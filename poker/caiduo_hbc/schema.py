"""Public-projection reader and the sealed feature layout.

Holdout decision lines are not parsed here unless the caller passes
`parse_decisions=True`. G0 hashes every file and parses train and inner only.
G3 is the only caller that parses holdout decisions.

`me.player` is the export seat. `me.seat` is the chair and is not a feature.
The opponent block is the five player ids after `me.player`, modulo 6. On the
official export, `players[i].seat == i` while the hero's array index is
`me.seat`, so walking array indices from `me.player` would put the hero in
the opponent block. Player-id order keeps the chair out of the features.
"""

from __future__ import annotations

import hashlib
import json
import math
import re
from pathlib import Path

from poker.caiduo_hbc.errors import RecipeError
from poker.caiduo_hbc.sealed import (
    OBSERVATION_SEMANTICS,
    POSITIONS,
    RECENT_KEYS,
    RULES_VERSION,
    SCHEMA,
    STATES,
    STATIC_WIDTH,
    STREETS,
    TOKEN_MAX_LEN,
    TYPES,
)

RANKS = "23456789TJQKA"
SUITS = "shdc"
CARD_RE = re.compile(r"^[2-9TJQKA][shdc]$")
TYPE_TO_I = {name: index + 1 for index, name in enumerate(TYPES)}
STREET_TO_I = {name: index + 1 for index, name in enumerate(STREETS)}
POS_TO_I = {name: index + 1 for index, name in enumerate(POSITIONS)}


def is_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def is_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def file_sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def read_lines(path: Path) -> tuple[bytes, list[bytes]]:
    raw = path.read_bytes()
    lines = raw.splitlines(keepends=True)
    if len(lines) < 4:
        raise RecipeError(f"{path.name}: fewer than 4 lines")
    return raw, lines


def inspect_edges(path: Path, job: dict) -> dict:
    """Hash and trailer checks. Does not parse decision JSON."""
    raw, lines = read_lines(path)
    meta = json.loads(lines[0])
    outcome = json.loads(lines[-2])
    trailer = json.loads(lines[-1])
    decision_lines = lines[1:-2]
    decision_bytes = b"".join(decision_lines)
    faults = []
    if meta.get("type") != "metadata":
        faults.append("meta_type")
    if meta.get("schema") != SCHEMA:
        faults.append("schema")
    if meta.get("rules_version") != RULES_VERSION:
        faults.append("rules_version")
    if meta.get("observation_semantics") != OBSERVATION_SEMANTICS:
        faults.append("semantics")
    if meta.get("seat") != job["seat"]:
        faults.append("meta_seat")
    if meta.get("job_id") not in (None, job["job_id"]):
        faults.append("meta_job")
    if meta.get("game_id") not in (None, "poker"):
        faults.append("game_id")
    if outcome.get("type") != "outcome":
        faults.append("outcome_type")
    if trailer.get("type") != "export_complete" or trailer.get("complete") is not True:
        faults.append("trailer_complete")
    digest = hashlib.sha256(decision_bytes).hexdigest()
    if digest != trailer.get("sha256"):
        faults.append("trailer_sha")
    if len(decision_bytes) != trailer.get("raw_bytes"):
        faults.append("raw_bytes")
    if trailer.get("rows") != len(decision_lines):
        faults.append("rows")
    if int(job["rows"]) != len(decision_lines):
        faults.append("protocol_rows")
    if job.get("trailer_sha256") and digest != job["trailer_sha256"]:
        faults.append("protocol_trailer")
    file_hash = file_sha256(raw)
    if file_hash != job["sha256"]:
        faults.append("file_sha256")
    if faults:
        raise RecipeError(f"{path.name}: {','.join(faults)}")
    return {
        "job_id": job["job_id"],
        "seat": job["seat"],
        "role": job["role"],
        "sha256": file_hash,
        "trailer_sha256": digest,
        "bytes": len(raw),
        "rows": len(decision_lines),
        "in_original_holdout4": bool(job["in_original_holdout4"]),
    }


