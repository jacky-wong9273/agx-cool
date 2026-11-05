# FINDINGS — poker v11 / Amendment B superseded

**Status:** Findings only. Do not continue the v11 M7 pilot, and do not continue Amendment B §5b, as the next poker train.  
**Seed:** `seed/v8-v11-hybrid`, forked from `main` `1c8454a29bfee27cfd47c4f5c4e2daf0f155b48e`.  
**No tip. MAIN v10 stays LIVE** on its own track until a separate Jacky tip-go. This note does not flip it.  
**`poker/v11/` is not on this branch.** The retired tip `2cd1a6a3640afb2639bbebe2ed301030fcc944bf` held the trainer, the pilot checkpoints, and `data/poker/`. `train/poker-v11` was reset off that tip. Do not resume it.

The pilot numbers are the tables below. This branch does not keep a separate v11 trace file.

## Verdict

Amendment B is a selection-and-clamp patch on a pilot that already showed the wrong objective. Re-smoke #117 **PASS** means the code matches the §5b text. It does not mean the 2M policies are worth a 20M run. The composite can print about +600 mbb while every saved net loses the war v10 actually wins, the size head is barely used on premiums, and the written "LCB90 > 0" bar flips negative once `esc5x5` joins the mean without changing which net would be saved.

## MAIN v10, separate from this train

LIVE tip is `poker/runscript.js`, `net3_h505000_mbb+96`, sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, platform version **10**, landed #107 @ `042dbe82` from `train/poker-v10` `b8fc33d7`. Soft-watch on this main tip:

| When | n | Mean mbb/hand | Premium folds | Call | Doc |
| --- | ---: | ---: | --- | --- | --- |
| 2026-10-29 | 435 | **+806.843** | 0/2640 | KEEP | `docs/poker/SOFTWATCH_MAINv10_net3_h505000_mbb96.md`, `traces/softwatch_n435_summary.json` |
| 2026-11-02 | **1021** | **839.52** (was 833.425 at n=604) | **1/6096 FAIL** | **ROLLBACK** | same narrative; `traces/softwatch_n1021_summary.json` |

n=1021 also: faults 0, VPIP/PFR 24.7%/24.3%, `fat_dom` false, core (abs10k<15) mean **+139.524** (n=564), fat-tail WARN huge10/job ≈ 16.3, war2/job ≈ 28.7. Last tracked job `5450a727` @ 10:10Z. Recommend **ROLLBACK**. **The tip stays LIVE** until Jacky tip-go. v11 was the attempt to train a successor. It did not produce one.

## What v11 trained

PR #110 (`cursor/poker-v11-impl-1bf9` `f5f64792`, folder `poker/v11/`) on top of `train/poker-v10` `b8fc33d7`. Jacky GO on PR #109 @ `f6ab4f5` approved the 2026-10-31 pre-train plan: duplicate-panel selection against pinned MAIN v10, GRU H=128, the v10 reward unchanged (R1 −0.02, R2 −0.20, R3 +0.01), heat off, caps off.

M7 pilot, commit `db56e74` (`pilot: train result 261103`), three arms, 2,000,000 table-hands, seed `20261018`:

| Arm | Batch | Updates | Decisions / net / update | Wall | League the code saved |
| --- | --- | ---: | ---: | --- | --- |
| A0 | tables 8, accum 4 | 62,500 | 17.97 | 8.7 h | one net, `net5` @ 250k, LCB **+57.7** |
| A1 | A0 + running adv-norm | 62,500 | 22.33 | 9.6 h | **empty** |
| A2 | tables 128, accum 16 | 977 | 1,255.5 | **2.1 h** | three nets, best LCB **+584.7** |

Written M7 rule adopts **A2** (paired vs A0 best **+533 ± 85**, LCB90 **+393**). Fresh seed `91129001` keeps the order (composite Spearman 1.00, A2 `net1` fresh composite **+844**, LCB90 **+682**). Legal: `illegal = 0`, `heat_spots = 0`, `train_cap_hit = 0` on all three arms. That health does not make a tip. DIG #113 says do not resume these checkpoints into `--hands 20000000`.

Sources, as recorded on retired tip `2cd1a6a3` and in the PRs below. Those files are not on this branch:

