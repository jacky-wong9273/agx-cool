"""Rules, settlement, and information-set tests for the cash-game simulator.

Run from the repository root:

    python3 -m unittest poker.sim.test_holdem
"""

from __future__ import annotations

import ast
import copy
import inspect
import json
import os
import random
import re
import sys
import unittest
from pathlib import Path

if __name__ == "__main__" and __package__ is None:
    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from poker.sim.cards import (
    FLUSH,
    FULL_HOUSE,
    HIGH_CARD,
    PAIR,
    QUADS,
    STRAIGHT,
    STRAIGHT_FLUSH,
    TRIPS,
    TWO_PAIR,
    card_int,
    evaluate,
)
from poker.sim.holdem import (
    BB,
    SB,
    STACK,
    CashTable,
    Hand,
    HandStateError,
    IllegalAction,
    settle,
)

CARD_TOKEN = re.compile(r"^[2-9TJQKA][shdc]$")
BANNED_KEYS = {
    "deck",
    "holes",
    "hole",
    "remaining",
    "seed",
    "rng",
    "rng_state",
    "operator",
    "future",
    "intents",
    "intent",
    "pile",
    "scores",
    "initial",
    "layers",
    "pay",
    "used",
}
ACTING_KEYS = {
    "seats",
    "seat",
    "street",
    "button",
    "pot",
    "level",
    "startingStack",
    "me",
    "board",
    "players",
    "actions",
    "toAct",
    "toCall",
    "minRaiseTo",
    "maxRaiseTo",
    "canRaise",
    "legal",
    "status",
    "hand",
}
ME_KEYS = {"seat", "cards", "stack", "bet", "invested", "position"}
PLAYER_KEYS = {"seat", "stack", "bet", "invested", "state", "position"}
ACTION_KEYS = {"seat", "street", "type", "to"}


def cards(*tokens: str) -> list[int]:
    return [card_int(token) for token in tokens]


def walk_keys(value, found: list) -> None:
    if isinstance(value, dict):
        for key, item in value.items():
            found.append(key)
            walk_keys(item, found)
    elif isinstance(value, list):
        for item in value:
            walk_keys(item, found)


def collect_card_tokens(value) -> set[str]:
    """Card strings stored as values or keys. Substrings such as the 'Ac' in 'toAct' do not count."""
    found: set[str] = set()

    def walk(item) -> None:
        if isinstance(item, str):
            if CARD_TOKEN.fullmatch(item):
                found.add(item)
            return
        if isinstance(item, dict):
            for key, child in item.items():
                if isinstance(key, str) and CARD_TOKEN.fullmatch(key):
                    found.add(key)
                walk(child)
            return
        if isinstance(item, list):
            for child in item:
                walk(child)

    walk(value)
    return found


def secret_cards(record: dict, obs: dict) -> set[str]:
    allowed = set(obs["me"]["cards"])
    allowed.update(obs["board"])
    for shown in obs.get("shown", []):
        allowed.update(shown["cards"])
    secret = set()
    for hole in record["holes"]:
        secret.update(hole)
    secret.update(record["board"])
    secret.update(record["remaining"])
    return secret - allowed


class TestHandRanking(unittest.TestCase):
    def test_categories_and_kickers(self):
        royal = evaluate(cards("Ah", "Kh", "Qh", "Jh", "Th"))
        wheel_sf = evaluate(cards("Ah", "2h", "3h", "4h", "5h"))
        six_sf = evaluate(cards("2h", "3h", "4h", "5h", "6h"))
        self.assertEqual(royal[0], STRAIGHT_FLUSH)
        self.assertEqual(wheel_sf[0], STRAIGHT_FLUSH)
        self.assertGreater(royal, wheel_sf)
        self.assertGreater(six_sf, wheel_sf)

        quads = evaluate(cards("Ah", "Ad", "Ac", "As", "Kd"))
        quads_worse_kicker = evaluate(cards("Ah", "Ad", "Ac", "As", "Qd"))
        boat = evaluate(cards("Ah", "Ad", "Ac", "Kd", "Ks"))
        boat_worse = evaluate(cards("Ah", "Ad", "Ac", "Qd", "Qs"))
        self.assertEqual(quads[0], QUADS)
        self.assertGreater(quads, quads_worse_kicker)
        self.assertGreater(quads, boat)
        self.assertEqual(boat[0], FULL_HOUSE)
        self.assertGreater(boat, boat_worse)

        flush = evaluate(cards("Ah", "Qh", "9h", "4h", "2h"))
        straight = evaluate(cards("9c", "8d", "7h", "6s", "5c"))
        wheel = evaluate(cards("Ah", "2d", "3c", "4s", "5h"))
        six_straight = evaluate(cards("2c", "3d", "4h", "5s", "6c"))
        ace_high = evaluate(cards("Ah", "Kd", "Qc", "Js", "9h"))
        self.assertEqual(flush[0], FLUSH)
        self.assertEqual(straight[0], STRAIGHT)
        self.assertGreater(flush, straight)
        self.assertGreater(wheel, ace_high)
        self.assertGreater(six_straight, wheel)
        self.assertNotEqual(wheel[1], 12)

        trips = evaluate(cards("Ah", "Ad", "Ac", "Kd", "Qs"))
        trips_worse = evaluate(cards("Ah", "Ad", "Ac", "Kd", "Js"))
        two_pair = evaluate(cards("Ah", "Ad", "Kd", "Ks", "Qs"))
        two_pair_worse = evaluate(cards("Ah", "Ad", "Kd", "Ks", "Js"))
        pair = evaluate(cards("2h", "2d", "Ac", "Kd", "Qs"))
        pair_worse = evaluate(cards("2h", "2d", "Ac", "Jd", "Ts"))
        self.assertEqual(trips[0], TRIPS)
        self.assertGreater(trips, trips_worse)
        self.assertGreater(trips, two_pair)
        self.assertEqual(two_pair[0], TWO_PAIR)
        self.assertGreater(two_pair, two_pair_worse)
        self.assertGreater(two_pair, pair)
        self.assertEqual(pair[0], PAIR)
        self.assertGreater(pair, pair_worse)
        self.assertEqual(ace_high[0], HIGH_CARD)

    def test_best_five_of_seven_and_ties(self):
        board = cards("Ah", "Ad", "Ac", "Kh", "Kd")
        quads = evaluate(board + cards("As", "2c"))
        boat = evaluate(board + cards("Qh", "2c"))
        same_boat = evaluate(board + cards("2d", "3c"))
        self.assertEqual(quads[0], QUADS)
        self.assertEqual(boat[0], FULL_HOUSE)
        self.assertGreater(quads, boat)
        self.assertEqual(boat, same_boat)
        self.assertEqual(
            evaluate(cards("Ah", "Kd", "Qc", "Js", "9c")),
            evaluate(cards("As", "Kc", "Qd", "Jh", "9d")),
        )
        hand = cards("Ah", "Kd", "Qc", "Js", "9c", "4d", "3s")
        self.assertEqual(evaluate(hand), evaluate(list(reversed(hand))))

    def test_rejects_short_or_duplicate_hands(self):
        with self.assertRaises(ValueError):
            evaluate(cards("Ah", "Kd", "Qc", "Js"))
        with self.assertRaises(ValueError):
            evaluate(cards("Ah", "Ah", "Kd", "Qc", "Js"))


