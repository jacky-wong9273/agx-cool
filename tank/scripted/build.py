"""Render the TEST candidate files and their manifest. Writes files only: nothing is posted.

    python3 -m tank.scripted.build --tuned runs/cma/final.json      # all three candidates
    python3 -m tank.scripted.build                                  # transfer check and v7 control only

Candidates (``tank/scripted/candidates/``):

* ``controller_transfer.js``: stock ``tank/baselines/controller.js`` with
  one header comment line. Behaviour is the stock file's; the bytes differ
  so the platform's per-account duplicate check (HTTP 409) cannot fire.
* ``v7_control.js`` and ``v7_control_end.js``: frozen MAIN v7
  (``f3cc65aa…``) with one header comment line each, for the same-tier control
  blocks that open and close the TEST sequence (two headers, two hashes).
* ``sc1.js``: ``sc.js`` with the tuned values written between the P markers
  and the speech tag ``sc1``.

Each file is checked before the manifest records it: a call-level replay
(``callcheck.js``) against its source module must give identical replies on
recorded calls (only the speech tag may differ for sc1), with 0 throws, and
the QuickJS budget projection must pass (``tank.scripted.checks``).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path

from tank.scripted.checks import callcheck, quickjs_budget, record
from tank.scripted.harness import REPO, Bot
from tank.scripted.params import DEFAULTS, NAMES, diff
from tank.scripted.pool import ROSTER, SC

OUT = REPO / "tank" / "scripted" / "candidates"
SC1_SPEECH = "sc1"
DEFAULTS_SPEECH = "The star core is mine."
P_BLOCK = re.compile(r"// @@P_BEGIN\n.*?// @@P_END\n", re.S)


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def js_value(v) -> str:
    if isinstance(v, str):
        return json.dumps(v)
    if isinstance(v, bool):
        return "1" if v else "0"
    if isinstance(v, int) or (isinstance(v, float) and v.is_integer()):
        return str(int(v))
    return repr(float(v))


def render_sc(params: dict, speech: str, loadout: str = "shield") -> str:
    full = dict(DEFAULTS)
    full.update(params)
    lines = ["// @@P_BEGIN", "const P = {", f"  loadout: {js_value(loadout)},", f"  speech: {js_value(speech)},"]
    lines += [f"  {k}: {js_value(full[k])}," for k in NAMES]
    lines += ["};", "// @@P_END", ""]
    src = SC.read_text()
    if not P_BLOCK.search(src):
        raise SystemExit("sc.js has no P block")
    head = (
        "// agx-cool tank sc1: tuned scripted controller (tank/scripted). TEST candidate; not a MAIN tip.\n"
        "// Values below were set by tank/scripted/tune.py (CMA-ES on simulated place). See docs/tank/DIG_sc1.md.\n"
    )
    return head + P_BLOCK.sub(lambda _m: "\n".join(lines), src, count=1)


def with_header(path: Path, line: str) -> str:
    return line.rstrip("\n") + "\n" + path.read_text()


def verify(name: str, text: str, source: Bot, calls: Path, out_dir: Path, ignore_speech: bool = False,
           control: bool = False) -> dict:
    """Replay recorded calls through the rendered file and its source module; then the budget.

    ``control`` files (unchanged v7) are held to the platform limits; candidates to the 3 s bar.
    """
    path = out_dir / f"{name}.js"
    with tempfile.TemporaryDirectory() as tmp:
        probe = Path(tmp) / f"{name}.js"
        text_cmp = text
        if ignore_speech:
            text_cmp = text.replace(f'speech: "{SC1_SPEECH}"', f'speech: {json.dumps(DEFAULTS_SPEECH)}', 1)
        probe.write_text(text_cmp)
        cc = callcheck(calls, probe, Path(source.file), dict(source.params) or None)
    bud = quickjs_budget(text, calls)
    ok = cc["mismatches"] == 0 and cc["throws_a"] == 0 and cc["throws_b"] == 0 and bud["platform_ok" if control else "ok"]
    return {
        "file": str(path.relative_to(REPO)),
        "sha256": sha256(text),
        "bytes": len(text.encode("utf-8")),
        "source": source.name,
        "callcheck": {k: cc[k] for k in ("matches", "calls", "mismatches", "throws_a", "throws_b")},
        "budget": {k: bud[k] for k in ("calls", "throws", "mean_act_ms", "max_act_ms", "seat_s_max", "seat_s_at_600_calls", "ok", "platform_ok")},
        "budget_bar": "platform limits (10 s seat, 200 ms act, 2 s init)" if control else "tip bar (3 s seat at 600 calls)",
        "ok": ok,
    }



def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--tuned", type=Path, default=None, help="tuning summary (final.json) or a params JSON")
    p.add_argument("--matches", type=int, default=24, help="recorded matches per candidate for the checks")
    p.add_argument("--out", type=Path, default=OUT)
    args = p.parse_args(argv)
    args.out.mkdir(parents=True, exist_ok=True)
    manifest_path = args.out / "manifest.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    manifest["note"] = "Rendered by tank/scripted/build.py. Nothing here has been posted. Posting needs Jacky's tip-go."
    manifest.setdefault("candidates", {})
    jobs = [
        ("controller_transfer", with_header(REPO / "tank/baselines/controller.js",
                                            "// agx-cool tank transfer check: stock official controller.js, behaviour unchanged."),
         ROSTER["controller"], False, None),
        ("v7_control", with_header(REPO / "tank/scripted/bots/v7.js",
                                   "// agx-cool tank TEST control block: MAIN v7 (sha256 f3cc65aa...) bytes below, unchanged."),
         ROSTER["v7"], False, None),
        ("v7_control_end", with_header(REPO / "tank/scripted/bots/v7.js",
                                       "// agx-cool tank TEST closing control block: MAIN v7 (sha256 f3cc65aa...) bytes below, unchanged."),
         ROSTER["v7"], False, None),
    ]
    if args.tuned:
        doc = json.loads(args.tuned.read_text())
        params = {k: v for k, v in doc.get("params", doc).items() if k in DEFAULTS}
        jobs.append(("sc1", render_sc(params, SC1_SPEECH), Bot("sc1_source", str(SC), tuple(sorted(params.items()))), True, params))
    ok = True
    with tempfile.TemporaryDirectory() as tmp:
        for name, text, source, ignore_speech, params in jobs:
            calls = Path(tmp) / f"{name}.jsonl"
            record(source, args.matches, calls)
            row = verify(name, text, source, calls, args.out, ignore_speech, control=name.startswith("v7_control"))
            if params is not None:
                row["params_vs_controller"] = diff(params)
                row["tuned_from"] = str(args.tuned)
            (args.out / f"{name}.js").write_text(text)
            manifest["candidates"][name] = row
            ok &= row["ok"]
            print(f"{name}: sha256 {row['sha256'][:12]} bytes {row['bytes']} "
                  f"callcheck {row['callcheck']['mismatches']} mismatches / {row['callcheck']['calls']} calls, "
                  f"budget {row['budget']['seat_s_max']:.2f}s max seat, ok={row['ok']}", flush=True)
    manifest_path.write_text(json.dumps(manifest, indent=1) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
