"""Run the simulator tests and write a machine-readable report.

    python3 -m tank.sim.tests.run --out docs/tank/traces/<folder>/sim_tests.json
"""

import argparse
import json
import os
import sys
import time
import unittest


class Recorder(unittest.TextTestResult):
    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.rows = []

    def addSuccess(self, test):
        super().addSuccess(test)
        self.rows.append((test.id(), "pass", ""))

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.rows.append((test.id(), "fail", self.failures[-1][1].strip().splitlines()[-1]))

    def addError(self, test, err):
        super().addError(test, err)
        self.rows.append((test.id(), "error", self.errors[-1][1].strip().splitlines()[-1]))

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self.rows.append((test.id(), "skip", reason))


def run(start: str, top: str) -> dict:
    suite = unittest.defaultTestLoader.discover(start, top_level_dir=top)
    t0 = time.time()
    res = unittest.TextTestRunner(resultclass=Recorder, verbosity=0, stream=sys.stderr).run(suite)
    counts = {k: sum(1 for r in res.rows if r[1] == k) for k in ("pass", "fail", "error", "skip")}
    return {
        "suite": os.path.relpath(start, top),
        "python": sys.version.split()[0],
        "seconds": round(time.time() - t0, 2),
        "tests": res.testsRun,
        "counts": counts,
        "ok": res.wasSuccessful(),
        "results": [{"test": t.split("tests.", 1)[-1], "outcome": o, **({"detail": d} if d else {})} for t, o, d in sorted(res.rows)],
    }


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    top = os.path.dirname(os.path.dirname(os.path.dirname(here)))
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--suite", default=here)
    args = ap.parse_args()
    rep = run(os.path.abspath(args.suite), top)
    if args.out:
        with open(args.out, "w") as f:
            json.dump(rep, f, indent=1)
            f.write("\n")
    print(json.dumps({k: v for k, v in rep.items() if k != "results"}))
    sys.exit(0 if rep["ok"] else 1)


if __name__ == "__main__":
    main()
