"""Official-shaped observations for training (rsi-poker-4.1, the published schema).

`poker.sim` views use the simulator's vocabulary: a `seats` key, an `allin`
action type, no player identities, no cross-hand summary. agx.cool sends a
closed object (`/docs/poker.en.md` section 6 and the embedded schema, vendored
as `data/rsi-poker-4.1.observation.schema.json`):

- `rules`, `hand` (1..240), `rotation` (0..5), `rotationHand` (1..40),
  `handsPerRotation` (40), `player` (fixed anonymous id 0..5)
- `me` and every `players[]` row also carry `player`; there is no `seats` key
- `actions[].type` is only fold / check / call / bet / raise, and each action
  carries the actor's `player`
- `recent`: at most three public summaries of earlier hands in the same
  seating phase (`hand`, `board`, `winners[{seat, player, amount}]`,
  `shown[{seat, player, cards, rank}]`), cleared at each phase boundary

`official_view` turns a simulator view into that shape. `PhaseContext` holds
the per-table phase state: hand counters, a player-id permutation, and the
`recent` summaries it builds from each finished hand's public `result()`.

Mappings that the published guide does not pin down are choices, not facts
about the engine, and are listed in `docs/poker/DESIGN_cash_rnn_distill.md`:

- a simulator `allin` that raises the street total is logged as `bet` when
  nothing was bet on the street before it and as `raise` otherwise (the
  simulator already logs an all-in that only calls as `call`)
- `winners[].amount` is the chips that seat won from layers with at least two
  contributors; an uncalled bet coming back is not counted as a win
- `recent` is kept oldest first
"""

from __future__ import annotations

import json
import re
from collections import deque
from pathlib import Path
from typing import Mapping, Sequence

import numpy as np

from poker.sim.cards import evaluate, parse_card

RULES_ID = "rsi-poker-4.1"
ROTATIONS = 6
HANDS_PER_ROTATION = 40
TOTAL_HANDS = ROTATIONS * HANDS_PER_ROTATION
RECENT_MAX = 3
OFFICIAL_BLINDS = (50, 100)
OFFICIAL_TYPES = ("fold", "check", "call", "bet", "raise")
RANK_NAMES = (
    "high_card", "pair", "two_pair", "trips", "straight", "flush", "full_house", "quads", "straight_flush",
)
DATA = Path(__file__).resolve().parent / "data"
OBSERVATION_SCHEMA = DATA / "rsi-poker-4.1.observation.schema.json"
ACTION_SCHEMA = DATA / "rsi-poker-4.1.action.schema.json"


def official_action_types(actions: Sequence[Mapping], blinds_bb: int) -> list[str]:
    """Published action type for each simulator action, in order."""
    out = []
    street = "preflop"
    curbet = blinds_bb
    for action in actions:
        if action["street"] != street:
            street = action["street"]
            curbet = 0
        kind = action["type"]
        if kind == "allin":
            if action["to"] > curbet:
                kind = "bet" if curbet == 0 else "raise"
            else:
                kind = "call"
        out.append(kind)
        curbet = max(curbet, action["to"])
    return out


class PhaseContext:
    """One table's seating phase: counters, player ids, and `recent` summaries.

    `start_hand` before each hand; `finish_hand(result)` after it. Crossing a
    40-hand boundary starts the next rotation: `recent` is cleared and the
    player ids are drawn again, the way a new seating moves the same six
    identities to other seats. After hand 240 the next match starts.
    """

    def __init__(self, seats: int, rng: np.random.Generator, rotation: int = 0,
                 hands_per_rotation: int = HANDS_PER_ROTATION) -> None:
        self.seats = seats
        self.rng = rng
        self.hands_per_rotation = hands_per_rotation
        self.rotation = rotation % ROTATIONS
        self.rotation_hand = 0
        self.recent: deque = deque(maxlen=RECENT_MAX)
        self.players = self._draw_players()
        self.phase_started = True

    def _draw_players(self) -> list[int]:
        return [int(p) for p in self.rng.permutation(self.seats)]

    @property
    def hand(self) -> int:
        return self.hands_per_rotation * self.rotation + self.rotation_hand

    def start_hand(self) -> bool:
        """Advance the counters. Returns True when this hand opens a new seating phase."""
        self.phase_started = False
        if self.rotation_hand >= self.hands_per_rotation:
            self.rotation = (self.rotation + 1) % ROTATIONS
            self.rotation_hand = 0
            self.recent.clear()
            self.players = self._draw_players()
            self.phase_started = True
        elif self.rotation_hand == 0:
            self.phase_started = True
        self.rotation_hand += 1
        return self.phase_started

    def finish_hand(self, result: Mapping) -> dict:
        summary = hand_summary(result, self.hand, self.players)
        if self.hand < ROTATIONS * self.hands_per_rotation:
            self.recent.append(summary)
        return summary