def load_decision_lines(path: Path, job: dict) -> list[dict]:
    """Parse decision JSON. Callers must not use this on holdout before G3."""
    _raw, lines = read_lines(path)
    rows = []
    for index, line in enumerate(lines[1:-2], start=1):
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            raise RecipeError(f"{job['job_id']} decision {index} is not json") from exc
        if not isinstance(row, dict):
            raise RecipeError(f"{job['job_id']} decision {index} is not an object")
        rows.append(row)
    return rows


def hand_key(obs: dict) -> tuple[int, int]:
    rotation = obs.get("rotation")
    hand = obs.get("hand")
    if not is_int(rotation) or not is_int(hand):
        raise RecipeError("observation is missing rotation or hand")
    return int(rotation), int(hand)


def hand_scale(rows: list[dict]) -> float:
    """`level.bb` when it is a positive number, else the first decision's stack+invested.

    The value has to be the same on every decision of the hand.
    """
    first = rows[0]["observation"]["me"]
    if not is_int(first.get("stack")) or not is_int(first.get("invested")):
        raise RecipeError("first decision is missing stack or invested")
    fallback = float(first["stack"] + first["invested"])
    scales = []
    for row in rows:
        level = row["observation"].get("level") or {}
        bb = level.get("bb") if isinstance(level, dict) else None
        if is_number(bb) and float(bb) > 0:
            scales.append(float(bb))
        else:
            scales.append(fallback)
    if any(scale != scales[0] for scale in scales):
        raise RecipeError("chip scale is not constant across the hand")
    if not scales[0] > 0:
        raise RecipeError("chip scale is not positive")
    return scales[0]


def _require_players(obs: dict) -> list[dict]:
    players = obs.get("players")
    if not isinstance(players, list) or len(players) != 6:
        raise RecipeError("observation does not have six players")
    for index, player in enumerate(players):
        if not isinstance(player, dict):
            raise RecipeError("player row is not an object")
        if player.get("seat") != index:
            raise RecipeError("players[i].seat is not i")
        if player.get("state") not in STATES:
            raise RecipeError(f"player state {player.get('state')!r}")
        if player.get("position") not in POSITIONS:
            raise RecipeError(f"player position {player.get('position')!r}")
        for key in ("stack", "bet", "invested", "player"):
            if not is_int(player.get(key)):
                raise RecipeError(f"player {index} missing integer {key}")
    return players


def opponent_rows(obs: dict) -> list[dict]:
    """Five opponents ordered by player id after `me.player`, modulo 6."""
    players = _require_players(obs)
    me = obs["me"]
    by_player: dict[int, dict] = {}
    for player in players:
        pid = int(player["player"])
        if pid in by_player:
            raise RecipeError("duplicate player id")
        by_player[pid] = player
    hero = me["player"]
    if not is_int(hero) or hero not in by_player:
        raise RecipeError("me.player is not in players[]")
    seated = by_player[hero]
    for key in ("stack", "bet", "invested", "position"):
        if seated.get(key) != me.get(key):
            raise RecipeError(f"me.{key} disagrees with the player row")
    if me.get("seat") != seated.get("seat"):
        raise RecipeError("me.seat disagrees with the player row")
    rows = []
    for step in range(1, 6):
        pid = (int(hero) + step) % 6
        if pid not in by_player:
            raise RecipeError(f"missing opponent player id {pid}")
        rows.append(by_player[pid])
    return rows


def legal_mask(obs: dict) -> tuple[list[bool], int, int]:
    legal = obs.get("legal")
    if not isinstance(legal, list):
        raise RecipeError("legal is not a list")
    unknown = [item for item in legal if item not in TYPES]
    if unknown:
        raise RecipeError(f"unknown legal type {unknown[0]!r}")
    if not is_int(obs.get("minRaiseTo")) or not is_int(obs.get("maxRaiseTo")):
        raise RecipeError("minRaiseTo or maxRaiseTo is not an integer")
    if not isinstance(obs.get("canRaise"), bool):
        raise RecipeError("canRaise is not a bool")
    lo = int(obs["minRaiseTo"])
    hi = int(obs["maxRaiseTo"]) - 1
    legal_set = set(legal)
    mask = []
    for typ in TYPES:
        ok = typ in legal_set
        if typ in ("bet", "raise"):
            ok = ok and obs["canRaise"] is True and hi >= lo
        mask.append(ok)
    return mask, lo, hi


