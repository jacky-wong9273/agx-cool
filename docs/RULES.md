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
8. Version source lives in `poker/v8`, `poker/v9`, `poker/v10`, `tank/v8`, `tank/v8.2`, … `tank/v8.7`. Data lives in the version folder on the train branch.
9. Train logs: poker every 1000 hands, tank every 100 rounds. The first line names the version.
