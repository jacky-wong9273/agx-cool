"""Stage the 54 sealed public training projections.

The bytes are in `poker/caiduo_hbc/data`, named `{job_id}_seat{seat}.jsonl`.
A checkout copies a file into the job data directory when its sha256 matches
the sealed manifest. Files that already match are left in place and are not
downloaded. A missing file or a hash mismatch is an error. The account-key
GET runs only when the operator passes `--refresh` and `agx_cool_api_key` is
set. The key is not printed and is not put in the URL.

Unauthenticated `training.jsonl` is left to the server (it is HTTP 404).
"""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

from poker.caiduo_hbc.errors import RecipeError
from poker.caiduo_hbc.preflight import assert_isolated_dir, redact
from poker.caiduo_hbc.protocol import file_for, load_protocol
from poker.caiduo_hbc.schema import file_sha256
from poker.caiduo_hbc.sealed import API_BASE, KEY_ENV

SEALED_RELATIVE = "poker/caiduo_hbc/data"


def sealed_data_dir() -> Path:
    return Path(__file__).resolve().parent / "data"


def training_url(job_id: str, seat: int) -> str:
    return f"{API_BASE}/jobs/{job_id}/training.jsonl?seat={seat}"


def api_key() -> str:
    key = os.environ.get(KEY_ENV, "")
    if not key:
        raise RecipeError(f"{KEY_ENV} is not set")
    return key


def retry_delay(header: str | None) -> int:
    """Seconds to wait after HTTP 429. Clamped so a bad header cannot stall the fetch."""
    try:
        delay = int(str(header).strip())
    except (TypeError, ValueError):
        delay = 60
    return min(max(delay, 1), 120)


def _get(url: str, key: str | None, timeout: int, attempts: int = 6) -> tuple[int, str | None, bytes]:
    headers = {"Accept": "application/x-ndjson, application/octet-stream, */*"}
    if key is not None:
        headers["Authorization"] = f"Bearer {key}"
    last_error: RecipeError | None = None
    for attempt in range(attempts):
        request = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return response.status, response.headers.get("x-request-id"), response.read()
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", "replace")
            request_id = exc.headers.get("x-request-id") if exc.headers else None
            last_error = RecipeError(
                f"HTTP {exc.code} x-request-id {request_id} {redact(body)[:240]}"
            )
            if exc.code == 429 and attempt + 1 < attempts:
                delay = retry_delay(exc.headers.get("retry-after") if exc.headers else None)
                print(f"HTTP 429 x-request-id {request_id} waiting {delay}s", flush=True)
                time.sleep(delay)
                continue
            raise last_error from exc
    if last_error is not None:
        raise last_error
    raise RecipeError("GET failed")


def _read_match(path: Path, job: dict) -> tuple[bool, str, bytes | None]:
    expected = job["sha256"]
    expected_bytes = int(job["bytes"])
    if not path.is_file():
        return (
            False,
            f"missing {path} (sealed sha256 {expected}, {expected_bytes} bytes)",
            None,
        )
    raw = path.read_bytes()
    digest = file_sha256(raw)
    if digest == expected and len(raw) == expected_bytes:
        return True, "", raw
    return (
        False,
        (
            f"{path} sha256 {digest} ({len(raw)} bytes) does not match the sealed manifest "
            f"{expected} ({expected_bytes} bytes)"
        ),
        None,
    )


def _write_bytes(path: Path, body: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".partial")
    tmp.write_bytes(body)
    tmp.replace(path)


def _record(job: dict, status: str, path: Path, **extra: object) -> dict:
    row = {
        "job_id": job["job_id"],
        "seat": job["seat"],
        "status": status,
        "sha256": job["sha256"],
        "bytes": path.stat().st_size,
    }
    row.update(extra)
    return row


def _copy_sealed(dest: Path, job: dict, body: bytes) -> dict:
    _write_bytes(dest, body)
    ok, fact, _raw = _read_match(dest, job)
    if not ok:
        raise RecipeError(f"{job['job_id']}: copy failed; {fact}")
    return _record(job, "copied", dest)


