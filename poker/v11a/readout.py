"""Regenerate every Plan A offline readout from committed code; write data + provenance manifest.

Evaluation only: fixed policies are played or replayed. Nothing is fitted, tuned or selected.

    python3 readout.py [--workers 4]

Writes docs/poker/traces/2026-11-06_planA_impl/:
  replay_summary.json, replay_{v10,testv3}_decisions.jsonl.gz   (replay.py)
  h0/smoke_*.json        G1 B6 smoke (seeds 9102..9142, 240 hands, 5 x H1-v7)
  h0/g2_*.json           G2 panels (3,000 deals per panel, dev seed 7700), paired vs v10 LIVE
  h0/attr_*.json         paired mbb split by the reference's hand class
  h0/rows/*.json.gz      per-hand rows (C0 omitted when identical to v10; its sha is recorded)
  h0/calibrate*.json, h0/selfzero.json, h0/field_agreement_main_v10.json
  h0/READOUT_MANIFEST.json   commands, seeds, bot sha256s, code commit, file sha256s
"""
import argparse
import glob
import gzip
import hashlib
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import bootstrap

HERE = bootstrap.HERE
IMPL = os.path.join(bootstrap.REPO, "docs", "poker", "traces", "2026-11-06_planA_impl")
OUT = os.path.join(IMPL, "h0")
ROWS = os.path.join(OUT, "rows")
SEED, DEALS = 7700, 3000
BOTS = ["v10", "planA_js:w0_identity.json", "planA_js:w1_draft.json", "h1v7", "C0:v10", "C1:v10", "C1x:v10"]
PROBE = {"v10": "reference (MAIN v10 LIVE bytes)", "planA_js:w0_identity.json": "C2 = W0 (H1-v7')",
         "planA_js:w1_draft.json": "W1 draft (untrained, unablated)", "h1v7": "C3 (H1-v7 unprojected)",
         "C0:v10": "C0 (v10 + premium floor)", "C1:v10": "C1 (v10 snapped to menu + jam floor)",
         "C1x:v10": "C1' (C1 + 2x-pot bucket)"}
SMOKES = [("smoke_w0", "planA_js:w0_identity.json", "v10", True),
          ("smoke_w1_vs_v10", "planA_js:w1_draft.json", "v10", True),
          ("smoke_w1_vs_c2", "planA_js:w1_draft.json", "planA_js:w0_identity.json", False),
          ("smoke_c3", "h1v7", "v10", False), ("smoke_c0", "C0:v10", "v10", False),
          ("smoke_c1", "C1:v10", "v10", False), ("smoke_c1x", "C1x:v10", "v10", False)]
ATTR = [("C1:v10", "v10"), ("C1x:v10", "v10"), ("planA_js:w0_identity.json", "h1v7"),
        ("planA_js:w0_identity.json", "v10"), ("planA_js:w1_draft.json", "planA_js:w0_identity.json")]


def tag(spec):
    return spec.replace(":", "_").replace(".json", "").replace(".", "_")


