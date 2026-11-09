r"""W2: motif ablation loop (PLAN_v11_A_hybrid.md §4.5).

NOT RUN in this PR. W2 selects weights by match results, which is tuning; it
needs Jacky's yes and runs on Jacky's node (w2.sbatch). No gradient step.

Greedy forward over the W1 draft, in sheet order (M9 stays off):
  base = W0 (Delta == 0). For each motif m: cand = kept + [m], compiled by
  motifs.compile_motifs. Both play the G2 MAIN panels on the development seeds
  (identical deals, same seat). Keep m iff the paired composite mbb >= 0 and no
  panel's paired mbb < -1 SE. Then the kept set is confirmed on a FRESH seed base
  that no motif was authored or selected against: paired vs W0 and vs v10 LIVE,
  with the G2 verdict.

Writes under --out (never weights/): w2_log.json (every step, every panel) and
w2_kept.json (residual format, trained=false, with the motif sheet and unit
counts that train_w3.py freezes). Registration in weights/MANIFEST.json is a
separate reviewed commit.

    python3 w2_ablate.py check
    python3 w2_ablate.py run --approved-w2 --fresh-seed SEED --out OUT [--deals 3000 --dev-seed 7700 --workers 4]

Windows (Anaconda, from the repo root). spawn still starts a child when
--workers is 1, and that child used to die on bootstrap.HERE. win32 and any
spawn start method now run in-process (_Serial.map). Pass --workers 1;
a larger value does not add processes. Linux fork and forkserver still use
ProcessPoolExecutor with --workers N. Fresh seed 15000 is just outside the
development span 7700..14699. Needs numpy and node >= 18.

    python poker\v11a\w2_ablate.py run --approved-w2 --deals 3000 --dev-seed 7700 --fresh-seed 15000 --workers 1 --out %USERPROFILE%\v11a_out\w2_manual

PowerShell: the same command with --out "$env:USERPROFILE\v11a_out\w2_manual".
See docs/poker/W2_WINDOWS.md.
"""
import argparse
import hashlib
import json
import multiprocessing
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import bootstrap  # noqa: F401
import h0
import motifs
import residual
from bots import Bot
from policy import PlanA

ORDER = [m["id"] for m in motifs.W1_DRAFT]
_SPAN = 1000 * len(h0.MAIN_PANELS)


def build(ids):
    sel = [m for m in motifs.W1_DRAFT if m["id"] in set(ids)]
    w, info = motifs.compile_motifs(sel)
    return w, info, sel


def weights_text(ids, stage="W2_kept"):
    w, info, sel = build(ids)
    return residual.dump(w, stage, False,
                         "W2 kept motif set (greedy ablation on development seeds). Authored and selected, not fitted.",
                         extra={"motifs": motifs.sheet(sel), "off": motifs.OFF, "units": info, "kept": list(ids)})


def bot_for(ids):
    txt = weights_text(ids)
    w = residual.parse(json.loads(txt))
    tag = "planA_py:W2[%s]" % ",".join(ids)
    pol = PlanA(w, {"stage": tag, "trained": False}, name=tag)
    return Bot(tag, pol.act, pol.decide, hashlib.sha256(txt.encode()).hexdigest(),
               "Plan A python reference with motifs %s" % (list(ids),))


def _panel_rows(args):
    spec, panel, n_deals, seed = args
    reg = h0.Registry()
    try:
        bot = bot_for(spec[1]) if spec[0] == "motifs" else reg.get(spec[1])
        idx = h0.MAIN_PANELS.index(panel)
        s = seed + 1000 * idx
        rows = h0.run_deals(bot, h0.opp_bots(reg, panel), h0.make_deals(panel, n_deals, s))
        for r in rows:
            r.pop("paths", None)
        return panel, {"seed": s, "rows": rows}, bot.sha256
    finally:
        reg.close()


class _Serial:
    """In-process stand-in for ProcessPoolExecutor. Implements map()."""

    def __init__(self, max_workers=1):
        self.max_workers = max_workers

    def map(self, fn, *iterables, timeout=None, chunksize=1):
        return map(fn, *iterables)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False


def _serial_for(platform, start_method):
    """win32 and spawn do not use ProcessPool. fork and forkserver do."""
    return platform == "win32" or start_method == "spawn"


def _start_method():
    method = multiprocessing.get_start_method(allow_none=True)
    if method is None:
        method = multiprocessing.get_start_method()
    return method


def _pool(workers):
    method = _start_method()
    serial = _serial_for(sys.platform, method)
    info = {"kind": "serial" if serial else "process", "start_method": method, "platform": sys.platform,
            "workers_requested": int(workers), "workers_used": 1 if serial else int(workers)}
    if serial:
        return _Serial(1), info
    return ProcessPoolExecutor(max_workers=workers), info


def rows_doc(pool, spec, n_deals, seed):
    jobs = [(spec, p, n_deals, seed) for p in h0.MAIN_PANELS]
    doc = {"bot": "%s:%s" % spec if spec[0] != "motifs" else "W2[%s]" % ",".join(spec[1]),
           "n_deals": n_deals, "seed": seed, "panels": {}}
    for panel, part, sha in pool.map(_panel_rows, jobs):
        doc["panels"][panel] = part
        doc["sha256"] = sha
    return doc


def _summ(m):
    return {"composite": m["composite"], "g2": m["g2"],
            "panels": {p: v["paired"] for p, v in m["panels"].items()},
            "premium_first_action_folds": sum(v["cand"]["premium_first_action_folds"] for v in m["panels"].values()),
            "faults": sum(v["cand"]["faults"] for v in m["panels"].values())}


