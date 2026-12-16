# Warm fine-tune fly, its play check, and the outcome signal

This directory holds the data that `docs/tank/V10_FINETUNE_REVIEW.md` (from "The warm fly" onward), `docs/tank/FLY_v10_official_finetune.md` and section 11 of `docs/tank/EVALUATION.md` cite for the third fine-tune design.

| file | what | source |
|---|---|---|
| `warm_run.json` | The second (warm) fly in `runs/finetune_official_2026-12-01_warm/`, its 4-seed smoke, its first 200-seed validation chunk against the league weights, and the full 1200-seed evaluates that died | as reported by Jacky on 2026-12-02 (`reported`, `play`); `derived` is arithmetic on those figures |
| `advantage_signal.json` | The league reward (score potential Phi and place utility u) rebuilt from the official boards of the 231 v12 matches, and the advantage by place for lambda 0.98 and 1.0 | `python3 -m tank.v10.finetune --signal` at the commit that adds this file; no weights are read |
| `host_probe.json` | Node host memory over 3000 context loads and over 400 and 1200 matches, and the cost of a host restart | measured on the cloud-agent VM, not on gpu2gate1 |
| `merge_check.json` | `evaluate --merge` of two chunk reports written by the `501b9d4` evaluate against one 4-seed run of this branch | measured on the cloud-agent VM with random weights on the smoke split |
| `standin_run.json` | The new trainer run end to end on all 231 matches with a random stand-in actor, including the screen and its resume | measured on the cloud-agent VM; mechanics only, not evidence about the league weights |

The warm run directory, its weights (`37e06b85…`), its export (`80bfe2b8…`) and the evaluate JSON files are on the GPU host and are not in git. The validation chunks with first=200 to first=1000 were still running on gpu2gate1 when these files were written. No 1200-seed result is assumed here.

`advantage_signal.json` reads only `docs/tank/traces/2026-12-01_08hkt/training/*.jsonl` and `jobs/*.json`, the same 231 MAIN v12 files as the flies. The 41 v11 files under `excluded/v11/` are not read.
