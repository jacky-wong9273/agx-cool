# GUI-MOCK-1 fidelity

Speech/name: **GUI-MOCK-1**. Tables and locked rules. No imitator. The policy below is the reviewed head `faea8d788e3422dd6b4318ba472dc7ca0f22d38a`. After Jacky's GO it was concatenated, without a table change, into `poker/runscript.js` and posted to MAIN as version 11.

Package: gui entry `263275f8-5dc2-4e76-a573-e4a9383c68f0`, competition `b70f410e-2e0b-5136-8883-2e81f340cb7e`. 20 official public replays.

## Replay sha256

**20/20 match** the manifest (hash and byte size). Re-hashed after download from `https://agx.cool/api/v1/jobs/{job_id}/replay.json`. Raw files stay in `$HOME/v11a_out/gui_mock1_manual/replays/` and are not committed.

## Extractor

Player-id, not seat-index. Gui's participant index is the job roster seat of `display_name == "gui"` (it matches the manifest seat on all 20 jobs). An act is kept only when `event["player"]` equals that index.

Williams reseating (`seating_id` `williams-private-relabel-v1`) changes `A` (seat → player) every rotation. Across all 40,270 acts, a filter of physical `seat == gui participant index` would have taken **5,629** opponent acts and missed **5,403** gui acts. `c8fe5967-c377-4407-a687-74bcc5697b8c` is the only job whose gui participant index is 3.

Chip state was checked against the replay frame immediately before every act: **40,270/40,270** match. Recorded actions sit in the reconstructed legal set: **40,270/40,270**. Holes present **4,800/4,800**. `auto` **0**. Starting stack **10,000** every hand.

Decisions: **6,470** (preflop 5,062, flop 803, turn 411, river 194). Train 16 jobs: **5,187**. Holdout 4 jobs: **1,283**, per job 313 / 318 / 350 / 302.

## Locked cells (holdout)

| Cell | Result | Count |
| --- | --- | --- |
| Limp on unopened first action | pass | 0 / 469 |
| Unopened raise snaps to 2.5bb UTG–BTN or 3.0bb SB | pass | 118 / 118 |
| SB vs one raise call | pass | 0 / 116 |
| HU flop not-facing bet rate ≥ 0.95, every bet snapped to 75% pot | pass | 72 / 72 bets, 72 / 72 sizes |
| MW flop not-facing check rate ≥ 0.90 | pass | 15 / 15 |
| BB vs one raise call share ≥ 0.45 and call > fold | pass | call 65, fold 42, raise 3 (n=110, share 0.591) |

Holdout HU flop labels: **55/72** bets sit in the 0.60–0.85 pot bucket, median **0.75**. The policy still snaps all 72 of its bets to 75% pot. Six HU turn bets are all-in because 75% of the pot is above `maxRaiseTo`; those are shove-like, not raises to `maxRaiseTo` or above. Every smaller HU flop/turn bet is the closest legal size to 75% pot.

## Action agreement (holdout, tables only)

| Slice | Agreement | Expected | n |
| --- | --- | --- | --- |
| Overall | 0.862 | 0.865 | 1283 |
| Preflop | 0.893 | 0.890 | 1021 |
| Flop | 0.814 | 0.832 | 145 |
| Turn | 0.683 | 0.717 | 82 |
| River | 0.571 | 0.625 | 35 |

Floors: overall ≥ 0.80, preflop ≥ 0.85, flop ≥ 0.75, turn ≥ 0.60. Turn is 0.683 (56/82). River is report-only (n=35). Train resubstitution, not the pass gate: overall 0.915, preflop 0.958, flop 0.813, turn 0.702, river 0.679.

## Size calibration (holdout)

Reported, not a 100% label-match gate.

- Opens we raise: 118/118 are the legal snap to 250 or 300. Label `to` matches on 93.2% (the rest are the rare non-modal opens; 325 is recorded on the train fit as documentation only).
- 3-bets: seat-modal `to` is UTG/HJ/CO/BTN 850, SB 1000, BB 1020. Label match 54.2% (24 raises), mean absolute error 100.5 chips.
- Raises against a bet use a pot-sized target. Mean absolute error versus the label `to` is 165 chips (181 label raises).
- Vs 4-bet or higher, a raise is all-in.

## Faults

**0**. Every returned action is in `legal`. Sized bets and raises use `to` in `[minRaiseTo, maxRaiseTo - 1]`.

## Imitator

Not shipped. Tables-only clears the locked cells and the action-class floors. No residual net was trained.

## Verdict

**Fidelity PASS**, including the corrected turn floor of ≥ 0.60 (holdout turn agreement 0.683). The same unchanged policy was bundled and is LIVE as MAIN version 11 (`94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`, 215,829 bytes). This branch does not merge to `main`. Rollback remains version 10. Receipt: `docs/poker/traces/2026-11-13_gui_mock1_submission.json`.
