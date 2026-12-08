"""The play check of a run that can move the actor (docs/tank/V10_CONTINUATION_CHECK.md).

The check plays weights as they would be exported (MAIN's loadout and mode, boost and argmax
for a continuation) against the weights the run started from, on the same dev seeds and seat
rotations, with the paired estimator of the tip bar (``tank.v10.evaluate.play_arms`` and
``summarize``). Play is deterministic, so the start read against itself gives delta 0 exactly:
the check has no baseline to estimate.

A plan is fixed in the config before the run (``play_check`` of a continuation, ``check`` of a
fine-tune)::

    {"split": "dev", "z": 1.645, "harm_z": 2.576, "looks": [240, 480, 720], "futility_from": 720,
     "head_to_head": {"first": 15000, "seeds": 1000},
     "pool": {"first": 16000, "seeds": 400, "pool": "calibration"}}

``head_to_head`` puts the start in every opponent seat (``evaluate --field``); ``pool`` draws
the opponents from a scripted pool, the bar's by default. ``looks`` are the interim iterations
of a training run (a fine-tune has none); the final look is the end of the run.

* An interim look stops the run when a reading is worse than the start by ``harm_z`` se
  (``harm_z``, default ``z``), when a match is not clean, or, from ``futility_from`` on, when
  the head-to-head delta is not below 0. Every look reuses the start's rows, so the looks share
  noise; ``harm_z`` above ``z`` keeps the interim stops from costing a learning run its pass.
* Only the final look passes: head-to-head ``ub < 0``, pool ``lb <= 0`` (both at ``z``), every
  match clean.

Only one look can pass and it is a one-sided test at ``z``, so weights no better than the start
pass with probability at most 5% whatever the interim looks did. A pass lets the run go to the
tip bar (1200 validation seeds against a9759ab1, ub < 0); it never replaces it.
"""

from __future__ import annotations

import hashlib
import json
import os

from . import splits

SPLITS = ("dev", "smoke")  # train is what the run learns from; validation and test belong to the bar
Z = 1.645
READINGS = ("head_to_head", "pool")
OPTIONAL_READINGS = ("strong_pool",)
ALL_READINGS = READINGS + OPTIONAL_READINGS
COUNTS = ("errors", "faults", "forfeits")
KEEP = ("n_seeds", "delta", "se", "sd", "ub", "lb", "place", "win_rate", "mean_points", "errors", "faults", "forfeits",
        "host_restarts")  # fmt: skip


def plan_readings(plan: dict | None) -> tuple[str, ...]:
    if not isinstance(plan, dict):
        return READINGS
    return tuple(n for n in ALL_READINGS if n in READINGS or n in plan)


def _int(v, low: int) -> bool:
    return isinstance(v, int) and not isinstance(v, bool) and v >= low