class TestSessionConstants(unittest.TestCase):
    def test_first_hand_posts_100_200_and_refills_to_10000(self):
        self.assertEqual((SB, BB, STACK), (100, 200, 10000))
        table = CashTable(seed=1)
        seat = table.start_hand()
        self.assertEqual(seat, 3)
        view = table.observation(seat)
        self.assertEqual(view["hand"], 1)
        self.assertEqual(view["button"], 0)
        self.assertEqual(view["street"], "preflop")
        self.assertEqual(view["level"], {"sb": 100, "bb": 200})
        self.assertEqual(view["startingStack"], 10000)
        self.assertEqual(view["pot"], 300)
        self.assertEqual(view["toCall"], 200)
        self.assertEqual(view["minRaiseTo"], 400)
        self.assertEqual(view["maxRaiseTo"], 10000)
        self.assertEqual(view["me"]["position"], "UTG")
        self.assertEqual(view["legal"], ["fold", "call", "raise", "allin"])
        by_seat = {player["seat"]: player for player in view["players"]}
        self.assertEqual(by_seat[1]["position"], "SB")
        self.assertEqual(by_seat[1]["bet"], 100)
        self.assertEqual(by_seat[1]["invested"], 100)
        self.assertEqual(by_seat[1]["stack"], 9900)
        self.assertEqual(by_seat[2]["position"], "BB")
        self.assertEqual(by_seat[2]["bet"], 200)
        self.assertEqual(by_seat[2]["invested"], 200)
        self.assertEqual(by_seat[2]["stack"], 9800)
        for player in view["players"]:
            self.assertEqual(player["stack"] + player["invested"], 10000)
            self.assertNotIn("cards", player)

    def test_foldout_pays_the_blinds_then_the_next_hand_refills(self):
        table = CashTable(seed=4)
        table.start_hand(deck=_labeled_deck("A", "K"))
        self._fold_to_big_blind(table)
        result = table.result()
        self.assertEqual(result["status"], "foldout")
        self.assertEqual(result["deltas"], [0, -100, 100, 0, 0, 0])
        self.assertEqual(sum(result["deltas"]), 0)
        self.assertEqual(result["shown"], [])
        winner_view = table.observation(2)
        self.assertEqual(winner_view["delta"], [0, -100, 100, 0, 0, 0])
        self.assertEqual(winner_view["board"], [])

        table.start_hand(deck=_labeled_deck("2", "3"))
        view = table.observation(table.to_act)
        self.assertEqual(view["hand"], 2)
        self.assertEqual(view["button"], 1)
        self.assertEqual(view["street"], "preflop")
        self.assertEqual(view["board"], [])
        self.assertEqual(view["actions"], [])
        self.assertNotIn("delta", view)
        self.assertNotIn("shown", view)
        by_seat = {player["seat"]: player for player in view["players"]}
        self.assertEqual(by_seat[2]["position"], "SB")
        self.assertEqual(by_seat[2]["invested"], 100)
        self.assertEqual(by_seat[2]["stack"], 9900)
        self.assertEqual(by_seat[3]["position"], "BB")
        self.assertEqual(by_seat[3]["invested"], 200)
        for player in view["players"]:
            self.assertEqual(player["stack"] + player["invested"], 10000)
        for seat in range(6):
            cards_now = table.observation(seat)["me"]["cards"]
            self.assertEqual(len(cards_now), 2)
            self.assertTrue(all(card[0] in "234" for card in cards_now))
            self.assertFalse(any(card[0] in "AKQ" for card in cards_now))

    def test_smaller_tables_use_the_same_blinds(self):
        for seats, first, folds in ((4, 3, 3), (5, 3, 4)):
            table = CashTable(seats=seats, seed=seats)
            self.assertEqual(table.start_hand(), first)
            view = table.observation(first)
            self.assertEqual(view["level"], {"sb": 100, "bb": 200})
            self.assertEqual(view["pot"], 300)
            self.assertEqual(view["me"]["position"], "UTG")
            for _ in range(folds):
                table.act(table.to_act, "fold")
            self.assertEqual(sum(table.result()["deltas"]), 0)
            self.assertEqual(table.result()["deltas"][1], -100)
            self.assertEqual(table.result()["deltas"][2], 100)
            table.start_hand()
            for player in table.observation(table.to_act)["players"]:
                self.assertEqual(player["stack"] + player["invested"], 10000)

    def test_published_level_is_opt_in(self):
        table = CashTable(seed=1, blinds=(50, 100))
        seat = table.start_hand()
        view = table.observation(seat)
        self.assertEqual(view["level"], {"sb": 50, "bb": 100})
        self.assertEqual((view["pot"], view["toCall"], view["minRaiseTo"]), (150, 100, 200))
        table.act(seat, "call")
        while table.to_act is not None and table.observation(table.to_act)["street"] == "preflop":
            legal = table.observation(table.to_act)["legal"]
            table.act(table.to_act, "check" if "check" in legal else "call")
        flop = table.observation(table.to_act)
        self.assertEqual(flop["street"], "flop")
        self.assertEqual(flop["minRaiseTo"], 100)
        table.blinds = (100, 200)
        while table.to_act is not None:
            table.act(table.to_act, "check" if "check" in table.observation(table.to_act)["legal"] else "fold")
        table.start_hand()
        self.assertEqual(table.observation(table.to_act)["level"], {"sb": 100, "bb": 200})
        self.assertEqual(CashTable(seed=1).blinds, (SB, BB))
        for bad in ((0, 100), (200, 100), (50.0, 100), (50,)):
            with self.assertRaises(ValueError):
                CashTable(blinds=bad)

    def test_cash_table_cannot_carry_stacks_in(self):
        parameters = inspect.signature(CashTable.start_hand).parameters
        self.assertNotIn("starting_stacks", parameters)
        self.assertNotIn("stacks", parameters)
        with self.assertRaises(ValueError):
            CashTable(seats=2)
        with self.assertRaises(ValueError):
            CashTable(seats=3)
        with self.assertRaises(HandStateError):
            CashTable().observation(0)

    def _fold_to_big_blind(self, table: CashTable) -> None:
        while table.to_act is not None:
            table.act(table.to_act, "fold")