- DIG: PR #113, `docs/poker/DIG_v11_pilot_2m_train.md` @ `d38db85f` (`cursor/dig-v11-pilot-2m-9afe`). Open, not merged.
- REVIEW: PR #115, `docs/poker/REVIEW_v11_pilot_locks_second_opinion.md` @ `741f082a` (`cursor/review-v11-pilot-locks-2850`). Open.
- INTENT Amendment B §5b: PR #114, `docs/poker/INTENT_v11.md` @ `3106fa20`, merged.
- Train code: PR #116 `01ba2985` (`cursor/amendment-b-train-b6c6`).
- Re-smoke: PR #117, `docs/poker/RESMOKE_v11_amendment_b_train.md`, land `2cd1a6a3`. **PASS** on gates B1–B4, B7, and the B5 deferral. No GPU result. No (d) mbb. No war counter.

## Why Amendment B is not a design to continue as-is

### 1. The premium gate froze the pool, and the fix does not create the missing weights

Confirm summed premium folds over the four composite panels **and** the diagnostics. `discrete_v1x5` is where the veto lived. MAIN v10 itself is **6/167** there and **0** on every other confirm panel, so v10 would fail the gate that trained v11.

| Arm | Confirm gate fail | Clean saves |
| --- | --- | --- |
| A0 | **19/20** | 1 (`net5` @ 250k, LCB +57.7). Later confirms up to LCB +319.9 were rejected |
| A1 | **15/15** | 0. Final-6 mean vs v10 about **+897** and none of it entered `best:` |
| A2 | **12/18** | 6. Highest confirm `net2` @ 2M, LCB **+669.6**, **4 folds all on `discrete_v1x5`**, was not saved |

§5b B1 splits the gate: 0 composite folds may enter `best:` even with diagnostic folds; one composite fold still rejects. #115 and #117 agree the arithmetic. Under that split, A2's top 3 would be `net2` @ 2M, `net5` @ 2M, `net1` @ 2M. **`net2` @ 2M and `net5` @ 2M were never written to `snapshots/`.** They exist only inside `latest.pt`. Re-ranking CSV cannot rebuild the PFSP those nets would have produced for the rest of the 2M. A1's split-gate leaders are mid-run and gone.

### 2. Composite ≠ the field, and putting esc5 into C does not pick a war policy

Composite was the mean paired mbb versus MAIN v10 on `h1v7x5`, `v8x5`, `v10x5`, `mixed5`. Diagnostics, including `esc5x5`, were ignored by `C`.

A2 saved best, `net1` @ 2,000,000, confirm deals (candidate − v10):

| Panel | In the old C? | Paired | v10 absolute | Candidate absolute |
| --- | --- | ---: | ---: | ---: |
| h1v7x5 | yes | **+706** | −700 | **+5.5** |
| v8x5 | yes | **+1,385** | −1,555 | **−171** |
| v10x5 | yes | **+1,086** | 0 | +1,086 |
| mixed5 | yes | **−195** | +1,539 | +1,344 |
| esc5x5 | was diag | **−2,585** | **+2,713** | **+128** |

Every gate-clean net loses to v10 on `mixed5` on both the confirm seed and the fresh seed (A2 `net1` fresh mixed5 **−558**, LCB **−966**). Absolute mbb versus H1-v7 for that best net is **+5.5** confirm and **−144** fresh. v10's esc5 money is a sized-raise policy (all-in class **0.1%**). The pilot nets are about **0 to +150** absolute there.

§5b B2 adds `esc5x5` as a fifth **equal** panel. No war-weight (none was locked). #115: across A2's 18 confirms, esc5 paired spans only **−2783 to −2491**. Pearson of 4-panel LCB vs 5-panel LCB is **0.991**. Same top 3, same order. Best LCB **+669.6 → −18.2**. The label changes. The policy does not. "Composite LCB90 > 0" would then reject every A2 confirm. That is a gate that fails closed, not a trainer that learned the war.

B3: do not drop `v10x5` on the fresh Spearman **0.40 at n=4**. Dropping it is also unnecessary for adopting A2, and without it the five-panel means go negative.

### 3. Escalators were seated and not hunted; the size head did not move

End of A2, explored mean mbb: esc5 **−114**, `v10_live` **−469**. Raw PFSP weight on esc5 is already **~0.388**. Floor 0.40 adds **+0.012**. Draw share of the three escalators **25.8% → 25.1%** if the floor drops to 0.20. Loss rate, not the clamp, sets the weight. Cutting `--pfsp-mbb-scale` so −114 matters makes `v10_live` −469 several times larger, and the escalator clamp does not apply to `v10_live`. #115 tells the code to leave power at 1 and scale at 10,000. §5b B4 does that. The honest reading is a one-point share change, not a war curriculum.

Explored premium all-in rate (AA/KK/QQ, any street, whole anneal):

