# What: tank v10 QuickJS seat_cpu, 2026-11-17

Base: `486e22fa6ca09f76c5bf4f24d4073483a1eea04e`. The change is `tank/v10/agent.js` only. `export.py` still uses factor 4.8, 600 calls, seat 5.0 s, worst call 50 ms, and init 1.0 s. `VALIDATED.json` is unchanged. No `sbatch` was run and no GPU job was started.

## The forward pass

`State` builds `this.C` once per match. `packColumns` copies `Wd`, `W1`, `Wh`, `Wt`, `Woh` and `Wot` into column-major `Float64Array`s. `H` and `G` are both divisible by 8; the constructor throws if that stops being true.

`axpy8` adds one live input across eight outputs per trip. A coefficient that is exactly `0` is skipped. `sumRows` keeps eight embedding outputs in locals and adds the active rows in active-row order, then writes them once. `trunk`, `context`, `scores` and `embedding` use those two helpers. The bias vectors, the skill and bomb head, and the embedding table stay in the decoded blob and are read in their old order.

Each output still accumulates its inputs from first to last, which is the same sum as the old row-wise dot. The ten map clears in `observe` use `fill`.

`agent.js` is 38,328 bytes (was 35,832). Node `node --check` accepts it.

## What this VM checked

Weights are Actor seed 0, sha256 `fce76e4f1d09535acf8158127de6ac9b1a2a7465b0154a8ca76891c20b03bd0d`, 84,226 float32 values. Observations are the two smoke matches `export.record` plays by default: indexes 90000 and 90001, seeds `124090000` (seat 0, 512 calls) and `124090001` (seat 1, 405 calls).

| Check | Result |
|---|---|
| QuickJS packets against the Node packets of the committed agent | 917/917, throws 0, four paired passes |
| `h0`, `h1` and option-score bits | 0 mismatches on the 917 calls |
| Training front end, `agent.js` plus the binary weights under Node | 917/917 |
| Cold start on that export | passed |
| `python3 -m unittest discover -s tank/v10/tests` | 97 tests, OK, 80.1 s |
| Exported source | 487,843 bytes |

The paired QuickJS numbers and the phase split are in `quickjs_seat.json`. The median ratio 0.5856 scales job 141259's 2.0711 ms and 0.1096 s to 1.213 ms, 0.1100 s and **4.021 s**. That scale is the reason to try the change on the 4080. It is not a 4080 result, and it does not by itself make a locked training recipe.

## What the 4080 still has to measure

One CPU export check of this file, on that host, with quickjs 1.19.4, Actor seed 0, and the same two smoke matches. The report that matters is `checks.export.quickjs`: `local_ms_per_call.mean`, `local_init_s_max`, `projected_seat_cpu_s`, and the existing worst-call and init projections. Pass is `projected_seat_cpu_s <= 5.0` with the worst call and init still passing and equal still 917/917.

This agent does not submit `sbatch`. Jacky prepares the tree locally, transfers it to the 4080, and replaces `~/tank`. After that transfer, `git checkout HEAD -- .` puts back any CRLF the copy introduced. `probe.sbatch` and `train.sbatch` stay unsubmitted. Stage 1b does not start. There is no locked recipe until that export number exists.
