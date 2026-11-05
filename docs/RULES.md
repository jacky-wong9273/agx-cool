# Standing rules (Jacky)

1. Ship only from `main`. Every shipping version is a `main` push.
2. Each `main` push is posted to agx.cool (both competitions unless that competition’s REPORT says otherwise).
3. Develop and test on `dev` (or other non-`main` branches). Never post from `dev`.
4. **Documentation is split by competition** — use `docs/tank/` and `docs/poker/` only:
   - `MODEL.md` — current algorithm / hypothesis / entrypoint
   - `REPORT.md` — why, what changed, data-driven results, and trace history index
   - reports cite results; raw `training.jsonl` / replay exports are not committed on `main`
5. Prefer traces to drive the next improvement.
6. Ask Jacky before direction, scope, or spend changes.

7. One train branch per revision. That branch contains only that paradigm. `main` is the only branch with both poker and tank.
8. Poker version source on this tree stays in `poker/v8`, `poker/v9`, `poker/v10`. Tank v8* version folders (`tank/v8` through `tank/v8.12*`) and poker v11 train trees are superseded and are not on `seed/v8-v11-hybrid`. Findings: `docs/tank/FINDINGS_v8_superseded.md`, `docs/poker/FINDINGS_v11_superseded.md`, pointer `docs/SEED_v8_v11_hybrid.md`. Historical data stays on the old `train/*` branches and is not merged here.
9. Train logs: poker every 1000 hands, tank every 100 rounds. The first line names the version.