class TestLegalActions(unittest.TestCase):
    def test_open_raise_clamps_and_sets_the_next_minimum(self):
        hand = Hand(6, 0, random.Random(0))
        hand.act(3, {"type": "raise", "to": 1})
        self.assertEqual(hand.actions[-1], {"seat": 3, "street": "preflop", "type": "raise", "to": 400})
        hand = Hand(6, 0, random.Random(0))
        hand.act(3, {"type": "raise", "to": 10**9})
        self.assertEqual(hand.actions[-1]["type"], "raise")
        self.assertEqual(hand.actions[-1]["to"], 9999)
        self.assertEqual(hand.stack[3], 1)
        view = hand.observation(hand.to_act)
        # The minimum full raise is larger than the next stack, so only an
        # all-in remains. minRaiseTo is capped at that seat's street total.
        self.assertEqual(view["minRaiseTo"], 10000)
        self.assertEqual(view["maxRaiseTo"], 10000)
        self.assertFalse(view["canRaise"])
        self.assertEqual(view["legal"], ["fold", "call", "allin"])
        hand = Hand(6, 0, random.Random(0))
        hand.act(3, {"type": "raise", "to": 400})
        self.assertEqual(hand.observation(hand.to_act)["minRaiseTo"], 600)
        hand.act(hand.to_act, "allin")
        self.assertEqual(hand.actions[-1]["type"], "allin")
        self.assertEqual(hand.actions[-1]["to"], 10000)

    def test_illegal_action_does_not_change_the_hand(self):
        table = CashTable(seed=3)
        seat = table.start_hand()
        before = copy.deepcopy(table.observation(seat))
        with self.assertRaises(IllegalAction):
            table.act(seat, {"type": "check"})
        with self.assertRaises(IllegalAction):
            table.act(seat, {"type": "bet", "to": 400})
        with self.assertRaises(IllegalAction):
            table.act(seat, "not-an-action")
        with self.assertRaises(IllegalAction):
            table.act((seat + 1) % 6, "fold")
        with self.assertRaises(IllegalAction):
            table.act(seat, {"to": 400})
        self.assertEqual(table.observation(seat), before)
        table.act(seat, "fold")
        self.assertNotEqual(table.observation(table.to_act)["actions"], [])

    def test_limp_pot_big_blind_option_and_postflop_bet(self):
        hand = Hand(6, 0, random.Random(1), deck=_street_deck())
        for _ in range(5):
            self.assertIn("call", hand.observation(hand.to_act)["legal"])
            hand.act(hand.to_act, "call")
        view = hand.observation(hand.to_act)
        self.assertEqual(view["me"]["position"], "BB")
        self.assertEqual(view["toCall"], 0)
        self.assertEqual(view["legal"], ["check", "raise", "allin"])
        self.assertNotIn("fold", view["legal"])
        hand.act(hand.to_act, "check")
        view = hand.observation(hand.to_act)
        self.assertEqual(view["street"], "flop")
        self.assertEqual(view["me"]["position"], "SB")
        self.assertEqual(len(view["board"]), 3)
        self.assertEqual(view["pot"], 1200)
        self.assertEqual(view["legal"], ["check", "bet", "allin"])
        self.assertEqual(view["minRaiseTo"], 200)
        self.assertEqual(view["maxRaiseTo"], 9800)
        with self.assertRaises(IllegalAction):
            hand.act(hand.to_act, "fold")
        hand.act(hand.to_act, {"type": "bet", "to": 50})
        self.assertEqual(hand.actions[-1], {"seat": 1, "street": "flop", "type": "bet", "to": 200})
        facing = hand.observation(hand.to_act)
        self.assertEqual(facing["legal"][0], "fold")
        self.assertIn("raise", facing["legal"])
        self.assertEqual(facing["minRaiseTo"], 400)
        hand.act(hand.to_act, {"type": "call", "to": 1})
        self.assertEqual(hand.actions[-1]["type"], "call")
        self.assertEqual(hand.actions[-1]["to"], 200)

    def test_pure_shove_is_allin_and_cover_allin_is_a_call(self):
        short = [10000, 10000, 10000, 400, 10000, 10000]
        hand = Hand(6, 0, random.Random(0), starting_stacks=short)
        view = hand.observation(3)
        self.assertEqual(view["minRaiseTo"], 400)
        self.assertEqual(view["maxRaiseTo"], 400)
        self.assertFalse(view["canRaise"])
        self.assertEqual(view["legal"], ["fold", "call", "allin"])
        with self.assertRaises(IllegalAction):
            hand.act(3, {"type": "raise", "to": 400})
        hand.act(3, "allin")
        self.assertEqual(hand.actions[-1]["type"], "allin")
        self.assertEqual(hand.actions[-1]["to"], 400)
        self.assertEqual(hand.state[3], "allin")

        hand = Hand(6, 0, random.Random(0))
        hand.act(3, "allin")
        view = hand.observation(hand.to_act)
        self.assertFalse(view["canRaise"])
        self.assertEqual(view["toCall"], 10000)
        self.assertEqual(view["legal"], ["fold", "call", "allin"])
        hand.act(hand.to_act, "allin")
        self.assertEqual(hand.actions[-1]["type"], "call")
        self.assertEqual(hand.actions[-1]["to"], 10000)
        self.assertEqual(hand.observation(hand.to_act)["toCall"], 10000)

    def test_short_allin_does_not_reopen_a_sized_raise(self):
        stacks = [10000, 10000, 10000, 10000, 700, 10000]
        hand = Hand(6, 0, random.Random(0), starting_stacks=stacks, deck=_street_deck())
        hand.act(3, {"type": "raise", "to": 600})
        view = hand.observation(4)
        self.assertFalse(view["canRaise"])
        self.assertGreater(view["me"]["stack"], view["toCall"])
        self.assertEqual(view["legal"], ["fold", "call", "allin"])
        before = hand.observation(4)
        hidden = secret_cards(hand.operator_record(), before)
        hand.act(4, "allin")
        self.assertEqual(hand.actions[-1], {"seat": 4, "street": "preflop", "type": "allin", "to": 700})
        self.assertEqual(before["board"], [])
        self.assertFalse(collect_card_tokens(before) & hidden)
        for _ in range(4):
            self.assertIn("fold", hand.observation(hand.to_act)["legal"])
            hand.act(hand.to_act, "fold")
        view = hand.observation(3)
        self.assertEqual(view["me"]["position"], "UTG")
        self.assertEqual(view["toCall"], 100)
        self.assertFalse(view["canRaise"])
        self.assertNotIn("raise", view["legal"])
        self.assertIn("allin", view["legal"])
        saved = hand.observation(3)
        future = secret_cards(hand.operator_record(), saved)
        self.assertTrue(future)
        hand.act(3, "call")
        self.assertTrue(hand.done)
        self.assertEqual(hand.status, "showdown")
        self.assertEqual(saved["board"], [])
        self.assertFalse(collect_card_tokens(saved) & future)
        self.assertEqual(len(hand.observation(3)["board"]), 5)

    def test_acted_player_allin_can_still_increase_the_wager(self):
        stacks = [10000, 10000, 10000, 10000, 700, 10000]
        hand = Hand(6, 0, random.Random(0), starting_stacks=stacks)
        hand.act(3, {"type": "raise", "to": 600})
        hand.act(4, "allin")
        for _ in range(4):
            hand.act(hand.to_act, "fold")
        self.assertFalse(hand.observation(3)["canRaise"])
        hand.act(3, "allin")
        self.assertEqual(hand.actions[-1]["type"], "allin")
        self.assertEqual(hand.actions[-1]["to"], 10000)
        self.assertTrue(hand.done)

    def test_button_moves_and_positions_follow_it(self):
        table = CashTable(seed=8, first_button=3)
        table.start_hand()
        view = table.observation(0)
        self.assertEqual(view["button"], 3)
        self.assertEqual(view["me"]["position"], "UTG")
        self.assertEqual(table.to_act, 0)


