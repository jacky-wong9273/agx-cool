"""Encoder tests: no hidden information reaches the features.

Run: python3 -m unittest poker.train.test_features
"""

from __future__ import annotations

import math
import random
import re
import unittest
from pathlib import Path

import numpy as np

from poker.sim import CashTable, Hand
from poker.train import actions as act
from poker.train.features import (
    ACTION_READ_KEYS,
    AUX,
    MAX_TOKENS,
    ME_READ_KEYS,
    PLAYER_READ_KEYS,
    READ_KEYS,
    SCALAR_DIM,
    TOKEN_DIM,
    TOKEN_FIELDS,
    TYPE_INDEX,
    Encoder,
    replay_public,
)

TRAIN_DIR = Path(__file__).resolve().parent
ENCODED_KEYS = ("scalars", "hand_class", "tokens", "token_mask", "legal", "aux")


class RecordingDict(dict):
    """A dict that records every key read through it, and wraps nested dicts and lists."""

    def __init__(self, data: dict, log: set, path: str) -> None:
        super().__init__(data)
        self._log = log
        self._path = path

    def _wrap(self, key, value):
        child = f"{self._path}.{key}"
        if isinstance(value, dict):
            return RecordingDict(value, self._log, child)
        if isinstance(value, list):
            return [RecordingDict(item, self._log, child + "[]") if isinstance(item, dict) else item for item in value]
        return value

    def __getitem__(self, key):
        self._log.add((self._path, key))
        return self._wrap(key, super().__getitem__(key))

    def get(self, key, default=None):
        self._log.add((self._path, key))
        return self._wrap(key, super().get(key, default))

    def _everything(self):
        self._log.add((self._path, "*"))

    def keys(self):
        self._everything()
        return super().keys()

    def items(self):
        self._everything()
        return [(key, self._wrap(key, value)) for key, value in super().items()]

    def values(self):
        self._everything()
        return [self._wrap(key, value) for key, value in super().items()]

    def __iter__(self):
        self._everything()
        return super().__iter__()


def scripted_choice(obs: dict, chooser: random.Random, fractions=act.DEFAULT_RAISE_FRACTIONS) -> int:
    """A legal discrete action drawn from a fixed stream. Depends on public facts only."""
    mask = act.legal_mask(obs, fractions)
    weights = np.zeros(mask.size)
    weights[act.FOLD] = 0.1
    weights[act.CHECK_CALL] = 0.6
    weights[act.RAISE0:act.allin_index(fractions)] = 0.25 / len(fractions)
    weights[act.allin_index(fractions)] = 0.03
    weights = np.where(mask, weights, 0.0)
    roll = chooser.random() * weights.sum()
    return int(np.searchsorted(np.cumsum(weights), roll, side="right").clip(max=mask.size - 1))


def hidden_variant(deck: list[int], seats: int, viewer: int, shuffler: random.Random) -> list[int]:
    """Same viewer hole cards and same board; every other card position reshuffled."""
    fixed = {2 * viewer, 2 * viewer + 1, *range(2 * seats, 2 * seats + 5)}
    movable = [position for position in range(52) if position not in fixed]
    cards = [deck[position] for position in movable]
    while True:
        shuffler.shuffle(cards)
        other_holes = [position for position in movable if position < 2 * seats]
        if any(cards[movable.index(position)] != deck[position] for position in other_holes):
            break
    variant = list(deck)
    for position, card in zip(movable, cards):
        variant[position] = card
    return variant


def viewer_encodings(seats: int, button: int, deck: list[int], viewer: int, script_seed: int, encoder: Encoder):
    hand = Hand(seats, button, random.Random(0), deck=deck)
    chooser = random.Random(script_seed)
    rows = []
    while hand.to_act is not None:
        seat = hand.to_act
        obs = hand.observation(seat)
        if seat == viewer:
            rows.append(encoder.encode(obs))
        hand.act(seat, act.decode(scripted_choice(obs, chooser), obs, encoder.fractions))
    return rows


