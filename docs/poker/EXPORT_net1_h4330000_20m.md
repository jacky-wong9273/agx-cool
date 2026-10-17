# Export net1 @ 4.33M (continuous-v1) — MAIN tip v9 artifact

Candidate JS for the v9 MAIN tip. **Not tipped.** TEST is skipped. `poker/runscript.js` is unchanged; PA lands the runscript after an AD tip-artifact PASS.

## Source

| | |
|---|---|
| Training commit | `d25f11bf9408bcf37bac46effa95458e63ed651d` (`d25f11b`, “4080 20m full training completed”) |
| Checkpoint | `poker/v9nn/runs/full_4080_20m/snapshots/net1_h4330000_mbb+49.pt` |
| Arch | `continuous-v1` (4-way class + size μ/logσ). `export_js.py` refuses a discrete 6-way head. |
| Hands | 4,330,000 |
| Greedy mbb | **+49.3245** (snapshot tag +49; late peak from `best3.json`) |
| Seats | 6 |

Backup was not needed. The primary checkpoint loaded (`pi` 4×256, `size` 2×256, `greedy_mbb` 49.3245). The spare `net2_h4710000_mbb+42.pt` (greedy **+42.358** @ 4.71M) was not exported.

## Why this snapshot

Locked pick: net1’s late peak, not an early spike. net1’s best-3 greedy scores are **+49.3245 @ 4.33M**, +41.975 @ 70k, +39.739 @ 2.625M. The 4.33M score is the peak and the latest of those three.

## Export

From `poker/v9nn/`:

```bash
python export_js.py \
  --ckpt runs/full_4080_20m/snapshots/net1_h4330000_mbb+49.pt \
  --out export/net1_h4330000_cont.js \
  --check
```

| | |
|---|---|
| Out | `poker/v9nn/export/net1_h4330000_cont.js` |
| sha256 | `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36` |
| `code_hash` | `c85b255a1ced1048` (first 16 hex of sha256) |
| Size | 976 KiB (999,615 bytes). Source limit 4096 KiB. |
| `--check` | **PASS.** 718 views. feature max-abs 2.29e-07, logit max-abs 5.16e-05, size max-abs 1.06e-05, size-map mismatches 0, action mismatches 0, illegal actions **0**, JS act+feats avg **0.167 ms/call**. |
