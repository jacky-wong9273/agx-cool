# Why: tank v10 QuickJS seat_cpu, 2026-11-17

Base: `486e22fa6ca09f76c5bf4f24d4073483a1eea04e`, the head of unmerged PR #218. No Slurm job was submitted from here. No GPU was started. Nothing was tipped. `VALIDATED.json` was not rewritten.

## What job 141259 measured

Jacky ran a clean-tree preflight on `gpu-4080-401`, job 141259, started 2026-11-17T10:28:52+08:00. The checkout was `7d11de54`. After he restored CRLF from the transfer, that tree's engine and `tank/v10` match this `486e22fa` tree. The earlier 5.171 s figure from job 141061 on `gpu-4080-402` is a dirty tree and is not the number used here.

Preflight passed config, split lock, simulator, front end, environment, bench and gates. Export was the only failure. QuickJS (`quickjs` 1.19.4) on Actor seed 0, smoke indexes 90000 and 90001 (match seeds 124090000 and 124090001, 917 observations, two matches):

| Check | Local | Projected at ×4.8 | Cap | Result |
|---|---|---|---|---|
| Packets | 917/917, throws 0 |  |  | pass |
| Worst call | 2.7858 ms | 13.372 ms | 50 ms | pass |
| Init | 0.1096 s | 0.526 s | 1.0 s | pass |
| Seat CPU | mean 2.0711 ms, p50 2.0681, p99 2.478 | 6.491 s | 5.0 s | fail |

The formula in `tank/v10/export.py` is `(mean_ms * 600 / 1000 + max_init_s) * 4.8`. With this init, the mean call has to fall to 1.553 ms (a ratio of 0.750 against 2.0711 ms) for the projected seat to land on 5.0 s. The 4.8 factor is the unmeasured planning assumption carried from the scripted line (local QuickJS to platform ×3.2, times 1.5 for load). Platform timing has not been measured for v10. This note does not change the factor, the 600 calls, or any cap.

## The timer is the work the host does

`check_quickjs` times `json.loads(call(text))`. Inside QuickJS, `call` is `JSON.stringify(act(JSON.parse(s)))`. Python `json.dumps` of the observation is outside the timer. The first call of each match is added to source evaluation and counted as init. Later calls are the mean.

On this review VM, the same 917 calls against the committed `agent.js`, split into phases (Python's call overhead is inside every phase; an empty function on the same strings is 0.0007 ms):

| Phase | ms |
|---|---|
| `JSON.parse` of the observation | 0.0163 |
| `observe`, including its own parse | 0.2347 (0.2184 after subtracting a separate parse) |
| Hull options | 0.0114 |
| Turret options, including a parse | 0.0525 (0.0362 after subtracting a separate parse) |
| Trunk, contexts, scores, the two picks, the skill and bomb logits | 0.7382 |

The network is about three quarters of a call that totals about 1.02 ms on this VM. Parse and stringify are inside the official path and stay inside the timer. They are not where the 6.491 s comes from. Init, 0.1096 s on the 4080 and about 0.054 s here, is source evaluation plus the first call, which decodes the base64 weights. It already passes, and the copies added below do not move it.

Across those 917 calls the features are sparse: 92.8 active embedding rows of 128, 44.2 of 80 dense features are exact zeros, 34.2 of 64 `h0` units and 35.2 of 64 `h1` units are exact zeros after ReLU, 28.3 hull-option features are nonzero out of 146.9, and 58.8 turret-option features are nonzero out of 243.4. QuickJS is an interpreter. A row-wise dot pays a JavaScript trip per weight. That is the cost.

## What was too small, and what clears the formula on the scaled estimate

Replacing the ten map-array clear loops with `TypedArray.fill` was measured on this VM at a mean ratio of 0.963 against its own baseline. Scaled onto job 141259 that is 1.994 ms and 6.261 s. It does not clear 5.0 s.

Column-packing the six dense matrices once per match, then doing one unrolled scaled add per live input, was the change that moved the call. Leaving the dense product dense (no exact-zero skip) landed at a ratio of 0.744 and a scaled seat of 4.965 s: under the cap on that point estimate, with almost no room if the 4080 keeps less of the gain. Skipping exact zeros is bit-exact here because the add is `y += s * w` and `s === 0` contributes nothing, including for `-0`. Summing the active embedding rows in locals, eight outputs at a time, is the same sum in the same active-row order.

The shipped file, measured later in four paired passes pinned to one core on this VM, against the committed file, on the same Actor seed 0 weights and the same 917 calls:

|  | Mean of the per-pass means | Init |
|---|---|---|
| Committed `agent.js` | 1.0412 ms | 0.0544 s |
| This change | 0.6097 ms | 0.0546 s |
| Ratio | 0.5856 | 1.0039 |

Scaled onto job 141259: mean 1.213 ms, init 0.1100 s, projected seat **4.021 s**. Holding init at the measured 0.1096 s gives 4.019 s. The slowest fast pass over the fastest baseline pass on this VM is a ratio of 0.616, which still scales to 4.199 s.

These are review-VM ratios applied to the 4080's baseline. They are not 4080 timings. If the 4080 keeps 70% of the measured gain and init stays 0.1096 s, the projection is 4.761 s. The 5.0 s line is about 60% of the gain. A gain that shrinks to the dense-only ratio of 0.744 would project to 4.965 s, which is why the zero skip and the embedding-row locals are in the shipped file rather than left as a follow-up.

Copying the whole embedding table (70,336 floats) into another typed array made the call slower on this VM and was not shipped. The embedding rows stay in the decoded weight blob. The column copies are the six small matrices: 13,536 floats, about 108 KiB, built once in `State`. The exported source of Actor seed 0 is 487,843 bytes, under the 2 MiB project limit and the 4 MiB platform limit.
