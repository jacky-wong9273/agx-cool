"""Run every check of the simulator against official material and record the outcome.

    python3 -m tank.sim.validate --out docs/tank/traces/<folder> [--fetch] [--stamp]

Writes ``sim_parity.json`` (every replay set, per set and per role), ``sim_knockouts.json`` (one
behaviour changed at a time), ``sim_exports.json`` (own-seat exports: solo replay, mutations,
respawn cells, shell order, strategy files), ``sim_tests.json`` (the unit suite) and
``sim_validation.json`` (the summary). With ``--stamp`` the summary also becomes
``tank/sim/VALIDATED.json``, which the v10 preflight requires to match the engine it is about
to train on. ``--fetch`` lets git fetch the branches that hold the official files.

A validation passes only when every official set was available and nothing differed. It is a
statement about the listed evidence, not about the unpublished official engine.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import platform
import tempfile

from . import corpus, exports, parity, stamp
from .arena import VARIANTS


def ledger_problems() -> list[str]:
    """Every rule has a status, every test it names exists, every variant is owned by exactly one rule."""
    import unittest

    with open(stamp.LEDGER) as f:
        led = json.load(f)
    names = set()

    def walk(suite):
        for t in suite:
            if isinstance(t, unittest.TestSuite):
                walk(t)
            else:
                names.add(t.id().split("tests.test_", 1)[-1])

    here = os.path.join(stamp.HERE, "tests")
    walk(unittest.defaultTestLoader.discover(here, top_level_dir=stamp.ROOT))
    bad = []
    owners: dict[str, list[str]] = {}
    seen = set()
    for r in led["rules"]:
        if r["id"] in seen:
            bad.append(f"{r['id']}: listed twice")
        seen.add(r["id"])
        if r["status"] not in led["statuses"]:
            bad.append(f"{r['id']}: unknown status {r['status']}")
        if r["status"] != "external" and not r.get("tests"):
            bad.append(f"{r['id']}: no test")
        for t in r.get("tests", []):
            if t not in names:
                bad.append(f"{r['id']}: test {t} does not exist")
        if r.get("variant"):
            owners.setdefault(r["variant"], []).append(r["id"])
        # section 13 left the official page on 2026-11-13: a rule that cites it says what the present page still states
        if ("S13" in r["rule"]) != (r.get("text_now") in led["text"]["text_now"]):
            bad.append(f"{r['id']}: text_now must be set exactly when the rule cites S13")
    for k in VARIANTS:
        if len(owners.get(k, [])) != 1:
            bad.append(f"variant {k}: owned by {owners.get(k, [])}, expected exactly one rule")
    for k in owners:
        if k not in VARIANTS:
            bad.append(f"variant {k} is not in arena.VARIANTS")
    return bad


def run(out_dir: str, fetch: bool = False, write_stamp: bool = False) -> dict:
    os.makedirs(out_dir, exist_ok=True)
    os.environ["TANK_SIM_VALIDATING"] = "1"
    failed = []
    with tempfile.TemporaryDirectory() as tmp:
        dirs = corpus.extract_all(tmp, allow_fetch=fetch)
        missing = sorted(k for k, v in dirs.items() if v is None)
        if missing:
            failed.append("replay sets not in this clone: " + ", ".join(missing))
        par = parity.run_sets(dirs, "seeded")
        parity.write(par, os.path.join(out_dir, "sim_parity.json"))
        ko = parity.knockouts([d for d in dirs.values() if d])
    t = par["totals"]
    for key, want in (("ticks_diff", 0), ("obs_rows_diff", 0), ("replays_state_exact", t.get("replays")),
                      ("replays_result_exact", t.get("replays")), ("exports_obs_exact", t.get("exports")),
                      ("export_call_ticks_exact", t.get("exports")), ("export_identity_ok", t.get("exports")),
                      ("map_from_seed_exact", t.get("seeded")),
                      ("spawn_rule_ok", t.get("seeded"))):  # fmt: skip
        if t.get(key, 0) != want:
            failed.append(f"replays: {key} = {t.get(key, 0)}, expected {want}")
    if t.get("supply_star_diff") or t.get("supply_crate_diff"):
        failed.append("replays: supply placement differs")

    exp = exports.run()
    exp["mutations"] = exports.mutations()
    exp["respawns"] = exports.respawns()
    exp["shell_order"] = exports.shell_order()
    exp["policies"] = exports.policies()
    et = exp["totals"]
    if not et.get("exports"):
        failed.append("no export-only set is in this clone")
    if len([s for s in exp["sources"] if s["files"]]) != len(exp["sources"]):
        failed.append("export sets not in this clone: " + ", ".join(s["date"] for s in exp["sources"] if not s["files"]))
    if et.get("solo.unexplained", 0) or et.get("exports_without_format_fault") != et.get("exports"):
        failed.append("exports: unexplained solo rows or format faults")
    if et.get("map_from_seed") != et.get("exports") or et.get("spawn_rule") != et.get("exports"):
        failed.append("exports: a map or spawn does not follow from the seed")
    silent = [k for k, v in exp["mutations"].items() if not v["unexplained"] and k not in ("MAX_BOUNCES=3", "BOMB_COOLDOWN=41")]
    if silent:
        failed.append(f"exports: wrong constants not noticed: {silent}")
    rt = exp["respawns"]["totals"]
    if rt.get("off_spawn.agrees.xy", 0) != rt.get("off_spawn_cell", 0):
        failed.append("exports: a respawn away from the spawn cell is not where the search puts it")
    st = exp["shell_order"]["totals"]
    if st.get("pairs_out_of_order.double_unrounded", 0) or st.get("exact_ties.double_unrounded.contradicts", 0):
        failed.append("exports: shell list order differs from the engine key")
    pt = exp["policies"]["totals"]
    if pt.get("node_equal") != pt.get("rows") or (exp["policies"]["quickjs"] and pt.get("quickjs_equal") != pt.get("rows")):
        failed.append("exports: a strategy file does not return the recorded packets")
    rows = exp.pop("exports")
    with open(os.path.join(out_dir, "sim_exports.json"), "w") as f:
        f.write(json.dumps(exp, indent=1)[:-2] + ',\n "exports": [\n  ' + ",\n  ".join(json.dumps(r) for r in rows) + "\n ]\n}\n")

    # the respawn order is settled by an export, not by a replay: say so next to the replay result
    for k in VARIANTS["respawn_order"][1:]:
        row = ko["runs"][f"respawn_order={k}"]
        row["distinguished_by_exports"] = rt.get(f"off_spawn.differs.{k}", 0) > 0
    ko["not_distinguished"] = sorted(k for k, v in ko["runs"].items() if k != "default" and not v["distinguished_by_corpus"]
                                     and not v.get("distinguished_by_exports"))  # fmt: skip
    with open(os.path.join(out_dir, "sim_knockouts.json"), "w") as f:
        json.dump(ko, f, indent=1, sort_keys=True)
        f.write("\n")

    led = ledger_problems()
    failed += ["ledger: " + p for p in led]

    from .tests import run as test_run

    tests = test_run.run(os.path.join(stamp.HERE, "tests"), stamp.ROOT)
    with open(os.path.join(out_dir, "sim_tests.json"), "w") as f:
        json.dump(tests, f, indent=1)
        f.write("\n")
    # the two stamp tests compare against the file this run is about to write; every other test must run
    skipped = [r["test"] for r in tests["results"] if r["outcome"] == "skip" and not r["test"].startswith("test_stamp.Stamp.")]
    if not tests["ok"] or skipped:
        failed.append(f"unit suite: {tests['counts']}" + (f", skipped {skipped}" if skipped else ""))

    with open(stamp.LEDGER) as f:
        ledger = json.load(f)
    by_status: dict[str, int] = {}
    for r in ledger["rules"]:
        by_status[r["status"]] = by_status.get(r["status"], 0) + 1
    summary = {
        "kind": "tank.sim validation",
        "claim": "The listed official material is reproduced by this engine. Not a claim about the unpublished official engine.",
        "validated_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "engine_sha256": stamp.engine_sha(), "engine_files": list(stamp.ENGINE_FILES),
        "python": platform.python_version(), "node": stamp.node_version(),
        "passed": not failed, "failed": failed,
        "replays": {"sets": {k: {"role": v["role"], "date": v["date"], **({"missing": v["missing"]} if "missing" in v else
                                 {x: v["totals"].get(x, 0) for x in ("replays", "ticks", "ticks_diff", "exports", "obs_rows", "obs_rows_diff")})}
                             for k, v in par["sets"].items()},
                    "by_role": {role: {x: v.get(x, 0) for x in ("replays", "ticks", "ticks_diff", "replays_result_exact", "exports", "obs_rows",
                                                               "obs_rows_diff", "supply_star_ok", "supply_crate_ok")}
                                for role, v in par["by_role"].items()},
                    "versions": "simulation_version rsi-tank-3.0, rules_version rsi-tank-3.1 on every replay"},
        "knockouts": {"alternatives": len(ko["runs"]) - 1, "not_distinguished": ko["not_distinguished"]},
        "exports": {"export_only": et.get("exports", 0), "observations": et.get("observations", 0),
                    "solo_equal": et.get("solo.equal", 0), "solo_differs_after_outside_event": et.get("solo.differs_after_outside_event", 0),
                    "solo_unexplained": et.get("solo.unexplained", 0), "respawns": rt, "shell_order": st, "strategy_files": pt},
        "ledger": {"rules": len(ledger["rules"]), "by_status": dict(sorted(by_status.items())), "problems": led,
                   "cite_withdrawn_section_13": {k: sum(r.get("text_now") == k for r in ledger["rules"]) for k in ledger["text"]["text_now"]}},
        "tests": {"tests": tests["tests"], **tests["counts"]},
        "reference_games": stamp.reference_games(),
    }  # fmt: skip
    with open(os.path.join(out_dir, "sim_validation.json"), "w") as f:
        json.dump(summary, f, indent=1)
        f.write("\n")
    if write_stamp:
        with open(stamp.STAMP, "w") as f:
            json.dump(summary, f, indent=1)
            f.write("\n")
    return summary


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, help="directory for the reports")
    ap.add_argument("--fetch", action="store_true", help="git fetch the branches that hold the official files when they are absent")
    ap.add_argument("--stamp", action="store_true", help="also write tank/sim/VALIDATED.json")
    args = ap.parse_args()
    s = run(args.out, args.fetch, args.stamp)
    print(json.dumps({k: s[k] for k in ("passed", "failed", "engine_sha256", "replays", "knockouts", "ledger", "tests")}, indent=1))
    raise SystemExit(0 if s["passed"] else 1)


if __name__ == "__main__":
    main()