class TestPots(unittest.TestCase):
    def test_showdown_pair_of_aces_wins_the_limped_blinds(self):
        hand = Hand(6, 0, random.Random(0), deck=_showdown_deck())
        for seat in (3, 4, 5, 0):
            self.assertEqual(hand.to_act, seat)
            hand.act(seat, "fold")
        hand.act(1, "call")
        hand.act(2, "check")
        while hand.to_act is not None:
            self.assertIn("check", hand.observation(hand.to_act)["legal"])
            hand.act(hand.to_act, "check")
        result = hand.result()
        self.assertEqual(result["status"], "showdown")
        self.assertEqual(result["deltas"], [0, 200, -200, 0, 0, 0])
        self.assertEqual(sum(result["deltas"]), 0)
        shown = {row["seat"]: row["cards"] for row in result["shown"]}
        self.assertEqual(set(shown), {1, 2})
        self.assertEqual(shown[1], ["As", "Ah"])
        self.assertEqual(shown[2], ["Kd", "Ks"])

    def test_side_pots_pay_the_best_hand_in_each_layer(self):
        pay, layers = settle(
            [500, 1500, 10000, 0, 0, 0],
            ["allin", "allin", "allin", "folded", "folded", "folded"],
            {0: (3,), 1: (2,), 2: (1,)},
            button=5,
        )
        self.assertEqual(pay, [1500, 2000, 8500, 0, 0, 0])
        self.assertEqual([layer["amount"] for layer in layers], [1500, 2000, 8500])
        self.assertEqual(layers[0]["winners"], [0])
        self.assertEqual(layers[1]["winners"], [1])
        self.assertEqual(layers[2]["winners"], [2])
        self.assertTrue(all(not layer["fallback"] for layer in layers))

        stacks = [500, 1500, 10000, 10000, 10000, 10000]
        hand = Hand(6, 5, random.Random(0), starting_stacks=stacks, deck=_side_pot_deck())
        self.assertEqual(hand.to_act, 2)
        hand.act(2, "allin")
        for _ in range(3):
            hand.act(hand.to_act, "fold")
        self.assertEqual(hand.to_act, 0)
        self.assertEqual(hand.observation(0)["legal"], ["fold", "call", "allin"])
        hand.act(0, "allin")
        self.assertEqual(hand.actions[-1]["type"], "call")
        self.assertEqual(hand.actions[-1]["to"], 500)
        hand.act(1, "allin")
        self.assertEqual(hand.actions[-1]["type"], "call")
        self.assertEqual(hand.actions[-1]["to"], 1500)
        self.assertTrue(hand.done)
        result = hand.result()
        self.assertEqual(result["deltas"], [1000, 500, -1500, 0, 0, 0])
        self.assertEqual(sum(result["deltas"]), 0)
        self.assertEqual(result["layers"][0]["winners"], [0])
        self.assertEqual(result["layers"][1]["winners"], [1])
        self.assertEqual(result["layers"][2]["winners"], [2])
        self.assertEqual(result["layers"][2]["amount"], 8500)
        shown_seats = {row["seat"] for row in result["shown"]}
        self.assertEqual(shown_seats, {0, 1, 2})

    def test_odd_chip_goes_to_the_winner_nearest_the_left_of_the_button(self):
        pay, layers = settle(
            [1, 1, 1],
            ["in", "in", "folded"],
            {0: (1, 0), 1: (1, 0)},
            button=0,
        )
        self.assertEqual(pay, [1, 2, 0])
        self.assertEqual(layers[0]["winners"], [1, 0])
        self.assertEqual(layers[0]["paid"], [{"seat": 1, "chips": 2}, {"seat": 0, "chips": 1}])

        hand = Hand(6, 0, random.Random(0), deck=_odd_chip_deck())
        hand.act(3, {"type": "raise", "to": 401})
        hand.act(4, {"type": "raise", "to": 1000})
        hand.act(5, "call")
        for _ in range(3):
            hand.act(hand.to_act, "fold")
        hand.act(3, "fold")
        while hand.to_act is not None:
            hand.act(hand.to_act, "check")
        result = hand.result()
        self.assertEqual(result["status"], "showdown")
        self.assertEqual(sum(result["deltas"]), 0)
        self.assertEqual(result["deltas"], [0, -100, -200, -401, 351, 350])
        odd_layer = next(layer for layer in result["layers"] if layer["level"] == 401)
        self.assertEqual(odd_layer["winners"], [4, 5])
        self.assertEqual(odd_layer["paid"][0], {"seat": 4, "chips": 302})
        self.assertEqual(odd_layer["paid"][1], {"seat": 5, "chips": 301})
        self.assertEqual(sum(layer["amount"] for layer in result["layers"]), 2701)

    def test_empty_eligible_layer_is_a_defensive_fallback(self):
        pay, layers = settle([5, 0], ["folded", "in"], {}, button=0)
        self.assertEqual(pay, [0, 5])
        self.assertTrue(layers[0]["fallback"])

    def test_short_blind_posts_only_the_chips_it_has(self):
        stacks = [50, 10000, 10000, 10000, 10000, 10000]
        hand = Hand(6, 5, random.Random(0), starting_stacks=stacks)
        self.assertEqual(hand.sb_seat, 0)
        self.assertEqual(hand.invested[0], 50)
        self.assertEqual(hand.state[0], "allin")
        self.assertEqual(hand.invested[1], 200)
        self.assertEqual(hand.observation(2)["pot"], 250)
        self.assertEqual(hand.stack[0] + hand.invested[0], 50)