def sha(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def content_sha(path):
    with (gzip.open(path, "rb") if path.endswith(".gz") else open(path, "rb")) as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def git(*a):
    return subprocess.run(["git", "-C", bootstrap.REPO] + list(a), capture_output=True, text=True, check=True).stdout.strip()


def h0(args, log):
    t0 = time.time()
    p = subprocess.run([sys.executable, os.path.join(HERE, "h0.py")] + args, cwd=HERE, capture_output=True, text=True)
    log.append({"argv": ["python3", "poker/v11a/h0.py"] + args, "exit": p.returncode,
                "seconds": round(time.time() - t0, 1)})
    if p.returncode != 0:
        raise SystemExit("h0 %s failed:\n%s" % (args, p.stderr[-3000:]))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args(argv)
    os.makedirs(ROWS, exist_ok=True)
    tmp = os.path.join("/tmp", "v11a_readout")
    os.makedirs(tmp, exist_ok=True)
    head, dirty = git("rev-parse", "HEAD"), git("status", "--porcelain", "--untracked-files=no", "--", "poker")
    t0 = time.time()
    log = []
    rows = {b: os.path.join(tmp if b == "C0:v10" else ROWS, "rows_%s.json.gz" % tag(b)) for b in BOTS}
    jobs = [["panelrows", "--cand", b, "--deals", str(DEALS), "--seed", str(SEED), "--out", rows[b]] for b in BOTS]
    for name, cand, ref, trace in SMOKES:
        jobs.append(["smoke", "--cand", cand, "--ref", ref, "--out", os.path.join(OUT, name + ".json")]
                    + (["--trace"] if trace else []))
    jobs += [["calibrate", "--out", os.path.join(OUT, "calibrate104.json")],
             ["calibrate580", "--deals", "3000", "--out", os.path.join(OUT, "calibrate580.json")],
             ["selfzero", "--out", os.path.join(OUT, "selfzero.json")]]
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        list(ex.map(lambda j: h0(j, log), jobs))
    for b in BOTS[1:]:
        h0(["merge", "--rows", rows[b], rows["v10"], "--out", os.path.join(OUT, "g2_%s.json" % tag(b))], log)
    for c, r in ATTR:
        h0(["attribute", "--rows", rows[c], rows[r], "--out",
            os.path.join(OUT, "attr_%s__vs__%s.json" % (tag(c), tag(r)))], log)
    t1 = time.time()
    p = subprocess.run([sys.executable, os.path.join(HERE, "replay.py")], cwd=HERE, capture_output=True, text=True)
    log.append({"argv": ["python3", "poker/v11a/replay.py"], "exit": p.returncode, "seconds": round(time.time() - t1, 1)})
    if p.returncode != 0:
        raise SystemExit("replay.py failed:\n%s" % p.stderr[-3000:])
    import residual
    import train_w3
    fa = {}
    for name in ("w0_identity.json", "w1_draft.json"):
        w, meta = residual.load_fixture(os.path.join(residual.WEIGHTS_DIR, name))
        fa[meta["stage"]] = {"weights_sha256": meta["sha256"], **train_w3.field_agreement(w)}
    fa["note"] = ("Untrained builds vs v10 LIVE's recorded MAIN decisions, v10 actions projected onto A(view) "
                  "(premium fold -> check/call, jam above SPR 3 -> nearest bucket). Eval only; no fit.")
    with open(os.path.join(OUT, "field_agreement_main_v10.json"), "w") as fh:
        json.dump(fa, fh, indent=1, sort_keys=True)
        fh.write("\n")
    c0_same = None
    with gzip.open(rows["C0:v10"], "rt") as f1, gzip.open(rows["v10"], "rt") as f2:
        c0_same = json.load(f1)["panels"] == json.load(f2)["panels"]
    if not c0_same:
        dst = os.path.join(ROWS, os.path.basename(rows["C0:v10"]))
        os.replace(rows["C0:v10"], dst)
        rows["C0:v10"] = dst
    bots = {}
    for f in glob.glob(os.path.join(OUT, "*.json")):
        with open(f) as fh:
            d = json.load(fh)
        for k, v in (d.get("bots") or {}).items():
            bots[k] = v
    src = {os.path.basename(f): sha(f) for f in sorted(glob.glob(os.path.join(HERE, "*.py")) +
                                                       glob.glob(os.path.join(HERE, "*.js")) +
                                                       glob.glob(os.path.join(HERE, "weights", "*.json")) +
                                                       glob.glob(os.path.join(HERE, "exports", "*.js")) +
                                                       glob.glob(os.path.join(HERE, "vendor", "*.js")))}
    files = {}
    for f in sorted(glob.glob(os.path.join(IMPL, "*")) + glob.glob(os.path.join(OUT, "*")) +
                    glob.glob(os.path.join(ROWS, "*"))):
        if os.path.isfile(f) and not f.endswith("READOUT_MANIFEST.json") and not f.endswith("test_results.json"):
            files[os.path.relpath(f, bootstrap.REPO)] = {"sha256": sha(f), "bytes": os.path.getsize(f),
                                                         "content_sha256": content_sha(f)}
    man = {
        "what": "Plan A offline readout: evaluation of fixed policies only (no fit, no tuning, no selection)",
        "code_commit": head, "poker_tree_dirty_at_run": bool(dirty), "seconds": round(time.time() - t0, 1),
        "g2": {"deals_per_panel": DEALS, "seed_base": SEED, "panel_seed": "seed_base + 1000 * panel index",
               "panels": ["h1v7x5", "v8x5", "v9x5", "v10x5", "esc5x5", "mixed5", "base5"], "rotations": 6,
               "seed_role": "development seeds; no motif was authored or selected against them; "
                            "a fresh seed set decides G2 (PLAN §5.4)"},
        "g1": {"seeds": [9102, 9112, 9122, 9132, 9142], "hands_per_seed": 240, "opponents": "5 x H1-v7",
               "deal_derivation": "seq_mod6 (#104, reproduced exactly)"},
        "probes": PROBE,
        "c0_rows_identical_to_v10": c0_same,
        "c0_rows_content_sha256": content_sha(rows["C0:v10"]),
        "bots": bots, "source_sha256": src, "commands": log, "files": files,
        "unverified": ["war counter definitions (abs5k, huge10, allin_our, war2): soft-watch tool not in git",
                       "fat_dom (core-job mean positive): needs live jobs, not computable offline"],
    }
    with open(os.path.join(OUT, "READOUT_MANIFEST.json"), "w") as fh:
        json.dump(man, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print(json.dumps({"out": os.path.relpath(OUT, bootstrap.REPO), "files": len(files), "seconds": man["seconds"],
                      "c0_rows_identical_to_v10": c0_same}))


if __name__ == "__main__":
    main(sys.argv[1:])
