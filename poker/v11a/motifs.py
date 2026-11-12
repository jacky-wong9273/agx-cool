"""W1 motif compiler. PLAN_v11_A_hybrid.md §4.5.

A motif is a conjunction of conditions over phi written onto one or more
output classes:

- binary literals (one first-layer unit):
  ReLU(sum(pos) + sum(1 - neg) + sum(any-groups) - (k - 1)) in {0, 1};
- thresholds (two first-layer units each, a ramp pair):
  x >= theta: ReLU(K(x - theta0)) - ReLU(K(x - theta0) - 1), theta0 = theta - width,
  which is 0 at x <= theta - width and 1 at x >= theta - width + 1/K;
  x <= theta is 1 minus the mirrored ramp;
- one second-layer AND unit per motif: ReLU(sum(terms) - (M - 1));
- the output layer writes `amp` onto the target classes.

Feature values are discrete where thresholds bite (ranks in 1/14 steps,
preflop score in 0.5/20 steps, live players in 1/6 steps), and every ramp
sits fully inside a gap between reachable values. A motif is therefore
exactly 0 or 1 on every engine view, so a fired motif moves a class by
exactly `amp` and a silent motif moves nothing.

THE W1 SET BELOW IS A DRAFT. It is compiled from the plan's motif list,
not fitted, not ablated (W2 is Jacky's), and not a tip candidate. Every
threshold is a starting value for W2 to keep or drop. M9 is off.
"""
import json
import os

import numpy as np

import bootstrap
import residual
from phi import NAMES
from rules import CC, NC, RL, RM, RS

IDX = {n: i for i, n in enumerate(NAMES)}
AMP = 3.0  # > kappa (2): a fired motif overrides the teacher by a 1-nat margin
RAISES = (RS, RM, RL)


def _m(mid, what, target, pos=(), neg=(), any_=(), ge=(), le=(), amp=AMP):
    return {"id": mid, "what": what, "target": target, "pos": list(pos), "neg": list(neg),
            "any": [list(g) for g in any_], "ge": [list(t) for t in ge], "le": [list(t) for t in le], "amp": amp}


UNOPENED_POT = ("log_pot", 0.166, 0.03)  # pot == 150 (blinds only): 0.1652; one limper (250): 0.2259
CHECKED_TO = ("pot_odds", 0.0, 0.001)    # toCall == 0; any bet faced gives >= 100/60100 = 0.00166
MULTIWAY = ("live6", 0.45, 0.05)         # >= 3 live (0.5); 2 live = 0.333 -> 0