class TestNoInformationLeak(unittest.TestCase):
    def test_observation_schema_hides_other_holes_and_future_board(self):
        table = CashTable(seed=11)
        table.start_hand(deck=_street_deck())
        record = table.operator_record()
        views = [table.observation(seat) for seat in range(6)]
        publics = [_public(view) for view in views]
        for public in publics[1:]:
            self.assertEqual(public, publics[0])
        holes = [view["me"]["cards"] for view in views]
        self.assertEqual(len({tuple(hole) for hole in holes}), 6)
        for seat, view in enumerate(views):
            self._assert_player_view(view, done=False, hand_index=True)
            self.assertEqual(view["board"], [])
            self.assertNotIn("shown", view)
            self.assertNotIn("delta", view)
            secret = secret_cards(record, view)
            self.assertGreaterEqual(len(secret), 2 * 5)
            self.assertFalse(collect_card_tokens(view) & secret)
            self.assertEqual(view["me"]["cards"], record["holes"][seat])
            self.assertNotEqual(view["me"]["cards"], record["holes"][(seat + 1) % 6])
        self.assertIn(record["remaining"][0], secret_cards(record, views[0]))
        self.assertNotIn("seed", json.dumps(views[0]))
        self.assertNotIn("8675309", repr(CashTable(seed=8675309)))

    def test_saved_observation_does_not_gain_later_cards(self):
        hand = Hand(6, 0, random.Random(0), deck=_street_deck())
        for _ in range(5):
            hand.act(hand.to_act, "call")
        saved = hand.observation(hand.to_act)
        saved_board = list(saved["board"])
        saved_cards = list(saved["me"]["cards"])
        snapshot = copy.deepcopy(saved)
        record = hand.operator_record()
        upcoming = list(record["remaining"])
        self.assertGreaterEqual(len(upcoming), 5)
        self.assertEqual(len(saved["board"]), 0)
        hand.act(hand.to_act, "check")
        flop = hand.observation(hand.to_act)
        self.assertEqual(saved["board"], saved_board)
        self.assertEqual(saved["me"]["cards"], saved_cards)
        self.assertEqual(saved, snapshot)
        self.assertEqual(flop["board"], upcoming[:3])
        later = set(upcoming[3:])
        self.assertTrue(later.isdisjoint(flop["board"]))
        self.assertTrue(later.isdisjoint(saved["board"]))
        hidden_before_flop = set(upcoming) - set(saved["me"]["cards"])
        self.assertFalse(collect_card_tokens(saved) & hidden_before_flop)
        flop["board"].append("As")
        flop["actions"].append({"seat": 0, "street": "flop", "type": "fold", "to": 0})
        flop["me"]["cards"].append("Kh")
        flop["players"][0]["stack"] = -1
        again = hand.observation(hand.to_act)
        self.assertEqual(len(again["board"]), 3)
        self.assertNotEqual(again["board"], flop["board"])
        self.assertIsNot(again["board"], flop["board"])
        self.assertIsNot(again["actions"], flop["actions"])
        self.assertIsNot(again["me"]["cards"], flop["me"]["cards"])
        self.assertNotEqual(again["players"][0]["stack"], -1)

    def test_folded_cards_and_previous_hand_do_not_leak(self):
        table = CashTable(seed=19)
        first_deck = _labeled_deck("A", "K")
        table.start_hand(deck=first_deck)
        held = []
        while table.to_act is not None:
            seat = table.to_act
            for viewer in range(6):
                view = table.observation(viewer)
                held.append(view)
                self._assert_player_view(view, done=False, hand_index=True)
                secret = secret_cards(table.operator_record(), view)
                self.assertFalse(collect_card_tokens(view) & secret)
            table.act(seat, "fold")
        terminal = [table.observation(seat) for seat in range(6)]
        result = table.result()
        record = table.operator_record()
        self.assertEqual(result["status"], "foldout")
        for view in terminal:
            self._assert_player_view(view, done=True, hand_index=True)
            self.assertEqual(view["shown"], [])
            secret = secret_cards(record, view)
            self.assertFalse(collect_card_tokens(view) & secret)
            self.assertFalse(collect_card_tokens(result) & secret)
        for hole in record["holes"]:
            self.assertIn(hole[0], collect_card_tokens(record))
        self.assertTrue(record["remaining"])
        self.assertEqual(record["seed"], 19)
        self.assertNotIn("seed", json.dumps(terminal[0]))

        table.start_hand(deck=_labeled_deck("2", "3"))
        for seat in range(6):
            view = table.observation(seat)
            self.assertNotIn("delta", view)
            self.assertNotIn("shown", view)
            self.assertEqual(view["actions"], [])
            self.assertEqual(view["board"], [])
            blob = json.dumps(view)
            self.assertNotIn('"delta"', blob)
            tokens = collect_card_tokens(view)
            self.assertTrue(tokens <= set(view["me"]["cards"]))
            old_holes = {card for hole in record["holes"] for card in hole}
            self.assertTrue((old_holes - set(view["me"]["cards"])).isdisjoint(tokens))
        for old in held:
            self.assertEqual(old["board"], [])

    def test_showdown_reveals_only_live_hands(self):
        hand = Hand(6, 0, random.Random(0), deck=_showdown_deck())
        for _ in range(4):
            hand.act(hand.to_act, "fold")
        hand.act(hand.to_act, "call")
        hand.act(hand.to_act, "check")
        while hand.to_act is not None:
            hand.act(hand.to_act, "check")
        record = hand.operator_record()
        result = hand.result()
        for seat in range(6):
            view = hand.observation(seat)
            self._assert_player_view(view, done=True, hand_index=False)
            secret = secret_cards(record, view)
            self.assertFalse(collect_card_tokens(view) & secret)
            self.assertFalse(collect_card_tokens(result) & (secret - _shown_cards(result)))
        self.assertEqual({row["seat"] for row in result["shown"]}, {1, 2})
        folded = set(record["holes"][0])
        self.assertFalse(folded & _shown_cards(result))
        self.assertTrue(folded <= collect_card_tokens(record))

    def test_seed_and_rng_are_operator_only_and_do_not_affect_each_other(self):
        random.seed(1)
        first = CashTable(seed=2)
        random.seed(99)
        second = CashTable(seed=2)
        self.assertEqual(_foldout_holes(first), _foldout_holes(second))
        other = CashTable(seed=3)
        self.assertNotEqual(_foldout_holes(first), _foldout_holes(other))
        table = CashTable(seed=8675309)
        table.start_hand()
        blob = json.dumps(table.observation(table.to_act))
        self.assertNotIn("8675309", blob)
        self.assertNotIn("rng_state", blob)
        self.assertEqual(table.operator_record()["seed"], 8675309)

    def test_simulator_source_does_not_import_training_or_runscript(self):
        root = Path(__file__).resolve().parent
        for path in root.glob("*.py"):
            if path.name == "test_holdem.py":
                continue
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                modules = []
                if isinstance(node, ast.Import):
                    modules = [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom) and node.module:
                    modules = [node.module]
                for module in modules:
                    self.assertFalse(module.startswith("poker.v"))
                    self.assertNotIn("runscript", module)
                    self.assertFalse(module.startswith("poker.v8"))
                    self.assertFalse(module.startswith("poker.v9"))
                    self.assertFalse(module.startswith("poker.v10"))

    def _assert_player_view(self, view: dict, done: bool, hand_index: bool) -> None:
        allowed = set(ACTING_KEYS)
        if not hand_index:
            allowed.discard("hand")
        if done:
            allowed |= {"shown", "delta"}
        self.assertEqual(set(view), allowed)
        keys = []
        walk_keys(view, keys)
        self.assertFalse(set(keys) & BANNED_KEYS)
        self.assertEqual(set(view["me"]), ME_KEYS)
        self.assertEqual(len(view["me"]["cards"]), 2)
        self.assertEqual(set(view["level"]), {"sb", "bb"})
        self.assertEqual(view["level"], {"sb": 100, "bb": 200})
        self.assertEqual(view["startingStack"], STACK)
        for player in view["players"]:
            self.assertEqual(set(player), PLAYER_KEYS)
        for action in view["actions"]:
            self.assertEqual(set(action), ACTION_KEYS)
        me = view["me"]
        mirrored = view["players"][view["seat"]]
        for key in ("seat", "stack", "bet", "invested", "position"):
            self.assertEqual(me[key], mirrored[key])
        json.dumps(view)
        if not done:
            expect = {"preflop": 0, "flop": 3, "turn": 4, "river": 5}[view["street"]]
            self.assertEqual(len(view["board"]), expect)
            self.assertEqual(view["status"], "acting")


