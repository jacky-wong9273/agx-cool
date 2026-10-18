"""Reward and calibration checks that do not need a training run.

The dense window charges hull points only. A lost life is taken-out, not a
second subtraction in that window. The taken-out midpoint for c=2 is about
−36.55; training does not retune c to force the brief's "mid ≈ −31".
The default mode adds the idle and star-denied terms and shares tied
place bonuses; ``locked`` is the PR #39 reward without them. ``rank``
charges the death as the life plus the respawn trip at the forfeit rate.
"""

from __future__ import annotations

import math

from tank.v8.constants import (
    FORFEIT_RATE,
    IDLE_PENALTY,
    MAX_HP,
    PLACE_RANK,
    SCORE_LIFE,
    STAR_DENIED,
    TAKEN_OUT_SCALE,
)
from tank.v8.reward import (
    forfeit_penalty,
    place_bonus,
    shared_place_bonus,
    shares_ties,
    taken_out_penalty,
    uses_dense,
    uses_forfeit,
    uses_taken_out,
    window_dense,
)
from tank.v8.sim import REWARD_TERMS, Match


def taken_out_anchors(match_ticks: float = 1200.0) -> dict:
    start = taken_out_penalty(0, match_ticks)
    mid = taken_out_penalty(match_ticks / 2.0, match_ticks)
    end = taken_out_penalty(match_ticks, match_ticks)
    if start != -50.0 or end != 0.0:
        raise AssertionError(f"taken-out endpoints {start}, {end}")
    if not (-36.56 < mid < -36.54):
        raise AssertionError(
            f"midpoint {mid} is not the c=2 closed form (~−36.55). Do not retune c to force −31."
        )
    return {"t0": start, "mid": mid, "tT": end, "brief_mid_not_used": -31.0}


def simulate_hull_hit(mode: str = "default", death_tick: int = 10, max_ticks: int = 100, damage: int = 3) -> dict:
    """Seat 0 loses ``damage`` hull points at ``death_tick``. Seat 1 is the shooter.

    Everyone otherwise waits, so stars stay 0 and the only dense inputs are
    that hull loss and, if it kills, one kill.
    """
    match = Match(seed=1, map_name="iron", max_ticks=max_ticks, reward_mode=mode, window=50)
    totals = [0.0, 0.0, 0.0, 0.0]
    snapshot = None
    while match.tick < match.max_ticks and not match.finished:
        match.begin()
        if match.tick == death_tick and snapshot is None:
            match.hurt(match.tanks[0], damage, shooter=1)
            victim = match.tanks[0]
            snapshot = {
                "hp_lost": victim.hp_lost_win,
                "lives": victim.lives,
                "alive": victim.alive,
                "hp": victim.hp,
                "killer_kills": match.tanks[1].kills,
            }
        rewards, done = match.finish({})
        for i, value in enumerate(rewards):
            totals[i] += value
        if done:
            break
    if snapshot is None:
        raise AssertionError("hit tick was never reached")
    return {
        "mode": mode,
        "death_tick": death_tick,
        "max_ticks": max_ticks,
        "damage": damage,
        "totals": totals,
        "terms": [dict(row) for row in match.terms],
        "places": match.places(),
        "place_rewards": match.place_rewards(),
        "keys": [match._rank_key(i) for i in range(4)],
        "order": match._order(),
        "snapshot": snapshot,
        "scores": [t.score() for t in match.tanks],
        "lives": [t.lives for t in match.tanks],
        "kills": [t.kills for t in match.tanks],
        "stars": [t.stars for t in match.tanks],
        "idle_windows": [t.idle_windows for t in match.tanks],
        "hp_lost_after_window": [t.hp_lost_win for t in match.tanks],
    }


