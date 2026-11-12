"""Build a Plan A runscript from act_template.js + vendored H1-v7 + sha-checked weights.

    python3 export_planA.py --weights w0_identity.json --out exports/planA_w0_identity.js

The output is a candidate file for offline tests only. It never writes
poker/runscript.js (the live MAIN v10 file) and is not a tip.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess

import bootstrap
import residual

TEMPLATE = os.path.join(bootstrap.HERE, "act_template.js")
H1V7_JS = os.path.join(bootstrap.HERE, "vendor", "h1v7_f8cb1d2.js")
H1V7_SHA = "72dbc29446d32fcdffcca97c4c1db96dc636a9c6a6901914c202ec81a213457f"
LIVE = os.path.realpath(os.path.join(bootstrap.REPO, "poker", "runscript.js"))
BEGIN, END = "//__H1V7_BEGIN__\n", "//__H1V7_END__\n"
EXPORTS = os.path.join(bootstrap.HERE, "exports")


def h1v7_bytes():
    with open(H1V7_JS, "rb") as fh:
        b = fh.read()
    got = hashlib.sha256(b).hexdigest()
    if got != H1V7_SHA:
        raise SystemExit("vendored H1-v7 sha256 %s != %s" % (got, H1V7_SHA))
    if not b.endswith(b"\n"):
        raise SystemExit("vendored H1-v7 must end with a newline")
    return b.decode("utf-8")


def method_text(meta):
    lines = [
        "Plan A hybrid (poker v11a): rules own legality, pot/SPR, the premium floor, the jam floor and",
        "the discrete size menu (7 classes, raise_x = cur + 2*span); H1-v7' (H1-v7 f8cb1d2 projected",
        "onto the allowed set) is the teacher, prior and fallback; a 49-64-64-7 ReLU residual",
        "(7,815 params) adds clip(+-4) to 2*onehot(teacher). No size head.",
        "Spec: docs/poker/PLAN_v11_A_hybrid.md. Stage: %s. Trained: %s." % (meta["stage"], meta["trained"]),
        "Weights: %s sha256 %s." % (meta["weights_file"], meta["weights_sha256"]),
        "Teacher bytes: H1-v7 sha256 %s, embedded byte-for-byte." % H1V7_SHA,
        "NOT A TIP. Offline-test candidate only; MAIN v10 stays live.",
    ]
    if meta.get("padded_rx"):
        lines.append("Source file is 6-class. The raise_x output row and bias are 0 (not a fitted seventh class).")
    return "\n".join(lines)


def _assemble(w, meta_w):
    meta = {
        "format": "v11a-planA-runscript-1",
        "stage": meta_w["stage"],
        "trained": meta_w["trained"],
        "weights_file": meta_w["file"],
        "weights_sha256": meta_w["sha256"],
        "h1v7_sha256": H1V7_SHA,
        "n_params": residual.N_PARAMS,
        "kappa": residual.KAPPA,
        "clip": residual.CLIP,
        "jam_spr_max": 3.0,
        "dims": list(residual.DIMS),
        "padded_rx": bool(meta_w.get("padded_rx")),
        "plan": "docs/poker/PLAN_v11_A_hybrid.md",
    }
    wj = {k: w[k].tolist() for k in ("w1", "b1", "w2", "b2", "w3", "b3")}
    with open(TEMPLATE) as fh:
        src = fh.read()
    src = src.replace("__METHOD__", method_text(meta), 1)
    src = src.replace("__H1V7_BYTES__", h1v7_bytes(), 1)
    src = src.replace("__META__", json.dumps(meta, sort_keys=True), 1)
    src = src.replace("__W__", json.dumps(wj, separators=(",", ":")), 1)
    return src, meta


def build(weights_name):
    path = os.path.join(residual.WEIGHTS_DIR, weights_name)
    w, meta_w = residual.load_fixture(path)
    return _assemble(w, meta_w)


def build_external(path):
    """7-class file outside weights/. Does not register it and does not pad a 6-class snapshot."""
    w, meta_w = residual.parse_external(path)
    return _assemble(w, meta_w)


def embedded_h1v7(src):
    i = src.index(BEGIN) + len(BEGIN)
    j = src.index(END, i)
    return src[i:j]


def check(src):
    """Static checks. Returns a dict of facts; raises on a violation."""
    emb = hashlib.sha256(embedded_h1v7(src).encode("utf-8")).hexdigest()
    if emb != H1V7_SHA:
        raise SystemExit("embedded H1-v7 sha256 mismatch: %s" % emb)
    if "Math.random" in src or re.search(r"\bDate\b", src):
        raise SystemExit("runscript must not use Math.random or Date")
    if "require(" in src:
        raise SystemExit("runscript must not require modules")
    return {"embedded_h1v7_sha256": emb, "bytes": len(src.encode("utf-8")),
            "sha256": hashlib.sha256(src.encode("utf-8")).hexdigest()}


def write(src, out):
    real = os.path.realpath(out)
    if real == LIVE:
        raise SystemExit("refused: never write the live poker/runscript.js")
    os.makedirs(os.path.dirname(real), exist_ok=True)
    tmp = "%s.%d.tmp" % (real, os.getpid())
    with open(tmp, "w") as fh:
        fh.write(src)
    os.replace(tmp, real)  # atomic: concurrent harness processes may rebuild the same export
    return real


def node_smoke(path):
    js = ("const m=require(%s);const v={street:'preflop',pot:150,toCall:100,minRaiseTo:200,maxRaiseTo:10000,"
          "canRaise:true,legal:['fold','call','raise','allin'],board:[],actions:[],"
          "me:{seat:3,cards:['As','Ad'],stack:10000,bet:0,position:'UTG'},"
          "players:[0,1,2,3,4,5].map(s=>({seat:s,stack:s==1?9950:s==2?9900:10000,bet:s==1?50:s==2?100:0,state:'in'}))};"
          "console.log(JSON.stringify(m.act(v)));") % json.dumps(path)
    return subprocess.run(["node", "-e", js], check=True, capture_output=True, text=True).stdout.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--weights", default="w0_identity.json")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    src, meta = build(a.weights)
    facts = check(src)
    out = a.out or os.path.join(EXPORTS, "planA_%s.js" % meta["stage"])
    real = write(src, out)
    facts.update({"out": os.path.relpath(real, bootstrap.REPO), "stage": meta["stage"],
                  "weights_sha256": meta["weights_sha256"], "smoke_AA_UTG": node_smoke(real)})
    print(json.dumps(facts, indent=2))


if __name__ == "__main__":
    main()