def label_of(action: dict, mask: list[bool], lo: int, hi: int) -> tuple[str, int | None, bool]:
    """Return type, size target for bet/raise, and whether the label is illegal."""
    if not isinstance(action, dict) or action.get("type") not in TYPES:
        return str(action.get("type") if isinstance(action, dict) else ""), None, True
    typ = action["type"]
    index = TYPES.index(typ)
    to: int | None = None
    if typ in ("bet", "raise"):
        raw_to = action.get("to")
        if not is_int(raw_to):
            return typ, None, True
        to = int(raw_to)
        if not mask[index] or to < lo or to > hi:
            return typ, to, True
    elif not mask[index]:
        return typ, None, True
    return typ, to, False


def norm_action(action: dict) -> tuple[str, int | None]:
    """Requested or applied action. `to` counts only for bet and raise."""
    if not isinstance(action, dict) or action.get("type") not in TYPES:
        raise RecipeError("action type is not one of the six")
    typ = str(action["type"])
    if typ in ("bet", "raise"):
        raw_to = action.get("to")
        if not is_int(raw_to):
            raise RecipeError(f"{typ} is missing integer to")
        return typ, int(raw_to)
    return typ, None


def sort_hole(cards: list[str]) -> list[str]:
    if len(cards) != 2:
        raise RecipeError("me.cards is not length 2")
    for card in cards:
        if not isinstance(card, str) or CARD_RE.match(card) is None:
            raise RecipeError("hole card is not rank+suit")

    def key(card: str) -> tuple[int, int]:
        return (-RANKS.index(card[0]), SUITS.index(card[1]))

    return sorted(cards, key=key)


def _card_onehots(card: str) -> list[float]:
    if not isinstance(card, str) or CARD_RE.match(card) is None:
        raise RecipeError("card is not rank+suit")
    values = [0.0] * 17
    values[RANKS.index(card[0])] = 1.0
    values[13 + SUITS.index(card[1])] = 1.0
    return values


def _board_block(board: object) -> list[float]:
    if not isinstance(board, list) or len(board) > 5:
        raise RecipeError("board is longer than 5 or not a list")
    values: list[float] = []
    for slot in range(5):
        if slot < len(board):
            values.append(1.0)
            values.extend(_card_onehots(board[slot]))
        else:
            values.extend([0.0] * 18)
    return values


def static_vector(obs: dict, scale: float) -> list[float]:
    me = obs["me"]
    values: list[float] = []
    values.extend(part for card in sort_hole(list(me["cards"])) for part in _card_onehots(card))
    values.extend(_board_block(obs.get("board")))
    street = obs.get("street")
    if street not in STREETS:
        raise RecipeError(f"street {street!r}")
    values.extend(1.0 if street == name else 0.0 for name in STREETS)
    for key in ("pot", "toCall"):
        if not is_int(obs.get(key)):
            raise RecipeError(f"{key} is not an integer")
    for key in ("stack", "bet", "invested"):
        if not is_int(me.get(key)):
            raise RecipeError(f"me.{key} is not an integer")
    lo = int(obs["minRaiseTo"])
    hi = int(obs["maxRaiseTo"]) - 1
    chips = [
        obs["pot"],
        obs["toCall"],
        me["stack"],
        me["bet"],
        me["invested"],
        lo,
        obs["maxRaiseTo"],
        max(0, hi - lo),
    ]
    values.extend(float(chip) / scale for chip in chips)
    values.append(1.0 if obs["canRaise"] else 0.0)
    pot = int(obs["pot"])
    to_call = int(obs["toCall"])
    stack = int(me["stack"])
    values.append(math.log1p(stack / max(pot, 1)))
    values.append(to_call / max(pot + to_call, 1))
    if me.get("position") not in POSITIONS:
        raise RecipeError("me.position")
    values.extend(1.0 if me["position"] == name else 0.0 for name in POSITIONS)
    legal = set(obs["legal"])
    values.extend(1.0 if typ in legal else 0.0 for typ in TYPES)
    for opp in opponent_rows(obs):
        values.append(float(opp["stack"]) / scale)
        values.append(float(opp["bet"]) / scale)
        values.append(float(opp["invested"]) / scale)
        values.extend(1.0 if opp["state"] == name else 0.0 for name in STATES)
        values.extend(1.0 if opp["position"] == name else 0.0 for name in POSITIONS)
    if len(values) != STATIC_WIDTH:
        raise RecipeError(f"static width {len(values)}")
    return values