class TestRandomHands(unittest.TestCase):
    def test_random_hands_conserve_chips_and_do_not_leak(self):
        for seats, hands in ((6, 40), (5, 15), (4, 15)):
            table = CashTable(seats=seats, seed=20261130 + seats)
            chooser = random.Random(seats)
            previous_terminal = None
            for hand_index in range(hands):
                table.start_hand()
                self.assertEqual(table.hand_index, hand_index + 1)
                if previous_terminal is not None:
                    fresh = table.observation(0)
                    self.assertNotIn("delta", fresh)
                    self.assertEqual(fresh["actions"], [])
                    self.assertEqual(fresh["board"], [])
                    old_cards = collect_card_tokens(previous_terminal)
                    fresh_cards = collect_card_tokens(fresh)
                    self.assertTrue(fresh_cards <= set(fresh["me"]["cards"]) | set(fresh["board"]))
                    leaked_old = old_cards - set(fresh["me"]["cards"])
                    self.assertTrue(leaked_old.isdisjoint(fresh_cards))
                seen = []
                while table.to_act is not None:
                    actor = table.to_act
                    actor_view = table.observation(actor)
                    record = table.operator_record()
                    self._assert_record_is_a_deck(record, seats)
                    for seat in range(seats):
                        view = actor_view if seat == actor else table.observation(seat)
                        self.assertEqual(view["status"], "acting")
                        self.assertNotIn("delta", view)
                        self.assertNotIn("shown", view)
                        secret = secret_cards(record, view)
                        leaked = collect_card_tokens(view) & secret
                        self.assertFalse(leaked, f"hand {hand_index} seat {seat} leaked {sorted(leaked)}")
                        self.assertEqual(view["me"]["stack"] + view["me"]["invested"], record["initial"][seat])
                        self.assertNotIn("cards", view["players"][seat])
                    self.assertEqual(actor_view["canRaise"], ("bet" in actor_view["legal"] or "raise" in actor_view["legal"]))
                    self.assertEqual("fold" in actor_view["legal"], actor_view["toCall"] > 0)
                    self.assertEqual("check" in actor_view["legal"], actor_view["toCall"] == 0)
                    self.assertEqual("call" in actor_view["legal"], actor_view["toCall"] > 0)
                    self.assertIn("allin", actor_view["legal"])
                    self.assertFalse({"bet", "raise"} <= set(actor_view["legal"]))
                    saved_board = list(actor_view["board"])
                    saved_cards = list(actor_view["me"]["cards"])
                    table.act(actor, _choose(chooser, actor_view))
                    self.assertEqual(actor_view["board"], saved_board)
                    self.assertEqual(actor_view["me"]["cards"], saved_cards)
                    seen.append(actor_view)
                result = table.result()
                self.assertEqual(sum(result["deltas"]), 0)
                self.assertEqual(sum(layer["amount"] for layer in result["layers"]), result["pot"])
                record = table.operator_record()
                for seat in range(seats):
                    view = table.observation(seat)
                    secret = secret_cards(record, view)
                    leaked = collect_card_tokens(view) & secret
                    self.assertFalse(leaked, f"terminal hand {hand_index} seat {seat} leaked {sorted(leaked)}")
                    leaked_result = collect_card_tokens(result) & secret
                    self.assertFalse(leaked_result)
                previous_terminal = copy.deepcopy(table.observation(0))
                for old in seen:
                    street_len = {"preflop": 0, "flop": 3, "turn": 4, "river": 5}[old["street"]]
                    self.assertEqual(len(old["board"]), street_len)

    def test_same_seed_replays_the_same_hands(self):
        self.assertEqual(_replay(7), _replay(7))
        self.assertNotEqual(_replay(7), _replay(8))

    def _assert_record_is_a_deck(self, record: dict, seats: int) -> None:
        dealt = [card for hole in record["holes"] for card in hole]
        dealt.extend(record["board"])
        dealt.extend(record["remaining"])
        self.assertEqual(len(dealt), 52)
        self.assertEqual(len(set(dealt)), 52)
        self.assertEqual(sum(record["stack"]) + sum(record["invested"]), sum(record["initial"]))
        self.assertEqual(sum(record["invested"]), record["pot"])
        self.assertEqual(len(record["holes"]), seats)


