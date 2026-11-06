"""Run every Plan A correctness gate; exit 1 on any failure.

    python3 run_tests.py [--full] [--write]

--full   U1 fuzz on 10^6 views (default 20,000); U7/G0 parity on 80,000 fuzz + 718 + recorded views.
--write  also write docs/poker/traces/2026-11-06_planA_impl/test_results.json.

Suites: test_rules (R0-R6, U1-U6, U9), test_export (U7/U8, G0 on JS), test_evidence
(archive integrity, corrected counts, exact-bytes replay, provenance, pathology),
train_w3 check and w2_ablate check (no optimizer step, no match), boundaries.
No suite fits, tunes or selects weights.
"""
import hashlib
import io
import json
import os
import subprocess
import sys
import time
import traceback
from contextlib import redirect_stdout

import bootstrap

LIVE_POKER_SHA = "9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc"
BASE_REF = "origin/train/poker-v11"
OUT = os.path.join(bootstrap.REPO, "docs", "poker", "traces", "2026-11-06_planA_impl", "test_results.json")


def _git(*args):
    return subprocess.run(["git", "-C", bootstrap.REPO] + list(args), capture_output=True, text=True, check=True).stdout


def boundaries():
    with open(os.path.join(bootstrap.REPO, "poker", "runscript.js"), "rb") as fh:
        live = hashlib.sha256(fh.read()).hexdigest()
    assert live == LIVE_POKER_SHA, live
    changed = set(_git("diff", "--name-only", BASE_REF).split())
    changed |= {l[3:] for l in _git("status", "--porcelain", "--untracked-files=all").splitlines()}
    bad = sorted(p for p in changed if p.startswith("tank/") or p in ("poker/runscript.js", "tank/runscript.js")
                 or "/deploy" in p or p.startswith("scripts/"))
    assert not bad, bad
    return {"poker_runscript_sha256": live, "base": BASE_REF, "changed_paths": len(changed),
            "tank_or_live_or_deploy_touched": []}


def _suite(mod, argv):
    m = __import__(mod)
    return m.main(argv)


def main(argv):
    full = "--full" in argv
    suites = [
        ("test_rules", lambda: _suite("test_rules", ["--full"] if full else [])),
        ("test_export", lambda: _suite("test_export", ["--n", "80000"] if full else [])),  # G0 >= 10^5 views
        ("test_evidence", lambda: _suite("test_evidence", [])),
        ("train_w3_check", lambda: __import__("train_w3").phase_check()),
        ("w2_ablate_check", lambda: __import__("w2_ablate").check()),
        ("boundaries", boundaries),
    ]
    res, ok = {}, True
    for name, fn in suites:
        t0 = time.time()
        buf = io.StringIO()
        try:
            with redirect_stdout(buf):
                out = fn()
            res[name] = {"pass": True, "seconds": round(time.time() - t0, 1), "result": out}
        except BaseException as e:  # SystemExit from a refused path is a failure too
            ok = False
            res[name] = {"pass": False, "seconds": round(time.time() - t0, 1), "error": repr(e)[:2000],
                         "trace": traceback.format_exc()[-4000:]}
        print("%s %s (%.1fs)" % ("PASS" if res[name]["pass"] else "FAIL", name, res[name]["seconds"]), flush=True)
    doc = {"all_pass": ok, "full_fuzz": full, "head": _git("rev-parse", "HEAD").strip(),
           "dirty": bool(_git("status", "--porcelain").strip()), "suites": res}
    if "--write" in argv:
        with open(OUT, "w") as fh:
            json.dump(doc, fh, indent=1, sort_keys=True, default=str)
            fh.write("\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