def hand_summary(result: Mapping, hand: int, players: Sequence[int]) -> dict:
    """The published `recent[]` entry for one finished hand, from public settlement only."""
    won = [0] * len(players)
    previous = 0
    for layer in result["layers"]:
        step = layer["level"] - previous
        previous = layer["level"]
        contributors = layer["amount"] // step if step > 0 else 0
        if contributors < 2:
            continue
        for paid in layer["paid"]:
            won[paid["seat"]] += paid["chips"]
    winners = [{"seat": seat, "player": int(players[seat]), "amount": int(amount)}
               for seat, amount in enumerate(won) if amount > 0]
    if not winners:
        top = max(range(len(players)), key=lambda seat: result["deltas"][seat])
        winners = [{"seat": top, "player": int(players[top]), "amount": int(result["pot"])}]
    board = list(result["board"])
    shown = []
    for row in result["shown"]:
        cards = list(row["cards"])
        category = evaluate([parse_card(card) for card in cards + board])[0] if len(board) >= 3 else 0
        shown.append({"seat": row["seat"], "player": int(players[row["seat"]]), "cards": cards,
                      "rank": RANK_NAMES[category]})
    return {"hand": int(hand), "board": board, "winners": winners, "shown": shown}


def official_view(obs: Mapping, ctx: PhaseContext) -> dict:
    """The published observation for the acting seat of a simulator view.

    `recent` entries are the context's own summaries, shared between views; readers
    must not modify them (`json.loads(json.dumps(view))` gives an independent copy).
    """
    seat = obs["seat"]
    players = ctx.players
    bb = obs["level"]["bb"]
    types = official_action_types(obs["actions"], bb)
    me = obs["me"]
    return {
        "rules": RULES_ID,
        "hand": ctx.hand,
        "rotation": ctx.rotation,
        "rotationHand": ctx.rotation_hand,
        "handsPerRotation": ctx.hands_per_rotation,
        "seat": seat,
        "player": int(players[seat]),
        "street": obs["street"],
        "board": list(obs["board"]),
        "button": obs["button"],
        "pot": obs["pot"],
        "level": dict(obs["level"]),
        "me": {
            "seat": seat, "player": int(players[seat]), "cards": list(me["cards"]), "stack": me["stack"],
            "bet": me["bet"], "invested": me["invested"], "position": me["position"],
        },
        "players": [
            {
                "seat": row["seat"], "player": int(players[row["seat"]]), "stack": row["stack"], "bet": row["bet"],
                "invested": row["invested"], "state": row["state"], "position": row["position"],
            }
            for row in obs["players"]
        ],
        "actions": [
            {"seat": action["seat"], "player": int(players[action["seat"]]), "street": action["street"],
             "type": kind, "to": action["to"]}
            for action, kind in zip(obs["actions"], types)
        ],
        "recent": list(ctx.recent),
        "toCall": obs["toCall"],
        "minRaiseTo": obs["minRaiseTo"],
        "maxRaiseTo": obs["maxRaiseTo"],
        "canRaise": bool(obs["canRaise"]),
        "legal": list(obs["legal"]),
        "startingStack": obs["startingStack"],
    }


# ------------------------------------------------------------ schema check


def load_schema(path: Path = OBSERVATION_SCHEMA) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def schema_errors(value, schema: Mapping, root: Mapping | None = None, path: str = "$") -> list[str]:
    """Violations of the subset of JSON Schema 2020-12 the published poker schemas use."""
    root = schema if root is None else root
    if "$ref" in schema:
        ref = schema["$ref"]
        if not ref.startswith("#/"):
            raise ValueError(f"unsupported $ref {ref}")
        target = root
        for part in ref[2:].split("/"):
            target = target[part]
        return schema_errors(value, target, root, path)
    errors: list[str] = []
    for sub in schema.get("allOf", ()):
        errors += schema_errors(value, sub, root, path)
    kind = schema.get("type")
    checks = {
        "object": lambda v: isinstance(v, dict),
        "array": lambda v: isinstance(v, list),
        "string": lambda v: isinstance(v, str),
        "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
        "boolean": lambda v: isinstance(v, bool),
    }
    if kind is not None and not checks[kind](value):
        return errors + [f"{path}: expected {kind}, got {type(value).__name__}"]
    if "const" in schema and value != schema["const"]:
        errors.append(f"{path}: {value!r} != const {schema['const']!r}")
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: {value!r} not in {schema['enum']}")
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(f"{path}: {value} < {schema['minimum']}")
        if "maximum" in schema and value > schema["maximum"]:
            errors.append(f"{path}: {value} > {schema['maximum']}")
    if isinstance(value, str):
        if len(value) < schema.get("minLength", 0) or len(value) > schema.get("maxLength", 1 << 30):
            errors.append(f"{path}: length {len(value)} outside the schema bounds")
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errors.append(f"{path}: {value!r} does not match {schema['pattern']}")
    if isinstance(value, dict):
        properties = schema.get("properties", {})
        for key in schema.get("required", ()):
            if key not in value:
                errors.append(f"{path}: missing {key}")
        if schema.get("additionalProperties") is False:
            for key in value:
                if key not in properties:
                    errors.append(f"{path}: unlisted key {key}")
        for key, sub in properties.items():
            if key in value:
                errors += schema_errors(value[key], sub, root, f"{path}.{key}")
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0) or len(value) > schema.get("maxItems", 1 << 30):
            errors.append(f"{path}: {len(value)} items outside the schema bounds")
        if schema.get("uniqueItems") and len({json.dumps(item, sort_keys=True) for item in value}) != len(value):
            errors.append(f"{path}: items are not unique")
        prefix = schema.get("prefixItems", ())
        for index, item in enumerate(value):
            sub = prefix[index] if index < len(prefix) else schema.get("items")
            if sub is not None:
                errors += schema_errors(item, sub, root, f"{path}[{index}]")
    return errors