def recent_status(obs: dict) -> tuple[str, tuple[str, ...]]:
    """How `recent` is treated. The hand index is never embedded.

    `rotationHand == 1` drops `recent`. Otherwise the last three objects are
    kept only when every key is in the sealed set. Any other key drops the
    whole list and the key set is recorded.
    """
    if obs.get("rotationHand") == 1:
        return "rotation-boundary", ()
    recent = obs.get("recent") or []
    if not isinstance(recent, list):
        raise RecipeError("recent is not a list")
    if not recent:
        return "empty", ()
    last = recent[-3:]
    if not all(isinstance(item, dict) for item in last):
        return "dropped-keys", ()
    keys: set[str] = set()
    for item in last:
        keys.update(item.keys())
    if not keys <= RECENT_KEYS:
        return "dropped-keys", tuple(sorted(keys))
    return "keep", ()


def _actor(action: dict, players: list[dict]) -> tuple[int, str]:
    if "seat" in action:
        seat = action["seat"]
        if not is_int(seat) or not 0 <= int(seat) < 6:
            raise RecipeError("action seat is not 0..5")
        row = players[int(seat)]
        if "player" in action and action["player"] != row["player"]:
            raise RecipeError("action player disagrees with players[seat]")
        position = row["position"]
        if "position" in action and action["position"] != position:
            raise RecipeError("action position disagrees with players[seat]")
        return int(row["player"]), str(position)
    if "player" in action:
        matches = [row for row in players if row["player"] == action["player"]]
        if len(matches) != 1:
            raise RecipeError("action player does not match one seat")
        position = matches[0]["position"]
        if "position" in action and action["position"] != position:
            raise RecipeError("action position disagrees with player id")
        return int(matches[0]["player"]), str(position)
    raise RecipeError("action has no actor field")


def encode_token(
    action: dict,
    players: list[dict],
    me_player: int,
    scale: float,
    recent_bit: float,
) -> dict[str, float | int]:
    if not isinstance(action, dict):
        raise RecipeError("action is not an object")
    if "street" not in action or "type" not in action:
        raise RecipeError("action is missing street or type")
    typ = action["type"]
    street = action["street"]
    if typ not in TYPE_TO_I or street not in STREET_TO_I:
        raise RecipeError(f"action type/street {typ!r}/{street!r}")
    if typ in ("bet", "raise", "allin") and not is_int(action.get("to")):
        raise RecipeError(f"{typ} in the action list has no integer to")
    actor_player, position = _actor(action, players)
    if position not in POS_TO_I:
        raise RecipeError(f"actor position {position!r}")
    raw_to = action.get("to")
    size_frac = float(raw_to) / scale if is_int(raw_to) else 0.0
    return {
        "type_idx": TYPE_TO_I[typ],
        "street_idx": STREET_TO_I[street],
        "pos_idx": POS_TO_I[position],
        "self_bit": 1.0 if actor_player == me_player else 0.0,
        "size_frac": size_frac,
        "recent_bit": recent_bit,
    }


def action_tokens(obs: dict, scale: float, recent_flag: bool) -> list[dict[str, float | int]]:
    players = _require_players(obs)
    me_player = int(obs["me"]["player"])
    tokens: list[dict[str, float | int]] = []
    status, _keys = recent_status(obs)
    if recent_flag and status == "keep":
        recent = obs.get("recent") or []
        for item in recent[-3:]:
            tokens.append(encode_token(item, players, me_player, scale, 1.0))
    actions = obs.get("actions")
    if not isinstance(actions, list):
        raise RecipeError("actions is not a list")
    for action in actions:
        tokens.append(encode_token(action, players, me_player, scale, 0.0))
    if len(tokens) > TOKEN_MAX_LEN:
        tokens = tokens[-TOKEN_MAX_LEN:]
    return tokens


