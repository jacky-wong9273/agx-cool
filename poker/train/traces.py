"""Official AGX Cool poker match traces: discovery, integrity, attribution, replay re-simulation.

Inputs are the public files of official `poker-4-cash` (rsi-poker-4.1) jobs as
the daily collections store them (`jobs/{id}.json`, `training/{id}_training.jsonl`,
`replay/{id}_replay.json`, optional `manifest.json`), or loose files whose names
carry the job id. Every row this module yields comes from one of those files
and keeps its file and line (export) or `$.streams.public_events[i]` (replay).
Nothing is invented: a file that fails a check is refused, never repaired.

Integrity:

- training export (`agent-tournament.training-export.v2` or `.v3`): metadata
  first, one `outcome`, `export_complete` last, whose `rows`, `raw_bytes`, and
  `sha256` (over each decision line plus its newline) match and whose
  `seat_calls` names only our participant
- public replay (`agx.public-replay.v1`, descriptor `agent-tournament.replay.v2`):
  `complete`, and the `public_events` row count, byte count, and sha256 over its
  compact JSON lines match the descriptor
- job JSON: `game_id` poker, `status` succeeded, the competition (MAIN poker
  unless told otherwise)
- a corpus `manifest.json` that lists a file must agree on its sha256 and size

Attribution (`docs/poker/DESIGN_cash_rnn_trace_ft.md`, section 3). Our agent is
one participant index `p`, fixed for the match. `p` is the export row `seat`,
`observation.player`, `observation.me.player`, the v2 metadata's single
participant (or the v3 metadata's top-level `seat`), the job JSON participant
with `is_mine`, and the replay `player` (`A[chair]`). `observation.seat` is the
chair, which moves every 40-hand phase; `players[i].seat == i` is chair order.
All of those must agree. Display names, participant 0, and file order are
never read.

Re-simulation (`replay_hands`): each replay hand is replayed in `poker.sim` with
the deck the replay publishes (every seat's holes from `hand_start`, then the
board). The `holes` field of `hand_start` is the only hidden information in
the replay; it only drives the simulator. Each acting seat's view is `Hand.observation(seat)`
(own cards only) through `official.official_view` and `normalize_legal` (the
platform's `canRaise` / `legal` vocabulary), with `recent` rebuilt from
public `award` and `show` events of earlier hands in the same phase and cleared
at each phase boundary. A view that contains another seat's hole card is an
error. Every act, board, blind, and settlement must agree with the simulator.
"""

from __future__ import annotations

import hashlib
import json
import random
import re
from collections import deque
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterator, Mapping, Sequence

from poker.sim.cards import card_str, evaluate, parse_card
from poker.sim.holdem import Hand, IllegalAction
from poker.train.official import (
    HANDS_PER_ROTATION,
    OFFICIAL_BLINDS,
    RANK_NAMES,
    RECENT_MAX,
    ROTATIONS,
    official_action_types,
    official_view,
)
from poker.train.rewards import chips_added

TRAINING_SCHEMAS = ("agent-tournament.training-export.v2", "agent-tournament.training-export.v3")
REPLAY_SCHEMA = "agx.public-replay.v1"
REPLAY_DESCRIPTOR = "agent-tournament.replay.v2"
GAME_ID = "poker"
RULES_VERSION = "rsi-poker-4.1"
MAIN_COMPETITION = "b70f410e-2e0b-5136-8883-2e81f340cb7e"
SEATS = 6
STARTING_STACK = 10000
SYNTHETIC = "synthetic"
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
HEX64 = re.compile(r"[0-9a-f]{64}")
KINDS = ("job", "training", "replay")
REPLAY_EVENTS = ("rotation_start", "hand_start", "blind", "deal", "act", "street", "uncalled", "award", "hand_end",
                 "table", "show", "muck", "match_end", "final")


class TraceError(ValueError):
    """An input that is not a complete, consistent official trace."""


def _require(condition: object, where: str, message: str) -> None:
    if not condition:
        raise TraceError(f"{where}: {message}")