def _public(view: dict) -> dict:
    return {key: value for key, value in view.items() if key not in ("seat", "me")}


def _shown_cards(result: dict) -> set[str]:
    found = set()
    for row in result["shown"]:
        found.update(row["cards"])
    return found


def _choose(rng: random.Random, view: dict) -> dict:
    kind = rng.choice(view["legal"])
    if kind in ("bet", "raise"):
        low = view["minRaiseTo"]
        high = view["maxRaiseTo"] - 1
        roll = rng.randrange(4)
        if roll == 0:
            total = low
        elif roll == 1:
            total = high
        else:
            total = rng.randint(low, high)
        return {"type": kind, "to": total}
    return {"type": kind}


def _replay(seed: int, hands: int = 8) -> list:
    table = CashTable(seats=6, seed=seed)
    chooser = random.Random(seed)
    log = []
    for _ in range(hands):
        table.start_hand()
        while table.to_act is not None:
            view = table.observation(table.to_act)
            action = _choose(chooser, view)
            log.append((view["me"]["cards"], view["board"], view["legal"], action["type"]))
            table.act(table.to_act, action)
        log.append(tuple(table.result()["deltas"]))
    return log


def _foldout_holes(table: CashTable) -> list:
    table.start_hand()
    while table.to_act is not None:
        table.act(table.to_act, "fold")
    return table.operator_record()["holes"]


