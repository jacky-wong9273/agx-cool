# Standing rules (Jacky)

1. Ship only from `main`. Every shipping version is a `main` push.
2. Each `main` push is posted to agx.cool (both competitions unless that competition’s REPORT says otherwise).
3. Develop and test on `dev` (or other non-`main` branches). Never post from `dev`.
4. **Documentation is split by competition** — use `docs/tank/` and `docs/poker/` only:
   - `MODEL.md` — current algorithm / hypothesis / entrypoint
   - `REPORT.md` — why, what changed, data-driven results, and trace history index
   - `traces/` — raw `training.jsonl` / replay exports
5. Prefer traces to drive the next improvement.
6. Ask Jacky before direction, scope, or spend changes.
