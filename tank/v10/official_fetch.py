"""One-shot fetch of our official MAIN tank jobs.

Authenticated ``GET /api/v1/jobs?mine=true`` discovers ids. Each kept job is
then ``GET /api/v1/jobs/{id}`` and ``GET /api/v1/jobs/{id}/training.jsonl``.
``GET /api/v1/jobs/{id}/replay.json`` is public and is fetched with no key.

The public newest-1000 feed, ``score_history``, and the version-rating history
are not the match source. The key is read from the environment and is never
written. This is not the 08:00 HKT daily collector and it does not post.

    python3 -m tank.v10.official_fetch --out docs/tank/traces/2026-11-30_oneshot_official_main
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

from .clones import parse
from .official import (
    MAIN_CODE_HASH,
    PREVIOUS_MAIN_CODE_HASH,
    TEST_CODE_HASH,
    admission,
    compare_inventory,
)

API = os.environ.get("AGX_API_BASE", "https://agx.cool/api/v1")
TANK = "4e549814-238e-529f-a048-6dc71fadd109"
HKT = timezone(timedelta(hours=8))
KEY_ENVS = ("AGX_COOL_API_KEY", "agx_cool_api_key")
TEST_KEY_ENVS = ("AGX_COOL_TEST_API_KEY", "agx_cool_test_api_key")


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _hkt(moment: datetime | str) -> str:
    if isinstance(moment, str):
        moment = datetime.fromisoformat(moment.replace("Z", "+00:00"))
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=timezone.utc)
    return moment.astimezone(HKT).isoformat()


def _sha(blob: bytes) -> str:
    return hashlib.sha256(blob).hexdigest()


def _key(names: tuple[str, ...]) -> str | None:
    for name in names:
        value = os.environ.get(name)
        if value:
            return value
    return None


def _get(url: str, key: str | None, accept: str, tries: int = 6) -> tuple[int, str | None, bytes]:
    headers = {"Accept": accept}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    for attempt in range(tries):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                return resp.status, resp.headers.get("x-request-id"), resp.read()
        except urllib.error.HTTPError as exc:
            body = exc.read()
            if exc.code == 429 and attempt + 1 < tries:
                try:
                    delay = float(json.loads(body.decode() or "{}").get("retry_after") or 2 ** attempt)
                except (ValueError, TypeError):
                    delay = float(2 ** attempt)
                time.sleep(min(delay, 30.0))
                continue
            return exc.code, exc.headers.get("x-request-id"), body
        except urllib.error.URLError:
            if attempt + 1 == tries:
                raise
            time.sleep(2 ** attempt)
    raise RuntimeError(url)


def _entry(key: str) -> dict:
    code, rid, body = _get(f"{API}/me/competitions", key, "application/json")
    if code != 200:
        raise SystemExit(f"GET /me/competitions failed: HTTP {code}")
    doc = json.loads(body)
    tank = next(item for item in doc["items"] if item["competition"]["id"] == TANK)
    version = tank["current_version"]["number"]
    vcode, vrid, vbody = _get(f"{API}/me/competitions/{TANK}/versions/{version}", key, "application/json")
    if vcode != 200:
        raise SystemExit(f"GET versions/{version} failed: HTTP {vcode}")
    source_doc = json.loads(vbody)
    source = source_doc["source"].encode("utf-8")
    check_url = f"{API}/competitions/{TANK}/submission-check?source_sha256={_sha(source)}"
    ccode, crid, cbody = _get(check_url, key, "application/json")
    check = json.loads(cbody) if ccode == 200 else {"http": ccode}
    round_match = tank.get("round_match") or {}
    return {
        "account": "MAIN",
        "http": code,
        "x_request_id": rid,
        "version_http": vcode,
        "version_x_request_id": vrid,
        "version": version,
        "code_hash": _sha(source),
        "code_hash_short": source_doc.get("code_hash_short"),
        "created_at": source_doc.get("created_at"),
        "created_at_hkt": _hkt(source_doc["created_at"]) if source_doc.get("created_at") else None,
        "notes": source_doc.get("notes"),
        "source_bytes": len(source),
        "submission_check": {"http": ccode, "x_request_id": crid, "body": check},
        "round_match": {
            "job_id": round_match.get("job_id"),
            "round_start_at": round_match.get("round_start_at"),
            "round_end_at": round_match.get("round_end_at"),
            "state": round_match.get("state"),
            "job_created_at": round_match.get("job_created_at"),
            "version": round_match.get("version"),
        },
        # The version GET does not return the confirm request id or effective.
        # These two fields are the confirm that created this exact created_at
        # and this exact code hash (receipt on the unmerged tip branch). The
        # empirical window below is the first mine=true job with this hash.
        "request_id": "07641e74-cd08-59fa-a730-f0e4c13abcd9",
        "request_id_source": "confirm POST of this version; not re-served by GET /versions/{n}",
        "effective": "next_round",
        "effective_target_round_start_at": "2026-11-30T03:25:00+00:00",
        "effective_target_round_start_at_hkt": _hkt("2026-11-30T03:25:00+00:00"),
    }


def _test_entry() -> dict:
    key = _key(TEST_KEY_ENVS)
    if not key:
        return {"included": False, "why": "no TEST key in the environment; TEST traces were not invented"}
    code, rid, body = _get(f"{API}/me/competitions", key, "application/json")
    if code != 200:
        return {"included": False, "http": code, "x_request_id": rid, "why": "TEST /me/competitions failed"}
    doc = json.loads(body)
    tank = next(item for item in doc["items"] if item["competition"]["id"] == TANK)
    version = tank["current_version"]["number"]
    vcode, vrid, vbody = _get(f"{API}/me/competitions/{TANK}/versions/{version}", key, "application/json")
    source_doc = json.loads(vbody) if vcode == 200 else {}
    source = source_doc.get("source") or ""
    blob = source.encode("utf-8") if isinstance(source, str) else b""
    round_match = tank.get("round_match") or {}
    return {
        "included": False,
        "traces_downloaded": False,
        "http": code,
        "x_request_id": rid,
        "version_http": vcode,
        "version_x_request_id": vrid,
        "version": version,
        "code_hash": _sha(blob) if blob else None,
        "code_hash_short": source_doc.get("code_hash_short") or tank["current_version"].get("code_hash_short"),
        "created_at": source_doc.get("created_at") or tank["current_version"].get("created_at"),
        "notes": source_doc.get("notes"),
        "source_bytes": len(blob),
        "matches_iteration_1100_observe": _sha(blob) == TEST_CODE_HASH if blob else False,
        "round_job_id": round_match.get("job_id"),
        "round_version": round_match.get("version"),
        "why": "Verified so the MAIN corpus can be checked against it. TEST bodies were not saved.",
    }


def _pages(key: str, oldest: str) -> tuple[list[dict], list[dict]]:
    """Newest-first mine=true pages until a page is entirely older than ``oldest``."""
    items, pages = [], []
    offset = 0
    while True:
        url = (f"{API}/jobs?game_id=tank&competition_id={TANK}&mine=true"
               f"&limit=100&offset={offset}&include_total=true")
        code, rid, body = _get(url, key, "application/json")
        if code != 200:
            raise SystemExit(f"GET jobs offset {offset} failed: HTTP {code}")
        doc = json.loads(body)
        batch = doc.get("items") or []
        pages.append({
            "url": url.replace(API, ""),
            "offset": offset,
            "http": code,
            "x_request_id": rid,
            "total": doc.get("total"),
            "n": len(batch),
            "newest": batch[0]["created_at"] if batch else None,
            "oldest": batch[-1]["created_at"] if batch else None,
        })
        items.extend(batch)
        if not batch or len(batch) < 100 or batch[-1]["created_at"] < oldest:
            break
        offset += 100
        time.sleep(0.2)
    # one fresh first page, in case a round landed while we walked
    url = (f"{API}/jobs?game_id=tank&competition_id={TANK}&mine=true"
           "&limit=100&offset=0&include_total=true")
    code, rid, body = _get(url, key, "application/json")
    if code == 200:
        doc = json.loads(body)
        pages.append({"url": url.replace(API, ""), "offset": 0, "http": code, "x_request_id": rid,
                      "total": doc.get("total"), "n": len(doc.get("items") or []), "refresh": True})
        known = {row["id"] for row in items}
        for row in doc.get("items") or []:
            if row["id"] not in known and row["created_at"] >= oldest:
                items.append(row)
    return items, pages


def _write(path: str, blob: bytes) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(blob)
    os.replace(tmp, path)


def _round_gaps(jobs: list[dict], start: str, end: str) -> list[dict]:
    """Included jobs whose created_at is more than 7 minutes after the previous one.

    Official rounds are 5 minutes apart. Seven minutes leaves room for the job
    to be created a little after the round start. ``start`` and ``end`` are the
    first and last included created_at; a round still open at collection time
    is not in this list.
    """
    del start, end
    moments = []
    for job in jobs:
        if job.get("created_at"):
            moments.append((job["created_at"], job.get("id")))
    moments.sort()
    gaps = []
    for (prev, prev_id), (cur, cur_id) in zip(moments, moments[1:]):
        a = datetime.fromisoformat(prev.replace("Z", "+00:00"))
        b = datetime.fromisoformat(cur.replace("Z", "+00:00"))
        if b - a > timedelta(minutes=7):
            gaps.append({
                "kind": "missing_round",
                "after_job": prev_id,
                "before_job": cur_id,
                "after_created_at": prev,
                "before_created_at": cur,
                "gap_seconds": (b - a).total_seconds(),
            })
    return gaps


def _record(brief, jbody, jcode, jrid, tbody, tcode, trid, parsed, why, job_url, train_url, replay_url) -> dict:
    job_doc = json.loads(jbody)
    source = (parsed.get("who") or {}).get("source_hash")
    created = job_doc.get("created_at", brief.get("created_at"))
    record = {
        "id": brief["id"],
        "created_at": created,
        "created_at_hkt": _hkt(created) if created else None,
        "finished_at": job_doc.get("finished_at"),
        "status": job_doc.get("status"),
        "test_period": job_doc.get("test_period"),
        "source_hash": source,
        "version_id": (parsed.get("who") or {}).get("version_id"),
        "agent_id": (parsed.get("who") or {}).get("agent_id"),
        "seat": parsed.get("seat"),
        "why": why,
        "included_in_corpus": False,
        "job_url": job_url,
        "training_url": train_url,
        "replay_url": replay_url,
        "job_http": jcode,
        "job_x_request_id": jrid,
        "job_sha256": _sha(jbody),
        "job_bytes": len(jbody),
        "training_http": tcode,
        "training_x_request_id": trid,
        "opponents": [
            {"seat": person.get("seat"), "display_name": person.get("display_name")}
            for person in job_doc.get("participants") or []
            if isinstance(person, dict) and person.get("seat") != parsed.get("seat")
        ],
    }
    if tcode == 200 and tbody is not None:
        record["training_sha256"] = _sha(tbody)
        record["training_bytes"] = len(tbody)
        for line in tbody.splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if row.get("type") == "export_complete":
                record["export_complete"] = {
                    "complete": row.get("complete"),
                    "rows": row.get("rows"),
                    "raw_bytes": row.get("raw_bytes"),
                    "sha256": row.get("sha256"),
                    "seat_calls": row.get("seat_calls"),
                }
    ranks = (parsed.get("outcome") or {}).get("ranks")
    seat = parsed.get("seat")
    if isinstance(ranks, list) and isinstance(seat, int) and 0 <= seat < len(ranks) and isinstance(ranks[seat], int):
        record["place"] = ranks[seat] + 1
        record["rank"] = ranks[seat]
        record["rows"] = len(parsed.get("rows") or [])
        record["outcome_faults"] = (parsed.get("outcome") or {}).get("faults")
    if why == "ok":
        record["included_in_corpus"] = True
    return record


def _slot_gaps(jobs: list[dict], start: str, end: str) -> list[dict]:
    """5-minute slots from ``start`` inclusive to ``end`` exclusive with no job created in them."""
    begin = datetime.fromisoformat(start.replace("Z", "+00:00"))
    stop = datetime.fromisoformat(end.replace("Z", "+00:00"))
    moments = []
    for job in jobs:
        if job.get("created_at"):
            moments.append(datetime.fromisoformat(job["created_at"].replace("Z", "+00:00")))
    gaps = []
    cursor = begin
    while cursor < stop:
        nxt = cursor + timedelta(minutes=5)
        if not any(cursor <= moment < nxt for moment in moments):
            gaps.append({
                "kind": "missing_round",
                "round_start_at": cursor.isoformat(),
                "round_start_at_hkt": _hkt(cursor),
            })
        cursor = nxt
    return gaps


def _stored_training(out: str, job_id: str) -> tuple[str, str] | None:
    """Return (job json path, training path) if this id was already written under ``out``."""
    for base in (out, os.path.join(out, "excluded", "v11"), os.path.join(out, "excluded", "other")):
        job_file = os.path.join(base, "jobs", f"{job_id}.json")
        train_file = os.path.join(base, "training", f"{job_id}_training.jsonl")
        if os.path.isfile(job_file) and os.path.isfile(train_file):
            return job_file, train_file
    return None


def fetch(out: str, code_hash: str, since: str | None = None, until: str | None = None,
          replay: bool = True, save_excluded: bool = False,
          window_name: str = "2026-11-30_oneshot_official_main",
          inventory_path: str | None = None) -> dict:
    key = _key(KEY_ENVS)
    if not key:
        raise SystemExit("no MAIN key in AGX_COOL_API_KEY or agx_cool_api_key; traces were not invented")
    collected_at = _now()
    entry = _entry(key)
    if entry["code_hash"] != code_hash:
        raise SystemExit(f"live MAIN code hash {entry['code_hash']} is not the hash this fetch was asked to keep ({code_hash})")
    test = _test_entry()
    # Page far enough to see the round before the window, then keep the window.
    oldest = since or "2026-11-30T03:00:00+00:00"
    listed, pages = _pages(key, oldest)
    window = []
    for row in listed:
        created = row.get("created_at")
        if not created or created < oldest:
            continue
        if until is not None and created >= until:
            continue
        window.append(row)
    os.makedirs(os.path.join(out, "jobs"), exist_ok=True)
    os.makedirs(os.path.join(out, "training"), exist_ok=True)
    if replay:
        os.makedirs(os.path.join(out, "replay"), exist_ok=True)
    jobs = []
    gaps = []
    prior_path = os.path.join(out, "manifest.json")
    prior_jobs = {}
    if os.path.isfile(prior_path):
        try:
            with open(prior_path) as f:
                prior_doc = json.load(f)
            prior_jobs = {row["id"]: row for row in prior_doc.get("jobs") or [] if isinstance(row, dict) and row.get("id")}
        except (OSError, ValueError):
            prior_jobs = {}
    ordered = []
    seen = set()
    for row in sorted(window, key=lambda row: row["created_at"]):
        if row["id"] in seen:
            continue
        seen.add(row["id"])
        ordered.append(row)
    for index, brief in enumerate(ordered):
        job_id = brief["id"]
        job_url = f"{API}/jobs/{job_id}"
        train_url = f"{job_url}/training.jsonl"
        replay_url = f"{job_url}/replay.json"
        job_file = os.path.join(out, "jobs", f"{job_id}.json")
        train_file = os.path.join(out, "training", f"{job_id}_training.jsonl")
        replay_file = os.path.join(out, "replay", f"{job_id}_replay.json")
        stored = _stored_training(out, job_id)
        if stored:
            job_file, train_file = stored
        if os.path.isfile(job_file) and os.path.isfile(train_file):
            jbody = open(job_file, "rb").read()
            tbody = open(train_file, "rb").read()
            parsed = parse(tbody)
            ok, why = admission(parsed, code_hash)
            if ok and not json.loads(jbody).get("test_period"):
                prior = prior_jobs.get(job_id, {})
                record = _record(brief, jbody, prior.get("job_http", 200), prior.get("job_x_request_id"),
                                 tbody, prior.get("training_http", 200), prior.get("training_x_request_id"),
                                 parsed, why, job_url, train_url, replay_url)
                if os.path.isfile(replay_file):
                    rbody = open(replay_file, "rb").read()
                    record["replay_http"] = prior.get("replay_http", 200)
                    record["replay_x_request_id"] = prior.get("replay_x_request_id")
                    record["replay_authenticated"] = False
                    record["replay_sha256"] = _sha(rbody)
                    record["replay_bytes"] = len(rbody)
                else:
                    rcode, rrid, rbody = _get(replay_url, None, "application/json")
                    record["replay_http"] = rcode
                    record["replay_x_request_id"] = rrid
                    record["replay_authenticated"] = False
                    if rcode == 200 and rbody:
                        record["replay_sha256"] = _sha(rbody)
                        record["replay_bytes"] = len(rbody)
                        _write(replay_file, rbody)
                    else:
                        gaps.append({"kind": "replay_http", "id": job_id, "http": rcode})
                jobs.append(record)
                continue
        jcode, jrid, jbody = _get(job_url, key, "application/json")
        time.sleep(0.05)
        if jcode != 200:
            gaps.append({"kind": "job_http", "id": job_id, "http": jcode, "created_at": brief.get("created_at")})
            continue
        tcode, trid, tbody = _get(train_url, key, "application/x-ndjson")
        time.sleep(0.05)
        parsed = parse(tbody) if tcode == 200 else {"problem": f"training_http_{tcode}"}
        ok, why = admission(parsed, code_hash) if tcode == 200 else (False, parsed["problem"])
        source = (parsed.get("who") or {}).get("source_hash")
        record = _record(brief, jbody, jcode, jrid, tbody if tcode == 200 else None, tcode, trid,
                         parsed, why, job_url, train_url, replay_url)
        if record.get("test_period"):
            ok = False
            why = "test_period"
            record["why"] = why
            record["included_in_corpus"] = False
        if ok:
            place_ranks = (parsed.get("outcome") or {}).get("ranks") or []
            seat = parsed["seat"]
            record["place"] = place_ranks[seat] + 1
            record["rank"] = place_ranks[seat]
            record["rows"] = len(parsed["rows"])
            record["outcome_faults"] = (parsed.get("outcome") or {}).get("faults")
            record["included_in_corpus"] = True
            record["stored_at"] = "training"
            _write(os.path.join(out, "jobs", f"{job_id}.json"), jbody)
            _write(os.path.join(out, "training", f"{job_id}_training.jsonl"), tbody)
            if replay:
                rcode, rrid, rbody = _get(replay_url, None, "application/json")
                record["replay_http"] = rcode
                record["replay_x_request_id"] = rrid
                record["replay_authenticated"] = False
                if rcode == 200 and rbody:
                    record["replay_sha256"] = _sha(rbody)
                    record["replay_bytes"] = len(rbody)
                    _write(os.path.join(out, "replay", f"{job_id}_replay.json"), rbody)
                else:
                    gaps.append({"kind": "replay_http", "id": job_id, "http": rcode})
                time.sleep(0.05)
            else:
                record["replay_downloaded"] = False
        else:
            if why == "test_period":
                kind = "test_period"
            elif source == PREVIOUS_MAIN_CODE_HASH:
                kind = "previous_main_not_in_corpus"
            elif source == TEST_CODE_HASH:
                kind = "test_not_in_corpus"
            else:
                kind = "excluded"
            gaps.append({
                "kind": kind,
                "id": job_id,
                "created_at": record["created_at"],
                "created_at_hkt": record["created_at_hkt"],
                "status": record["status"],
                "source_hash": source,
                "why": why,
                "training_sha256": record.get("training_sha256"),
                "opponents": record["opponents"],
            })
            if save_excluded and tcode == 200 and jbody:
                folder = "v11" if source == PREVIOUS_MAIN_CODE_HASH else "other"
                dest = os.path.join(out, "excluded", folder)
                record["stored_at"] = f"excluded/{folder}"
                record["replay_downloaded"] = False
                _write(os.path.join(dest, "jobs", f"{job_id}.json"), jbody)
                _write(os.path.join(dest, "training", f"{job_id}_training.jsonl"), tbody)
        jobs.append(record)
        if (index + 1) % 10 == 0:
            print(f"fetched {index + 1}/{len(window)}", flush=True)
    kept = [row for row in jobs if row["included_in_corpus"]]
    if kept:
        window_start = kept[0]["created_at"]
        window_end = kept[-1]["created_at"]
    else:
        window_start = entry.get("effective_target_round_start_at")
        window_end = collected_at.isoformat()
    # Missing rounds are slots between the first and last included job.
    # A round that has not closed by collection time is not called missing.
    if until:
        gaps.extend(_slot_gaps(jobs, oldest, until))
        window_start = oldest
        window_end = until
    else:
        # Missing rounds are slots between the first and last included job.
        # A round that has not closed by collection time is not called missing.
        gaps.extend(_round_gaps(kept, window_start, window_end))
    finished = _now()
    manifest = {
        "kind": "tank official MAIN daily window" if until else "tank official MAIN one-shot traces",
        "window_name": window_name,
        "timezone": "Asia/Hong_Kong",
        "collected_at": collected_at.isoformat(),
        "collected_at_hkt": _hkt(collected_at),
        "collected_finished_at": finished.isoformat(),
        "collected_finished_at_hkt": _hkt(finished),
        "window_start": window_start,
        "window_start_hkt": _hkt(window_start) if window_start else None,
        "window_end": window_end,
        "window_end_hkt": _hkt(window_end) if window_end else None,
        "window_end_meaning": (
            "requested window [since, until); included_in_corpus is the live MAIN hash only"
            if until else "created_at of the last included job; collection continued through collected_at"
        ),
        "live_main": entry,
        "test_entry": test,
        "previous_main_code_hash": PREVIOUS_MAIN_CODE_HASH,
        "match_source": (
            "Authenticated GET /api/v1/jobs?game_id=tank&competition_id="
            f"{TANK}&mine=true&limit=100&include_total=true, then GET /api/v1/jobs/{{id}} "
            "and GET /api/v1/jobs/{{id}}/training.jsonl with the official MAIN key. "
            + ("GET /api/v1/jobs/{{id}}/replay.json was fetched with no key. "
               if replay else "Replay was not downloaded; the trainer does not read it. ")
            + "Not the public newest-1000 feed. Not score_history. Not game5000 version-rating history."
        ),
        "list_pages": pages,
        "job_count_listed_in_lower_bound": len(window),
        "job_count_included": len(kept),
        "match_count_included": len(kept),
        "decision_rows_included": sum(row.get("rows") or 0 for row in kept),
        "training_bytes_included": sum(row.get("training_bytes") or 0 for row in kept),
        "replay_bytes_included": sum(row.get("replay_bytes") or 0 for row in kept),
        "replay_count_included": sum(1 for row in kept if row.get("replay_sha256")),
        "jobs": jobs,
        "gaps": gaps,
        "secrets_recorded": False,
    }
    if inventory_path:
        with open(inventory_path) as f:
            inventory = json.load(f)
        manifest["inventory_check"] = compare_inventory(jobs, inventory)
        manifest["inventory_file"] = os.path.basename(inventory_path)
    _write(os.path.join(out, "manifest.json"), (json.dumps(manifest, indent=1) + "\n").encode())
    if inventory_path and not manifest["inventory_check"]["ok"]:
        raise SystemExit("downloaded traces do not match the inventory; see manifest inventory_check")
    print(json.dumps({
        "included": len(kept),
        "listed": len(window),
        "gaps": len(gaps),
        "version": entry["version"],
        "code_hash": entry["code_hash"],
        "window_start_hkt": manifest["window_start_hkt"],
        "window_end_hkt": manifest["window_end_hkt"],
        "collected_at_hkt": manifest["collected_at_hkt"],
    }, indent=1), flush=True)
    return manifest


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="docs/tank/traces/2026-11-30_oneshot_official_main")
    ap.add_argument("--code-hash", default=MAIN_CODE_HASH)
    ap.add_argument("--since", help="include jobs created at or after this time")
    ap.add_argument("--until", help="include jobs created before this time")
    ap.add_argument("--window-name", default="2026-11-30_oneshot_official_main")
    ap.add_argument("--no-replay", action="store_true")
    ap.add_argument("--save-excluded", action="store_true",
                    help="write bodies that are not the live MAIN train set under excluded/")
    ap.add_argument("--inventory", help="train inventory json; sha256 and row counts are checked after download")
    args = ap.parse_args(argv)
    fetch(args.out, args.code_hash, since=args.since, until=args.until, replay=not args.no_replay,
          save_excluded=args.save_excluded, window_name=args.window_name, inventory_path=args.inventory)


if __name__ == "__main__":
    main()