def _is_index(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and 0 <= value < SEATS


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


# ------------------------------------------------------------------ discovery


@dataclass
class JobFiles:
    job_id: str
    job: Path | None = None
    training: Path | None = None
    replay: Path | None = None

    def items(self) -> list[tuple[str, Path]]:
        return [(kind, getattr(self, kind)) for kind in KINDS if getattr(self, kind) is not None]


def file_kind(path: Path) -> str | None:
    name = path.name
    if name.endswith("_training.jsonl"):
        return "training"
    if name.endswith("_replay.json"):
        return "replay"
    if name.endswith(".json") and UUID.fullmatch(name[:-5]):
        return "job"
    return None


def discover(inputs: Sequence[str | Path], include_excluded: bool = False) -> list[JobFiles]:
    """Group trace files by job id. Directories are searched recursively; a corpus's
    `excluded/` subtree is skipped unless `include_excluded`."""
    found: list[Path] = []
    for item in inputs:
        path = Path(item)
        if path.is_dir():
            for candidate in sorted(path.rglob("*")):
                if not candidate.is_file() or file_kind(candidate) is None:
                    continue
                if not include_excluded and "excluded" in candidate.relative_to(path).parts[:-1]:
                    continue
                found.append(candidate)
        elif path.is_file():
            _require(file_kind(path) is not None, str(path),
                     "not a training export (*_training.jsonl), replay (*_replay.json), or job JSON ({id}.json)")
            found.append(path)
        else:
            raise TraceError(f"{path} does not exist")
    jobs: dict[str, JobFiles] = {}
    for path in found:
        match = UUID.search(path.name)
        _require(match is not None, str(path), "no job id in the file name")
        kind = file_kind(path)
        entry = jobs.setdefault(match.group(0), JobFiles(match.group(0)))
        current = getattr(entry, kind)
        if current is not None and current.resolve() != path.resolve():
            _require(sha256_file(current) == sha256_file(path), str(path),
                     f"a different {kind} file for job {entry.job_id} is also listed ({current})")
            continue
        setattr(entry, kind, path)
    return [jobs[key] for key in sorted(jobs)]


def manifest_index(inputs: Sequence[str | Path]) -> dict[tuple[str, str], dict]:
    """(job id, kind) -> sha256 and size from every corpus `manifest.json` in or above the inputs."""
    candidates: list[Path] = []
    for item in inputs:
        path = Path(item)
        if path.is_dir():
            candidates += sorted(path.rglob("manifest.json"))
            candidates += [parent / "manifest.json" for parent in path.resolve().parents[:2]]
        else:
            candidates += [parent / "manifest.json" for parent in path.resolve().parents[:3]]
    index: dict[tuple[str, str], dict] = {}
    seen: set[Path] = set()
    for path in candidates:
        path = path.resolve()
        if path in seen or not path.is_file():
            continue
        seen.add(path)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise TraceError(f"{path}: manifest is not JSON ({exc.msg})") from None
        if not isinstance(data, dict):
            continue
        for job in data.get("jobs") or ():
            files = job.get("files") if isinstance(job, dict) else None
            if not isinstance(files, dict) or not UUID.fullmatch(str(job.get("id", ""))):
                continue
            for kind, entry in files.items():
                if kind in KINDS and isinstance(entry, dict) and HEX64.fullmatch(str(entry.get("sha256", ""))):
                    key = (job["id"], kind)
                    record = {"sha256": entry["sha256"], "bytes": entry.get("bytes"), "manifest": str(path)}
                    _require(index.get(key, record)["sha256"] == record["sha256"], str(path),
                             f"manifests disagree on the {kind} sha256 of job {job['id']}")
                    index[key] = record
    return index


# ------------------------------------------------------------- training export


@dataclass
class Decision:
    """One decision row of our agent: the observation the policy saw and what it returned."""

    line: int
    seat: int
    step: int | None
    observation: dict
    action: dict | None
    applied: dict | None
    fault: bool

    @property
    def hand(self) -> int:
        return int(self.observation["hand"])

    @property
    def auto(self) -> bool:
        return bool(self.fault or (self.applied or {}).get("auto"))


@dataclass
class Export:
    path: Path
    sha256: str
    schema: str
    metadata: dict
    participant: int
    source_hash: str | None
    decisions: list[Decision]
    outcome: dict | None
    trailer: dict
    synthetic: bool

    @property
    def job_id(self) -> str:
        return str(self.metadata["job_id"])


def _export_participant(meta: Mapping, where: str) -> tuple[int, str | None]:
    entries = meta.get("participants")
    _require(isinstance(entries, list) and entries, where, "metadata has no participants list")
    declared = meta.get("seat")
    if declared is None:
        _require(len(entries) == 1, where, "metadata has no top-level seat and does not list exactly one participant")
        declared = entries[0].get("seat")
    _require(_is_index(declared), where, f"our participant {declared!r} is not 0..5")
    ours = [entry for entry in entries if isinstance(entry, dict) and entry.get("seat") == declared]
    _require(len(ours) == 1, where, f"metadata participants list participant {declared} {len(ours)} times")
    source_hash = ours[0].get("source_hash")
    _require(source_hash is None or HEX64.fullmatch(str(source_hash)), where, "source_hash is not a sha256")
    return int(declared), source_hash


def _check_observation(obs: Mapping, participant: int, where: str) -> None:
    _require(isinstance(obs, dict), where, "observation is not an object")
    me = obs.get("me") or {}
    _require(obs.get("player") == participant and me.get("player") == participant, where,
             f"observation player {obs.get('player')!r} / me.player {me.get('player')!r} is not participant {participant}")
    players = obs.get("players")
    _require(isinstance(players, list) and len(players) == SEATS, where, "players is not a 6-entry list")
    _require(all(isinstance(row, dict) and row.get("seat") == index for index, row in enumerate(players)), where,
             "players[i].seat != i (players is chair-indexed)")
    _require(sorted(row.get("player") for row in players) == list(range(SEATS)), where,
             "players[].player is not a permutation of 0..5")
    chair = obs.get("seat")
    _require(_is_index(chair) and me.get("seat") == chair and players[chair].get("player") == participant, where,
             f"chair {chair!r} does not hold participant {participant}")
    per = obs.get("handsPerRotation")
    hand = obs.get("hand")
    _require(per == HANDS_PER_ROTATION and isinstance(hand, int) and 1 <= hand <= ROTATIONS * HANDS_PER_ROTATION,
             where, f"hand {hand!r} / handsPerRotation {per!r} is not a 6 x 40 official match")
    _require(obs.get("rotation") == (hand - 1) // per and obs.get("rotationHand") == (hand - 1) % per + 1, where,
             "rotation / rotationHand do not match hand")
    _require(obs.get("level") == {"sb": OFFICIAL_BLINDS[0], "bb": OFFICIAL_BLINDS[1]}, where,
             f"level {obs.get('level')!r} is not the published 50/100")
    recent = obs.get("recent")
    _require(isinstance(recent, list) and len(recent) <= RECENT_MAX, where, "recent is not a list of at most 3")
    for entry in recent:
        earlier = entry.get("hand") if isinstance(entry, dict) else None
        _require(isinstance(earlier, int) and earlier < hand and (earlier - 1) // per == obs["rotation"], where,
                 f"recent names hand {earlier!r}, outside hand {hand}'s 40-hand phase")


def load_export(path: str | Path, allow_synthetic: bool = False) -> Export:
    path = Path(path)
    data = path.read_bytes()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    _require(lines, str(path), "empty file")
    records = []
    for number, raw in enumerate(lines, start=1):
        try:
            records.append(json.loads(raw))
        except json.JSONDecodeError as exc:
            raise TraceError(f"{path}:{number}: not JSON ({exc.msg})") from None
    where = f"{path}:1"
    meta = records[0]
    _require(isinstance(meta, dict) and meta.get("type") == "metadata", where, "the first line is not the metadata")
    _require(meta.get("schema") in TRAINING_SCHEMAS, where, f"schema {meta.get('schema')!r} is not {TRAINING_SCHEMAS}")
    _require(meta.get("game_id") == GAME_ID, where, f"game_id {meta.get('game_id')!r} is not poker")
    _require(meta.get("rules_version") == RULES_VERSION, where, f"rules_version {meta.get('rules_version')!r}")
    _require(UUID.fullmatch(str(meta.get("job_id", ""))), where, "job_id is not a uuid")
    _require(meta.get("decision_encoding", "original-jsonl-bytes") == "original-jsonl-bytes", where,
             f"decision_encoding {meta.get('decision_encoding')!r}")
    synthetic = SYNTHETIC in meta
    _require(allow_synthetic or not synthetic, where, f"synthetic fixture ({meta.get(SYNTHETIC)}); official traces only")
    participant, source_hash = _export_participant(meta, where)
    trailer = records[-1]
    where = f"{path}:{len(records)}"
    _require(isinstance(trailer, dict) and trailer.get("type") == "export_complete" and trailer.get("complete") is True,
             where, "the last line is not a complete export_complete trailer")
    decisions: list[Decision] = []
    outcome = None
    digest, raw_bytes = hashlib.sha256(), 0
    for number in range(2, len(records)):
        record, raw = records[number - 1], lines[number - 1]
        where = f"{path}:{number}"
        _require(isinstance(record, dict), where, "not an object")
        if "observation" in record and "type" not in record:
            digest.update(raw + b"\n")
            raw_bytes += len(raw) + 1
            _require(record.get("seat") == participant, where,
                     f"row seat {record.get('seat')!r} is not our participant {participant}")
            _check_observation(record["observation"], participant, where)
            decisions.append(Decision(line=number, seat=participant, step=record.get("step"),
                                      observation=record["observation"], action=record.get("action"),
                                      applied=record.get("applied_action"), fault=bool(record.get("fault"))))
        elif record.get("type") == "outcome":
            _require(outcome is None, where, "a second outcome record")
            outcome = record
        else:
            raise TraceError(f"{where}: unexpected record {record.get('type')!r}")
    where = f"{path}:{len(records)}"
    _require(trailer.get("rows") == len(decisions), where, f"trailer rows {trailer.get('rows')} != {len(decisions)}")
    _require(trailer.get("raw_bytes") == raw_bytes, where, f"trailer raw_bytes {trailer.get('raw_bytes')} != {raw_bytes}")
    _require(trailer.get("sha256") == digest.hexdigest(), where, "trailer sha256 does not match the decision lines")
    calls = {str(participant): len(decisions)} if decisions else {}
    _require((trailer.get("seat_calls") or {}) == calls, where, f"seat_calls {trailer.get('seat_calls')} != {calls}")
    _check_phases(decisions, path)
    return Export(path=path, sha256=hashlib.sha256(data).hexdigest(), schema=meta["schema"], metadata=meta,
                  participant=participant, source_hash=source_hash, decisions=decisions, outcome=outcome,
                  trailer=trailer, synthetic=synthetic)


def _check_phases(decisions: Sequence[Decision], path: Path) -> None:
    """Hands only move forward, and inside a phase the seating (chair -> player) never changes."""
    seating: dict[int, list[int]] = {}
    previous = 0
    for decision in decisions:
        obs = decision.observation
        where = f"{path}:{decision.line}"
        _require(decision.hand >= previous, where, f"hand {decision.hand} after hand {previous}")
        previous = decision.hand
        chairs = [row["player"] for row in obs["players"]]
        _require(seating.setdefault(obs["rotation"], chairs) == chairs, where,
                 f"seating changed inside phase {obs['rotation']}")


# ------------------------------------------------------------------- job JSON


def load_job(path: str | Path, competition: str | None = MAIN_COMPETITION, allow_synthetic: bool = False) -> dict:
    path = Path(path)
    where = str(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise TraceError(f"{where}: not JSON ({exc.msg})") from None
    _require(isinstance(data, dict) and UUID.fullmatch(str(data.get("id", ""))), where, "job id is not a uuid")
    _require(allow_synthetic or SYNTHETIC not in data, where, f"synthetic fixture ({data.get(SYNTHETIC)})")
    _require(data.get("game_id") == GAME_ID, where, f"game_id {data.get('game_id')!r} is not poker")
    _require(data.get("status") == "succeeded", where, f"status {data.get('status')!r} is not succeeded")
    if competition is not None:
        _require(data.get("competition_id") == competition, where,
                 f"competition {data.get('competition_id')!r} is not {competition}")
    job_participant(data, where)
    return data


def job_participant(job: Mapping, where: str = "job") -> int:
    """Our participant index in a job JSON: the one participant with `is_mine` true."""
    parts = job.get("participants")
    _require(isinstance(parts, list) and len(parts) == SEATS, where, "participants is not a 6-entry list")
    _require(all(isinstance(row, dict) and row.get("seat") == index for index, row in enumerate(parts)), where,
             "participants[i].seat != i")
    mine = [index for index, row in enumerate(parts) if row.get("is_mine") is True]
    _require(len(mine) == 1, where, f"{len(mine)} participants have is_mine true")
    return mine[0]


# --------------------------------------------------------------------- replay


@dataclass
class Replay:
    path: Path
    sha256: str
    job_id: str
    descriptor: dict
    events: list
    synthetic: bool


def event_lines_digest(events: Sequence[Mapping]) -> tuple[int, str]:
    """Bytes and sha256 of a replay stream as the descriptor counts them: compact JSON lines."""
    digest, size = hashlib.sha256(), 0
    for event in events:
        line = (json.dumps(event, separators=(",", ":"), ensure_ascii=False) + "\n").encode("utf-8")
        digest.update(line)
        size += len(line)
    return size, digest.hexdigest()


def load_replay(path: str | Path, allow_synthetic: bool = False) -> Replay:
    path = Path(path)
    where = str(path)
    raw = path.read_bytes()
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise TraceError(f"{where}: not JSON ({exc.msg})") from None
    _require(isinstance(data, dict) and data.get("schema") == REPLAY_SCHEMA, where, f"schema is not {REPLAY_SCHEMA}")
    _require(allow_synthetic or SYNTHETIC not in data, where, f"synthetic fixture ({data.get(SYNTHETIC)})")
    descriptor = data.get("descriptor") or {}
    _require(descriptor.get("schema") == REPLAY_DESCRIPTOR, where, f"descriptor schema is not {REPLAY_DESCRIPTOR}")
    _require(UUID.fullmatch(str(descriptor.get("job_id", ""))), where, "descriptor job_id is not a uuid")
    _require(descriptor.get("game_id") == GAME_ID, where, "descriptor game_id is not poker")
    _require(descriptor.get("rules_version") == RULES_VERSION, where, f"rules_version {descriptor.get('rules_version')!r}")
    _require(data.get("complete") is True and descriptor.get("complete") is True, where, "replay is not complete")
    events = (data.get("streams") or {}).get("public_events")
    _require(isinstance(events, list) and events, where, "no public_events stream")
    stream = (descriptor.get("streams") or {}).get("public_events") or {}
    size, digest = event_lines_digest(events)
    _require(stream.get("rows") == len(events), where, f"public_events rows {stream.get('rows')} != {len(events)}")
    _require(stream.get("raw_bytes") == size and stream.get("sha256") == digest, where,
             "public_events bytes or sha256 do not match the descriptor")
    for index, event in enumerate(events):
        _require(isinstance(event, dict) and event.get("event") in REPLAY_EVENTS, f"{where}:$.streams.public_events[{index}]",
                 f"unknown event {event.get('event') if isinstance(event, dict) else event!r}")
        _require(event.get("i", index) == index, f"{where}:$.streams.public_events[{index}]", "event index i is out of order")
    return Replay(path=path, sha256=hashlib.sha256(raw).hexdigest(), job_id=descriptor["job_id"],
                  descriptor=descriptor, events=events, synthetic=SYNTHETIC in data)


# --------------------------------------------------------------------- match


@dataclass
class Match:
    job_id: str
    participant: int
    export: Export | None
    job: dict | None
    replay: Replay | None
    source_hash: str | None
    synthetic: bool
    files: dict = field(default_factory=dict)
    checks: list = field(default_factory=list)

    def record(self, kind: str) -> str:
        """File name used in citations: the corpus-relative name when the layout is standard."""
        entry = self.files.get(kind)
        return entry["name"] if entry else f"<no {kind} file>"


def _file_entry(kind: str, path: Path, sha: str, manifest: Mapping | None, job_id: str) -> dict:
    size = path.stat().st_size
    entry = {"name": f"{path.parent.name}/{path.name}" if path.parent.name in ("jobs", "training", "replay") else path.name,
             "path": str(path), "sha256": sha, "bytes": size}
    listed = (manifest or {}).get((job_id, kind))
    if listed is not None:
        _require(listed["sha256"] == sha and listed.get("bytes") in (None, size), str(path),
                 f"sha256/size differ from {listed['manifest']}")
        entry["manifest"] = listed["manifest"]
    return entry


def load_match(files: JobFiles, *, competition: str | None = MAIN_COMPETITION, allow_synthetic: bool = False,
               manifest: Mapping | None = None, require_manifest: bool = False) -> Match:
    """Load one job's files and attribute our participant. Every source that names it must agree."""
    job_id = files.job_id
    export = load_export(files.training, allow_synthetic) if files.training else None
    job = load_job(files.job, competition, allow_synthetic) if files.job else None
    replay = load_replay(files.replay, allow_synthetic) if files.replay else None
    _require(export is not None or job is not None, job_id, "neither a training export nor a job JSON names our agent")
    digests = {}
    for kind, source in (("training", export), ("replay", replay)):
        if source is not None:
            digests[kind] = _file_entry(kind, source.path, source.sha256, manifest, job_id)
    if files.job:
        digests["job"] = _file_entry("job", files.job, sha256_file(files.job), manifest, job_id)
    if require_manifest:
        missing = [kind for kind, entry in digests.items() if "manifest" not in entry]
        _require(not missing, job_id, f"not listed in a corpus manifest.json: {missing}")
    checks = []
    candidates = {}
    if export is not None:
        _require(export.job_id == job_id, str(export.path), f"metadata job_id {export.job_id} != file name {job_id}")
        candidates["export metadata"] = export.participant
        checks.append(f"export {export.schema.rsplit('.', 1)[-1]} metadata participant {export.participant}; "
                      f"{len(export.decisions)} rows with seat == observation.player == me.player")
    if job is not None:
        _require(job["id"] == job_id, str(files.job), f"job id {job['id']} != file name {job_id}")
        candidates["job is_mine"] = job_participant(job, str(files.job))
        checks.append(f"job JSON is_mine participant {candidates['job is_mine']}")
    _require(len(set(candidates.values())) == 1, job_id, f"attribution sources disagree: {candidates}")
    participant = next(iter(candidates.values()))
    synthetic = any(source is not None and source.synthetic for source in (export, replay)) or bool(job and SYNTHETIC in job)
    if replay is not None:
        _require(replay.job_id == job_id, str(replay.path), f"descriptor job_id {replay.job_id} != {job_id}")
    nets = {}
    if export is not None and export.outcome is not None:
        nets["export outcome"] = export.outcome.get("net")
    if job is not None:
        nets["job result"] = (job.get("result") or {}).get("net")
    if replay is not None:
        final = [event for event in replay.events if event["event"] in ("final", "match_end")]
        if final:
            nets["replay final"] = final[-1].get("net")
    values = [json.dumps(value) for value in nets.values()]
    _require(len(set(values)) <= 1, job_id, f"per-participant net differs between sources: {nets}")
    if nets:
        checks.append(f"net agrees across {sorted(nets)}")
    return Match(job_id=job_id, participant=participant, export=export, job=job, replay=replay,
                 source_hash=export.source_hash if export else None, synthetic=synthetic, files=digests, checks=checks)


# ----------------------------------------------------------- re-simulation


@dataclass
class Act:
    """One act event, with the acting seat's official view just before it."""

    event: int
    chair: int
    player: int
    street: str
    kind: str
    to: int
    amount: int
    all_in: bool
    auto: bool
    forfeited: bool
    view: dict
    added: int
    step_kind: int
    legal_types: list


@dataclass
class HandReplay:
    hand: int
    rotation: int
    rotation_hand: int
    event: int
    seating: list
    button: int
    acts: list
    result: dict
    deltas: list
    summary: dict
    forfeited: list
    actions: list


class _Phase:
    """The fields `official_view` reads from a `PhaseContext`, set from the replay."""

    def __init__(self, seating: Sequence[int], hand: int, rotation: int, rotation_hand: int, recent: Sequence[dict]):
        self.players = list(seating)
        self.hand = hand
        self.rotation = rotation
        self.rotation_hand = rotation_hand
        self.hands_per_rotation = HANDS_PER_ROTATION
        self.recent = list(recent)


def _group_hands(events: Sequence[Mapping], where: str) -> list[tuple[int, list[tuple[int, Mapping]]]]:
    hands: list[tuple[int, list[tuple[int, Mapping]]]] = []
    for index, event in enumerate(events):
        if event["event"] in ("rotation_start", "match_end", "final"):
            continue
        hand = event.get("hand")
        _require(isinstance(hand, int), f"{where}[{index}]", "event without a hand number")
        if event["event"] == "hand_start":
            _require(not hands or hand == hands[-1][0] + 1, f"{where}[{index}]", f"hand {hand} is out of order")
            hands.append((hand, []))
        _require(hands and hands[-1][0] == hand, f"{where}[{index}]", f"event of hand {hand} outside that hand")
        hands[-1][1].append((index, event))
    return hands


def _sim_action(event: Mapping, obs: Mapping, where: str) -> dict:
    kind = event.get("action")
    if kind in ("fold", "check", "call"):
        return {"type": kind}
    if kind in ("bet", "raise", "allin"):
        to = event.get("to")
        _require(isinstance(to, int), where, f"{kind} without an integer to")
        if kind == "allin" or to >= obs["maxRaiseTo"]:
            return {"type": "allin"}
        return {"type": kind, "to": to}
    raise TraceError(f"{where}: unknown action {kind!r}")


def normalize_legal(view: Mapping, *, raise_open: bool | None = None) -> dict:
    """Apply the official platform's `canRaise` and `legal` vocabulary to a rebuilt view.

    `poker.sim` names an unopened sized wager `"bet"` in `legal` and turns `canRaise`
    off when `minRaiseTo == maxRaiseTo` (a pure shove, including a short shove with
    `me.stack > toCall`). Official exports never put `"bet"` in `legal` (history
    `actions[].type` still uses `"bet"`), and set `canRaise` true with `"raise"` in
    `legal` whenever raising is open to the acting seat, at least one other seat is
    `"in"`, and `me.stack > toCall`.
    """
    seat = view["seat"]
    to_call = view["toCall"]
    stack = view["me"]["stack"]
    others_in = any(row["seat"] != seat and row["state"] == "in" for row in view["players"])
    if raise_open is None and view["minRaiseTo"] < view["maxRaiseTo"]:
        can_raise = bool(view["canRaise"])
    else:
        can_raise = bool((True if raise_open is None else raise_open) and others_in and stack > to_call)
    legal = ["fold", "call"] if to_call > 0 else ["check"]
    if can_raise:
        legal.append("raise")
    if stack > 0:
        legal.append("allin")
    return {**view, "canRaise": can_raise, "legal": legal}


def _leak_guard(view: Mapping, holes: Sequence[Sequence[str]], chair: int, where: str) -> None:
    _require(list(view["me"]["cards"]) == list(holes[chair]), where, "view cards are not the actor's hole cards")
    public = json.dumps({key: value for key, value in view.items() if key != "recent"})
    for other, hole in enumerate(holes):
        if other == chair:
            continue
        for card in hole:
            _require(f'"{card}"' not in public, where, f"chair {chair}'s view contains chair {other}'s hole card {card}")


def _rank(cards: Sequence[str], board: Sequence[str]) -> str:
    if len(board) < 3:
        return RANK_NAMES[0]
    return RANK_NAMES[evaluate([parse_card(card) for card in list(cards) + list(board)])[0]]


def replay_hands(replay: Replay, rules: str | None = None) -> Iterator[HandReplay]:
    """Re-simulate every hand of a replay. `rules` overrides the views' `rules` string
    (official rows say "rsi-poker-4.0"; `official_view` writes the rules version)."""
    where_base = f"{replay.path.name}:$.streams.public_events"
    recent: deque = deque(maxlen=RECENT_MAX)
    rotation, phase_seating = None, None
    for hand, group in _group_hands(replay.events, where_base):
        start_index, start = group[0]
        where = f"{where_base}[{start_index}]"
        seating, button = start.get("A"), start.get("button")
        _require(isinstance(seating, list) and sorted(seating) == list(range(SEATS)), where, "A is not a permutation")
        _require(_is_index(button), where, "button is not a chair")
        rot, rot_hand = start.get("rotation"), start.get("rotation_hand")
        _require(hand == rot * HANDS_PER_ROTATION + rot_hand and 1 <= rot_hand <= HANDS_PER_ROTATION, where,
                 f"hand {hand} is not rotation {rot} hand {rot_hand}")
        if rot != rotation:
            recent.clear()
            rotation, phase_seating = rot, list(seating)
        _require(list(seating) == phase_seating, where, "seating changed inside a phase")
        replayed = _replay_hand(hand, rot, rot_hand, group, list(recent), rules, where_base)
        yield replayed
        recent.append(replayed.summary)


def _replay_hand(hand: int, rotation: int, rotation_hand: int, group: Sequence[tuple[int, Mapping]],
                 recent: Sequence[dict], rules: str | None, where_base: str) -> HandReplay:
    start_index, start = group[0]
    where = f"{where_base}[{start_index}]"
    seating, button = list(start["A"]), start["button"]
    stacks, holes = start.get("start_stacks"), start.get("holes")
    _require(isinstance(stacks, list) and len(stacks) == SEATS and all(isinstance(s, int) and s >= 0 for s in stacks),
             where, "start_stacks is not six chip counts")
    _require(isinstance(holes, list) and len(holes) == SEATS and all(isinstance(h, list) and len(h) == 2 for h in holes),
             where, "holes is not six two-card lists (chair order)")
    forfeited = list(start.get("forfeited") or [False] * SEATS)
    boards = [event["board"] for _, event in group if event["event"] == "street"]
    board = list(boards[-1]) if boards else []
    dealt = [card for hole in holes for card in hole] + board
    used = {parse_card(card) for card in dealt}
    _require(len(used) == len(dealt), where, "a card is dealt twice")
    deck = dealt + [card_str(card) for card in range(52) if card not in used]
    table = Hand(SEATS, button, random.Random(0), starting_stacks=list(stacks), deck=deck, blinds=OFFICIAL_BLINDS)
    ctx = _Phase(seating, hand, rotation, rotation_hand, recent)
    acts: list[Act] = []
    shown: dict[int, list[str]] = {}
    blinds_seen: list[tuple[int, int]] = []
    awards = end = None
    for index, event in group[1:]:
        at = f"{where_base}[{index}]"
        kind = event["event"]
        if kind == "blind":
            blinds_seen.append((event.get("seat"), event.get("amount")))
        elif kind == "act":
            chair = event.get("seat")
            _require(chair == table.to_act, at, f"act by chair {chair!r}; the simulator's actor is {table.to_act}")
            _require(event.get("player") == seating[chair], at, f"player {event.get('player')!r} is not A[{chair}]")
            obs = table.observation(chair)
            _require(event.get("street") == obs["street"], at, f"street {event.get('street')!r} != {obs['street']}")
            view = normalize_legal(json.loads(json.dumps(official_view(obs, ctx))),
                                   raise_open=bool(table.raise_ok[chair]))
            if rules is not None:
                view["rules"] = rules
            _leak_guard(view, holes, chair, at)
            action = _sim_action(event, obs, at)
            added, step_kind = chips_added(obs, action)
            _require(added == event.get("amount", added), at, f"amount {event.get('amount')} != chips added {added}")
            try:
                table.act(chair, action)
            except IllegalAction as exc:
                raise TraceError(f"{at}: the simulator refuses {action}: {exc}") from None
            logged = table.observation(chair)["actions"][-1]
            official = official_action_types(table.observation(chair)["actions"], OFFICIAL_BLINDS[1])[-1]
            _require(official == event["action"] and logged["to"] == event.get("to"), at,
                     f"simulator logged {official} to {logged['to']}, replay says {event['action']} to {event.get('to')}")
            acts.append(Act(event=index, chair=chair, player=seating[chair], street=obs["street"], kind=event["action"],
                            to=int(event.get("to", 0)), amount=int(added), all_in=bool(event.get("all_in")),
                            auto=bool(event.get("auto")), forfeited=bool(event.get("forfeited") or forfeited[chair]),
                            view=view, added=int(added), step_kind=int(step_kind), legal_types=list(view["legal"])))
        elif kind == "street":
            dealt_board = [card_str(card) for card in table.board]
            _require(dealt_board[:len(event["board"])] == list(event["board"]), at,
                     f"board {event['board']} != simulator {dealt_board}")
        elif kind == "show":
            player = event.get("player")
            _require(_is_index(player), at, "show without a player")
            chair = seating.index(player)
            _require(list(event.get("cards") or []) == list(holes[chair]), at, "shown cards are not that seat's holes")
            shown[chair] = list(event["cards"])
        elif kind == "award":
            awards = event.get("awards")
        elif kind == "hand_end":
            end = event
    _require(table.done, where, "the simulator's hand is not over at hand_end")
    posted = [(seat, min(blind, stacks[seat])) for seat, blind in zip((table.sb_seat, table.bb_seat), OFFICIAL_BLINDS)
              if stacks[seat] > 0]
    _require(blinds_seen == posted, where, f"blinds {blinds_seen} != simulator {posted}")
    _require(end is not None and isinstance(awards, list) and len(awards) == SEATS, where, "no hand_end or award")
    result = table.result()
    deltas = list(result["deltas"])
    end_stacks = end.get("end_stacks")
    _require(isinstance(end_stacks, list) and [end_stacks[c] - stacks[c] for c in range(SEATS)] == deltas, where,
             f"settlement {deltas} != end_stacks - start_stacks")
    before, after = start.get("net_before"), end.get("net")
    if isinstance(before, list) and isinstance(after, list):
        _require([after[seating[c]] - before[seating[c]] for c in range(SEATS)] == deltas, where,
                 "hand_end net does not move by the settlement")
    won = [0] * SEATS
    previous = 0
    for layer in result["layers"]:
        step = layer["level"] - previous
        previous = layer["level"]
        if step > 0 and layer["amount"] // step >= 2:
            for paid in layer["paid"]:
                won[paid["seat"]] += paid["chips"]
    _require(list(awards) == won, where, f"awards {awards} != simulator pots {won}")
    final_board = [card_str(card) for card in table.board]
    result["shown"] = [{"seat": chair, "cards": cards} for chair, cards in sorted(shown.items())]
    summary = {
        "hand": hand,
        "board": final_board if result["status"] == "showdown" else [],
        "winners": [{"seat": c, "player": seating[c], "amount": won[c]} for c in range(SEATS) if won[c] > 0],
        "shown": [{"seat": c, "player": seating[c], "cards": shown[c], "rank": _rank(shown[c], final_board)}
                  for c in _show_order(group, seating)],
    }
    return HandReplay(hand=hand, rotation=rotation, rotation_hand=rotation_hand, event=start_index, seating=seating,
                      button=button, acts=acts, result=result, deltas=deltas, summary=summary, forfeited=forfeited,
                      actions=table.observation(0)["actions"])


def _show_order(group: Sequence[tuple[int, Mapping]], seating: Sequence[int]) -> list[int]:
    return [seating.index(event["player"]) for _, event in group if event["event"] == "show"]


# --------------------------------------------------------------- own parity


def canonical(view: Mapping) -> dict:
    return {key: value for key, value in view.items() if key != "rules"}


def first_difference(a: object, b: object, path: str = "$") -> str | None:
    if type(a) is not type(b):
        return f"{path}: {type(a).__name__} != {type(b).__name__}"
    if isinstance(a, dict):
        for key in sorted(set(a) | set(b)):
            if key not in a or key not in b:
                return f"{path}.{key}: present on one side only"
            found = first_difference(a[key], b[key], f"{path}.{key}")
            if found:
                return found
        return None
    if isinstance(a, list):
        if len(a) != len(b):
            return f"{path}: length {len(a)} != {len(b)}"
        for index, (x, y) in enumerate(zip(a, b)):
            found = first_difference(x, y, f"{path}[{index}]")
            if found:
                return found
        return None
    return None if a == b else f"{path}: {a!r} != {b!r}"


def pair_own_decisions(match: Match, hands: Sequence[HandReplay]) -> tuple[list[tuple[Act, Decision]], list[str]]:
    """Pair our act events with our export rows, in order, and compare the rebuilt view with the
    observation the policy received. Returns the pairs and the mismatches found."""
    export = match.export
    if export is None:
        return [], ["no training export"]
    acts = [a for hand in hands for a in hand.acts if a.player == match.participant and not a.forfeited]
    problems = []
    if len(acts) != len(export.decisions):
        problems.append(f"{len(acts)} own act events vs {len(export.decisions)} export rows")
    pairs = []
    for act, decision in zip(acts, export.decisions):
        diff = first_difference(canonical(act.view), canonical(decision.observation))
        if diff:
            problems.append(f"{match.record('training')}:{decision.line} vs replay event {act.event}: {diff}")
        else:
            pairs.append((act, decision))
    return pairs, problems
