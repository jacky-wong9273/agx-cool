"""Rebuild one seat's decision sequence from the current platform view.

Tip `act(view)` cannot keep a hidden state across calls. Training carries
`h` inside a hand and drops it when the hand ends. Both paths see the same
120-d vectors: this replay walks `view["actions"]` from h = 0 (a fresh
hand) and featurizes every decision that belongs to `view["seat"]`,
including the decision being asked now.

The replay uses public chips and the hero's own cards. Opponent hole cards
are not in the feature vector. Board prefixes come from the current board.
"""
import numpy as np

import bootstrap  # noqa: F401
from features import featurize
from poker import POS


def _initial_stack(player):
    return int(player.get("stack") or 0) + int(player.get("invested") or 0)


def replay_hero_views(view):
    """Views at each of hero's decisions, oldest first, current view last.

    Raises if the action list cannot be aligned with the betting order.
    The caller (export `act`) turns that into the passive fallback.
    """
    players = list(view.get("players") or [])
    n = len(players)
    if n not in POS:
        raise RuntimeError(f"replay seat count {n} is not a supported table")
    by_seat = {}
    for i, p in enumerate(players):
        seat = int(p.get("seat", i))
        by_seat[seat] = p
    if sorted(by_seat) != list(range(n)):
        raise RuntimeError("replay players are not seats 0..n-1")
    button = int(view.get("button") or 0)
    hero = int(view.get("seat"))
    level = view.get("level") or {}
    sb = int(level.get("sb", 50))
    bb = int(level.get("bb", 100))
    initial = [_initial_stack(by_seat[s]) for s in range(n)]
    board_full = list(view.get("board") or [])
    hole = list((view.get("me") or {}).get("cards") or [])
    if len(hole) != 2:
        raise RuntimeError("replay needs two hole cards")
    actions = [dict(a) for a in (view.get("actions") or [])]
    names = POS[n]

    def pos(s):
        return names[(s - button) % n]

    stack = initial[:]
    bet = [0] * n
    inv = [0] * n
    state = ["in"] * n

    def put(s, to):
        to = int(to)
        amt = to - bet[s]
        if amt < 0 or amt > stack[s]:
            raise RuntimeError((s, to, bet[s], stack[s]))
        stack[s] -= amt
        bet[s] = to
        inv[s] += amt
        if stack[s] == 0:
            state[s] = "allin"

    sbs, bbs = (button + 1) % n, (button + 2) % n
    put(sbs, sb)
    put(bbs, bb)
    hero_views = []
    streets = ["preflop", "flop", "turn", "river"]
    board = []
    ai = 0
    for st in range(4):
        live = [s for s in range(n) if state[s] != "folded"]
        if len(live) <= 1:
            break
        if st > 0:
            if st == 1:
                board = board_full[:3]
            elif st == 2:
                board = board_full[:4]
            else:
                board = board_full[:5]
            bet = [0] * n
            curbet, last_raise = 0, bb
            ptr = (button + 1) % n
        else:
            curbet, last_raise = bb, bb
            ptr = (bbs + 1) % n
            board = []
        raise_ok = [True] * n
        pending = {s for s in range(n) if state[s] == "in"}
        guard = 0
        while pending:
            guard += 1
            if guard > 400:
                raise RuntimeError("replay did not finish the street")
            ins = [s for s in range(n) if state[s] == "in"]
            live = [s for s in range(n) if state[s] != "folded"]
            if len(live) <= 1:
                break
            if len(ins) == 1 and curbet - bet[ins[0]] <= 0:
                break
            if ptr not in pending:
                ptr = (ptr + 1) % n
                continue
            s = ptr
            to_call = min(curbet - bet[s], stack[s])
            others_in = len(ins) - 1
            max_to = bet[s] + stack[s]
            full_min = curbet + last_raise
            can_raise = (
                raise_ok[s]
                and others_in >= 1
                and stack[s] > to_call
                and max_to >= full_min
            )
            min_to = min(full_min, max_to)
            can_allin = stack[s] > 0
            pot = sum(inv)
            legal = ["fold", "call"] if to_call > 0 else ["check"]
            if can_raise:
                legal.append("raise" if curbet > 0 else "bet")
            if can_allin:
                legal.append("allin")
            snap = {
                "seat": s,
                "street": streets[st],
                "button": button,
                "pot": pot,
                "level": {"sb": sb, "bb": bb},
                "startingStack": initial[s],
                "me": {
                    "seat": s,
                    "cards": list(hole) if s == hero else ["2s", "3d"],
                    "stack": stack[s],
                    "bet": bet[s],
                    "invested": inv[s],
                    "position": pos(s),
                },
                "board": list(board),
                "players": [
                    {
                        "seat": q,
                        "stack": stack[q],
                        "bet": bet[q],
                        "invested": inv[q],
                        "state": state[q],
                        "position": pos(q),
                    }
                    for q in range(n)
                ],
                "actions": [dict(a) for a in actions[:ai]],
                "toCall": to_call,
                "minRaiseTo": min_to,
                "maxRaiseTo": max_to,
                "canRaise": can_raise,
                "legal": legal,
            }
            if s == hero:
                hero_views.append(snap)
            if ai >= len(actions):
                if s != hero:
                    raise RuntimeError("replay ended on a seat that is not the view seat")
                return hero_views
            act = actions[ai]
            ai += 1
            if int(act.get("seat")) != s:
                raise RuntimeError(
                    f"replay action seat {act.get('seat')} != betting seat {s}"
                )
            typ = act.get("type")
            if typ == "fold":
                state[s] = "folded"
            elif typ == "check":
                pass
            elif typ == "call":
                put(s, act.get("to"))
            elif typ in ("bet", "raise", "allin"):
                prev = curbet
                put(s, act.get("to"))
                to = bet[s]
                size = to - prev
                if size >= last_raise:
                    last_raise = size
                    for o in range(n):
                        if o != s:
                            raise_ok[o] = True
                curbet = to
                for o in range(n):
                    if o != s and state[o] == "in":
                        pending.add(o)
            else:
                raise RuntimeError(f"replay unknown action {typ}")
            pending.discard(s)
            raise_ok[s] = False
            ptr = (ptr + 1) % n
    raise RuntimeError("replay ended before the current decision")


def decision_sequence(view):
    """float32 array [T, 120] of hero decisions in this hand, including now."""
    views = replay_hero_views(view)
    return np.stack([featurize(v) for v in views]).astype(np.float32)
