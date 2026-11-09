# Docs

Global: `RULES.md`, `competitions.json`.

Per competition (keep separate):

| Competition | Model | Report + results | Traces | Superseded-train findings |
| --- | --- | --- | --- | --- |
| Tank | [tank/MODEL.md](tank/MODEL.md) | [tank/REPORT.md](tank/REPORT.md) | [tank/traces/](tank/traces/) | [tank/FINDINGS_v8_superseded.md](tank/FINDINGS_v8_superseded.md) |
| Poker | [poker/MODEL.md](poker/MODEL.md) | [poker/REPORT.md](poker/REPORT.md) | [poker/traces/](poker/traces/) | [poker/FINDINGS_v11_superseded.md](poker/FINDINGS_v11_superseded.md) |

Seed: [SEED_v8_v11_hybrid.md](SEED_v8_v11_hybrid.md). New `train/tank-v8` and `train/poker-v11` rewrite work forks from `seed/v8-v11-hybrid`. That branch does not tip.

Poker v11 plans (drafts, not a tip): [Plan A, expert hybrid](poker/PLAN_v11_A_hybrid.md) · [Plan B, pure weight-space](poker/PLAN_v11_B_weightspace.md) · [compare](poker/PLAN_v11_COMPARE.md).

Poker v11 Plan A implementation (untrained, not a tip): [IMPL_v11_A_planA.md](poker/IMPL_v11_A_planA.md) · code `poker/v11a/` · evidence [poker/traces/2026-11-06_planA_evidence/](poker/traces/2026-11-06_planA_evidence/). Windows W2 command (in-process pool, not a result): [poker/W2_WINDOWS.md](poker/W2_WINDOWS.md).

`MAINLOG.md` is retired as the sole log — migrate entries into each competition’s `REPORT.md`.