def reward_report(mode: str = "default", damage: int = 3, max_ticks: int = 100) -> dict:
    """Run one scripted hit and require the reward to split without a life term."""
    report = simulate_hull_hit(mode=mode, damage=damage, max_ticks=max_ticks)
    snap = report["snapshot"]
    if snap["hp_lost"] != damage:
        raise AssertionError(
            f"hp_lost {snap['hp_lost']} != hull damage {damage}. "
            "A lost life must not be added into hp_lost."
        )
    killed = snap["lives"] == 2 and not snap["alive"]
    if damage >= MAX_HP and not killed:
        raise AssertionError("full hull burst did not take a life")
    if damage < MAX_HP and (killed or snap["lives"] != 3):
        raise AssertionError("a non-lethal hull hit changed lives")
    if report["stars"] != [0, 0, 0, 0]:
        raise AssertionError(f"unexpected stars {report['stars']}")
    if report["kills"] != [0, 1 if killed else 0, 0, 0]:
        raise AssertionError(f"unexpected kills {report['kills']}")

    if shares_ties(mode):
        places = shared_place_bonus(report["order"], report["keys"], mode)
    else:
        places = [place_bonus(p, mode) for p in report["places"]]
    for seat in range(4):
        terms = report["terms"][seat]
        to_term = 0.0
        if seat == 0 and killed and uses_taken_out(mode):
            to_term = taken_out_penalty(report["death_tick"], max_ticks)
        elif seat == 0 and killed and uses_forfeit(mode):
            to_term = forfeit_penalty(report["death_tick"], max_ticks, False, FORFEIT_RATE)
        if uses_dense(mode):
            dense = window_dense(0, report["kills"][seat], snap["hp_lost"] if seat == 0 else 0)
        else:
            dense = 0.0
        expected = {"taken_out": to_term, "dense": dense, "place": places[seat]}
        for key, value in expected.items():
            if not math.isclose(terms[key], value, abs_tol=1e-8):
                raise AssertionError(
                    f"seat {seat} {key} {terms[key]} != {value}. A lost life is not an extra dense "
                    f"subtraction; charging {SCORE_LIFE} life-points would move it by {SCORE_LIFE}."
                )
        if terms["star_denied"] != 0.0:
            raise AssertionError(f"seat {seat} star_denied {terms['star_denied']} with no star picked up")
        if not math.isclose(terms["idle"], -IDLE_PENALTY * report["idle_windows"][seat], abs_tol=1e-8):
            raise AssertionError(f"seat {seat} idle {terms['idle']} != {report['idle_windows'][seat]} windows")
        if not math.isclose(report["totals"][seat], sum(terms[k] for k in REWARD_TERMS), abs_tol=1e-8):
            raise AssertionError(f"seat {seat} reward {report['totals'][seat]} != sum of terms {terms}")

    acc = {k: report["terms"][0][k] for k in REWARD_TERMS}
    acc["total"] = sum(acc[k] for k in REWARD_TERMS)
    acc["life_points_not_applied"] = SCORE_LIFE
    report["accounted"] = acc
    return report


def main() -> int:
    anchors = taken_out_anchors()
    print(
        f"taken-out c=2 scale={TAKEN_OUT_SCALE:g} over T=1200: "
        f"t=0 {anchors['t0']:.2f}, t=T/2 {anchors['mid']:.4f}, t=T {anchors['tT']:.2f} "
        f"(brief mid ≈ −31 is not used)"
    )
    print(
        f"default shaping: idle −{IDLE_PENALTY:g} per idle 50-tick window (≤ −{IDLE_PENALTY * 24:g} per 1200-tick match), "
        f"star_denied −{STAR_DENIED:g} per rival star (≤ −{STAR_DENIED * 24:g}), tied places share their bonus"
    )
    print(
        f"rank death over T=1200 at rate {FORFEIT_RATE:g}: with lives left "
        f"{forfeit_penalty(600, 1200, False):.2f}; taken out at t=0 {forfeit_penalty(0, 1200, True):.2f}, "
        f"t=300 {forfeit_penalty(300, 1200, True):.2f}, t=900 {forfeit_penalty(900, 1200, True):.2f}, "
        f"t=T {forfeit_penalty(1200, 1200, True):.2f}; place {' / '.join(f'{v:+g}' for v in PLACE_RANK)}"
    )
    for mode, damage in (
        ("rank", 3),
        ("rank", 1),
        ("default", 3),
        ("default", 1),
        ("locked", 3),
        ("place_only", 3),
        ("place_jacky", 3),
    ):
        report = reward_report(mode=mode, damage=damage)
        acc = report["accounted"]
        label = "kill" if damage >= MAX_HP else "chip"
        print(
            f"{mode:12} {label:4} seat0={report['totals'][0]:9.4f} "
            f"= taken-out {acc['taken_out']:.4f} + dense {acc['dense']:.2f} + place {acc['place']:.2f} "
            f"+ idle {acc['idle']:.2f} + star_denied {acc['star_denied']:.2f} "
            f"hp_lost={report['snapshot']['hp_lost']} lives_after_hit={report['snapshot']['lives']}"
        )
    print("dense −0.5×hp_lost is hull only. Lost lives are taken-out, not a second dense term.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
