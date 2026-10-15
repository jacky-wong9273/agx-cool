# Poker Expert reviews

Stub index of Expert reviews already named in the poker notes and commits. This file does not add a measurement. Counts stay in the cited note.

| Review | Commit / place | Where the text already is | What that text decided |
| --- | --- | --- | --- |
| H1-v5 re-smoke, fail | `8d70654` (PR #16) | `docs/poker/REPORT.md`, the H1-v5 hotfix entry (commit `418d984`) | The CO/BTN/SB blocker 3bet still fired when a caller was already in. The hotfix counts preflop calls and folds that spot. |
| H1-v5 re-smoke, pass | `418d984` (PR #17) | Same REPORT entry | The no-caller gate is the passing re-smoke. The single-open mix stays; an open that already has a caller is off the mix. |
| PLAN v5 | PR #19 | `docs/poker/PLAN_v5.md` §9 and §10 (commit `a724e25` on that PR; the file is not on `dev` yet) | Poker Expert + AD approved H1-v5.1 with no blocks. The five answers and the AD hard checks are in that section. |
| `eb595415` trace check | Job `eb595415-af4f-4c33-a89b-7ad59835fad4` | `docs/poker/LEARN_H1v4_eb595415.md` (PR #15) and the H1-v4 / H1-v5 entries in `docs/poker/REPORT.md` | **HOLD main.** Tip v5 stays. The match clears T30 and is still the cellar. |
| `a724e25` re-smoke | `a724e25` on PR #19 | That commit's message: H1-v5.1 MODEL, REPORT entry, and the PLAN v5 review outcome | Docs record of the review, the smoke, and the what-if. The numbers stay in `PLAN_v5.md` §10. |
| `a8f39f5` docs-only | `a8f39f5` on PR #19 | That commit's message | Brings `LEARN_H1v4_eb595415.md` onto the H1-v5 docs, byte-identical to PR #15 (`395ef31`). The runscript is unchanged in that commit. |
| H1-v6 re-score | PR #29, eight matches, 2026-10-15 | `docs/poker/LEARN_H1v6_8matches.md` | **HOLD main.** Keep tip v6 and `LATE_3BET`. Fold-to-open is the only miss. H1-v7 is locked in that note and is not coded there. |
