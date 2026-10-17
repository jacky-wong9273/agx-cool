# Export net1 @ 1.44M (continuous-v1) — TEST tip artifact

TEST tip candidate. AD tip-artifact PASS @ `9ad1ca86`. **Not tipped.** The same bytes are `poker/runscript.js` (`code_hash` `98f0bbd2c6d1e5953878260330da778a8d3e27dc8382431177e61b5d2a10f0c5`). This replaces discrete TEST tip v1 (`net4`, `94b19ddf33ffc2a80804708140ca85b91a92ea65946e9ccbd0c81134d09a05e3`). Git `main` held. PA posts the TEST tip; this note does not.

## Source

| | |
|---|---|
| Training commit | `e9db41ca5b02af028bef5914d0f63c629bb1f69b` (`e9db41c`, “2m training”) |
| Checkpoint | `poker/v9nn/runs/full_4080_2m/snapshots/net1_h1440000_mbb+40.pt` |
| Arch | `continuous-v1` (4-way class + size μ/logσ). `export_js.py` refuses a discrete 6-way head. |
| Hands | 1,440,000 |
| Greedy mbb | **+39.6035** (snapshot tag +40) |
| Seats | 6 |

Backup was not needed. The primary zip loaded (`pi` 4×256, `size` 2×256). The spare is `net1_h1345000_mbb+38.pt` (greedy **+37.523**).

## Why this snapshot

Late continuous net1, not an early spike. net1’s best-3 greedy scores are +41.81 @ 115k, **+39.60 @ 1.44M**, +37.52 @ 1.345M. The 1.44M score is 94.7% of that net’s peak and sits at ~72% of the 2M anneal. net4’s best-3 is only the early spike (+223 @ 5k, +151 @ 10k, +98 @ 15k) and is the same failure class as discrete `net4_h14000`. Do not tip those.

## Export

From `poker/v9nn/`:

```bash
python export_js.py \
  --ckpt runs/full_4080_2m/snapshots/net1_h1440000_mbb+40.pt \
  --out export/net1_h1440000_cont.js \
  --check
```

| | |
|---|---|
| Out | `poker/v9nn/export/net1_h1440000_cont.js` |
| sha256 (`code_hash`) | `98f0bbd2c6d1e5953878260330da778a8d3e27dc8382431177e61b5d2a10f0c5` |
| Size | 980 KiB (1,003,516 bytes). Source limit 4096 KiB. |
| `--check` | **PASS.** 718 views. feature max-abs 2.29e-07, logit max-abs 3.30e-05, size max-abs 1.88e-05, size-map mismatches 0, action mismatches 0, illegal actions **0**, JS act+feats avg **0.170 ms/call**. |

## Tip path

`poker/runscript.js` is a byte-identical copy of `poker/v9nn/export/net1_h1440000_cont.js`. TEST tip candidate is continuous **net1_h1440000**. `code_hash` `98f0bbd2c6d1e5953878260330da778a8d3e27dc8382431177e61b5d2a10f0c5`. Replaces discrete v1 `94b19ddf33ffc2a80804708140ca85b91a92ea65946e9ccbd0c81134d09a05e3`. Main held. Not posted. |
