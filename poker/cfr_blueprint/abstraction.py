"""Pot-fraction menu and the decode into a platform action.

The menu is the later-street pair from the 2026-11-20 plan: half pot, one
pot, and all-in, on every street. It is not a grid fit to the 5,111 off-menu
raises. Half-up is the same integer the menu read used.

`legal` never lists `bet` on the sealed train split, so a sized action is
returned as `{type:'raise', to}`. All-in is returned as `{type:'allin'}`.
The action log, written by the engine, uses bet/raise instead. That is a
different vocabulary. This module is the request.
"""

from __future__ import annotations

from poker.cfr_blueprint.locked import ACTIONS, MAX_AGGRESSIONS_PER_STREET, POT_FRACTIONS

INDEX = {name: index for index, name in enumerate(ACTIONS)}
AGGRESSIVE = ("half", "pot", "allin")
LOG_AGGRESSION = ("bet", "raise", "allin")


def half_up(cur: int, pot_after: int, numer: int, denom: int) -> int:
    """floor(cur + (numer/denom)*pot_after + 0.5), integer arithmetic."""
    num = 2 * denom * cur + 2 * numer * pot_after + denom
    den = 2 * denom
    return num // den


def pot_total(view: dict, numer: int, denom: int) -> int:
    """Street total for a pot-fraction raise. cur is the total after calling."""
    cur = int(view["me"]["bet"]) + int(view["toCall"])
    pot_after = int(view["pot"]) + int(view["toCall"])
    return half_up(cur, pot_after, numer, denom)


def _aggressions_this_street(view: dict) -> int:
    street = view["street"]
    count = 0
    for action in view.get("actions") or []:
        if action.get("street") == street and action.get("type") in LOG_AGGRESSION:
            count += 1
    return count


def _sized_room(view: dict) -> bool:
    legal = view.get("legal") or []
    if "raise" not in legal:
        return False
    lo = int(view["minRaiseTo"])
    hi = int(view["maxRaiseTo"]) - 1
    return lo <= hi


def legal_names(view: dict) -> list[str]:
    """Abstract actions that are on the platform list and distinct in chips.

    A cover-jam all-in ships the same chips as a call, so it is not a second
    action. Half and pot are off when the decoded integer misses
    `[minRaiseTo, maxRaiseTo)`, when they decode to the same integer, or after
    the street cap. They are not snapped to a min-raise or to all-in.
    """
    legal = set(view.get("legal") or [])
    names: list[str] = []
    to_call = int(view["toCall"])
    if "fold" in legal and to_call > 0:
        names.append("fold")
    if (to_call > 0 and "call" in legal) or (to_call == 0 and "check" in legal):
        names.append("check_call")
    room = _sized_room(view)
    capped = _aggressions_this_street(view) >= MAX_AGGRESSIONS_PER_STREET
    seen: set[int] = set()
    if room and not capped:
        lo = int(view["minRaiseTo"])
        hi = int(view["maxRaiseTo"]) - 1
        for name in ("half", "pot"):
            numer, denom = POT_FRACTIONS[name]
            total = pot_total(view, numer, denom)
            if lo <= total <= hi and total not in seen:
                names.append(name)
                seen.add(total)
    stack = int(view["me"]["stack"])
    if "allin" in legal and stack > to_call:
        names.append("allin")
    return names


def decode_request(name: str, view: dict) -> dict:
    """Platform request. Sized actions are `raise`, never `bet`."""
    if name == "fold":
        return {"type": "fold"}
    if name == "check_call":
        if int(view["toCall"]) > 0:
            return {"type": "call"}
        return {"type": "check"}
    if name == "allin":
        return {"type": "allin"}
    if name in POT_FRACTIONS:
        numer, denom = POT_FRACTIONS[name]
        return {"type": "raise", "to": int(pot_total(view, numer, denom))}
    raise ValueError(name)


def request_is_legal(action: dict, view: dict) -> bool:
    legal = set(view.get("legal") or [])
    typ = action.get("type")
    if typ not in legal:
        return False
    if typ in ("bet", "raise"):
        to = action.get("to")
        if not isinstance(to, int) or isinstance(to, bool):
            return False
        return int(view["minRaiseTo"]) <= int(to) <= int(view["maxRaiseTo"]) - 1
    if typ == "allin":
        return "to" not in action or action.get("to") is None
    return typ in ("fold", "check", "call")


def engine_action(name: str, view: dict, engine) -> tuple:
    if name == "fold":
        return (engine.FOLD, None)
    if name == "check_call":
        return (engine.CHECK_CALL, None)
    if name == "allin":
        return (engine.ALLIN, None)
    if name in POT_FRACTIONS:
        numer, denom = POT_FRACTIONS[name]
        return (engine.RAISE, int(pot_total(view, numer, denom)))
    raise ValueError(name)


def passive_request(view: dict) -> dict:
    legal = set(view.get("legal") or [])
    if int(view.get("toCall") or 0) == 0 and "check" in legal:
        return {"type": "check"}
    if "fold" in legal:
        return {"type": "fold"}
    if "call" in legal:
        return {"type": "call"}
    if "allin" in legal:
        return {"type": "allin"}
    if "check" in legal:
        return {"type": "check"}
    return {"type": "check"}
