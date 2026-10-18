"""Export a poker-v10 continuous snapshot to one AGX act(view) JS file.

The inference body is the continuous-v1 exporter (4-way greedy, z = μ, passive
fallback, all-in legal when chips remain). This file only changes the METHOD
header so a v10 checkpoint is not labeled as the v9 A2C run. It does not post
and it does not write poker/runscript.js.

  python export_js.py --ckpt runs/.../gaussian_net0.pt --out export/smoke.js --check
"""
import argparse
import importlib.util
import os

import torch

import bootstrap  # noqa: F401
from bootstrap import V9

METHOD = """/* METHOD
Category: Neural policy (poker-v10, MLP __D__->__H__->__H__ -> 4 class logits + size mu/log_std), greedy, weights inlined. 6-max tip-bound. NOT A TIP.
Approach: features from own cards + public state; legal-action masking; argmax class. Raise/bet size is z=mu mapped onto [minRaiseTo, maxRaiseTo-1], with z=0 a 1x pot size. all-in stays legal when chips remain even if canRaise is false.
Data & training: v10 league (6 learnable nets + frozen PFSP) on two 6-max tables, GAE(lambda)+clipped PPO, continuous raise. v8 MAIN (net1_h1440000) stays the live tip. v9 is the continuous-v1 20M finish and is not this file. No external data.
END */"""


def _v9_export():
    path = V9 / "export_js.py"
    spec = importlib.util.spec_from_file_location("v9nn_export_js", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _swap_method(src):
    start = src.index("/* METHOD")
    end = src.index("END */", start) + len("END */")
    return METHOD + src[end:]


def export(ckpt, out):
    v9 = _v9_export()
    ck = torch.load(ckpt, map_location="cpu", weights_only=False)
    sd = ck["state_dict"]
    hidden = ck["hidden"]
    d_in = ck["d_in"]
    if sd["pi.weight"].shape[0] != 4 or "size.weight" not in sd:
        raise SystemExit("checkpoint is not a continuous 4-way + size head (discrete 6-way is not exportable)")
    r = lambda t: [float(f"{x:.6g}") for x in t.flatten().tolist()]
    W = {
        "h": hidden,
        "w1": r(sd["fc1.weight"]), "b1": r(sd["fc1.bias"]),
        "w2": r(sd["fc2.weight"]), "b2": r(sd["fc2.bias"]),
        "wp": r(sd["pi.weight"]), "bp": r(sd["pi.bias"]),
        "ws": r(sd["size.weight"]), "bs": r(sd["size.bias"]),
    }
    import json
    src = _swap_method(v9.JS_TMPL)
    src = src.replace("__WEIGHTS__", json.dumps(W, separators=(",", ":")))
    src = src.replace("__D__", str(d_in)).replace("__H__", str(hidden))
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    open(out, "w", encoding="utf-8").write(src)
    return ck, len(src.encode())


def check(ckpt, js, n=300):
    return _v9_export().check(ckpt, js, n)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--ckpt", required=True)
    ap.add_argument("--out", default="export/net.js")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    ck, size = export(args.ckpt, args.out)
    kib = size / 1024
    print(f"wrote {args.out} ({kib:.0f} KiB, source limit 4096 KiB) arch={ck.get('arch', '?')} version={ck.get('version', '?')}")
    if kib > 4096:
        raise SystemExit("export exceeds the 4 MiB source cap")
    if args.check:
        check(args.ckpt, args.out)
        print("CHECK PASS")
