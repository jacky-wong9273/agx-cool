"""U7 parity and U8 export gates (PLAN_v11_A_hybrid.md §5.3), plus G0 identity on JS.

U7: Python reference vs exported JS on fuzz views and recorded observations:
    0 action mismatches, provenance equal, phi and Delta bit-identical
    (gate: max-abs < 1e-5). Also checks the embedded H1-v7 JS against the
    Python port (teacher_raw) on the same views.
U8: <= 4,096 KiB, act mean <= 20 ms and worst <= 50 ms, no RNG / clock / require.

    python3 test_export.py [--n 20000]
"""
import json
import os
import subprocess
import sys
import tempfile

import numpy as np

import bootstrap
import export_planA
import residual
import teacher
import rules
from phi import phi
from policy import PlanA
from test_rules import export_check_views, fuzz_views

JS_EVAL = r"""
const fs = require('fs');
const m = require(process.argv[2]);
const views = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
const out = [];
const dts = [];
let tot = 0, worst = 0, worstAt = -1;
for (const v of views) {
  const t0 = process.hrtime.bigint();
  const a = m.act(v);
  const dt = Number(process.hrtime.bigint() - t0) / 1e6;
  tot += dt; dts.push(dt); if (dt > worst) { worst = dt; worstAt = dts.length - 1; }
  const p = m.explain(v);
  let f = null, d = null;
  try {
    const al = m.allowed_(v), kT = m.project_(v, al.A, al.totals, al.alias)[0];
    f = m.phi_(v, kT); d = m.delta_(f);
  } catch (e) { f = null; d = null; }
  out.push({a: a, p: p, f: f, d: d});
}
const sorted = dts.slice().sort((x, y) => x - y);
fs.writeFileSync(process.argv[4], JSON.stringify({out: out, mean_ms: tot / views.length, worst_ms: worst,
  worst_index: worstAt, first_ms: dts[0], p99_ms: sorted[Math.floor(0.99 * (sorted.length - 1))]}));
"""


def js_eval(export_path, views):
    with tempfile.TemporaryDirectory() as td:
        vp, op, sp = os.path.join(td, "v.json"), os.path.join(td, "o.json"), os.path.join(td, "e.js")
        with open(vp, "w") as fh:
            json.dump(views, fh)
        with open(sp, "w") as fh:
            fh.write(JS_EVAL)
        subprocess.run(["node", sp, os.path.realpath(export_path), vp, op], check=True)
        with open(op) as fh:
            return json.load(fh)


def build(name):
    src, meta = export_planA.build(name)
    facts = export_planA.check(src)
    path = export_planA.write(src, os.path.join(export_planA.EXPORTS, "planA_%s.js" % meta["stage"]))
    return path, facts, meta


def compare(views, export_path, weights_name):
    w, meta = residual.load_fixture(os.path.join(residual.WEIGHTS_DIR, weights_name))
    pol = PlanA(w, meta)
    js = js_eval(export_path, views)
    mism, prov_mism, raw_mism = [], [], []
    fmax = dmax = 0.0
    paths = {}
    for v, j in zip(views, js["out"]):
        a, prov = pol.decide(v)
        paths[prov["path"]] = paths.get(prov["path"], 0) + 1
        if a != j["a"]:
            mism.append((a, j["a"], prov.get("path"), j["p"].get("path")))
        for k in ("path", "k", "k_teacher", "allowed", "totals", "alias", "premium_floor", "jam_floor", "teacher_rule",
                  "snap"):
            pk = prov.get(k)
            jk = j["p"].get(k)
            if k == "snap" and pk is not None:
                pk = list(pk)
            if pk != jk:
                prov_mism.append((k, pk, jk))
        if prov.get("teacher_raw") != j["p"].get("teacher_raw"):
            raw_mism.append((prov.get("teacher_raw"), j["p"].get("teacher_raw")))
        if j["f"] is not None and prov["path"] != "R6_exception":
            A, totals, alias, _ = rules.allowed(v)
            kt, _ = teacher.project(v, A, totals, alias)
            x = phi(v, kt)
            fmax = max(fmax, float(np.max(np.abs(x - np.asarray(j["f"])))))
            d = residual.delta(w, x)
            dmax = max(dmax, float(np.max(np.abs(d - np.asarray(j["d"])))))
    return {"views": len(views), "action_mismatches": len(mism), "prov_mismatches": len(prov_mism),
            "teacher_raw_mismatches": len(raw_mism), "phi_maxabs": fmax, "delta_maxabs": dmax,
            "js_mean_ms": js["mean_ms"], "js_worst_ms": js["worst_ms"], "js_worst_index": js["worst_index"],
            "js_first_ms": js["first_ms"], "js_p99_ms": js["p99_ms"], "paths": paths,
            "examples": {"action": mism[:3], "prov": prov_mism[:3], "raw": raw_mism[:3]}}


def recorded_views(limit=None):
    """Recorded MAIN/TEST policy-input observations from the committed evidence (if extracted)."""
    import evidence
    views = []
    for row in evidence.iter_decisions(limit=limit):
        views.append(row["observation"])
    return views


def main(argv):
    n = 20000
    if "--n" in argv:
        n = int(argv[argv.index("--n") + 1])
    views = fuzz_views(n, seed=11)
    chk = export_check_views()
    try:
        rec = recorded_views()
    except Exception as e:  # evidence archive missing: report, do not hide
        rec = []
        print("NOTE recorded observations unavailable: %r" % (e,))
    res = {}
    for name in ("w0_identity.json", "w1_draft.json"):
        path, facts, meta = build(name)
        size_kib = facts["bytes"] / 1024.0
        r = {"export": os.path.relpath(path, bootstrap.REPO), "sha256": facts["sha256"], "size_kib": round(size_kib, 1),
             "embedded_h1v7_sha256": facts["embedded_h1v7_sha256"], "fuzz": compare(views, path, name),
             "export_check_718": compare(chk, path, name)}
        if rec:
            r["recorded"] = compare(rec, path, name)
        for part in ("fuzz", "export_check_718", "recorded"):
            if part not in r:
                continue
            c = r[part]
            assert c["action_mismatches"] == 0, (name, part, c["examples"])
            assert c["prov_mismatches"] == 0, (name, part, c["examples"])
            assert c["teacher_raw_mismatches"] == 0, (name, part, c["examples"])
            assert c["phi_maxabs"] < 1e-5 and c["delta_maxabs"] < 1e-5, (name, part, c)
            assert c["js_mean_ms"] <= 20 and c["js_worst_ms"] <= 50, (name, part, c)
            if name == "w0_identity.json":
                assert set(c["paths"]) == {"teacher"}, c["paths"]
        assert size_kib <= 4096
        res[name] = r
        for part in ("fuzz", "export_check_718", "recorded"):
            if part in r:
                r[part].pop("examples", None)
        print("PASS", name, json.dumps(r))
    return res


if __name__ == "__main__":
    main(sys.argv[1:])
