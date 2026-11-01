"""Export a poker-v10 GRU snapshot to one AGX act(view) JS file.

The body lives in cont_export.py: single-layer GRU, GELU, and a hand-history
recompute so act(view) does not need a persisted hidden state. This file does
not post and it does not write poker/runscript.js.

  python export_js.py --ckpt runs/.../gaussian_net0.pt --out export/smoke.js --check
"""
import argparse

import bootstrap  # noqa: F401
import cont_export


def export(ckpt, out, sig=6):
    return cont_export.export(ckpt, out, sig=sig)


def check(ckpt, js, n=300):
    return cont_export.check(ckpt, js, n)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--ckpt", required=True)
    ap.add_argument("--out", default="export/net.js")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    ck, size = export(args.ckpt, args.out)
    kib = size / 1024
    print(
        f"wrote {args.out} ({kib:.0f} KiB, source limit {cont_export.AGX_SOURCE_CAP_KIB} KiB) "
        f"arch={ck.get('arch', '?')} version={ck.get('version', '?')} trunk={ck.get('trunk', 'gru')}"
    )
    if kib > cont_export.AGX_SOURCE_CAP_KIB:
        raise SystemExit("export exceeds the AGX production source cap")
    if args.check:
        check(args.ckpt, args.out)
        print("CHECK PASS")
