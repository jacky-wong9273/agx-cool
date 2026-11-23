"""External-sampling Monte Carlo CFR with linear weights.

Six players. No Nash claim. One traversal fixes the deck and the button,
names one traverser, and expands every abstract action at that seat.
Opponents sample the current regret-matching strategy. The weight of
traversal t (1-based) is t. Regret is updated by that weight. The average
strategy is updated by that weight times the traverser's reach, because
every traverser action is expanded. Opponent reach is not an extra factor:
those actions are sampled.

The traverser's value is that seat's chip delta. Search is not part of
act(view); this file is the blueprint, and it runs before distillation.
"""

from __future__ import annotations

from poker.cfr_blueprint.abstraction import engine_action, legal_names
from poker.cfr_blueprint.buckets import infoset_key
from poker.cfr_blueprint.locked import ACTIONS, MAX_INFOSETS, N_SEATS


class Blueprint:
    def __init__(self):
        self.regret: dict[tuple, list[float]] = {}
        self.strategy: dict[tuple, list[float]] = {}
        self.visits = 0
        self.expansions = 0

    def __len__(self) -> int:
        return len(self.regret)

    def _touch(self, key: tuple) -> bool:
        if key in self.regret:
            return True
        if len(self.regret) >= MAX_INFOSETS:
            return False
        self.regret[key] = [0.0] * len(ACTIONS)
        self.strategy[key] = [0.0] * len(ACTIONS)
        return True

    def current(self, key: tuple, names: list[str]) -> dict[str, float]:
        row = self.regret.get(key)
        if row is None:
            share = 1.0 / len(names)
            return {name: share for name in names}
        positive = [max(0.0, row[ACTIONS.index(name)]) for name in names]
        total = sum(positive)
        if total <= 0.0:
            share = 1.0 / len(names)
            return {name: share for name in names}
        return {name: value / total for name, value in zip(names, positive)}

    def average(self, key: tuple, names: list[str]) -> dict[str, float]:
        row = self.strategy.get(key)
        if row is None:
            share = 1.0 / len(names)
            return {name: share for name in names}
        weight = [row[ACTIONS.index(name)] for name in names]
        total = sum(weight)
        if total <= 0.0:
            share = 1.0 / len(names)
            return {name: share for name in names}
        return {name: value / total for name, value in zip(names, weight)}


def _sample(probs: dict[str, float], rng) -> str:
    names = list(probs)
    draw = rng.random() * sum(probs.values())
    acc = 0.0
    for name in names:
        acc += probs[name]
        if draw <= acc:
            return name
    return names[-1]


def traverse(
    hand,
    engine,
    blueprint: Blueprint,
    traverser: int,
    weight: float,
    reach: float,
    rng,
    history: tuple[str, ...],
) -> float:
    """External sampling. `reach` is the traverser's own probability of this node.

    Opponent nodes are sampled, so the sampled path already stands in for the
    opponents' reach and the regret update is not multiplied by it. The
    average strategy is multiplied by `reach`, because every traverser action
    is expanded, including lines the current strategy almost never plays.
    `weight` is the linear iteration weight.
    """
    node = hand.decision()
    if node is None:
        return float(hand.delta[traverser])
    seat, view, _mask = node
    names = legal_names(view)
    if not names:
        raise RuntimeError("abstract menu is empty")
    key = infoset_key(engine, view, history)
    probs = blueprint.current(key, names)
    blueprint.expansions += 1
    if seat != traverser:
        choice = _sample(probs, rng)
        hand.apply(engine_action(choice, view, engine))
        return traverse(hand, engine, blueprint, traverser, weight, reach, rng, history + (choice,))
    values: dict[str, float] = {}
    for name in names:
        child = hand.clone()
        child.apply(engine_action(name, view, engine))
        values[name] = traverse(
            child,
            engine,
            blueprint,
            traverser,
            weight,
            reach * probs[name],
            rng,
            history + (name,),
        )
    expected = sum(probs[name] * values[name] for name in names)
    if not blueprint._touch(key):
        return expected
    regret = blueprint.regret[key]
    strategy = blueprint.strategy[key]
    for name in names:
        index = ACTIONS.index(name)
        regret[index] += weight * (values[name] - expected)
        strategy[index] += weight * reach * probs[name]
    blueprint.visits += 1
    return expected


def one_traversal(engine, blueprint: Blueprint, t: int, rng) -> None:
    """t is 1-based. Button and traverser cover all 36 pairs across a cycle."""
    if t < 1:
        raise ValueError("traversal index starts at 1")
    button = (t - 1) % N_SEATS
    traverser = ((t - 1) // N_SEATS) % N_SEATS
    deck = engine.new_deck(rng)
    hand = engine.Hand(N_SEATS, button, rng, deck=deck)
    traverse(hand, engine, blueprint, traverser, float(t), 1.0, rng, ())
