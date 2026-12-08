"""Our own official MAIN tank traces, for a later fine-tune.

The files are the platform's own-seat ``training.jsonl`` exports and the job
records they belong to. A row is usable only when its metadata ``source_hash``
is the live official MAIN code hash named by the caller. TEST hashes and the
previous MAIN hash stay out. Opponent packets are not in these files: the
authenticated export is one seat, and this module refuses a file that mixes
seats.

Nothing here trains, posts, or reads a key.
"""

from __future__ import annotations

import glob
import hashlib
import json
import os

import numpy as np

from .clones import parse
from .state import potential, utility

SPLIT_MODES = ("chronological", "job_hash")

# Live official identities verified on 2026-11-30. The fine-tune config repeats
# the MAIN hash and the loader checks the file, so a later dump of the same
# entry can replace the directory without a code change. A different live hash
# is a config change, not a parser change.
MAIN_CODE_HASH = "0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe"
PREVIOUS_MAIN_CODE_HASH = "f597fd34ab5c361be54e17ff405deb2eb003d89cc36c535aea1a6f7a5b870c9a"
TEST_CODE_HASH = "26869856d763549bfe6ea1bb8dc88bab213441c35bca3a1a475a36b1eb26ea9a"
# MAIN version 13, live from the 17:45 HKT round of 2026-12-02
# (docs/tank/traces/2026-12-03_08hkt/manifest.json live_main).
V13_CODE_HASH = "3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04"
LOADOUT = "boost"

# The weights each live MAIN export plays. Every export so far is ``--mode argmax``, so each
# logged decision is that actor's own top option and its traces belong to it alone: a fine-tune
# of other weights on them reads another policy's decisions (docs/tank/V10_FINETUNE_PARADIGM.md).
LIVE_ACTORS = {
    MAIN_CODE_HASH: {"version": 12, "weights_sha256": "a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4",
                     "trained_decisions": 2000107094, "loadout": "boost", "mode": "argmax"},
    V13_CODE_HASH: {"version": 13, "weights_sha256": "582b829e8d58b86c909a178518059e4f24ff5ec42349c38181dfdaf8b4a9215a",
                    "trained_decisions": 2000194298, "loadout": "boost", "mode": "argmax"},
}  # fmt: skip

# Place 1 is upweighted. Place 4 does not pull the policy. Losses are not a
# negative push: every weight is >= 0, and the worse place is never heavier.
DEFAULT_PLACE_WEIGHT = {"1": 1.0, "2": 0.35, "3": 0.05, "4": 0.0}


def place_weights(table: dict | None = None) -> dict[int, float]:
    """``{1: w, 2: w, 3: w, 4: w}`` checked against the conservative order."""
    raw = dict(DEFAULT_PLACE_WEIGHT if table is None else table)
    out = {}
    for place in (1, 2, 3, 4):
        key = str(place) if str(place) in raw else place
        if key not in raw:
            raise ValueError(f"place weight {place} is missing")
        value = raw[key]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"place weight {place} is not a number")
        if value < 0:
            raise ValueError(f"place weight {place} is {value}: a loss is not a negative push")
        out[place] = float(value)
    if not (out[1] >= out[2] >= out[3] >= out[4]):
        raise ValueError(f"place weights must fall from place 1 to place 4, got {out}")
    if out[1] < 0.5:
        raise ValueError(f"place 1 weight {out[1]} is below 0.5")
    if out[3] > 0.15:
        raise ValueError(f"place 3 weight {out[3]} is above 0.15")
    if out[4] > 0.05:
        raise ValueError(f"place 4 weight {out[4]} is above 0.05")
    return out


def place_of(parsed: dict) -> int:
    """1-based place of the exported seat. Rank 0 is place 1."""
    ranks = (parsed.get("outcome") or {}).get("ranks")
    seat = parsed.get("seat")
    if not isinstance(ranks, list) or not isinstance(seat, int) or not 0 <= seat < len(ranks):
        raise ValueError("outcome ranks do not name this seat")
    rank = ranks[seat]
    if not isinstance(rank, int) or isinstance(rank, bool) or not 0 <= rank <= 3:
        raise ValueError(f"rank {rank!r} is not 0..3")
    return rank + 1