def keep_rule(m):
    comp = m["composite"]["mbb"] >= 0.0
    worst = all(v["paired"]["mbb"] >= -v["paired"]["se"] for v in m["panels"].values())
    return comp and worst, {"composite_ge_0": comp, "no_panel_below_minus_1se": worst}


def run(n_deals, dev_seed, fresh_seed, out, workers):
    if abs(fresh_seed - dev_seed) < _SPAN:
        raise SystemExit("refused: fresh seed base %d overlaps the development seeds %d..%d"
                         % (fresh_seed, dev_seed, dev_seed + _SPAN - 1))
    t0 = time.time()
    pool, pool_info = _pool(workers)
    log = {"order": ORDER, "off": motifs.OFF, "n_deals": n_deals, "dev_seed": dev_seed, "fresh_seed": fresh_seed,
           "rule": "keep iff paired composite >= 0 and no panel < -1 SE (vs current kept set, dev seeds)",
           "pool": pool_info, "steps": []}
    print("W2 pool: %s start_method=%s platform=%s workers_used=%d requested=%d" % (
        pool_info["kind"], pool_info["start_method"], pool_info["platform"],
        pool_info["workers_used"], pool_info["workers_requested"]), file=sys.stderr)
    kept = []
    with pool:
        base = rows_doc(pool, ("motifs", tuple()), n_deals, dev_seed)
        for mid in ORDER:
            cand_ids = tuple(kept + [mid])
            cand = rows_doc(pool, ("motifs", cand_ids), n_deals, dev_seed)
            m = h0.merge(cand, base)
            ok, why = keep_rule(m)
            log["steps"].append({"motif": mid, "kept": ok, "why": why, "vs": list(kept), **_summ(m)})
            if ok:
                kept.append(mid)
                base = cand
            with open(os.path.join(out, "w2_log.json"), "w") as fh:
                json.dump(log, fh, indent=1, default=str)
        final = ("motifs", tuple(kept))
        fr_c = rows_doc(pool, final, n_deals, fresh_seed)
        fr_w0 = rows_doc(pool, ("motifs", tuple()), n_deals, fresh_seed)
        fr_v10 = rows_doc(pool, ("bot", "v10"), n_deals, fresh_seed)
    log["kept"] = kept
    log["fresh"] = {"vs_W0": _summ(h0.merge(fr_c, fr_w0)), "vs_v10": _summ(h0.merge(fr_c, fr_v10))}
    log["seconds"] = round(time.time() - t0, 1)
    txt = weights_text(kept)
    with open(os.path.join(out, "w2_kept.json"), "w") as fh:
        fh.write(txt)
    log["weights"] = {"path": os.path.join(out, "w2_kept.json"), "sha256": hashlib.sha256(txt.encode()).hexdigest()}
    with open(os.path.join(out, "w2_log.json"), "w") as fh:
        json.dump(log, fh, indent=1, default=str)
    return log


def check():
    """Compile every prefix set in ORDER and every single motif; no match is played."""
    from test_rules import fuzz_views
    views = fuzz_views(200, seed=41)
    out = {"order": ORDER, "sets": []}
    for i in range(len(ORDER) + 1):
        for ids in ({tuple(ORDER[:i])} | ({(ORDER[i - 1],)} if i else set())):
            w, info, _ = build(ids)
            assert residual.count_params(w) == residual.N_PARAMS
            bot = bot_for(ids)
            for v in views:
                bot.act(v)
            out["sets"].append({"ids": list(ids), "l1": info["l1_units"], "l2": info["l2_units"]})
    full = build(ORDER)[0]
    w1, _ = residual.load_weights(os.path.join(residual.WEIGHTS_DIR, "w1_draft.json"))
    assert all((full[k] == w1[k]).all() for k in residual._KEYS), "full ORDER set != committed w1_draft.json"
    out["full_set_equals_w1_draft"] = True
    out["matches_played"] = 0
    assert _serial_for("win32", "spawn") and _serial_for("win32", "fork")
    assert _serial_for("linux", "spawn") and _serial_for("darwin", "spawn")
    assert not _serial_for("linux", "fork") and not _serial_for("linux", "forkserver")
    assert list(_Serial(4).map(lambda n: n + 1, [1, 2, 3])) == [2, 3, 4]
    out["pool_policy"] = {"serial_when": "win32 or start method spawn",
                          "process_when": "fork or forkserver", "serial_map": True}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("check", "run"))
    ap.add_argument("--approved-w2", action="store_true", help="required for run: Jacky's yes for W2 (tuning)")
    ap.add_argument("--deals", type=int, default=3000)
    ap.add_argument("--dev-seed", type=int, default=7700)
    ap.add_argument("--fresh-seed", type=int, default=None)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    if a.cmd == "check":
        res = check()
    else:
        if not a.approved_w2:
            raise SystemExit("refused: W2 selects weights by match results (tuning) and needs Jacky's yes "
                             "(--approved-w2)")
        if a.fresh_seed is None or not a.out:
            raise SystemExit("--fresh-seed and --out are required")
        if os.path.realpath(a.out).startswith(os.path.realpath(residual.WEIGHTS_DIR)):
            raise SystemExit("refused: --out must not be weights/ (registration is a reviewed step)")
        os.makedirs(a.out, exist_ok=True)
        res = run(a.deals, a.dev_seed, a.fresh_seed, a.out, a.workers)
    print(json.dumps(res, indent=1, default=str))
    return res


if __name__ == "__main__":
    main(sys.argv[1:])