| Arm | Premium decisions | All-in | Raise |
| --- | ---: | ---: | ---: |
| A0 | 176,285 | 0.149 | 0.103 |
| A1 | 114,351 | 0.478 | 0.293 |
| A2 | 89,542 | **0.787** | **0.047** |

Greedy all-in **class** on the h1v7 confirm deals is ~9–12% for the later A2 nets, with commit/VPIP ~60%, against v10's **0%** and **12%**. A0's only saved net is a jam (commit/VPIP 100%). `--reward-cap-bb` and `--spr-jam-cap-bb` skip premiums. `size_shortfall_loss` is a hinge on a taken postflop raise; an all-in is a different class. Heat skips premiums and stays off.

**B5 leave-off:** soft size/SPR (candidate −0.05 at open, stack ≥ 0.50, non-premium) is **deferred**. Do not implement it by flipping the cap, the SPR jam cap, the size aux, or heat. #117 confirms those defaults are unchanged and no `--soft-size` flag exists. The monster-jam rate is therefore untouched by Amendment B.

### 4. Do not resume 2M into 20M

A2 ended at update 977 of 977, fully annealed (lr 3.0e-5, T 1.00, ε 0.05, ent 0.008). `RESUME=1 HANDS=20000000` puts update 977 at cosine **t ≈ 0.053**, lr **~3.0e-4**, ε **0.14**, and reloads Adam. Among gate-clean A2 nets the LCB path is **+578 → +565 → +585**. The 500k-to-2M move is **+7** against an SE of ~95. More hands on this objective and this gate did not move the saved frontier.

§5b B7 and #117: the trainer now refuses a resume whose saved `--hands` differs. **WARN** from the re-smoke: `RESUME=1` with the **same** `HANDS=2000000` is not refused. The loop body does not run, and the final panel still runs under the new five-panel default and can rewrite `best:`. Do not point `RESUME=1` at `runs/pilot_m7_A2` (or A0/A1). `--init-from` of the 2M checkpoint is weights-only and is allowed only when a later Jacky yes names the file. This seed does not name one.

`train.log` was not in `db56e74`. The windowed `dist[f,c,r,a]` line is not a measured file. `panel.csv` / `eval.csv` on the post-`f111a25` tree are the `db56e74` bodies appended twice. #117 dedupes in the test and does not rewrite the files. A re-rank has to dedupe first.

### 5. No platform smoke, so there is no tip candidate

§2 smoke list is the **old** league, and even that smoke was never run:

1. `poker/v11/runs/pilot_m7_A2/snapshots/net1_h2000000_lcb+585.pt`
2. `poker/v11/runs/pilot_m7_A2/snapshots/net5_h500224_lcb+578.pt`
3. `poker/v11/runs/pilot_m7_A2/snapshots/net2_h1250560_lcb+565.pt`

#117 searched this repo and `main` and found no CLI that reports platform (d) mbb plus war counters for those files. Seed 9102 in the INTENT is not that smoke. `export_net0.pt` is not a pick. Split-gate `net2` @ 2M and `net5` @ 2M have no snapshot files.

B6: tip eligibility is multi-seed platform (d) plus war counters, not composite LCB. AD does not tip. Those counters do not exist. MAIN soft-watch stays ROLLBACK on the live v10 tip, which is a different decision from promoting any v11 net.

## What the reset removed

Retired `train/poker-v11` @ `2cd1a6a3640afb2639bbebe2ed301030fcc944bf` was about 175 MB: `data/poker/` ~129 MB (consolidated versions 1–9, not v11 match dumps) and `poker/v11/` ~46 MB (trainer, frozen v10, pilot `best3.json` / `panel.csv` / `eval.csv` / `latest.pt` / snapshots). That tree is not on this branch. `poker/v8`, `poker/v9`, and `poker/v10` stay. They are not v11 spill. `poker/runscript.js` was not part of the reset.

## Leave-off for the rewrite

1. `train/poker-v11` starts from this seed. Do not resume `2cd1a6a3`.
2. Do not treat #117 PASS as a go to train. The pass is "the patch matches §5b." §5b itself leaves B5 unimplemented, forbids the 2M→20M resume, and says composite LCB is not a tip.
3. A successor has to be scored on the field v10 wins (`esc5`, mixed, war counters), not on a mean that is carried by beating v10's losses to H1-v7 and v8.
4. `poker/runscript.js` stays the LIVE v10 tip. ROLLBACK is a recommendation already on `main`. This seed does not post a replacement.
