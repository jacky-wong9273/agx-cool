"""Plan A decision: rules -> teacher -> residual -> argmax -> encode (R0-R6).

    k* = argmax_{k in A} (kappa * onehot(k_T) + clip(net(phi), +-4))[k]

Ties go to k_T. Non-finite Delta returns k_T. An exception anywhere returns
the R6 fail-safe. `decide` returns (action, provenance) so every action can
be traced to the path that produced it (teacher, residual override, or
fail-safe). The platform accepts only {type, to?}, so provenance stays out
of the action; the JS `explain(view)` export gives the same record live.
"""
import math
import os

import numpy as np

import bootstrap  # noqa: F401
import residual
import rules
import teacher
from phi import phi
from rules import CLASS_NAMES, NC


class PlanA:
    def __init__(self, weights=None, meta=None, name="planA"):
        self.w = weights if weights is not None else residual.zeros()
        self.meta = meta or {"stage": "W0_identity", "trained": False}
        self.name = name

    def scores(self, view):
        A, totals, alias, facts = rules.allowed(view)
        k_t, tinfo = teacher.project(view, A, totals, alias)
        x = phi(view, k_t)
        d = residual.delta(self.w, x)
        return A, totals, alias, facts, k_t, tinfo, x, d

    def decide(self, view):
        try:
            A, totals, alias, facts, k_t, tinfo, _x, d = self.scores(view)
            if not np.all(np.isfinite(d)):
                k, path = k_t, "R6_nonfinite_teacher"
            else:
                s = residual.KAPPA * np.eye(NC)[k_t] + d
                k = k_t
                for c in sorted(A):
                    if s[c] > s[k]:
                        k = c
                path = "teacher" if k == k_t else "residual_override"
            act = rules.encode(k, view, totals)
            prov = {
                "path": path,
                "k": CLASS_NAMES[k],
                "k_teacher": CLASS_NAMES[k_t],
                "teacher_raw": tinfo.get("raw"),
                "teacher_rule": tinfo.get("rule"),
                "snap": tinfo.get("snap"),
                "allowed": [CLASS_NAMES[c] for c in sorted(A)],
                "totals": {CLASS_NAMES[c]: int(t) for c, t in sorted(totals.items())},
                "alias": {CLASS_NAMES[c]: CLASS_NAMES[t] for c, t in sorted(alias.items())},
                "premium_floor": facts["premium_floor"],
                "jam_floor": facts["jam_floor"],
                "spr_eff": None if facts["spr_eff"] is None else round(float(facts["spr_eff"]), 6),
                "delta": [round(float(v), 6) if math.isfinite(float(v)) else None for v in d],
                "stage": self.meta.get("stage"),
            }
            return act, prov
        except Exception as e:  # R6: any failure in rules/teacher/phi/net
            return rules.failsafe(view), {"path": "R6_exception", "error": repr(e)[:200],
                                          "stage": self.meta.get("stage")}

    def act(self, view):
        return self.decide(view)[0]


def load(name):
    """PlanA from weights/<name> (sha-checked)."""
    w, meta = residual.load_weights(os.path.join(residual.WEIGHTS_DIR, name))
    return PlanA(w, meta, name=meta["stage"])