def _sha(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def check_plan(plan, iterations: int | None = None, warmup: int = 0, interim: bool = True) -> list[str]:
    """Everything wrong with a plan (empty when it may be used).

    ``iterations`` and ``warmup`` are the run's; ``interim=False`` (a fine-tune) allows no interim look.
    """
    from .evaluate import POOLS

    if not isinstance(plan, dict):
        return ["play_check: an object with split, z, head_to_head, pool and looks (docs/tank/V10_CONTINUATION_CHECK.md)"]
    bad = []
    split = plan.get("split")
    if split not in SPLITS:
        bad.append(f"play_check.split {split!r}: one of {list(SPLITS)}; validation and test are the bar's")
    z = plan.get("z")
    if isinstance(z, bool) or not isinstance(z, (int, float)) or z < Z:
        bad.append(f"play_check.z {z!r}: at least {Z} (one-sided 5%)")
    spans = []
    names = plan_readings(plan)
    for name in names:
        r = plan.get(name)
        if not isinstance(r, dict) or not _int(r.get("first"), 0) or not _int(r.get("seeds"), 2):
            bad.append(f"play_check.{name}: {{first >= 0, seeds >= 2}}")
            continue
        if split in SPLITS and r["first"] + r["seeds"] > splits.STREAMS[split][1]:
            bad.append(f"play_check.{name}: indices {r['first']}..{r['first'] + r['seeds'] - 1} outside the {split} stream")
        spans.append((r["first"], r["first"] + r["seeds"], name))
        if name != "head_to_head":
            default_pool = "strong_anchors" if name == "strong_pool" else "calibration"
            if r.get("pool", default_pool) not in POOLS:
                bad.append(f"play_check.{name}.pool {r.get('pool')!r}: one of {sorted(POOLS)}")
    spans.sort()
    for (a0, a1, an), (b0, _, bn) in zip(spans, spans[1:]):
        if b0 < a1:
            bad.append(f"play_check: {an} and {bn} share seeds; each reading has its own")
    looks = plan.get("looks", [])
    if not isinstance(looks, list) or not all(_int(x, 1) for x in looks) or sorted(set(looks)) != looks:
        bad.append("play_check.looks: increasing iterations")
        looks = []
    if looks and not interim:
        bad.append("play_check.looks: a fine-tune is read once, at its end")
    if looks and looks[0] <= warmup:
        bad.append(f"play_check.looks: the first look ({looks[0]}) comes after the critic warm-up (1-{warmup})")
    if looks and iterations is not None and looks[-1] >= iterations:
        bad.append(f"play_check.looks: {looks[-1]} is not before the end of the run ({iterations}), which is the final look")
    fut = plan.get("futility_from")
    if fut is not None and fut not in looks:
        bad.append(f"play_check.futility_from {fut!r}: one of the looks, or leave it out")
    if "harm_z" in plan:
        hz = plan["harm_z"]
        if isinstance(hz, bool) or not isinstance(hz, (int, float)) or not isinstance(z, (int, float)) or hz < z:
            bad.append(f"play_check.harm_z {hz!r}: at least z")
        if not looks:
            bad.append("play_check.harm_z: only interim looks use it, and the plan has none")
    return bad


def arm(path: str, loadout: str = "boost", mode: str = "argmax", name: str = "") -> dict:
    return {"kind": "v10", "weights": os.path.abspath(path), "loadout": loadout, "mode": mode,
            "name": name or "v10:" + os.path.basename(path)}  # fmt: skip


def reading(plan: dict, name: str, start: dict, cand: dict, out: str, tag: str, workers: int = 0,
            match: dict | None = None) -> dict:  # fmt: skip
    """One reading of ``cand`` against ``start``.

    The start's arm is played once per run and kept in ``<out>/<name>_start.rows.jsonl``; each
    look's arm goes to ``<out>/<name>_<tag>.rows.jsonl``. Running a look again resumes both.
    """
    from .evaluate import POOLS, play_arms, summarize

    os.makedirs(out, exist_ok=True)
    r = plan[name]
    default_pool = "strong_anchors" if name == "strong_pool" else "calibration"
    if name == "head_to_head":
        field = {"start": dict(start, name="start")}
        pool = ["start"]
    else:
        field, pool = None, POOLS[r.get("pool", default_pool)]
    args = (plan["split"], r["first"], r["seeds"], pool, workers, match, None)
    ref = play_arms({"ref": start}, *args, rows=os.path.join(out, f"{name}_start.rows.jsonl"), field=field)
    got = play_arms({"cand": cand}, *args, rows=os.path.join(out, f"{name}_{tag}.rows.jsonl"), field=field)
    res = summarize({**ref["records"], **got["records"]})
    clean = all(res[k]["cand"] == 0 and res[k]["ref"] == 0 for k in COUNTS) and res["n_seeds"] == r["seeds"]
    return {"split": plan["split"], "first": r["first"], "seeds": r["seeds"],
            "opponents": "start" if field else r.get("pool", default_pool), "clean": clean,
            **{k: res[k] for k in KEEP}, "seconds": ref["seconds"] + got["seconds"],
            "resumed_records": ref["resumed"] + got["resumed"]}  # fmt: skip


def decide(plan: dict, readings: dict, final: bool, futility: bool = False) -> tuple[str, str]:
    """``continue`` or ``stop`` at an interim look, ``pass`` or ``fail`` at the final one, with the reason."""
    z = plan["z"]
    hz = z if final else plan.get("harm_z", z)
    names = [n for n in ALL_READINGS if n in readings]
    h, p = readings["head_to_head"], readings["pool"]
    unclean = [n for n in names if not readings[n]["clean"]]
    worse = [n for n in names if readings[n]["delta"] - hz * readings[n]["se"] > 0]
    no = "fail" if final else "stop"
    if unclean:
        return no, f"{unclean}: errors, faults, forfeits or missing seeds"
    if worse:
        return no, f"{worse}: significantly worse than the start (delta - {hz} se > 0)"
    if final:
        ub = h["delta"] + z * h["se"]
        if ub < 0:
            extra = ""
            if "strong_pool" in readings:
                sp = readings["strong_pool"]
                extra = f" and strong_pool lb {sp['delta'] - z * sp['se']:.4f} <= 0"
            return "pass", f"head_to_head ub {ub:.4f} < 0 and pool lb {p['delta'] - z * p['se']:.4f} <= 0{extra}"
        return "fail", f"head_to_head ub {ub:.4f} is not below 0"
    if futility and not h["delta"] < 0:
        return "stop", f"futility: head_to_head delta {h['delta']:.4f} is not below 0"
    return "continue", "no reading is worse than the start"


def look(plan: dict, start: dict, cand: dict, out: str, tag: str, final: bool, futility: bool = False, workers: int = 0,
         match: dict | None = None) -> dict:  # fmt: skip
    """Readings and the decision; the record is also written to ``<out>/look_<tag>.json``."""
    os.makedirs(out, exist_ok=True)
    readings = {name: reading(plan, name, start, cand, out, tag, workers, match) for name in plan_readings(plan)}
    decision, reason = decide(plan, readings, final, futility)
    rec = {"tag": tag, "final": final, "futility": futility, "weights": os.path.basename(cand["weights"]),
           "weights_sha256": _sha(cand["weights"]), "start_sha256": _sha(start["weights"]),
           "loadout": cand["loadout"], "mode": cand["mode"], "readings": readings, "decision": decision,
           "reason": reason}  # fmt: skip
    tmp = os.path.join(out, f"look_{tag}.json.tmp")
    with open(tmp, "w") as f:
        json.dump(rec, f, indent=1)
        f.write("\n")
    os.replace(tmp, os.path.join(out, f"look_{tag}.json"))
    return rec
