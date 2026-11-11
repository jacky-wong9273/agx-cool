# poker v11a — Plan A (rules + H1-v7′ teacher + ≤10k residual)

Implements [PLAN_v11_A_hybrid.md](../../docs/poker/PLAN_v11_A_hybrid.md). The record, test results and readouts are in [IMPL_v11_A_planA.md](../../docs/poker/IMPL_v11_A_planA.md). **Untrained, not a tip.** Nothing here writes `poker/runscript.js`.

Requires python3 + numpy, and node ≥ 18 (for the exact-bytes bots and the JS export). Torch is not used. The engine and feature helpers are imported from `poker/v10/` read-only, and their sha256s are pinned in `test_rules.py`.

| File | Role |
| --- | --- |
| `rules.py` | R0–R6: legality, size menu, premium floor, jam floor (SPR ≤ 3), encode, fail-safe |
| `teacher.py` | H1-v7 projected onto A(view) (H1-v7′) |
| `phi.py` | 49 features |
| `residual.py` | 49→64→64→6 net (7,750 params), sha-checked loader |
| `policy.py` | `PlanA.decide(view) -> (action, provenance)` |
| `motifs.py` | W1 motif compiler; writes `weights/w0_identity.json`, `weights/w1_draft.json` |
| `act_template.js`, `export_planA.py`, `vendor/` | JS export with `act` and `explain`. The embedded H1-v7 is `f8cb1d2` bytes |
| `node_bridge.js`, `bots.py` | Exact-bytes bots (v10 LIVE, v8, v9, TEST v3, baselines) and path labels |
| `h0.py` | Harness: B6 smoke (G1), G2 panels, `panelrows` / `merge` / `attribute`, calibrations, probes C0–C3 |
| `evidence.py`, `replay.py` | Committed evidence archive reader, corrected counts, exact-bytes replay |
| `readout.py` | Regenerates every offline readout into `docs/poker/traces/2026-11-06_planA_impl/` with a manifest |
| `run_tests.py` | All correctness gates; exits 1 on failure |
| `w2_ablate.py`, `w2.sbatch` | W2 ablation. **Needs Jacky's yes**; `run` refuses without `--approved-w2` |
| `train_w3.py`, `w3.sbatch` | W3 supervised fit to v10. **Needs Jacky's separate yes**; `fit` refuses without `--approved-w3`. The corpus copies the view at the decision. Diagnosis of candidate `6a119ecc…`: [REPORT_v11_A_W3_tightness.md](../../docs/poker/REPORT_v11_A_W3_tightness.md) |

```bash
cd poker/v11a
python3 run_tests.py            # add --full for 10^6 fuzz views and >= 10^5 G0 views
python3 h0.py smoke --cand planA_js:w1_draft.json --ref v10
python3 h0.py panelrows --cand planA_js:w1_draft.json --deals 3000 --seed 7700 --out /tmp/w1.json.gz
python3 h0.py merge --rows /tmp/w1.json.gz /tmp/v10.json.gz
python3 readout.py              # evaluation only
```

Weights become loadable only when they sit in `weights/` and their sha256 is in `weights/MANIFEST.json` (`residual.register`, a reviewed commit). Paths under `poker/v11/runs/` are refused.