def admission(parsed: dict, code_hash: str, loadout: str = LOADOUT) -> tuple[bool, str]:
    """Whether one parsed export may enter the official-MAIN corpus, and why not."""
    if parsed.get("problem"):
        return False, str(parsed["problem"])
    who = parsed.get("who") or {}
    source = who.get("source_hash")
    if source == TEST_CODE_HASH:
        return False, "test_code_hash"
    if source == PREVIOUS_MAIN_CODE_HASH and source != code_hash:
        return False, "previous_main_code_hash"
    if source != code_hash:
        return False, "source_hash"
    if parsed.get("meta", {}).get("game_id") != "tank":
        return False, "game"
    outcome = parsed.get("outcome") or {}
    seat = parsed["seat"]
    faults = outcome.get("faults") or []
    if isinstance(faults, list) and seat < len(faults) and faults[seat]:
        return False, "seat_faults"
    if any(row.get("fault") for row in parsed["rows"]):
        return False, "row_fault"
    steps = [row.get("step") for row in parsed["rows"]]
    if steps != sorted(steps) or len(set(steps)) != len(steps):
        return False, "steps_not_in_order"
    load = parsed["rows"][0].get("action", {}).get("loadout")
    if load != loadout:
        return False, f"loadout_{load}"
    try:
        place_of(parsed)
    except ValueError as exc:
        return False, str(exc)
    return True, "ok"


def data_dirs(data: str | list[str] | tuple[str, ...]) -> list[str]:
    """Normalise a trace corpus argument (one path, ``os.pathsep``/comma-separated paths, or a list of paths)."""
    if isinstance(data, (list, tuple)):
        dirs = [str(d).strip() for d in data if str(d).strip()]
        if not dirs:
            raise ValueError("data directory list is empty")
        return dirs
    if not isinstance(data, str) or not data.strip():
        raise ValueError("data directory must be a path or non-empty list of paths")
    text = data.strip()
    if os.path.exists(text):
        return [text]
    for sep in (",", os.pathsep):
        if sep in text:
            dirs = [part.strip() for part in text.split(sep) if part.strip()]
            if dirs:
                return dirs
    return [text]


def corpus_blocker(data_dir: str | list[str] | tuple[str, ...]) -> str | None:
    """A sentence when any named directory was scaffolded but the bodies were not fetched."""
    for d in data_dirs(data_dir):
        path = os.path.join(d, "manifest.json")
        if not os.path.isfile(path):
            continue
        with open(path) as f:
            doc = json.load(f)
        if doc.get("fetch_status") == "blocked":
            return doc.get("blocker") or "official trace fetch is blocked"
    return None


def inventory_jobs(doc) -> list[dict]:
    """Rows of an attached train inventory. Accepts a list or an object with a job list."""
    if isinstance(doc, list):
        rows = doc
    elif isinstance(doc, dict):
        rows = None
        for key in ("jobs", "matches", "items"):
            if isinstance(doc.get(key), list):
                rows = doc[key]
                break
        if rows is None:
            raise ValueError("inventory has no job list")
    else:
        raise ValueError("inventory is not a list or object")
    return [row for row in rows if isinstance(row, dict)]


def _inv_id(row: dict) -> str | None:
    return row.get("id") or row.get("job_id")


def _inv_sha(row: dict) -> str | None:
    return row.get("training_sha256") or row.get("training_jsonl_sha256") or row.get("sha256")


