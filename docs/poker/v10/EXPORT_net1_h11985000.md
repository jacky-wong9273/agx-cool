# Export v10 net1 @ 11.985M — TEST tip artifact

TEST tip candidate cut from the budget-abort checkpoint. **Not posted.** Git `main` stays v9 (`poker/runscript.js` code_hash `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36` at `47d5317`). Do not merge until an AD tip-artifact PASS. This note does not submit to agx.cool.

The same bytes are `poker/v10/export/net1_h11985000_cont.js` and `poker/runscript.js` on this tip branch only.

## Source

| | |
|---|---|
| Training commit | `06c2c98937c394ecef401c9d4b4691d0e2e58a83` (`06c2c98`, PR #55 clean head). Raw push was `8016c46`. |
| Checkpoint | `poker/v10/runs/full_4080/latest.pt` |
| File sha256 | `4a662c4beb86e29e41e66aeadee631b86b83e7582a8cb3e5895b93774d328cab` (identical bytes at `8016c46` and `06c2c98`; git blob `ef78d63f0f132a64c131765d33d01e6de6331826`) |
| Arch | `poker-v10` continuous (4-way class + size μ/logσ). `export_js.py` refuses a discrete 6-way head. |
| Table-hands | 11,985,000 (`st.hands`). Seat-hands per bot 5,992,500. |
| Seats | 6 |
| Net | **1** (fallback; rank below) |

Early `league_best` snaps (125k–145k) were not exported. See [MIDTRAIN_full_4080_abort.md](MIDTRAIN_full_4080_abort.md).

## Why net1

Quick greedy rank of nets 0–5 inside `latest.pt`, same loop as the trainer’s `greedy_selfplay`: `random.Random(777)`, 200 fixed-deal hands, six learnable seats shuffled each hand, greedy actions, mbb = chip delta / 10.

| net | mbb/hand | decisions |
| --- | --- | --- |
| 0 | +0.100 | 166 fold, all preflop |
| 1 | −0.175 | 173 fold, all preflop |
| 2 | +0.175 | 163 fold, all preflop |
| 3 | 0.000 | 166 fold, all preflop |
| 4 | −0.250 | 174 fold, all preflop |
| 5 | +0.150 | 158 fold, all preflop |

Mean 0. A forced-fold actor on the same seed and the same seat shuffles reproduces those six scores exactly. Every one of the 1,000 decisions was a preflop fold, so the scores are seat assignment, not a policy ranking. The rank is inconclusive. Expert rule: tip **net1**.

## Export

From `poker/v10/`, net1’s `state_dict` packed the way `export_js.py` reads a snapshot (`d_in=120`, `hidden=256`, `seats=6`, `pi` 4×256, `size` head present):

```bash
python export_js.py \
  --ckpt /tmp/v10_net1_latest.pt \
  --out export/net1_h11985000_cont.js \
  --check
```

`/tmp/v10_net1_latest.pt` is that pack of `latest.pt` net index 1. It is not a second checkpoint in git.

| | |
|---|---|
| Out | `poker/v10/export/net1_h11985000_cont.js` |
| Tip path | `poker/runscript.js` (byte-identical copy) |
| sha256 (`code_hash`) | `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e` |
| Size | 875 KiB (895,553 bytes). Source limit 4096 KiB. |
| Re-export | A second `export_js.py` run wrote the same sha256. |

### `--check`

The exporter’s parity gate ran on the committed file (718 views, 6-max hands).

| Gate | Result |
| --- | --- |
| feature max-abs | 2.29e-07 |
| logit max-abs | 2.30e+03 |
| size max-abs | 1.06e+00 |
| size-map mismatches | 0 |
| action mismatches | 0 |
| illegal actions | **0** |
| JS act+feats | 0.169 ms/call |
| process exit | **1** (`export parity failed`) |

Exit 1 is the absolute logit/size threshold (`1e-4`), not an illegal action. Hidden activations on this abort are ~1e7 and class logits ~1e10, so float32 torch versus the JS float64 matmul differs by ~1e3 absolute (about 1e-7 relative). Argmax class still matched on all 718 views. `act()` returns only `fold`, `check`, `call`, `bet`/`raise` with an integer `to` inside `[minRaiseTo, maxRaiseTo-1]`, or `allin`. The in-file METHOD comment still says `NOT A TIP` because that is the `poker/v10/export_js.py` header. The tip use is this copy onto `poker/runscript.js`.

## Tip path

`poker/runscript.js` is a byte-identical copy of `poker/v10/export/net1_h11985000_cont.js`. TEST only. `code_hash` `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e`. MAIN v9 (`c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36`) is not this file. Not posted. Tank logs from `8016c46` stay off this branch.
