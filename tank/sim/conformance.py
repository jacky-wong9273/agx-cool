"""Section 11 of the official text: the two example strategies and their measured table.

The official run used "the built-in controller, rusher and sniper strategies" in seats 1-3
and seeds 17, 29, 43. The text publishes the two examples but neither the built-in
strategies nor the per-seat random stream. This script runs the examples (cut verbatim from
the stored copy of the text) against the three sample strategies in ``tank/baselines`` and
reports how the outcome compares with the published table. It is a check of the interface
and of what can be reproduced, not a parity proof: see ``reproducible`` in the output.

    python3 -m tank.sim.conformance --out report.json
"""

from __future__ import annotations

import argparse
import json
import os
import re

from .jshost import JsHost, JsPolicy
from .match import Match

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DOC = os.path.join(ROOT, "docs", "tank", "official", "tank.en.md")
BASELINES = os.path.join(ROOT, "tank", "baselines")

# Example, seed -> (ticks, one-based rank, rejected commands of the example seat)
PUBLISHED = {
    ("Minimal", 17): (1200, 2, 0),
    ("Minimal", 29): (1200, 4, 3),
    ("Minimal", 43): (1200, 2, 1),
    ("Rule tree", 17): (1200, 2, 0),
    ("Rule tree", 29): (1200, 4, 3),
    ("Rule tree", 43): (1200, 2, 1),
}


def example_sources(doc: str = DOC) -> dict[str, str]:
    text = open(doc, encoding="utf-8").read()
    sec = text[text.index('<a id="example"></a>'):text.index('<a id="submission"></a>')]
    blocks = re.findall(r"```js\n(.*?)```", sec, flags=re.S)
    if len(blocks) != 2:
        raise RuntimeError(f"expected two js examples in section 11, found {len(blocks)}")
    return {"Minimal": blocks[0], "Rule tree": blocks[1]}


def run(random_seeds=(0, 1, 2)) -> dict:
    sources = example_sources()
    rows = []
    with JsHost() as host:
        for (name, seed), (ticks, rank, rejected) in PUBLISHED.items():
            for rs in random_seeds:
                pol = [JsPolicy(host, "s0", source=sources[name], seed=rs)]
                for i, b in enumerate(("controller", "rusher", "sniper"), start=1):
                    pol.append(JsPolicy(host, f"s{i}", file=os.path.join(BASELINES, b + ".js"), seed=rs * 4 + i))
                m = Match(seed, pol, record=True)
                res = m.run()
                rej = sum(1 for _, e in m.arena.log if e["type"] == "rejected" and e["seat"] == 0)
                rows.append({
                    "example": name, "seed": seed, "random_seed": rs,
                    "ticks": res["ticks"], "rank": res["ranks"][0] + 1, "rejected": rej,
                    "faults": res["faults"], "errors": len(res["errors"]),
                    "published": {"ticks": ticks, "rank": rank, "rejected": rejected},
                    "equal": (res["ticks"], res["ranks"][0] + 1, rej) == (ticks, rank, rejected),
                })  # fmt: skip
    per_case = {}
    for r in rows:
        per_case.setdefault(f"{r['example']}/{r['seed']}", []).append(r["equal"])
    return {
        "what": "official section 11 examples in seat 0 against tank/baselines controller, rusher, sniper",
        "random_seeds": list(random_seeds),
        "interface_ok": all(r["faults"] == [0, 0, 0, 0] and r["errors"] == 0 for r in rows),
        "cases_equal_for_every_random_seed": sum(all(v) for v in per_case.values()),
        "cases_equal_for_some_random_seed": sum(any(v) for v in per_case.values()),
        "cases": len(per_case),
        "outcome_depends_on_random_seed": any(len({(r["ticks"], r["rank"], r["rejected"]) for r in rows if (r["example"], r["seed"]) == k}) > 1 for k in PUBLISHED),
        "reproducible": False,
        "why_not": "the built-in strategies of the official local engine and their random stream are not published; "
                   "tank/baselines are sample strategies that call Math.random",
        "rows": rows,
    }  # fmt: skip


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    args = ap.parse_args()
    rep = run()
    if args.out:
        with open(args.out, "w") as f:
            json.dump(rep, f, indent=1)
            f.write("\n")
    print(json.dumps({k: v for k, v in rep.items() if k != "rows"}))
    for r in rep["rows"]:
        print(r["example"], r["seed"], r["random_seed"], r["ticks"], r["rank"], r["rejected"], r["published"], r["equal"])


if __name__ == "__main__":
    main()