def compare_inventory(downloaded: list[dict], inventory) -> dict:
    """Checksum and count check of a download against the collection inventory."""
    want = {}
    for row in inventory_jobs(inventory):
        job_id = _inv_id(row)
        if job_id:
            want[job_id] = row
    got = {}
    for row in downloaded:
        job_id = _inv_id(row)
        if job_id:
            got[job_id] = row
    missing = sorted(set(want) - set(got))
    extra = sorted(set(got) - set(want))
    mismatches = []
    for job_id, spec in want.items():
        have = got.get(job_id)
        if not have:
            continue
        checks = {
            "training_sha256": (_inv_sha(spec), have.get("training_sha256")),
            "source_hash": (spec.get("source_hash"), have.get("source_hash")),
            "rows": (spec.get("decision_rows", spec.get("rows")), have.get("rows")),
            "place": (spec.get("place"), have.get("place")),
        }
        for field, (expected, actual) in checks.items():
            if expected is None or actual is None:
                continue
            if expected != actual:
                mismatches.append({"id": job_id, "field": field, "inventory": expected, "downloaded": actual})
    return {
        "inventory_jobs": len(want),
        "downloaded_jobs": len(got),
        "missing": missing,
        "extra": extra,
        "mismatches": mismatches,
        "ok": not missing and not extra and not mismatches,
    }


def training_paths(data_dir: str) -> list[str]:
    """``*_training.jsonl`` files under ``data_dir``, excluding any nested ``excluded`` subdirectory."""
    found = glob.glob(os.path.join(data_dir, "**", "*_training.jsonl"), recursive=True)
    out = []
    for path in sorted(found):
        rel_parts = set(os.path.normpath(os.path.relpath(path, data_dir)).split(os.sep))
        if "excluded" in rel_parts:
            continue
        out.append(path)
    return out


def job_path(data_dir: str, job_id: str) -> str | None:
    for name in (
        os.path.join(data_dir, "jobs", f"{job_id}.json"),
        os.path.join(data_dir, "jobs", f"{job_id}_job.json"),
    ):
        if os.path.isfile(name):
            return name
    return None


def load_job(path: str | None) -> dict | None:
    if not path:
        return None
    with open(path) as f:
        doc = json.load(f)
    return doc if isinstance(doc, dict) else None


def opponents(job: dict | None, seat: int) -> list[dict]:
    """Display names of the other seats. No source, no weights, no packets."""
    if not job:
        return []
    out = []
    for person in job.get("participants") or []:
        if not isinstance(person, dict) or person.get("seat") == seat:
            continue
        out.append({
            "seat": person.get("seat"),
            "display_name": person.get("display_name"),
        })
    return out


def manifest_ids(manifest: dict, code_hash: str) -> set[str]:
    """Job ids a collection manifest admits for ``code_hash``.

    A manifest that marks its jobs with ``included_in_corpus`` admits the marked ones. A daily
    collection that inventories every version in its window (2026-12-03_08hkt) marks none and
    admits the jobs it lists under ``code_hash``.
    """
    jobs = [row for row in manifest.get("jobs") or [] if isinstance(row, dict)]
    if any("included_in_corpus" in row for row in jobs):
        return {row["id"] for row in jobs if row.get("included_in_corpus")}
    return {row["id"] for row in jobs if row.get("source_hash") == code_hash}


