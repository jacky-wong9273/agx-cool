"""Multiplayer no-limit Texas Hold'em for one cash table.

Session rules for this simulator, from Jacky's brief:

- each seat is refilled to 10000 chips at the start of every hand
- the small blind is 100 and the big blind is 200
- there is no ante and no cap on the number of raises

Conflict with the in-repo platform notes: `poker/v8/DESIGN.md` and the
v8/v10 engines describe `rsi-poker-4.1` / `poker-4-cash` as blinds 50/100,
no ante, with the same 10000 refill (100 big blinds). This module follows
the 100/200 and 10000 constants by default. 10000 chips is therefore 50 big
blinds here. `Hand(..., blinds=(50, 100))` and `CashTable(blinds=(50, 100))`
play the published rsi-poker-4.1 level instead (100 big blinds); nothing
else changes, and the default stays 100/200.

Table shape, streets, showdown, side pots, and the legal-action vocabulary
follow those in-repo engines where they do not fight the constants above.
`CashTable` never carries a bankroll between hands. `Hand` can be given a
one-hand `starting_stacks` list so side-pot rules can be tested; that list
is not kept and `CashTable` does not accept it.

Player observations are built fresh from public table facts plus that
seat's own hole cards. The remaining deck, other seats' hole cards, and
cards not yet dealt to the board are available only from `operator_record`.
"""

from __future__ import annotations

import copy
import random
from typing import Mapping, Sequence

from poker.sim.cards import card_str, evaluate, parse_card

SB = 100
BB = 200
STACK = 10000
SUPPORTED_SEATS = (4, 5, 6)
POSITIONS = {
    4: ("BTN", "SB", "BB", "UTG"),
    5: ("BTN", "SB", "BB", "UTG", "CO"),
    6: ("BTN", "SB", "BB", "UTG", "HJ", "CO"),
}
STREET_NAMES = ("preflop", "flop", "turn", "river")
_SIZED = ("bet", "raise")


class HandStateError(Exception):
    """The table is not in the phase the call requires."""


class IllegalAction(Exception):
    """The seat cannot take that action right now."""


def _check_seats(seats: int) -> int:
    if isinstance(seats, bool) or not isinstance(seats, int) or seats not in SUPPORTED_SEATS:
        raise ValueError(f"seats must be one of {SUPPORTED_SEATS}")
    return seats


def _check_blinds(blinds: Sequence[int]) -> tuple[int, int]:
    try:
        sb, bb = blinds
    except (TypeError, ValueError) as exc:
        raise ValueError("blinds must be (small, big)") from exc
    for value in (sb, bb):
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError("blinds must be ints")
    if not 0 < sb <= bb:
        raise ValueError("blinds must satisfy 0 < small <= big")
    return sb, bb