class NoLeakTest(unittest.TestCase):
    def test_hidden_cards_never_change_the_encoding(self):
        rng = random.Random(20261201)
        checked = postflop = 0
        for trial in range(36):
            seats = (4, 5, 6)[trial % 3]
            button = rng.randrange(seats)
            viewer = rng.randrange(seats)
            deck = list(range(52))
            rng.shuffle(deck)
            variant = hidden_variant(deck, seats, viewer, rng)
            script_seed = rng.randrange(10**9)
            first = viewer_encodings(seats, button, deck, viewer, script_seed, Encoder())
            second = viewer_encodings(seats, button, variant, viewer, script_seed, Encoder())
            self.assertEqual(len(first), len(second))
            for left, right in zip(first, second):
                for key in ENCODED_KEYS:
                    self.assertTrue(np.array_equal(left[key], right[key]), f"{key} differs in trial {trial}")
                checked += 1
                postflop += int(left["aux"][AUX["street"]] > 0)
        self.assertGreater(checked, 60)
        self.assertGreater(postflop, 20)

    def test_own_cards_do_change_the_encoding(self):
        deck = list(range(52))
        random.Random(3).shuffle(deck)
        swapped = list(deck)
        swapped[0], swapped[20] = swapped[20], swapped[0]
        encoder = Encoder()
        first = encoder.encode(Hand(6, 3, random.Random(0), deck=deck).observation(0))
        second = encoder.encode(Hand(6, 3, random.Random(0), deck=swapped).observation(0))
        self.assertFalse(np.array_equal(first["scalars"], second["scalars"]))

    def test_encoder_reads_only_documented_keys(self):
        log: set = set()
        encoder = Encoder()
        for seats in (4, 5, 6):
            table = CashTable(seats=seats, seed=77 + seats)
            chooser = random.Random(seats)
            for _ in range(25):
                table.start_hand()
                while table.to_act is not None:
                    seat = table.to_act
                    obs = table.observation(seat)
                    encoder.encode(RecordingDict(obs, log, "obs"))
                    table.act(seat, act.decode(scripted_choice(obs, chooser), obs, encoder.fractions))
        allowed = {
            "obs": READ_KEYS,
            "obs.me": ME_READ_KEYS,
            "obs.players[]": PLAYER_READ_KEYS,
            "obs.actions[]": ACTION_READ_KEYS,
            "obs.level": {"sb", "bb"},
        }
        for path, key in log:
            self.assertIn(path, allowed, f"unexpected read path {path}")
            self.assertIn(key, allowed[path], f"{path}[{key!r}] is not a documented read")
        self.assertNotIn(("obs", "hand"), log)
        self.assertIn(("obs.me", "cards"), log)
        self.assertIn(("obs.actions[]", "to"), log)

    def test_encoding_does_not_depend_on_earlier_hands(self):
        table = CashTable(seats=6, seed=5)
        chooser = random.Random(5)
        warm = Encoder()
        observations = []
        for _ in range(30):
            table.start_hand()
            while table.to_act is not None:
                obs = table.observation(table.to_act)
                observations.append(obs)
                warm.encode(obs)
                table.act(table.to_act, act.decode(scripted_choice(obs, chooser), obs, warm.fractions))
        fresh = Encoder()
        for obs in observations[-40:]:
            left, right = warm.encode(obs), fresh.encode(obs)
            for key in ENCODED_KEYS:
                self.assertTrue(np.array_equal(left[key], right[key]))

    def test_trainer_sources_never_touch_operator_state(self):
        forbidden = re.compile(r"operator_record|\.holes\b|\._pile\b|\._hand\b|\._used\b|\._draw\b|getstate|rng_state")
        for path in sorted(TRAIN_DIR.glob("*.py")):
            if path.name.startswith("test_"):
                continue
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
                stripped = line.split("#", 1)[0]
                if forbidden.search(stripped) and "`operator_record`" not in line:
                    self.fail(f"{path.name}:{number} references operator-only state: {line.strip()}")