def load_matches(data_dir: str | list[str] | tuple[str, ...], code_hash: str,
                 loadout: str = LOADOUT) -> tuple[list[dict], list[dict]]:  # fmt: skip
    """Included matches and the rejects across one or more trace directories, deduplicated by ``job_id``.

    A ``manifest.json`` in a directory limits that directory to the job ids of ``manifest_ids``.
    A directory with no manifest is every non-excluded training file that passes ``admission``.
    """
    included, rejected = [], []
    seen_ids: set[str] = set()
    for single_dir in data_dirs(data_dir):
        wanted = None
        manifest_path = os.path.join(single_dir, "manifest.json")
        if os.path.isfile(manifest_path):
            with open(manifest_path) as f:
                manifest = json.load(f)
            wanted = manifest_ids(manifest, code_hash)
        for path in training_paths(single_dir):
            with open(path, "rb") as f:
                blob = f.read()
            parsed = parse(blob)
            job_id = (parsed.get("meta") or {}).get("job_id")
            if wanted is not None and job_id not in wanted:
                rejected.append({"file": os.path.basename(path), "job_id": job_id, "why": "not_in_manifest"})
                continue
            if job_id in seen_ids:
                rejected.append({"file": os.path.basename(path), "job_id": job_id, "why": "duplicate_job_id"})
                continue
            ok, why = admission(parsed, code_hash, loadout)
            if not ok:
                rejected.append({"file": os.path.basename(path), "job_id": job_id, "why": why,
                                 "source_hash": (parsed.get("who") or {}).get("source_hash")})
                continue
            seen_ids.add(job_id)
            job = load_job(job_path(single_dir, job_id))
            seat = parsed["seat"]
            included.append({
                "job_id": job_id,
                "file": path,
                "seat": seat,
                "place": place_of(parsed),
                "ranks": list(parsed["outcome"]["ranks"]),
                "rows": parsed["rows"],
                "seed": parsed["meta"].get("seed"),
                "created_at": (job or {}).get("created_at"),
                "source_hash": parsed["who"].get("source_hash"),
                "version_id": parsed["who"].get("version_id"),
                "agent_id": parsed["who"].get("agent_id"),
                "max_ticks": ((parsed.get("outcome") or {}).get("config") or {}).get("max_ticks", 1200),
                "opponents": opponents(job, seat),
                "loadout": loadout,
            })
    included.sort(key=lambda m: (m["created_at"] or "", m["job_id"]))
    return included, rejected


def outcome_track(match: dict) -> dict:
    """Per decision: tick and the score potential Phi; per match: the place utility u.

    Phi and u are the league's reward (``state.potential``, ``state.utility``; ``ppo.py``). The
    points of every seat come from the observation's ``board`` rows ``[seat, points, lives,
    alive]`` (``tank.sim.arena``), so a trace yields the same reward the league trained on.
    A board that does not list four seats, or disagrees with ``me.score``, is a ValueError.
    """
    seat = match["seat"]
    ticks, phi = [], []
    for row in match["rows"]:
        obs = row["observation"]
        points = [None] * 4
        for entry in obs.get("board") or []:
            if isinstance(entry, list) and len(entry) >= 2 and entry[0] in (0, 1, 2, 3):
                points[entry[0]] = entry[1]
        if any(not isinstance(p, (int, float)) or isinstance(p, bool) for p in points):
            raise ValueError(f"step {row.get('step')}: board does not give four seats' points")
        if obs.get("me", {}).get("score") != points[seat]:
            raise ValueError(f"step {row.get('step')}: board points {points[seat]} are not me.score {obs.get('me', {}).get('score')}")
        ticks.append(int(obs["tick"]))
        phi.append(potential(points, seat))
    ranks = match["ranks"]
    return {"tick": np.array(ticks, np.int32), "phi": np.array(phi, np.float32), "u": float(utility(ranks, seat))}


def split_holdout(matches: list[dict], share: float = 0.2, mode: str = "chronological") -> tuple[list[dict], list[dict]]:
    """Hold out ``share`` of matches by ``created_at`` (``chronological``) or ``sha256(job_id)`` (``job_hash``).

    Fewer than five matches hold nothing out: a unit corpus stays one piece.
    """
    if share < 0 or share >= 1:
        raise ValueError(f"holdout share {share}")
    if mode not in SPLIT_MODES:
        raise ValueError(f"split mode {mode!r}: expected one of {list(SPLIT_MODES)}")
    ordered = sorted(matches, key=lambda m: (m["created_at"] or "", m["job_id"]))
    n_hold = 0 if len(ordered) < 5 else max(1, int(round(len(ordered) * share)))
    if not n_hold:
        return ordered, []
    if mode == "job_hash":
        ranked = sorted(ordered, key=lambda m: (hashlib.sha256(str(m["job_id"]).encode()).hexdigest(), m["job_id"]))
        held_ids = {m["job_id"] for m in ranked[-n_hold:]}
    else:
        held_ids = {m["job_id"] for m in ordered[-n_hold:]}
    train = [m for m in ordered if m["job_id"] not in held_ids]
    held = [m for m in ordered if m["job_id"] in held_ids]
    return train, held
