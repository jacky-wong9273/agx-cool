"""Lockstep hands. Several generators yield together; each decision is batched by actor.

Training iterations pass two or more 6-max seatings (pairs from league.pair_tables).
Greedy eval reuses the same loop with whatever seating it wants. Experience is
recorded only for learnable seats, and only when `collect` is set.
"""
import collections
import random

import bootstrap  # noqa: F401
from features import featurize
from poker import ALLIN, RAISE, play_hand
from reward_xform import (
    CHECK_BONUS,
    FOLD_PENALTY,
    FREE_CHECK_FOLD_PENALTY,
    shape_step_reward,
    spr_of,
)
from spots import context_from_view


def _view_has_allin(view):
    for a in view.get("actions") or []:
        if a and a.get("type") == "allin":
            return True
    return False


def play_tables(population, seatings, seeds_rng, temp, eps, greedy, collect, spr_thr=6.0):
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
    # One hand per table. Hidden state starts at zero here and is dropped
    # when play_tables returns, so the next hand cannot see this h.
    h_bank = [[None for _ in range(n)] for _ in range(k_n)]
    req = [None] * k_n
    res = [None] * k_n
    traj = [[[] for _ in range(n)] for _ in range(k_n)]
    counts = [0, 0, 0, 0]
    potfracs = []
    decisions = 0
    learn_decisions = 0
    ended_allin = [False] * k_n
    jam_spr = [[None for _ in range(n)] for _ in range(k_n)]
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
            groups[key].append((k, seat, featurize(view), list(mask), view, h_bank[k][seat]))
        for key, items in groups.items():
            feats = [it[2] for it in items]
            masks = [it[3] for it in items]
            views = [it[4] for it in items]
            hiddens = [it[5] for it in items]
            kind, ident = key
            want_logp = collect and kind == "learn" and not greedy
            decided = population.act(key, feats, masks, views, temp, eps, greedy, want_logp, hiddens)
            if len(decided) != len(items):
                raise RuntimeError(f"actor {key} returned {len(decided)} actions for {len(items)} spots")
            for (k, seat, feat, mask, view, _h_in), dec in zip(items, decided):
                if dec.get("h") is not None:
                    h_bank[k][seat] = dec["h"]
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
                        step = {
                            "f": feat,
                            "m": mask,
                            "a": dec["cls"],
                            "z": dec["z"],
                            "logp": dec["logp"],
                            "v": dec["value"],
                            "temp": float(temp),
                            "eps": float(eps),
                            "pot_frac": dec.get("pot_frac"),
                            "bonus": 0.0,
                        }
                        step.update(context_from_view(view, spr_thr))
                        traj[k][seat].append(step)
                # Hand-level all-in is any shipped all-in, including a frozen
                # seat. jam_spr is the learnable seat's effective SPR at the
                # decision where they jammed or were already facing an all-in.
                # Latest such decision wins. A fold before the jam stays None
                # so a preflop open SPR does not pretend to be a jam SPR.
                if dec["cls"] == ALLIN or _view_has_allin(view):
                    ended_allin[k] = True
                    if kind == "learn":
                        jam_spr[k][seat] = spr_of(view)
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
        "ended_allin": ended_allin,
        "jam_spr": jam_spr,
    }


def learnable_returns(
    traj_seat,
    delta,
    reward_scale,
    gamma,
    lam,
    train_delta=None,
    min_post_potfrac=0.25,
    fold_penalty=FOLD_PENALTY,
    free_check_fold_penalty=FREE_CHECK_FOLD_PENALTY,
    check_bonus=CHECK_BONUS,
):
    """GAE for one learnable seat. Empty if that seat never acted.

    The terminal target is `train_delta` when given, else the raw chip delta,
    and it is added only on the last decision. R1–R3 (and any aux `bonus`)
    sit on the decision that took the action. Neither shaping nor a clamp
    is the logged mbb. Heat and size-shortfall flags ride along for the PPO
    aux; they are not features.
    """
    from gae import generalized_advantage
    if not traj_seat:
        return []
    used = float(delta if train_delta is None else train_delta)
    rewards = []
    for step in traj_seat:
        rewards.append(
            float(step.get("bonus") or 0.0)
            + shape_step_reward(
                step["a"],
                step.get("to_call") or 0,
                bool(step.get("check_legal")),
                fold_penalty=fold_penalty,
                free_check_fold_penalty=free_check_fold_penalty,
                check_bonus=check_bonus,
            )
        )
    rewards[-1] += used / float(reward_scale)
    values = [step["v"] for step in traj_seat]
    adv, ret = generalized_advantage(rewards, values, gamma, lam)
    rows = []
    for step, a_t, r_t in zip(traj_seat, adv, ret):
        pot_frac = step.get("pot_frac")
        is_raise = step["a"] == RAISE
        small = 0.0
        if step.get("post") and is_raise and pot_frac is not None and float(pot_frac) < float(min_post_potfrac):
            small = 1.0
        heat = 1.0 if (step.get("facing_heat") and not step.get("premium")) else 0.0
        rows.append((
            step["f"], step["m"], step["a"], step["z"], step["logp"],
            step["temp"], step["eps"], a_t, r_t,
            heat, small, 0.0 if pot_frac is None else float(pot_frac),
        ))
    return rows
