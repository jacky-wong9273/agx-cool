"""Lockstep hands. Several generators yield together; each decision is batched by actor.

Training iterations pass two or more 6-max seatings (pairs from league.pair_tables).
Greedy eval reuses the same loop with whatever seating it wants. Experience is
recorded only for learnable seats, and only when `collect` is set.
"""
import collections
import random

import bootstrap  # noqa: F401
from features import featurize
from poker import RAISE, play_hand


def play_tables(population, seatings, seeds_rng, temp, eps, greedy, collect):
    """Play len(seatings) hands in lockstep.

    seatings[k][seat] is ('learn', net_id) or ('frozen', opponent_id).
    Returns deltas, trajectories, learnable class counts, learnable raise
    pot-fractions. Raises on an illegal action (the hand is not trained).
    """
    k_n = len(seatings)
    n = len(seatings[0])
    for seating in seatings:
        if len(seating) != n:
            raise ValueError("every table in a lockstep batch must have the same seat count")
    gens = [
        play_hand(n, seeds_rng.randrange(n), random.Random(seeds_rng.getrandbits(48)))
        for _ in range(k_n)
    ]
    req = [None] * k_n
    res = [None] * k_n
    traj = [[[] for _ in range(n)] for _ in range(k_n)]
    counts = [0, 0, 0, 0]
    potfracs = []
    decisions = 0
    learn_decisions = 0
    for k in range(k_n):
        req[k] = next(gens[k])
    live = k_n
    while live:
        groups = collections.defaultdict(list)
        for k in range(k_n):
            if req[k] is None:
                continue
            seat, view, mask = req[k]
            key = seatings[k][seat]
            groups[key].append((k, seat, featurize(view), list(mask), view))
        for key, items in groups.items():
            feats = [it[2] for it in items]
            masks = [it[3] for it in items]
            views = [it[4] for it in items]
            kind, ident = key
            want_logp = collect and kind == "learn" and not greedy
            decided = population.act(key, feats, masks, views, temp, eps, greedy, want_logp)
            if len(decided) != len(items):
                raise RuntimeError(f"actor {key} returned {len(decided)} actions for {len(items)} spots")
            for (k, seat, feat, mask, view), dec in zip(items, decided):
                if dec.get("illegal") or not mask[dec["cls"]]:
                    raise RuntimeError(
                        f"illegal action actor={key} cls={dec.get('cls')} to={dec.get('to')} "
                        f"legal={view.get('legal')} mask={mask} canRaise={view.get('canRaise')}"
                    )
                if dec["cls"] == RAISE:
                    to = dec["to"]
                    if not isinstance(to, int) or not (int(view["minRaiseTo"]) <= to <= int(view["maxRaiseTo"]) - 1):
                        raise RuntimeError(
                            f"illegal raise-to {to} actor={key} "
                            f"range {view['minRaiseTo']}..{view['maxRaiseTo'] - 1}"
                        )
                    send = (RAISE, to)
                    if kind == "learn":
                        potfracs.append(dec["pot_frac"])
                else:
                    send = (dec["cls"], None)
                if kind == "learn":
                    counts[dec["cls"]] += 1
                    learn_decisions += 1
                    if collect and not greedy:
                        traj[k][seat].append({
                            "f": feat,
                            "m": mask,
                            "a": dec["cls"],
                            "z": dec["z"],
                            "logp": dec["logp"],
                            "v": dec["value"],
                            "temp": float(temp),
                            "eps": float(eps),
                        })
                decisions += 1
                try:
                    req[k] = gens[k].send(send)
                except StopIteration as stop:
                    res[k] = stop.value
                    req[k] = None
                    live -= 1
    for k in range(k_n):
        if res[k] is None:
            raise RuntimeError("a table ended without a chip delta")
        if abs(sum(res[k])) > 1e-6:
            raise RuntimeError(f"chip delta not zero-sum: {res[k]}")
    return {
        "deltas": res,
        "traj": traj,
        "counts": counts,
        "potfracs": potfracs,
        "decisions": decisions,
        "learn_decisions": learn_decisions,
    }


def learnable_returns(traj_seat, delta, reward_scale, gamma, lam):
    """GAE for one learnable seat. Empty if that seat never acted."""
    from gae import generalized_advantage
    if not traj_seat:
        return []
    rewards = [0.0] * (len(traj_seat) - 1) + [float(delta) / float(reward_scale)]
    values = [step["v"] for step in traj_seat]
    adv, ret = generalized_advantage(rewards, values, gamma, lam)
    rows = []
    for step, a_t, r_t in zip(traj_seat, adv, ret):
        rows.append((step["f"], step["m"], step["a"], step["z"], step["logp"], step["temp"], step["eps"], a_t, r_t))
    return rows