W1_DRAFT = [
    _m("M1_HJ", "first-in open, HJ, preflop score >= 9", {RM: AMP},
       pos=["st_preflop", "pfr0", "pos_HJ", "t_fold"], ge=[("pre_score", 9 / 20, 0.02)], le=[UNOPENED_POT]),
    _m("M1_CO", "first-in open, CO, preflop score >= 8", {RM: AMP},
       pos=["st_preflop", "pfr0", "pos_CO", "t_fold"], ge=[("pre_score", 8 / 20, 0.02)], le=[UNOPENED_POT]),
    _m("M1_BTN", "first-in open, BTN, preflop score >= 6.5", {RM: AMP},
       pos=["st_preflop", "pfr0", "pos_BTN", "t_fold"], ge=[("pre_score", 6.5 / 20, 0.02)], le=[UNOPENED_POT]),
    _m("M1_SB", "first-in open, SB, preflop score >= 7", {RM: AMP},
       pos=["st_preflop", "pfr0", "pos_SB", "t_fold"], ge=[("pre_score", 7 / 20, 0.02)], le=[UNOPENED_POT]),
    _m("M2_pair", "flat a single open (toCall/pot <= 2/3) from BB or BTN with a pair", {CC: AMP},
       pos=["st_preflop", "pfr1", "t_fold", "pair"], any_=[["pos_BB", "pos_BTN"]], le=[("faced_frac", 0.2223, 0.005)]),
    _m("M2_sbw", "flat a single open (toCall/pot <= 2/3) from BB or BTN with suited broadways", {CC: AMP},
       pos=["st_preflop", "pfr1", "t_fold", "suited"], any_=[["pos_BB", "pos_BTN"]],
       ge=[("lo", 10 / 14, 0.5 / 14)], le=[("faced_frac", 0.2223, 0.005)]),
    _m("M3_wet", "flop c-bet on a 3-suited board: R_M instead of the teacher's R_S", {RM: AMP},
       pos=["st_flop", "t_rs", "board_3suited", "last_aggr"]),
    _m("M3_mw", "flop multiway lead/c-bet R_M with two pair or better when the teacher checks", {RM: AMP},
       pos=["st_flop", "t_cc"], any_=[["cat_two_pair", "cat_trips", "cat_straight_plus"]], ge=[MULTIWAY], le=[CHECKED_TO]),
    _m("M4_tp", "flop/turn call down top pair or overpair facing <= 1/2 pot", {CC: AMP},
       pos=["t_fold", "top_pair"], any_=[["st_flop", "st_turn"]], le=[("pot_odds", 0.25, 0.01)]),
    _m("M4_2p", "flop/turn call down two pair facing <= 1/2 pot", {CC: AMP},
       pos=["t_fold", "cat_two_pair"], any_=[["st_flop", "st_turn"]], le=[("pot_odds", 0.25, 0.01)]),
    _m("M5", "river thin value R_S, checked to, last to act, heads-up, top pair with both cards >= T", {RS: AMP},
       pos=["st_river", "t_cc", "top_pair"], ge=[("lo", 10 / 14, 0.5 / 14)],
       le=[CHECKED_TO, ("behind5", 0.0, 0.1), ("live6", 0.34, 0.1)]),
    _m("M6", "check back IP, multiway, SPR > 6, pair below top pair", {r: -AMP for r in RAISES},
       pos=["cat_pair"], neg=["st_preflop", "top_pair"], ge=[MULTIWAY, ("spr20", 0.3 + 0.001, 0.001)],
       le=[CHECKED_TO, ("behind5", 0.0, 0.1)]),
    _m("M7", "3-bet a single open from SB/BB with an H1-v7 steal/blocker hand when u < 0.21", {RM: AMP},
       pos=["st_preflop", "pfr1", "t_fold", "steal_band"], any_=[["pos_SB", "pos_BB"]],
       le=[("u", 0.21, 1e-9), ("faced_frac", 0.2223, 0.005)]),
    _m("M8", "multiway shrink: no raise postflop with no pair and no draw, 3+ live", {r: -AMP for r in RAISES},
       pos=["cat_none"], neg=["st_preflop", "flush_draw", "straight_draw"], ge=[MULTIWAY]),
]
OFF = {"M9": "escalator call-down of a 4-bet jam: panel-specific by the plan's own warning, off"}