def check_identity(row: dict, job_seat: int) -> None:
    obs = row.get("observation")
    if not isinstance(obs, dict):
        raise RecipeError("decision has no observation")
    me = obs.get("me")
    if not isinstance(me, dict):
        raise RecipeError("observation has no me")
    if row.get("seat") != job_seat or me.get("player") != job_seat:
        raise RecipeError("export seat is not me.player")
    if obs.get("player") != me.get("player"):
        raise RecipeError("observation.player disagrees with me.player")
    if row.get("fault") not in (0, False):
        raise RecipeError("decision fault is not 0")


def featurize_row(row: dict, job: dict, scale: float, recent_flag: bool) -> dict:
    check_identity(row, int(job["seat"]))
    obs = row["observation"]
    mask, lo, hi = legal_mask(obs)
    if "action" not in row or "applied_action" not in row:
        raise RecipeError("decision is missing action or applied_action")
    typ, to, illegal = label_of(row["action"], mask, lo, hi)
    if illegal:
        raise RecipeError(
            f"label_illegal job {job['job_id']} step {row.get('step')} type {typ}"
        )
    applied_type, applied_to = norm_action(row["applied_action"])
    u_star = 0.0
    size_row = False
    if typ in ("bet", "raise") and to is not None:
        size_row = True
        if hi > lo:
            u_star = (to - lo) / (hi - lo)
        else:
            u_star = 0.0
    tokens = action_tokens(obs, scale, recent_flag)
    return {
        "type_idx": [int(token["type_idx"]) for token in tokens],
        "street_idx": [int(token["street_idx"]) for token in tokens],
        "pos_idx": [int(token["pos_idx"]) for token in tokens],
        "self_bit": [float(token["self_bit"]) for token in tokens],
        "size_frac": [float(token["size_frac"]) for token in tokens],
        "recent_bit": [float(token["recent_bit"]) for token in tokens],
        "length": len(tokens),
        "static": static_vector(obs, scale),
        "type_index": TYPES.index(typ),
        "mask": mask,
        "size_row": size_row,
        "u_star": float(u_star),
        "lo": lo,
        "hi": hi,
        "scale": float(scale),
        "requested_type": typ,
        "requested_to": to,
        "applied_type": applied_type,
        "applied_to": applied_to,
        "street": obs["street"],
        "job_id": job["job_id"],
        "original4": bool(job["in_original_holdout4"]),
        "rules": obs.get("rules"),
        "chair_eq": me_seat_eq(obs),
        "recent_status": recent_status(obs)[0],
        "recent_keys": recent_status(obs)[1],
    }


def me_seat_eq(obs: dict) -> bool:
    me = obs["me"]
    return me.get("seat") == me.get("player")


def parse_examples(path: Path, job: dict, recent_flag: bool) -> tuple[list[dict], dict]:
    """Full parse of one train, inner, or (at G3 only) holdout file."""
    inspect_edges(path, job)
    rows = load_decision_lines(path, job)
    groups: dict[tuple[int, int], list[dict]] = {}
    order: list[tuple[int, int]] = []
    for row in rows:
        check_identity(row, int(job["seat"]))
        key = hand_key(row["observation"])
        if key not in groups:
            order.append(key)
            groups[key] = []
        groups[key].append(row)
    scales = {key: hand_scale(groups[key]) for key in order}
    examples = []
    rules: dict[str, int] = {}
    recent_counts: dict[str, int] = {}
    key_sets: set[tuple[str, ...]] = set()
    chair_eq = 0
    for row in rows:
        key = hand_key(row["observation"])
        example = featurize_row(row, job, scales[key], recent_flag)
        rule = example["rules"]
        rules[str(rule)] = rules.get(str(rule), 0) + 1
        recent_counts[example["recent_status"]] = recent_counts.get(example["recent_status"], 0) + 1
        if example["recent_keys"]:
            key_sets.add(tuple(example["recent_keys"]))
        if example["chair_eq"]:
            chair_eq += 1
        examples.append(example)
    audit = {
        "job_id": job["job_id"],
        "rows": len(examples),
        "label_illegal": 0,
        "rules": rules,
        "recent": recent_counts,
        "recent_key_sets": [list(item) for item in sorted(key_sets)],
        "chair_eq": chair_eq,
    }
    return examples, audit


def any_recent_kept(audits: list[dict]) -> bool:
    return any(int(audit.get("recent", {}).get("keep", 0)) > 0 for audit in audits)