def _street_deck() -> list[str]:
    """Seat-order holes, then a fixed board. Cards are unique and low."""
    holes = [
        "2c", "3c", "4c", "5c", "6c", "7c", "8c", "9c", "Tc", "Jc", "Qc", "Kc",
    ]
    board = ["2d", "3d", "4d", "5d", "6d"]
    rest = [rank + suit for suit in "hs" for rank in "23456789TJQKA"]
    used = set(holes + board)
    return holes + board + [card for card in rest if card not in used]


def _showdown_deck() -> list[str]:
    holes = [
        "2s", "2d",  # BTN, folds
        "As", "Ah",  # SB
        "Kd", "Ks",  # BB
        "3s", "3c",
        "4s", "4d",
        "5s", "5d",
    ]
    board = ["2c", "3d", "4h", "7s", "9c"]
    used = set(holes + board)
    rest = [rank + suit for suit in "shdc" for rank in "23456789TJQKA"]
    return holes + board + [card for card in rest if card not in used]


def _side_pot_deck() -> list[str]:
    holes = ["As", "Ah", "Kd", "Ks", "Qd", "Qc", "2s", "2d", "3s", "3c", "4s", "4d"]
    board = ["2c", "3d", "4h", "7s", "9c"]
    used = set(holes + board)
    rest = [rank + suit for suit in "shdc" for rank in "23456789TJQKA"]
    return holes + board + [card for card in rest if card not in used]


def _odd_chip_deck() -> list[str]:
    holes = ["2c", "3c", "4c", "5c", "6c", "7c", "8c", "9c", "2d", "3d", "4d", "5d"]
    board = ["Ah", "Kh", "Qh", "Jh", "Th"]
    used = set(holes + board)
    rest = [rank + suit for suit in "shdc" for rank in "23456789TJQKA"]
    return holes + board + [card for card in rest if card not in used]


def _labeled_deck(first: str, second: str) -> list[str]:
    """Twelve unique hole cards whose ranks start with `first` or `second`, then the rest of the deck.

    Two ranks only supply eight cards, so the third rank in the pair below fills the table.
    """
    holes = {
        ("A", "K"): ["As", "Ah", "Ad", "Ac", "Ks", "Kh", "Kd", "Kc", "Qs", "Qh", "Qd", "Qc"],
        ("2", "3"): ["2s", "2h", "2d", "2c", "3s", "3h", "3d", "3c", "4s", "4h", "4d", "4c"],
    }[(first, second)]
    used = set(holes)
    rest = [rank + suit for suit in "shdc" for rank in "23456789TJQKA" if rank + suit not in used]
    return holes + rest


if __name__ == "__main__":
    unittest.main()
