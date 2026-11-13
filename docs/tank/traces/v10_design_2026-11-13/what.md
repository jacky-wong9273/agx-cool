# What the v10 design probes measured

Inspected: `main@bf7f57c370a27b06306fcccabb8b688919493db5`. The engine is `tank/scripted/engine/`, a frozen copy of `train/tank-v8.12@561ba1d:tank/v8/`. The official engine revision is not available. All timings are from one 4-vCPU cloud VM without a GPU; none is an RTX 4080 host number.

| File | Script | What it holds |
| --- | --- | --- |
| `official_format.json` | `probes/official_format.py` | Format facts from the four official own-seat exports in `../2026-11-06_20hkt_weak/` (1,084 decisions): spawn formula, cell semantics, events, call gaps, shell order, crate sites. |
| `official_maps.json` | same | The four exported maps and seeds, input to the map probe. |
| `official_timing.json` | `probes/official_timing.py` | Star and crate visibility phase, event field roles, and the crate spawn rule tested on 19 waves (official rule 19 of 19, simulator rule 16 of 19). |
| `obs_schema.json` | `probes/obs_schema.py` | Key sets and coordinate rounding, official against simulator. |
| `sim_smoke.json` | `probes/sim_smoke.py` | Twelve constructed situations showing what the simulator does where the official text says otherwise (S1–S10), map statistics (S11), determinism and raw speed (S12). |
| `mapgen_probe.json` | `probes/mapgen_probe.py` | Attempt to rebuild the four official maps from their seeds. No exact reproduction. |
| `harness_speed.json` | `probes/harness_speed.py` | Wall time of 12 harness matches with four JS bots. Sources 990000000–990000011 are unregistered and no outcome is read. |
| `quickjs_cost_h64.json`, `quickjs_cost_h96.json` | `probes/quickjs_cost_h64.py`, `probes/quickjs_cost_h96.py` | Per-call cost in pip `quickjs` of two candidate actor shapes with random weights, a 21×21 BFS, and an observation parse. |
| `summary.json` | — | Revisions, hashes and the finding list by evidence class. |

Run any script from the repository root with `python3 docs/tank/traces/v10_design_2026-11-13/probes/<name>.py`. The two `quickjs_cost` scripts need `pip install quickjs`, which is not a dependency of `main`. The scripts read the engine and the committed exports and write only the JSON beside this file.

`sim_smoke.json` shows simulator behaviour. It is not an official-parity result. The `platform_check` and `replay_check` corpus is not on `main` and was not re-run.
