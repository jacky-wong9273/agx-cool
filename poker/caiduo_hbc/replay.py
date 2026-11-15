"""Replay check on train and inner ids only, before the first gradient.

The expected body is `agx.public-replay.v1` with `streams.public_events`.
Board cards and the public action list are compared to the training
observation. The observation's action list is the public table, which is the
applied action where requested and applied differ. Showdown holes are not
read. If the body is not that shape, the top-level keys are recorded and the
check is skipped. Holdout replays are not requested.
"""

from __future__ import annotations

import json
import os
from collections import defaultdict
from pathlib import Path

from poker.caiduo_hbc.errors import RecipeError
from poker.caiduo_hbc.fetch import _get, api_key
from poker.caiduo_hbc.protocol import file_for
from poker.caiduo_hbc.schema import inspect_edges, is_int, load_decision_lines
from poker.caiduo_hbc.sealed import API_BASE, KEY_ENV, REPLAY_SCHEMA


def replay_url(job_id: str) -> str:
    return f"{API_BASE}/jobs/{job_id}/replay.json"


def _public_tuple(action: dict) -> tuple:
    return (
        action.get("seat"),
        action.get("player"),
        action.get("street"),
        action.get("type"),
        action.get("to") if is_int(action.get("to")) else action.get("to"),
    )


def _replay_tuple(event: dict) -> tuple:
    return (
        event.get("seat"),
        event.get("player"),
        event.get("street"),
        event.get("action"),
        event.get("to") if is_int(event.get("to")) else event.get("to"),
    )


def shape_report(doc: object) -> dict | None:
    """Return a skip record when the body is not the expected public replay."""
    if not isinstance(doc, dict):
        return {"status": "skipped", "reason": "body is not an object", "top_keys": []}
    if doc.get("schema") != REPLAY_SCHEMA or not isinstance(doc.get("streams"), dict):
        return {
            "status": "skipped",
            "reason": "schema or streams",
            "top_keys": sorted(doc.keys()),
        }
    events = doc["streams"].get("public_events")
    if not isinstance(events, list):
        return {
            "status": "skipped",
            "reason": "public_events",
            "top_keys": sorted(doc.keys()),
            "stream_keys": sorted(doc["streams"].keys()),
        }
    act = next((event for event in events if isinstance(event, dict) and event.get("event") == "act"), None)
    needed = {"seat", "player", "street", "action", "to"}
    if act is None or not needed <= set(act):
        return {
            "status": "skipped",
            "reason": "act fields",
            "top_keys": sorted(doc.keys()),
            "act_keys": sorted(act.keys()) if isinstance(act, dict) else [],
        }
    return None


def compare_job(rows: list[dict], doc: dict, seat: int, job_id: str) -> None:
    events = doc["streams"]["public_events"]
    acts: dict[tuple, list] = defaultdict(list)
    boards: dict[tuple, dict] = defaultdict(lambda: {"preflop": []})
    for event in events:
        if not isinstance(event, dict):
            continue
        # Holes on hand_start are not read.
        key = (event.get("rotation"), event.get("hand"))
        kind = event.get("event")
        if kind == "act":
            acts[key].append(event)
        elif kind == "street":
            board = event.get("board")
            if not isinstance(board, list):
                raise RecipeError(f"{job_id} street event has no board list")
            boards[key][event.get("street")] = list(board)
        elif kind == "deal" and event.get("street") == "preflop":
            cards = event.get("cards") or []
            if isinstance(cards, list):
                boards[key]["preflop"] = list(cards)
    grouped: dict[tuple, list] = defaultdict(list)
    for row in rows:
        obs = row["observation"]
        grouped[(obs.get("rotation"), obs.get("hand"))].append(row)
    for key, decisions in grouped.items():
        hand_acts = acts.get(key, [])
        hero_at = [index for index, event in enumerate(hand_acts) if event.get("player") == seat]
        if len(hero_at) != len(decisions):
            raise RecipeError(
                f"{job_id} hand {key} replay hero acts {len(hero_at)} "
                f"versus training decisions {len(decisions)}"
            )
        hand_boards = boards.get(key, {"preflop": []})
        for row, act_index in zip(decisions, hero_at):
            obs = row["observation"]
            prior = hand_acts[:act_index]
            left = [_public_tuple(action) for action in obs.get("actions") or []]
            right = [_replay_tuple(event) for event in prior]
            if left != right:
                raise RecipeError(
                    f"{job_id} hand {key} public action list mismatch "
                    f"({len(left)} training vs {len(right)} replay)"
                )
            street = obs.get("street")
            if street not in hand_boards:
                raise RecipeError(f"{job_id} hand {key} has no replay board for {street}")
            if list(hand_boards[street]) != list(obs.get("board") or []):
                raise RecipeError(f"{job_id} hand {key} board mismatch on {street}")


def load_replay(cache: Path, job_id: str) -> dict:
    path = cache / f"{job_id}.json"
    if path.is_file():
        return json.loads(path.read_text())
    url = replay_url(job_id)
    try:
        _status, _request_id, body = _get(url, key=None, timeout=180)
    except RecipeError as exc:
        if not os.environ.get(KEY_ENV, ""):
            raise RecipeError(
                f"{job_id} public replay GET failed ({exc}); "
                f"{KEY_ENV} is unset, so the fit is not retrying with an account key"
            ) from exc
        _status, _request_id, body = _get(url, key=api_key(), timeout=180)
    try:
        doc = json.loads(body)
    except json.JSONDecodeError as exc:
        raise RecipeError(f"{job_id} replay is not json") from exc
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(body)
    return doc


def check_jobs(data_dir: Path, jobs: list[dict]) -> dict:
    for job in jobs:
        if job["role"] not in ("train", "inner"):
            raise RecipeError("replay check refuses a holdout id")
    cache = data_dir / "replays"
    skipped = []
    checked = 0
    decisions = 0
    for job in jobs:
        path = data_dir / file_for(job)
        inspect_edges(path, job)
        doc = load_replay(cache, job["job_id"])
        skip = shape_report(doc)
        if skip is not None:
            skip["job_id"] = job["job_id"]
            skipped.append(skip)
            continue
        rows = load_decision_lines(path, job)
        compare_job(rows, doc, int(job["seat"]), job["job_id"])
        checked += 1
        decisions += len(rows)
    return {
        "checked_jobs": checked,
        "checked_decisions": decisions,
        "skipped": skipped,
        "holdout_replays_read": 0,
    }