def stage_job(
    data_dir: Path,
    job: dict,
    *,
    refresh: bool = False,
    sealed_root: Path | None = None,
) -> dict:
    """Put one sealed file into `data_dir`.

    The default path reads the vendored tree and does not open a connection.
    `--refresh` downloads only when neither the tree nor `data_dir` matches.
    """
    root = sealed_data_dir() if sealed_root is None else sealed_root
    name = file_for(job)
    dest = data_dir / name
    source = root / name
    source_ok, source_fact, source_body = _read_match(source, job)
    dest_ok, dest_fact, _dest_body = _read_match(dest, job)

    if not refresh:
        if not source_ok:
            detail = source_fact if dest_ok else f"{source_fact}; {dest_fact}"
            raise RecipeError(f"{job['job_id']}: {detail}; not fetching")
        if dest_ok:
            return _record(job, "cached", dest)
        if source_body is None:
            raise RecipeError(f"{job['job_id']}: sealed file matched but the bytes were not read")
        return _copy_sealed(dest, job, source_body)

    if dest_ok:
        return _record(job, "cached", dest)
    if source_ok and source.resolve() != dest.resolve():
        if source_body is None:
            raise RecipeError(f"{job['job_id']}: sealed file matched but the bytes were not read")
        return _copy_sealed(dest, job, source_body)
    key = os.environ.get(KEY_ENV, "")
    if not key:
        raise RecipeError(
            f"{KEY_ENV} is not set; refresh was requested; "
            f"{job['job_id']}: {source_fact}; {dest_fact}"
        )
    return fetch_job(data_dir, job, key)


def fetch_job(data_dir: Path, job: dict, key: str) -> dict:
    path = data_dir / file_for(job)
    if path.is_file():
        digest = file_sha256(path.read_bytes())
        if digest == job["sha256"] and path.stat().st_size == int(job["bytes"]):
            return _record(job, "cached", path)
    url = training_url(job["job_id"], int(job["seat"]))
    if key and key in url:
        raise RecipeError("refusing to put the account key in the training URL")
    status, request_id, body = _get(url, key, timeout=120)
    digest = file_sha256(body)
    if digest != job["sha256"] or len(body) != int(job["bytes"]):
        raise RecipeError(
            f"{job['job_id']} sha256 {digest} ({len(body)} bytes) does not match the sealed manifest "
            f"{job['sha256']} ({job['bytes']} bytes) (x-request-id {request_id})"
        )
    _write_bytes(path, body)
    return _record(job, "fetched", path, http=status, x_request_id=request_id)


def stage_sealed(
    data_dir: Path,
    doc: dict | None = None,
    *,
    refresh: bool = False,
    protocol_path: Path | None = None,
    sealed_root: Path | None = None,
) -> dict:
    if doc is None:
        doc = load_protocol(protocol_path)
    data_dir.mkdir(parents=True, exist_ok=True)
    rows = [
        stage_job(data_dir, job, refresh=refresh, sealed_root=sealed_root) for job in doc["jobs"]
    ]
    return {
        "files": len(rows),
        "fetched": sum(1 for row in rows if row["status"] == "fetched"),
        "cached": sum(1 for row in rows if row["status"] == "cached"),
        "copied": sum(1 for row in rows if row["status"] == "copied"),
        "bytes": sum(int(row["bytes"]) for row in rows),
        "jobs": rows,
    }


def fetch_all(
    data_dir: Path,
    protocol_path: Path | None = None,
    *,
    refresh: bool = False,
) -> dict:
    return stage_sealed(data_dir, refresh=refresh, protocol_path=protocol_path)


def main(argv: list[str] | None = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(
        description="Copy the 54 sealed training files into the data directory."
    )
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--protocol", type=Path, default=None)
    parser.add_argument(
        "--refresh",
        action="store_true",
        help=(
            "Download a file only when it does not match the sealed sha256. "
            "Requires the account key in the environment. "
            "The locked sbatch does not pass this flag."
        ),
    )
    args = parser.parse_args(argv)
    try:
        data_dir = assert_isolated_dir(args.data_dir, "data dir")
        report = fetch_all(data_dir, args.protocol, refresh=args.refresh)
    except RecipeError as exc:
        print(f"caiduo-hbc fetch: {redact(str(exc))}", flush=True)
        return 1
    log_path = data_dir / "fetch_log.json"
    log_path.write_text(json.dumps(report, indent=2) + "\n")
    print(
        "files {files} fetched {fetched} cached {cached} copied {copied} bytes {bytes}".format(
            **report
        ),
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