class Builder:
    def __init__(self):
        self.w = residual.zeros()
        self.n1 = 0
        self.n2 = 0
        self.cache = {}
        self.units = []

    def _l1(self, key, coeffs, bias):
        if key in self.cache:
            return self.cache[key]
        if self.n1 >= residual.H1:
            raise ValueError("motif library exceeds %d first-layer units" % residual.H1)
        u = self.n1
        for i, c in coeffs.items():
            self.w["w1"][u, i] = c
        self.w["b1"][u] = bias
        self.n1 += 1
        self.cache[key] = u
        return u

    def conj(self, pos, neg, any_):
        k = len(pos) + len(neg) + len(any_)
        coeffs = {}
        for n in pos:
            coeffs[IDX[n]] = coeffs.get(IDX[n], 0.0) + 1.0
        for n in neg:
            coeffs[IDX[n]] = coeffs.get(IDX[n], 0.0) - 1.0
        for g in any_:
            for n in g:
                coeffs[IDX[n]] = coeffs.get(IDX[n], 0.0) + 1.0
        key = ("conj", tuple(sorted(pos)), tuple(sorted(neg)), tuple(tuple(sorted(g)) for g in any_))
        return self._l1(key, coeffs, float(len(neg) - (k - 1)))

    def ramp(self, name, theta, width):
        """Units (a, b): a - b = 0 at x <= theta - width, 1 at x >= theta - width/2 (K = 2/width)."""
        i = IDX[name]
        k = 2.0 / width
        t0 = theta - width
        a = self._l1(("ra", name, theta, width), {i: k}, -k * t0)
        b = self._l1(("rb", name, theta, width), {i: k}, -k * t0 - 1.0)
        return a, b

    def ramp_le(self, name, theta, width):
        """Units (a, b): 1 - (a - b) = 1 at x <= theta, 0 at x >= theta + width/2."""
        i = IDX[name]
        k = 2.0 / width
        a = self._l1(("la", name, theta, width), {i: k}, -k * theta)
        b = self._l1(("lb", name, theta, width), {i: k}, -k * theta - 1.0)
        return a, b

    def motif(self, m):
        if self.n2 >= residual.H2:
            raise ValueError("motif library exceeds %d second-layer units" % residual.H2)
        z = self.n2
        terms = 0
        const = 0.0
        if m["pos"] or m["neg"] or m["any"]:
            c = self.conj(m["pos"], m["neg"], m["any"])
            self.w["w2"][z, c] += 1.0
            terms += 1
        for name, theta, width in m["ge"]:
            a, b = self.ramp(name, theta, width)
            self.w["w2"][z, a] += 1.0
            self.w["w2"][z, b] -= 1.0
            terms += 1
        for name, theta, width in m["le"]:
            a, b = self.ramp_le(name, theta, width)
            self.w["w2"][z, a] -= 1.0
            self.w["w2"][z, b] += 1.0
            const += 1.0
            terms += 1
        self.w["b2"][z] = const - (terms - 1)
        for cls, amp in m["target"].items():
            self.w["w3"][cls, z] += amp
        self.n2 += 1
        self.units.append({"id": m["id"], "l2": z})
        return z


def compile_motifs(motifs):
    b = Builder()
    for m in motifs:
        b.motif(m)
    return b.w, {"l1_units": b.n1, "l2_units": b.n2, "motifs": b.units}


def fired(w, x):
    """Second-layer activations (one per compiled motif)."""
    h = np.maximum(0.0, residual._lin(w["w1"], w["b1"], x))
    return np.maximum(0.0, residual._lin(w["w2"], w["b2"], h))


def sheet(motifs):
    out = []
    for m in motifs:
        out.append({"id": m["id"], "what": m["what"],
                    "target": {["fold", "check_call", "raise_s", "raise_m", "raise_l", "jam"][c]: a
                               for c, a in m["target"].items()},
                    "pos": m["pos"], "neg": m["neg"], "any": m["any"], "ge": m["ge"], "le": m["le"]})
    return out


def write_weights():
    os.makedirs(residual.WEIGHTS_DIR, exist_ok=True)
    out = {}
    w0 = residual.zeros()
    txt = residual.dump(w0, "W0_identity", False,
                        "All zeros. Delta == 0, so the hybrid equals H1-v7' (gate U6/G0). Default build.")
    p0 = os.path.join(residual.WEIGHTS_DIR, "w0_identity.json")
    with open(p0, "w") as fh:
        fh.write(txt)
    residual.register(p0, "W0 identity: zeros; equals H1-v7'. Not trained.")
    out["w0"] = p0
    w1, info = compile_motifs(W1_DRAFT)
    txt = residual.dump(w1, "W1_draft", False,
                        "Compiled motif draft M1-M8 (M9 off). Not fitted, not ablated, NOT a tip candidate.",
                        extra={"motifs": sheet(W1_DRAFT), "off": OFF, "units": info})
    p1 = os.path.join(residual.WEIGHTS_DIR, "w1_draft.json")
    with open(p1, "w") as fh:
        fh.write(txt)
    residual.register(p1, "W1 draft: compiled M1-M8 from PLAN_v11_A §4.5; unablated, untrained, not a tip.")
    out["w1"] = p1
    out["w1_units"] = info
    return out


if __name__ == "__main__":
    raise SystemExit(
        "refused: C1p does not rewrite weights/w0_identity.json or w1_draft.json "
        "and does not register a 7-class file. D stays 49; NC is %d; the committed "
        "fixtures stay 6-class on disk and are zero-padded at load." % NC
    )
