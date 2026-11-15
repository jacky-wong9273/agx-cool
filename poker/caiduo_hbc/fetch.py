"""Account-key GET of the 54 public training projections.

Unauthenticated training.jsonl is left to the server (it is HTTP 404). The key
is read from `agx_cool_api_key` and is not printed. Files that already match
the sealed sha256 are not downloaded again.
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


def fetch_job(data_dir: Path, job: dict, key: str) -> dict:
    path = data_dir / file_for(job)
    if path.is_file():
        digest = file_sha256(path.read_bytes())
        if digest == job["sha256"]:
            return {
                "job_id": job["job_id"],
                "seat": job["seat"],
                "status": "cached",
                "sha256": digest,
                "bytes": path.stat().st_size,
            }
    url = training_url(job["job_id"], int(job["seat"]))
    if key and key in url:
        raise RecipeError("refusing to put the account key in the training URL")
    status, request_id, body = _get(url, key, timeout=120)
    digest = file_sha256(body)
    if digest != job["sha256"]:
        raise RecipeError(
            f"{job['job_id']} sha256 {digest} does not match the sealed manifest "
            f"(x-request-id {request_id})"
        )
    tmp = path.with_suffix(path.suffix + ".partial")
    tmp.write_bytes(body)
    tmp.replace(path)
    return {
        "job_id": job["job_id"],
        "seat": job["seat"],
        "status": "fetched",
        "http": status,
        "x_request_id": request_id,
        "sha256": digest,
        "bytes": len(body),
    }


def fetch_all(data_dir: Path, protocol_path: Path | None = None) -> dict:
    doc = load_protocol(protocol_path)
    key = api_key()
    data_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for job in doc["jobs"]:
        rows.append(fetch_job(data_dir, job, key))
    return {
        "files": len(rows),
        "fetched": sum(1 for row in rows if row["status"] == "fetched"),
        "cached": sum(1 for row in rows if row["status"] == "cached"),
        "bytes": sum(int(row["bytes"]) for row in rows),
        "jobs": rows,
    }


def main(argv: list[str] | None = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(description="Fetch the 54 sealed training.jsonl files.")
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--protocol", type=Path, default=None)
    args = parser.parse_args(argv)
    try:
        data_dir = assert_isolated_dir(args.data_dir, "data dir")
        report = fetch_all(data_dir, args.protocol)
    except RecipeError as exc:
        print(f"caiduo-hbc fetch: {redact(str(exc))}", flush=True)
        return 1
    log_path = data_dir / "fetch_log.json"
    log_path.write_text(json.dumps(report, indent=2) + "\n")
    print(
        f"files {report['files']} fetched {report['fetched']} cached {report['cached']} bytes {report['bytes']}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