def _as_chips(value: object, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise IllegalAction(f"{label} must be an int")
    return value


def settle(
    invested: Sequence[int],
    state: Sequence[str],
    scores: Mapping[int, tuple[int, ...]],
    button: int,
) -> tuple[list[int], list[dict]]:
    """Pay a pot, including side pots, from chips already invested.

    Each contribution level is a layer. Folded seats are not eligible.
    Equal hands split a layer. A remainder chip goes to the winner nearest
    the left of the button, then onward in that seat order. That remainder
    order is the in-repo engine's rule.

    Returns `(pay, layers)` where `pay[seat]` is chips pushed to that seat,
    including chips they put in themselves. Net result is `pay - invested`.
    """
    n = len(invested)
    if len(state) != n:
        raise ValueError("state length must match invested")
    live = [seat for seat in range(n) if state[seat] != "folded"]
    if not live:
        raise RuntimeError("no live player")
    pay = [0] * n
    layers: list[dict] = []
    levels = sorted({amount for amount in invested if amount > 0})
    previous = 0
    for level in levels:
        contributors = [seat for seat in range(n) if invested[seat] >= level]
        amount = (level - previous) * len(contributors)
        previous = level
        eligible = [seat for seat in contributors if state[seat] != "folded"]
        fallback = False
        if not eligible:
            fallback = True
            eligible = [max(live, key=lambda seat: (invested[seat], -seat))]
        if len(eligible) == 1:
            winners = list(eligible)
        else:
            missing = [seat for seat in eligible if seat not in scores]
            if missing:
                raise RuntimeError(f"missing showdown score for seats {missing}")
            best = max(scores[seat] for seat in eligible)
            winners = [seat for seat in eligible if scores[seat] == best]
        winners.sort(key=lambda seat: (seat - button - 1) % n)
        share, remainder = divmod(amount, len(winners))
        paid = []
        for index, seat in enumerate(winners):
            chips = share + (1 if index < remainder else 0)
            pay[seat] += chips
            paid.append({"seat": seat, "chips": chips})
        if sum(item["chips"] for item in paid) != amount:
            raise RuntimeError("layer did not balance")
        layers.append(
            {
                "level": level,
                "amount": amount,
                "eligible": list(eligible),
                "winners": list(winners),
                "paid": paid,
                "fallback": fallback,
            }
        )
    if sum(pay) != sum(invested):
        raise RuntimeError("payout did not conserve chips")
    return pay, layers


class Hand:
    """One Hold'em hand. Constructing a hand deals it and posts the blinds."""

    def __init__(
        self,
        seats: int,
        button: int,
        rng: random.Random,
        starting_stacks: Sequence[int] | None = None,
        deck: Sequence[int | str] | None = None,
        blinds: Sequence[int] = (SB, BB),
    ) -> None:
        self.n = _check_seats(seats)
        if isinstance(button, bool) or not isinstance(button, int) or not 0 <= button < self.n:
            raise ValueError("button out of range")
        self.sb, self.bb = _check_blinds(blinds)
        self.button = button
        self.sb_seat = (button + 1) % self.n
        self.bb_seat = (button + 2) % self.n
        if starting_stacks is None:
            self.initial = [STACK] * self.n
        else:
            if len(starting_stacks) != self.n:
                raise ValueError("starting_stacks length must equal seat count")
            self.initial = []
            for chips in starting_stacks:
                if isinstance(chips, bool) or not isinstance(chips, int) or chips < 0:
                    raise ValueError("starting stack must be a non-negative int")
                self.initial.append(chips)
        self._pile = _build_pile(rng, deck)
        self._used: set[int] = set()
        self.holes = [[self._draw(), self._draw()] for _ in range(self.n)]
        self.board: list[int] = []
        self.stack = list(self.initial)
        self.bet = [0] * self.n
        self.invested = [0] * self.n
        self.state = ["allin" if chips == 0 else "in" for chips in self.stack]
        self.actions: list[dict] = []
        self.street = 0
        self.done = False
        self.status = "acting"
        self.to_act: int | None = None
        self.curbet = 0
        self.last_raise = self.bb
        self.raise_ok = [True] * self.n
        self.pending: set[int] = set()
        self.ptr = 0
        self.delta: list[int] | None = None
        self.layers: list[dict] | None = None
        self._post_blind(self.sb_seat, self.sb)
        self._post_blind(self.bb_seat, self.bb)
        self.curbet = max(self.bet)
        self.last_raise = self.bb
        self.ptr = (self.bb_seat + 1) % self.n
        self.raise_ok = [True] * self.n
        self.pending = {seat for seat in range(self.n) if self.state[seat] == "in"}
        self._sync()

    def position(self, seat: int) -> str:
        self._check_seat(seat)
        return POSITIONS[self.n][(seat - self.button) % self.n]

    def observation(self, seat: int) -> dict:
        """Information set for `seat` at this moment.

        A new dict is returned on every call. It contains that seat's hole
        cards, the board cards already dealt, and the public betting state.
        It does not contain the deck, undealt board cards, or any other
        seat's hole cards. Shown cards are added only after a showdown, and
        only for seats that did not fold. Folded hole cards stay out.
        """
        self._check_seat(seat)
        if not self.done and self.to_act is None:
            raise RuntimeError("hand is waiting without an actor")
        view = {
            "seats": self.n,
            "seat": seat,
            "street": STREET_NAMES[self.street],
            "button": self.button,
            "pot": sum(self.invested),
            "level": {"sb": self.sb, "bb": self.bb},
            "startingStack": STACK,
            "me": self._me(seat),
            "board": [card_str(card) for card in self.board],
            "players": [self._public_player(other) for other in range(self.n)],
            "actions": [dict(action) for action in self.actions],
        }
        if self.done:
            view["toAct"] = None
            view["toCall"] = 0
            view["minRaiseTo"] = 0
            view["maxRaiseTo"] = 0
            view["canRaise"] = False
            view["legal"] = []
            view["status"] = self.status
            view["shown"] = self._shown()
            view["delta"] = list(self.delta or [])
            return view
        spot = self._spot(self.to_act)
        view["toAct"] = self.to_act
        view["toCall"] = spot["to_call"]
        view["minRaiseTo"] = spot["min_to"]
        view["maxRaiseTo"] = spot["max_to"]
        view["canRaise"] = spot["can_raise"]
        view["legal"] = list(spot["legal"])
        view["status"] = "acting"
        return view

    def legal_actions(self, seat: int | None = None) -> list[dict]:
        """Structured actions the current actor may submit to `act`."""
        if self.done or self.to_act is None:
            return []
        actor = self.to_act if seat is None else seat
        self._check_seat(actor)
        if actor != self.to_act:
            return []
        spot = self._spot(actor)
        actions = []
        for kind in spot["legal"]:
            if kind in _SIZED:
                actions.append(
                    {"type": kind, "minTo": spot["min_to"], "maxTo": spot["max_to"] - 1}
                )
            elif kind == "allin":
                actions.append({"type": "allin", "to": spot["max_to"]})
            elif kind == "call":
                actions.append({"type": "call", "to": self.bet[actor] + spot["to_call"]})
            else:
                actions.append({"type": kind})
        return actions

    def act(self, seat: int, action: str | Mapping) -> int | None:
        """Apply `action` for `seat`. Returns the next seat to act, or None.

        An illegal action raises `IllegalAction` and does not change the hand.
        A legal bet or raise whose `to` is outside `[minRaiseTo, maxRaiseTo)`
        is clamped into that interval and logged at the clamped total. The
        pre-clamp number is not stored. `allin` commits the rest of the stack.
        An all-in that only matches the current bet is logged as a call.
        """
        self._check_seat(seat)
        if self.done or self.to_act is None:
            raise HandStateError("hand is over")
        if seat != self.to_act:
            raise IllegalAction(f"seat {seat} is not the actor")
        kind, total = self._parse(seat, action)
        self._apply(seat, kind, total)
        self._close_turn(seat)
        self._sync()
        return self.to_act

    def result(self) -> dict:
        """Public settlement. Folded hole cards and the deck are omitted."""
        if not self.done or self.delta is None or self.layers is None:
            raise HandStateError("hand is not over")
        return {
            "status": self.status,
            "button": self.button,
            "pot": sum(self.invested),
            "board": [card_str(card) for card in self.board],
            "shown": self._shown(),
            "deltas": list(self.delta),
            "layers": copy.deepcopy(self.layers),
        }

    def operator_record(self) -> dict:
        """Full deterministic record for the operator, not a player observation.

        Includes every seat's hole cards and every card not yet dealt, in
        deal order. Player code should use `observation` instead.
        """
        return {
            "button": self.button,
            "street": STREET_NAMES[self.street],
            "status": "acting" if not self.done else self.status,
            "done": self.done,
            "to_act": self.to_act,
            "holes": [[card_str(card) for card in hole] for hole in self.holes],
            "board": [card_str(card) for card in self.board],
            "remaining": [card_str(card) for card in reversed(self._pile)],
            "stack": list(self.stack),
            "bet": list(self.bet),
            "invested": list(self.invested),
            "initial": list(self.initial),
            "state": list(self.state),
            "pot": sum(self.invested),
            "actions": [dict(action) for action in self.actions],
            "deltas": None if self.delta is None else list(self.delta),
            "layers": None if self.layers is None else copy.deepcopy(self.layers),
        }

    def __repr__(self) -> str:
        phase = self.status if self.done else STREET_NAMES[self.street]
        return f"Hand(seats={self.n}, button={self.button}, phase={phase}, to_act={self.to_act})"

    def _check_seat(self, seat: object) -> None:
        if isinstance(seat, bool) or not isinstance(seat, int) or not 0 <= seat < self.n:
            raise ValueError("seat out of range")

    def _draw(self) -> int:
        if not self._pile:
            raise RuntimeError("deck ran out of cards")
        card = self._pile.pop()
        if card in self._used:
            raise RuntimeError("duplicate card dealt")
        self._used.add(card)
        return card

    def _post_blind(self, seat: int, amount: int) -> None:
        if self.stack[seat] <= 0:
            return
        self._commit_chips(seat, min(amount, self.stack[seat]))

    def _commit_chips(self, seat: int, street_total: int) -> None:
        amount = street_total - self.bet[seat]
        if amount < 0 or amount > self.stack[seat]:
            raise RuntimeError("chip commit out of range")
        self.stack[seat] -= amount
        self.bet[seat] = street_total
        self.invested[seat] += amount
        if self.stack[seat] == 0 and self.state[seat] != "folded":
            self.state[seat] = "allin"
        if self.stack[seat] + self.invested[seat] != self.initial[seat]:
            raise RuntimeError("chip leak")

    def _live(self) -> list[int]:
        return [seat for seat in range(self.n) if self.state[seat] != "folded"]

    def _spot(self, seat: int) -> dict:
        if self.curbet < self.bet[seat]:
            raise RuntimeError("street bet exceeds the current bet")
        to_call = min(self.curbet - self.bet[seat], self.stack[seat])
        others_in = sum(
            1 for other in range(self.n) if other != seat and self.state[other] == "in"
        )
        max_to = self.bet[seat] + self.stack[seat]
        full_min = self.curbet + self.last_raise
        min_to = min(full_min, max_to)
        # A sized bet exists only when an integer street-total is strictly
        # below all-in. A pure shove is the all-in action, not a sized raise.
        # The in-repo engines' class mask uses that rule. Their `legal` string
        # list can still name `raise` in the pure-shove spot; this view does not.
        can_raise = (
            self.raise_ok[seat]
            and others_in >= 1
            and self.stack[seat] > to_call
            and max_to >= full_min
            and min_to <= max_to - 1
        )
        legal: list[str] = ["fold", "call"] if to_call > 0 else ["check"]
        if can_raise:
            legal.append("raise" if self.curbet > 0 else "bet")
        if self.stack[seat] > 0:
            legal.append("allin")
        return {
            "to_call": to_call,
            "min_to": min_to,
            "max_to": max_to,
            "can_raise": can_raise,
            "legal": legal,
        }

    def _parse(self, seat: int, action: str | Mapping) -> tuple[str, int | None]:
        kind, requested = _action_parts(action)
        spot = self._spot(seat)
        if kind not in spot["legal"]:
            raise IllegalAction(f"seat {seat} cannot {kind}")
        if kind in _SIZED:
            if requested is None:
                total = spot["min_to"]
            else:
                total = _as_chips(requested, "raise to")
                hi = spot["max_to"] - 1
                if total < spot["min_to"]:
                    total = spot["min_to"]
                elif total > hi:
                    total = hi
            return kind, total
        if kind == "allin":
            return kind, spot["max_to"]
        if kind == "call":
            return kind, self.bet[seat] + spot["to_call"]
        if kind == "check":
            return kind, self.bet[seat]
        if kind == "fold":
            return kind, self.bet[seat]
        raise IllegalAction(f"seat {seat} cannot {kind}")

    def _apply(self, seat: int, kind: str, total: int | None) -> None:
        if kind == "fold":
            self._log(seat, "fold", self.bet[seat])
            self.state[seat] = "folded"
            return
        if kind == "check":
            self._log(seat, "check", self.bet[seat])
            return
        if kind == "call":
            if total is None:
                raise RuntimeError("call is missing a total")
            self._commit_chips(seat, total)
            self._log(seat, "call", self.bet[seat])
            return
        if total is None:
            raise RuntimeError("wager is missing a total")
        previous = self.curbet
        if kind == "allin" and total <= previous:
            call_to = self.bet[seat] + min(previous - self.bet[seat], self.stack[seat])
            self._commit_chips(seat, call_to)
            self._log(seat, "call", self.bet[seat])
            return
        label = "allin" if kind == "allin" else ("raise" if previous > 0 else "bet")
        self._commit_chips(seat, total)
        self._log(seat, label, self.bet[seat])
        self._note_wager_increase(seat, self.bet[seat], previous)

    def _note_wager_increase(self, seat: int, new_total: int, previous_curbet: int) -> None:
        """Record a bet, raise, or all-in that raises the street total.

        Players who can still act must respond either way. A short all-in,
        smaller than the previous full raise, does not reopen a sized raise
        for someone who has already acted. An increase at least that large
        does. All-in stays legal when a sized raise is not; if that all-in
        is large enough it is still a wager increase. That is the in-repo
        engine's rule.
        """
        size = new_total - previous_curbet
        if size <= 0:
            raise RuntimeError("wager did not increase the bet")
        if size >= self.last_raise:
            self.last_raise = size
            for other in range(self.n):
                if other != seat:
                    self.raise_ok[other] = True
        self.curbet = new_total
        for other in range(self.n):
            if other != seat and self.state[other] == "in":
                self.pending.add(other)

    def _close_turn(self, seat: int) -> None:
        self.pending.discard(seat)
        self.raise_ok[seat] = False
        self.ptr = (self.ptr + 1) % self.n
        self.to_act = None

    def _log(self, seat: int, kind: str, total: int) -> None:
        self.actions.append(
            {
                "seat": seat,
                "street": STREET_NAMES[self.street],
                "type": kind,
                "to": int(total),
            }
        )

    def _sync(self) -> None:
        for _guard in range(64):
            if self.done:
                return
            if len(self._live()) <= 1:
                self._finish()
                return
            still_in = [seat for seat in range(self.n) if self.state[seat] == "in"]
            if len(still_in) == 1 and self.curbet - self.bet[still_in[0]] <= 0:
                self._next_street_or_finish()
                continue
            if not self.pending:
                self._next_street_or_finish()
                continue
            self.to_act = self._find_actor()
            return
        raise RuntimeError("betting loop did not settle")

    def _find_actor(self) -> int:
        for _ in range(self.n):
            if self.ptr in self.pending:
                return self.ptr
            self.ptr = (self.ptr + 1) % self.n
        raise RuntimeError("no pending actor")

    def _next_street_or_finish(self) -> None:
        if self.street >= 3 or len(self._live()) <= 1:
            self._finish()
            return
        self.street += 1
        for _ in range(3 if self.street == 1 else 1):
            self.board.append(self._draw())
        self.bet = [0] * self.n
        self.curbet = 0
        self.last_raise = self.bb
        self.ptr = (self.button + 1) % self.n
        self.raise_ok = [True] * self.n
        self.pending = {seat for seat in range(self.n) if self.state[seat] == "in"}

    def _finish(self) -> None:
        live = self._live()
        if len(live) > 1:
            while len(self.board) < 5:
                self.board.append(self._draw())
        scores = {}
        if len(live) > 1:
            for seat in live:
                scores[seat] = evaluate(self.holes[seat] + self.board)
            self.status = "showdown"
        else:
            self.status = "foldout"
        pay, layers = settle(self.invested, self.state, scores, self.button)
        self.layers = layers
        self.delta = [pay[seat] - self.invested[seat] for seat in range(self.n)]
        if sum(self.delta) != 0:
            raise RuntimeError("deltas are not zero-sum")
        self.done = True
        self.to_act = None

    def _me(self, seat: int) -> dict:
        return {
            "seat": seat,
            "cards": [card_str(card) for card in self.holes[seat]],
            "stack": self.stack[seat],
            "bet": self.bet[seat],
            "invested": self.invested[seat],
            "position": self.position(seat),
        }

    def _public_player(self, seat: int) -> dict:
        return {
            "seat": seat,
            "stack": self.stack[seat],
            "bet": self.bet[seat],
            "invested": self.invested[seat],
            "state": self.state[seat],
            "position": self.position(seat),
        }

    def _shown(self) -> list[dict]:
        if self.status != "showdown":
            return []
        return [
            {"seat": seat, "cards": [card_str(card) for card in self.holes[seat]]}
            for seat in range(self.n)
            if self.state[seat] != "folded"
        ]


class CashTable:
    """A sequence of refilled cash hands. Default table is 6-max.

    4- and 5-seat tables use the same blind and position rules as the in-repo
    engines and are not the live `poker-4-cash` table. Stacks are always
    10000 at the start of a hand. Won chips are not dealt back. `blinds` is
    read when each hand starts, so it may be changed between hands.
    """

    def __init__(self, seats: int = 6, seed: int = 0, first_button: int = 0,
                 blinds: Sequence[int] = (SB, BB)) -> None:
        self.n = _check_seats(seats)
        self.blinds = _check_blinds(blinds)
        if isinstance(seed, bool) or not isinstance(seed, int):
            raise ValueError("seed must be an int")
        if isinstance(first_button, bool) or not isinstance(first_button, int):
            raise ValueError("first_button must be an int")
        if not 0 <= first_button < self.n:
            raise ValueError("first_button out of range")
        self.seed = seed
        self.rng = random.Random(seed)
        self._next_button = first_button
        self._hand: Hand | None = None
        self.hand_index = 0

    @property
    def button(self) -> int:
        if self._hand is not None:
            return self._hand.button
        return self._next_button

    @property
    def to_act(self) -> int | None:
        if self._hand is None or self._hand.done:
            return None
        return self._hand.to_act

    @property
    def done(self) -> bool:
        return self._hand is not None and self._hand.done

    def start_hand(self, deck: Sequence[int | str] | None = None) -> int | None:
        """Refill, advance the button, and deal. Returns the first actor.

        `deck` is an operator or test fixture: cards in deal order, seat 0's
        first hole card first, with no burn card. It is not copied into a
        player observation. A scripted deck does not draw from the table RNG.
        """
        if self._hand is not None and not self._hand.done:
            raise HandStateError("hand in progress")
        button = self._next_button
        self._next_button = (button + 1) % self.n
        self.hand_index += 1
        self._hand = Hand(self.n, button, self.rng, deck=deck, blinds=_check_blinds(self.blinds))
        return self.to_act

    def observation(self, seat: int) -> dict:
        hand = self._require_hand()
        view = hand.observation(seat)
        view["hand"] = self.hand_index
        return view

    def legal_actions(self, seat: int | None = None) -> list[dict]:
        return self._require_hand().legal_actions(seat)

    def act(self, seat: int, action: str | Mapping) -> int | None:
        return self._require_hand().act(seat, action)

    def result(self) -> dict:
        settled = self._require_hand().result()
        settled["hand"] = self.hand_index
        return settled

    def operator_record(self) -> dict:
        """Operator log for the current hand, including the deck and the seed."""
        record = self._require_hand().operator_record()
        record["hand"] = self.hand_index
        record["seed"] = self.seed
        record["rng_state"] = _copy_rng_state(self.rng.getstate())
        return record

    def __repr__(self) -> str:
        return f"CashTable(seats={self.n}, hand={self.hand_index}, button={self.button})"

    def _require_hand(self) -> Hand:
        if self._hand is None:
            raise HandStateError("no hand has been started")
        return self._hand


def _action_parts(action: str | Mapping) -> tuple[str, object]:
    if isinstance(action, str):
        return action, None
    if isinstance(action, Mapping):
        kind = action.get("type")
        if isinstance(kind, str):
            if "to" in action:
                return kind, action.get("to")
            return kind, None
    raise IllegalAction("unreadable action")


def _build_pile(rng: random.Random, deck: Sequence[int | str] | None) -> list[int]:
    if deck is None:
        cards = list(range(52))
        for index in range(51, 0, -1):
            swap = rng.randrange(index + 1)
            cards[index], cards[swap] = cards[swap], cards[index]
        return cards
    parsed = [parse_card(card) for card in deck]
    if len(parsed) != len(set(parsed)):
        raise ValueError("duplicate card in deck")
    if len(parsed) > 52:
        raise ValueError("deck has more than 52 cards")
    return list(reversed(parsed))


def _copy_rng_state(state: object) -> object:
    if isinstance(state, tuple):
        return tuple(_copy_rng_state(item) for item in state)
    if isinstance(state, list):
        return list(state)
    return state

