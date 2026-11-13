"""Dimensions shared by ``agent.js`` and the Python side.

``agent.js`` is the source. ``spec.json`` is a copy so that the learner can build its
networks without starting Node; ``tests/test_frontend.py`` asserts the two agree.

    python3 -m tank.v10.spec --write     # refresh spec.json from agent.js
"""

from __future__ import annotations

import argparse
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
AGENT_JS = os.path.join(HERE, "agent.js")
SPEC_JSON = os.path.join(HERE, "spec.json")


def from_js() -> dict:
    from tank.sim.jshost import JsHost

    with JsHost() as host:
        host.load("spec", file=AGENT_JS)
        return host.call("spec", "v10_spec")


def load() -> dict:
    with open(SPEC_JSON) as f:
        return json.load(f)


class Layout:
    """Column offsets of one trace record (see ``record`` in agent.js)."""

    def __init__(self, spec: dict):
        self.spec = spec
        a, d, f = spec["maxActive"], spec["dense"], spec["optF"]
        self.active = slice(2, 2 + a)
        self.dense = slice(2 + a, 2 + a + d)
        self.n_hull = 2 + a + d
        self.hull = slice(self.n_hull + 1, self.n_hull + 1 + spec["hullMax"] * f)
        self.n_tur = self.hull.stop
        self.tur = slice(self.n_tur + 1, self.n_tur + 1 + spec["turMax"] * f)
        self.tail = self.tur.stop  # aH, aT, skillLegal, skill, bombLegal, bomb, logp
        assert self.tail + 7 == spec["rec"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    spec = from_js()
    if args.write:
        with open(SPEC_JSON, "w") as f:
            json.dump(spec, f, indent=1)
            f.write("\n")
    print(json.dumps({k: v for k, v in spec.items() if k != "layout"}))


if __name__ == "__main__":
    main()
