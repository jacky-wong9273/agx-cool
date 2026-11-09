"""The sc parameter space: names, controller defaults, search ranges, and the [0, 1] encoding.

``DEFAULTS`` are the values in ``sc.js``; at those values sc.js issues the
same commands as ``tank/baselines/controller.js``. The tuner searches the
unit cube, one coordinate per entry of ``SPACE``:

* ``float`` and ``int``: lo + x (hi - lo), ints rounded;
* ``bool``: x >= 0.5;
* ``cap``: like ``int``/``float``, but x >= 1 is the default "no limit" value.

``group`` is ``core`` (a controller threshold) or ``module`` (a v5-v7 piece
that is off at its default).
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Knob:
    name: str
    kind: str  # float | int | bool | cap
    lo: float
    hi: float
    default: float
    group: str
    unlimited: float | None = None  # cap only: the value used at x >= 1
    integer: bool = False  # cap only


SPACE: tuple[Knob, ...] = (
    # core: shield and dodge
    Knob("threatLook", "int", 2, 14, 8, "core"),
    Knob("threatR", "float", 0.3, 1.0, 0.6, "core"),
    Knob("skillOnThreat", "bool", 0, 1, 1, "core"),
    Knob("skillHp", "int", 0, 3, 2, "core"),
    Knob("skillRivalD", "cap", 1, 12, 99, "core", unlimited=99),
    Knob("oneCast", "bool", 0, 1, 0, "core"),
    Knob("dodge", "bool", 0, 1, 1, "core"),
    Knob("dodgeShielded", "bool", 0, 1, 0, "core"),
    # core: fire
    Knob("fireRange", "float", 2, 12, 7, "core"),
    Knob("fireCdMax", "int", 0, 4, 1, "core"),
    Knob("fireAmmoMin", "int", 1, 3, 1, "core"),
    Knob("skipGuarded", "bool", 0, 1, 0, "core"),
    Knob("skipShielded", "bool", 0, 1, 0, "core"),
    # core: pickups
    Knob("starSteps", "cap", 4, 40, 999, "core", unlimited=999, integer=True),
    Knob("repairHp", "int", 0, 3, 2, "core"),
    Knob("repairSteps", "cap", 2, 30, 999, "core", unlimited=999, integer=True),
    Knob("ammoAt", "int", 0, 3, 2, "core"),
    Knob("ammoSteps", "cap", 2, 30, 999, "core", unlimited=999, integer=True),
    # core: position
    Knob("approachR", "float", 0, 12, 6, "core"),
    Knob("approachCenterR", "float", 1, 10, 4, "core"),
    Knob("approachHpMin", "int", 0, 3, 0, "core"),
    Knob("holdR", "float", 0.5, 6, 2.5, "core"),
    Knob("waitTicks", "int", 1, 4, 2, "core"),
    Knob("stride", "int", 1, 3, 1, "core"),
    # modules (off at the default)
    Knob("skillLineR", "int", 0, 8, 0, "module"),
    Knob("hitFloor", "float", 0, 2, 0, "module"),
    Knob("earlyNoTrade", "int", 0, 200, 0, "module"),
    Knob("starRace", "bool", 0, 1, 0, "module"),
    Knob("starRaceMargin", "int", -2, 6, 0, "module"),
    Knob("repairFirstHp", "int", 0, 2, 0, "module"),
    Knob("turnAware", "bool", 0, 1, 0, "module"),
    Knob("lineStep", "int", 0, 8, 0, "module"),
    Knob("lowRetreatHp", "int", 0, 2, 0, "module"),
    Knob("retreatR", "float", 1, 8, 4, "module"),
    Knob("coverWait", "bool", 0, 1, 0, "module"),
)

NAMES = tuple(k.name for k in SPACE)
DEFAULTS = {k.name: k.default for k in SPACE}
# A bool at its default sits this far from the 0.5 threshold, so a sigma of 0.2-0.3 can flip it.
BOOL_OFF, BOOL_ON = 0.35, 0.65


def _round(v: float) -> float:
    return float(round(v, 3))


def decode(x) -> dict:
    """Unit-cube point (clipped) to a params dict for ``__SC_PARAMS``."""
    x = np.clip(np.asarray(x, dtype=float), 0.0, 1.0)
    out = {}
    for xi, k in zip(x, SPACE):
        if k.kind == "bool":
            out[k.name] = int(xi >= 0.5)
        elif k.kind == "cap":
            if xi >= 1.0:
                out[k.name] = k.unlimited
            else:
                v = k.lo + xi * (k.hi - k.lo)
                out[k.name] = int(round(v)) if k.integer else _round(v)
        elif k.kind == "int":
            out[k.name] = int(round(k.lo + xi * (k.hi - k.lo)))
        else:
            out[k.name] = _round(k.lo + xi * (k.hi - k.lo))
    return out


def encode(params: dict | None = None) -> np.ndarray:
    """Params dict (missing names take defaults) to the unit cube."""
    p = dict(DEFAULTS)
    p.update(params or {})
    x = []
    for k in SPACE:
        v = p[k.name]
        if k.kind == "bool":
            x.append(BOOL_ON if v else BOOL_OFF)
        elif k.kind == "cap" and v >= k.hi:
            x.append(1.0)
        else:
            x.append(min(1.0, max(0.0, (v - k.lo) / (k.hi - k.lo))))
    return np.array(x, dtype=float)


def diff(params: dict) -> dict:
    """Entries of ``params`` that differ from the controller defaults."""
    return {k: v for k, v in params.items() if k in DEFAULTS and v != DEFAULTS[k]}