class EncodingTest(unittest.TestCase):
    def test_shapes_and_finite_values(self):
        encoder = Encoder()
        for seats in (4, 5, 6):
            table = CashTable(seats=seats, seed=seats)
            chooser = random.Random(seats)
            observations = []
            for _ in range(20):
                table.start_hand()
                while table.to_act is not None:
                    obs = table.observation(table.to_act)
                    observations.append(obs)
                    table.act(table.to_act, act.decode(scripted_choice(obs, chooser), obs, encoder.fractions))
            batch = encoder.encode_batch(observations)
            count = len(observations)
            self.assertEqual(batch["scalars"].shape, (count, SCALAR_DIM))
            self.assertEqual(batch["tokens"].shape, (count, MAX_TOKENS, TOKEN_DIM))
            self.assertTrue(np.isfinite(batch["scalars"]).all())
            self.assertTrue(np.isfinite(batch["tokens"]).all())
            self.assertLess(float(np.abs(batch["scalars"]).max()), 50.0)
            for row, obs in enumerate(observations):
                self.assertEqual(int(batch["token_mask"][row].sum()), min(len(obs["actions"]), MAX_TOKENS))
                self.assertTrue(np.array_equal(batch["legal"][row], act.legal_mask(obs, encoder.fractions)))

    def test_batch_matches_single(self):
        table = CashTable(seats=5, seed=12)
        chooser = random.Random(12)
        encoder = Encoder()
        observations = []
        for _ in range(10):
            table.start_hand()
            while table.to_act is not None:
                obs = table.observation(table.to_act)
                observations.append(obs)
                table.act(table.to_act, act.decode(scripted_choice(obs, chooser), obs, encoder.fractions))
        batch = encoder.encode_batch(observations)
        for row, obs in enumerate(observations):
            single = encoder.encode(obs)
            for key in ENCODED_KEYS:
                self.assertTrue(np.array_equal(batch[key][row], single[key]))

    def test_action_token_fields(self):
        hand = Hand(6, 0, random.Random(1))
        self.assertEqual(hand.to_act, 3)
        hand.act(3, {"type": "raise", "to": 600})
        obs = hand.observation(hand.to_act)
        me = obs["seat"]
        tokens = Encoder().encode(obs)
        row = dict(zip(TOKEN_FIELDS, tokens["tokens"][0].tolist()))
        self.assertTrue(tokens["token_mask"][0])
        self.assertFalse(tokens["token_mask"][1])
        self.assertEqual(row["relative_seat"], (3 - me) % 6)
        self.assertEqual(row["button_distance"], 3)
        self.assertEqual(row["street"], 0)
        self.assertEqual(row["type"], TYPE_INDEX["raise"])
        self.assertAlmostEqual(row["to_stack"], 0.06, places=6)
        self.assertAlmostEqual(row["added_stack"], 0.06, places=6)
        self.assertAlmostEqual(row["log_added_pot"], math.log1p(600 / 300), places=5)
        self.assertAlmostEqual(row["log_increase_pot"], math.log1p(400 / 300), places=5)
        self.assertAlmostEqual(row["pot_stack"], 0.03, places=6)
        self.assertEqual(row["allin_after"], 0.0)

    def test_public_replay_matches_every_observation(self):
        for seats in (4, 5, 6):
            table = CashTable(seats=seats, seed=100 + seats)
            chooser = random.Random(seats)
            for _ in range(40):
                table.start_hand()
                while table.to_act is not None:
                    obs = table.observation(table.to_act)
                    history = replay_public(obs)
                    self.assertEqual(len(history["tokens"]), len(obs["actions"]))
                    for seat in range(seats):
                        self.assertEqual(history["start"][seat], 10000)
                    table.act(table.to_act, act.decode(scripted_choice(obs, chooser), obs, act.DEFAULT_RAISE_FRACTIONS))


if __name__ == "__main__":
    unittest.main()
