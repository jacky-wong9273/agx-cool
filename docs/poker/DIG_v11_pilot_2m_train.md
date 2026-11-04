# DIG — poker v11 pilot, 2M table-hands (M7)

**Status:** Analysis only. **No MAIN tip. No TEST tip.** `poker/runscript.js` is untouched. Nothing in this note promotes a checkpoint.

**Data:** Jacky’s run commit is `db56e74` (`pilot: train result 261103`, 2026-11-03 09:47 +0800) on `cursor/poker-v11-impl-1bf9` (PR #110 → `train/poker-v11`). Paths below are that tree: `poker/v11/runs/pilot_m7_A{0,1,2}/`. `train/poker-v11` itself is still `b8fc33d`, the same commit as `train/poker-v10`. The runs are not on `train/poker-v11` until #110 lands.

**Readout added here:** `poker/v11/pilot_compare.py` on those artifacts, including `--fresh --fresh-seed 91129001 --fresh-deals 3000` (CPU, 4 workers). That is the plan’s third seed set. It rescores the gate-clean league nets only. It does not rescore diagnostic panels.

**MAIN, unchanged.** Platform version 10, `net3_h505000_mbb+96`, `code_hash` `9fb1d1cdee0b6443…`. Soft-watch n=1021 (main `1c8454a`, `docs/poker/traces/softwatch_n1021_summary.json`): mean **+839.52** mbb/hand, legal PASS, VPIP/PFR PASS, premium **FAIL 1/6096**, fat-tail WARN (`fat_dom` false, war2/job 28.7), recommend **ROLLBACK**. This DIG does not flip that.

---

## Executive findings

Three arms finished 2,000,000 table-hands on the v11 loop (GRU + the v10 reward, duplicate-panel selection, MAIN v10 pinned, escalators seated, heat off, reward cap off). The arm the written M7 rule adopts is **A2** (`--tables 128 --accum 16`): its gate-clean best net is **+533 ± 85** paired mbb/hand ahead of A0’s best (LCB90 **+393**). A fresh seed keeps that order (composite Spearman **1.00**, A2 `net1` fresh composite **+844**, LCB90 **+682**).

The league files understate how the population moved. The premium-fold gate rejected **19/20** A0 confirms, **15/15** A1 confirms, and **12/18** A2 confirms. A0’s only saved snapshot is `net5` at 250k (LCB **+57.7**). A1 saved nothing. A2’s saved best (LCB **+584.7** at 2M) is 85 LCB behind a 2M confirm that folded four premiums, all on the diagnostic `discrete_v1x5` panel, which is fewer than MAIN v10’s **6/167** on that same panel.

Every gate-clean net **loses to MAIN v10 on `mixed5`** on both the confirm seed and the fresh seed, and loses to v10 by about **−2,600** paired mbb on `esc5x5` (confirm, ~8 SE). The headline composite is “lose less than v10 loses to H1-v7 and v8, and beat five copies of v10.” Absolute mbb versus H1-v7 for A2’s best is **+5.5** on the confirm seed and **−144** on the fresh seed.

Do not start the 20M run from this readout alone. Do not resume these checkpoints into `--hands 20000000`. Smoke the three A2 league snapshots on platform (d) and war first. Tip only after Expert re-smoke and Jacky’s yes.

---

## What was trained

`poker/v11/pilot_m7.sbatch` array 0–2, `--hands 2000000`, seed `20261018`, panel seed `91110001`, confirm seed `91119001`. Args stored in each `latest.pt` match the sbatch. `--init-from` is empty (O1 / arm A3 was not in this push). `--escalators 1`, `--heat-fold-bias 0`, `--reward-cap-bb 0`, `--spr-jam-cap-bb 0`, `--pfsp-mbb-scale 10000`.

| Arm | Launch | Updates | Decisions / net / update | Wall | Panel CPU | League |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| A0 | `--tables 8 --accum 4 --adv-norm batch` | 62,500 | **17.97** | 31,334 s (8.7 h) | 416 s | 1 net, LCB +57.7 |
| A1 | A0 + `--adv-norm running --adv-beta 0.99` | 62,500 | **22.33** | 34,722 s (9.6 h) | 368 s | **empty** |
| A2 | `--tables 128 --accum 16 --adv-norm batch` | **977** | **1,255.5** | **7,621 s (2.1 h)** | 392 s | 3 nets, best LCB +584.7 |

Plan §2.4 expected ~18 and ~1,165 decisions. Measured values are those. A2 is the batch the plan asked for, and it is the short wall-clock arm. Anneal at 2M is the **end** of the schedule (`eval.csv` last row: lr `3.00e-05`, T `1.000`, eps `0.050`, ent `0.0080`), because `--hands` was 2M (`train.py`: `frac = st["hands"] / target`).

`roll_mbb` and `roll_mbb_train` are identical on all 2,000 `eval.csv` rows of every arm (`train_cap_hit = 0` in `latest.pt`). End-of-window mean roll (learnables vs the table, not the panel): A0 **+402**, A1 **+744**, A2 **+347**.

---

## What is good (keep)

1. **The run is legally and mechanically healthy.** `latest.pt` `st`: `illegal = 0`, `heat_spots = 0`, `train_cap_hit = 0`, `fold_dist_streak = 0` on all three arms. `stop_reason` is absent. `export_net0.pt` was written, which `train.py` does only after the illegal check. Heat and both reward caps are the held-off defaults (V11-H1). Fold-dist abort cannot fire before 5M. Reference confirms are bit-identical across arms, and v10 versus itself on `v10x5` is **+0.0** (`best3.json` `reference_confirm`). Platform mbb is in force.

2. **A2 wins the written M7 rule, and the fresh seed agrees.** `pilot_compare.py` decision: **adopt A2**, `a2_retry_lr_x2 = false`.

   | Comparison | Composite mbb | SE | LCB90 |
   | --- | ---: | ---: | ---: |
   | A0 best vs v10 (confirm) | +211.9 | 93.7 | +57.7 |
   | A2 best vs v10 (confirm) | +745.3 | 97.6 | +584.7 |
   | A2 best − A0 best (paired, confirm deals) | +533.4 | 85.1 | **+393.4** |
   | A2 final-6 mean vs v10 | +724.1 | 90.1 | +575.9 |
   | A2 final-6 − A0 final-6 | +681.7 | 58.4 | +585.6 |
   | A2 `net1` fresh seed vs v10 | +844.2 | 98.9 | **+681.5** |

   Fresh set (`91129001`, 3,000 deals, the four gate-clean snapshots): composite Spearman **1.00**, mean confirm-to-fresh shift **−0.78 SE** (fresh is higher), `overfit = false`. H1-v7 Spearman 1.00, v8 0.80. A2’s pool actually refreshed: saved snapshots at 500,224, 1,250,560, and 2,000,000 hands. That is the failure mode v10 had on the old 200-hand key (pool frozen by 770k) and A2 did not repeat it among nets the gate allowed in.

3. **Keep the locked stack.** GRU H=128, R1/R2/R3, size aux 0.03, escalator floor 0.40 / cap 1.50, v10 pinned, heat off, caps off. Escalators were seated for the whole run (PFSP sample share: A0 **37.8%**, A1 **41.0%**, A2 **31.6%**). `v10_live` is a real opponent in the data: A2’s learnables finish **−469** mbb/hand against it (`latest.pt` `pfsp`), so the pin is the hard matchup, not a label. The premium gate, as a **tip** rule, matches the live failure (1/6096). The training veto is the issue in the next section, not the existence of the check.

---

## Issues to solve (ranked)

### 1. Selection: the premium gate is freezing the pool (M5 falsifier fired)

M5’s falsifier: if the gate fires on more than 20% of snapshots, check the definition before calling it a policy defect (`docs/poker/PLAN_v11_pretrain_2026-10-31.md`, on the review branch / PR #109). It fired.

| Arm | Screen gate fail (4 panels, 500 deals) | Confirm gate fail (8 panels) | Clean | Diag-only fail | Selection-panel fail |
| --- | ---: | ---: | ---: | ---: | ---: |
| A0 | 14/48 (29%) | **19/20 (95%)** | 1 | 10 | 9 |
| A1 | 27/48 (56%) | **15/15 (100%)** | 0 | 5 | 10 |
| A2 | 21/48 (44%) | **12/18 (67%)** | 6 | 4 | 8 |

Confirm behaviour sums premium folds over the four composite panels **and** the four diagnostics (`train.py` `_confirm`: `panels + diag_panels`). `discrete_v1x5` is diagnostic, 1,000 deals, and it is where almost every diag-only reject lives. On that panel MAIN v10 itself has **6 folds / 167 premiums** (`reference_confirm.discrete_v1x5`). v10 would fail this gate.

Consequences, from `panel.csv` / `best3.json` `gate_rejects`:

- **A0** saved only `net5 @ 250000`, LCB **+57.7**. Eight later confirms have a higher LCB and **none** passed. The best of those is `net2 @ 1,000,000`, LCB **+319.9**, 15 folds (2 on `v10x5`, 13 on `discrete_v1x5`). A diag-only reject at 500k (`net5`, LCB **+319.6**, 6 folds, all `discrete_v1x5`, the same count as v10) would have replaced the saved net. M3’s falsifier fires: `best:` stopped at **12.5%** of the run while later confirms and the screen mean moved (screen mean composite −576 at 250k, +114 at 2M).
- **A1** admitted nobody. Diag-only confirms would have filled a league (best `net4 @ 1,250,000`, LCB **+570.5**, 22 folds, all `discrete_v1x5`). The late nets that look strongest still fail the **selection** panels: final `net4` LCB **+857.2** has 1 fold on `v10x5` and 2 on `mixed5`. A1’s final-6 mean versus v10 is **+897**, LCB **+757**, and versus A0’s final-6 the paired LCB is **+765**. The written rule cannot adopt A1, because adoption keys off a gate-clean best net and A1 has none.
- **A2**’s highest confirm is `net2 @ 2,000,000`, composite **+829.7**, LCB **+669.6**, **4 folds, all on `discrete_v1x5`**, zero on h1v7 / v8 / v10 / mixed. It was not saved. `net5 @ 2,000,000` (LCB **+620.9**, 4 folds, same panel) was not saved either. The saved #1 is `net1` at LCB **+584.7**.

The coordinator paste `league … net5@250000:+58; gate_rejects=19 entered=[]` is the **final PANEL line of A0**. `entered=[]` is that eval’s new admissions. The league still holds the 250k net (`pool` contains `best:net5_h250000_lcb+58.pt`). It is not a description of A1 or A2.

**AD choice, before another train.** Keep zero premium folds on the four composite panels as the **tip** gate (that is the live rule). Stop letting a diagnostic panel veto `best:`. Split pool admission from tip eligibility so one to four folds cannot freeze PFSP for the rest of the run. Recomputing admission with diagnostics ignored would put A2’s `net2 @ 2M` (LCB +669.6) on top and would give A0 and A1 a non-empty league. Do that as a readout on the saved `panel/*.npz` before spending a rerun. A1’s late selection-panel folds are a separate, real gate event; do not waive those by calling them a logging bug.

### 2. The composite can look like +600 while the net is behind v10 on the field that includes wars

Composite = mean paired mbb versus MAIN v10 on `h1v7x5`, `v8x5`, `v10x5`, `mixed5`. Diagnostics (`esc3x5`, `esc4x5`, `esc5x5`, `discrete_v1x5`) are reported and then ignored by `C` (`poker/v11/DESIGN.md`, “Pick: duplicate panel”).

A2 saved best, `net1 @ 2,000,000`, confirm deals (absolute mbb is the candidate; paired is candidate − v10):

| Panel | In C? | Paired | v10 absolute | Candidate absolute | Candidate VPIP/PFR/all-in | Commit / VPIP |
| --- | --- | ---: | ---: | ---: | --- | ---: |
| h1v7x5 | yes | **+706** | −700 | **+5.5** | 15.5 / 7.7 / 9.7 | 63% |
| v8x5 | yes | **+1,385** | −1,555 | **−171** | 19.2 / 12.4 / 11.4 | 60% |
| v10x5 | yes | **+1,086** | 0 | +1,086 | 13.5 / 7.9 / 9.1 | 68% |
| mixed5 | yes | **−195** | +1,539 | +1,344 | 14.9 / 8.1 / 8.4 | 58% |
| esc3x5 | diag | **−854** | +4,128 | +3,274 | 15.1 / 7.1 / 8.9 | 59% |
| esc4x5 | diag | **−381** | +452 | +71 | 14.1 / 6.4 / 8.3 | 59% |
| esc5x5 | diag | **−2,585** | **+2,713** | **+128** | 14.7 / 6.8 / 8.5 | 58% |

Same shape on the other two saved A2 nets and on A0’s saved net (A0 `esc5x5` paired **−2,654**, absolute **+60** versus v10’s +2,713). v10’s own confirm style on these deals: h1v7 VPIP/PFR **25.0/23.4**, all-in class **0.0%**, commit/VPIP **12.5%**, absolute **−700**. v10’s money on `esc5x5` is **+2,713** with all-in class **0.1%**.

Fresh seed, same four nets, `mixed5` paired versus v10: A0 **−122**, A2 `net5` **−197**, A2 `net2` **−449**, A2 `net1` **−558** (LCB **−966**). Every gate-clean net is behind v10 on `mixed5` on both seeds. Rank order among those losses is unstable (mixed5 Spearman **−0.40**, n=4).

`v10x5` fresh Spearman is **0.40**. `pilot_compare.py` sets `drop_v10x5 = true`. The plan’s rule is to drop `v10x5` from the composite when that Spearman is under 0.5. n=4 is a coarse rank test, so treat the flag as the trigger the plan wrote, and check the average before obeying it blindly. Dropping `v10x5` on the fresh seed (mean of h1v7, v8, mixed5):

| Net | 4-panel LCB90 | 3-panel (no v10x5) LCB90 |
| --- | ---: | ---: |
| A0 `net5 @ 250k` | +249 | **+38** |
| A2 `net5 @ 500k` | +640 | **+410** |
| A2 `net2 @ 1.25M` | +628 | **+334** |
| A2 `net1 @ 2M` | +682 | **+361** |

A2 still leads. The adoption does not depend on `v10x5`. The mixed5 / esc5 hole does not go away when `v10x5` is removed: those panels are why the 3-panel LCB is hundreds of mbb lower than the 2-panel (h1v7+v8) LCB.

**AD choice.** Decide whether `esc5x5` (and the mixed5 loss) belongs in `C` before a 20M run. Leaving it as a diagnostic means the trainer will keep promoting nets that harvest v10’s H1-v7 and v8 losses and give back v10’s escalator profit. Putting it into `C` changes who gets saved. That is a selection change, and it wants a Jacky/Expert call, not a silent edit.

### 3. Size and all-in class: escalator PFSP seated the rules and did not train the war

Greedy all-in **class** rate on the confirm deals (share of hands that took the all-in action, not “committed”):

| Policy | h1v7 all-in | h1v7 PFR/VPIP | h1v7 commit/VPIP | v10x5 all-in |
| --- | ---: | ---: | ---: | ---: |
| MAIN v10 | **0.0%** | 0.94 | **12%** | **0.0%** |
| A0 saved `net5 @ 250k` | **18.4%** | 1.00 | **100%** | **16.3%** |
| A2 saved `net5 @ 500k` | 8.3% | 0.99 | **100%** | 8.3% |
| A2 saved `net2 @ 1.25M` | 10.6% | 0.40 | 58% | 10.0% |
| A2 saved `net1 @ 2M` | 9.7% | 0.50 | 63% | 9.1% |

A0’s saved net is a jam machine (VPIP = PFR = all-in class, every voluntary hand commits). A2’s later saved nets do call and do not commit every VPIP hand. They still take the all-in class on ~10% of hands, against v10’s ~0% on the same deals. v10’s esc5 profit is a sized-raise policy, not an all-in-class policy.

Training counters in `latest.pt` are cumulative over explored decisions, AA/KK/QQ only (`premium_allin / premium_spots`):

| Arm | Premium decisions | All-in rate | Raise rate |
| --- | ---: | ---: | ---: |
| A0 | 176,285 | **0.149** | **0.103** |
| A1 | 114,351 | 0.478 | 0.293 |
| A2 | 89,542 | **0.787** | **0.047** |

The coordinator paste `premium_allin_rate 0.15` / `premium_raise_rate 0.10` matches **A0** (0.1488 / 0.1031). It does not describe A2. On A2, monster decisions jam about four times in five and size-raise about one time in twenty. The size head is present (aux coef 0.03) and the explored premium mass barely uses it.

PFSP did seat esc3/esc4/esc5 for the whole run. It did not upweight them. End weights use floor 0.05, power 1, mbb scale 10,000, then the escalator clamp `[0.40, 1.50]` (`league.py::pfsp_weight`, `escalators.py::adjust_escalator_weights`). A few hundred mbb of loss adds a few hundredths to the weight (`500 / 10000 = 0.05`), the same size as the floor, and the clamp then pins every escalator at **0.40**. The cap never binds.

| Arm | vs esc3 mean mbb | vs esc4 | vs esc5 | vs v8 | vs v10_live | Escalator weight |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| A0 | +391 | +74 | +47 | **−311** | **−224** | all 0.40 (floor) |
| A1 | +603 | +189 | +208 | −141 | −25 | all 0.40 |
| A2 | +285 | −104 | −114 | **−461** | **−469** | all 0.40 |

Learners are ahead of the escalators under exploration (A2 is only ~100 mbb behind esc4/esc5, which still clamps to the floor). The opponents they lose chips to are **v8 and v10_live**. That is the same PFSP geometry the pre-train plan measured on v10: weights stay near the floor, and the escalator prior is a seat share, not a curriculum that hunts the war. Greedy `esc5x5` then shows the gap the explored mean hid: v10 **+2,713**, pilot nets about **0 to +150**.

`train.log` is not in `db56e74`. V11-M6 asked for it. `poker/v11/.gitignore` ignores `runs/slurm/`, `runs/smoke*/`, and `runs/*/panel_tmp/`, not `train.log`. The windowed `dist[f,c,r,a]` line (the paste’s fold ~0.69 / raise ~0.07 / all-in ~0.12) is stdout and is **not in the pushed files**. Do not treat that mix as measured. The cumulative counters above are measured. The next run should commit `train.log`.

### 4. Budget: do not resume 2M into a 20M horizon, and do not extend A0

Among A2’s **gate-clean** nets, LCB goes +578 at 500k, +565 at 1.25M, +585 at 2M. The 500k-to-2M move is **+7**, inside an SE of ~95. Screen mean composite was already +793 at 500k and +821 at 2M (peak +1,194 at 1.25M). Extra hands on this objective, with this gate, did not move the saved frontier.

A1’s screen mean did rise (about +466 at 250k to about +980 at 2M) and its final-6 panel is the strongest of the three, and the gate saved none of it. More A1 hands without a gate change repeat an empty league.

Resume math (`train.py` `lr_at` uses `st["upd"]` against `total_updates` from the **new** `--hands`; the explore schedule uses `st["hands"] / target`). A2 ended at update 977 of 977, fully annealed. `RESUME=1 HANDS=20000000` on that checkpoint makes the new horizon ~9,766 updates, so update 977 sits at the start of the cosine and `frac` falls from 1.0 to 0.1. Learning rate, temperature, ε, and entropy all reopen. If a longer run is wanted, start it fresh with `--hands` equal to the budget so the anneal matches the run. A2’s 2.1 h for 2M is the shape that fits a 48 h Slurm wall; A0’s 8.7 h does not scale the same way.

---

## Early-best versus the rest of the run

| Question | A0 | A1 | A2 |
| --- | --- | --- | --- |
| When is the saved peak? | 250k, LCB +57.7, and it never moves | no save | 2M, LCB +584.7, with 500k (LCB +578) still in the top 3 |
| Did a later confirm score higher? | Yes. Best confirm LCB +319.9 at 1M. Eight confirms beat +57.7. All eight failed the gate | Yes. Best confirm LCB +857 at 1.75M. All 15 failed the gate | Yes. `net2 @ 2M` LCB +669.6 failed on 4 diagnostic folds. Saved peak is the end of the run, by +7 over 500k |
| Screen mean composite, first eval → last | −576 → +114 | +466 → +980 | +632 → +821 (peak +1,194 at 1.25M) |
| v10 “early best then nothing” analogue | Yes, and the cause is the gate, not the old 200-hand key | Empty league from the first eval | No freeze. The metric gain after 500k is noise |

---

## M7 rule, applied literally

`pilot_compare.py` on the pushed runs:

- A1 has no best net, so it is not a contender.
- A2’s best composite (+745) is above A0’s (+212), and the paired LCB90 versus A0 is +393 > 0.
- **Adopt A2. Do not retry A2 at 2× learning rate** (`a2_retry_lr_x2 = false`).
- Fresh composite does not overfit. `drop_v10x5 = true` (Spearman 0.40). See issue 2. Dropping that panel on these four nets still leaves A2 ahead.

Adopting A2 means “the next training arm is the large batch,” not “tip `net1_h2000000`.” INTENT’s pre-tip gates are still open: this fresh seed is the M2 falsifier, not a TEST soft-watch, and esc5 was not on the fresh seed. Confirm-seed esc5 paired is about −2,600 ± 310, so the sign is not a 1,000-deal fluke, and it is still one seed.

---

## Recommended next steps

No launch and no tip from this note.

1. **Expert smoke, platform (d) and war, these files only** (all gate-clean, all under `poker/v11/runs/` at `db56e74`):
   - `pilot_m7_A2/snapshots/net1_h2000000_lcb+585.pt` — saved #1, LCB +584.7, fresh LCB +682. First smoke.
   - `pilot_m7_A2/snapshots/net5_h500224_lcb+578.pt` — saved #2, the tight jam (commit/VPIP 100%). The within-A2 early contrast.
   - `pilot_m7_A2/snapshots/net2_h1250560_lcb+565.pt` — saved #3, the calling mix (PFR/VPIP 0.40).
   - Optional control, only if (d) has room: `pilot_m7_A0/snapshots/net5_h250000_lcb+58.pt`.
   - Do not smoke `export_net0.pt`. `train.py` writes it as an export check, and A2’s final `net0` failed the gate (7 premium folds).
2. **AD, before any 20M job.** Fix what may enter `best:` (issue 1). Decide `v10x5` and whether `esc5x5` joins `C` (issue 2). Re-rank the saved confirm npz under the chosen rule, including A1, before paying for a rerun. A1’s weights are only in `pilot_m7_A1/latest.pt` (no snapshot was written).
3. **If Jacky then says go on a longer train:** new `--out`, A2 batch (`tables 128`, `accum 16`), `--hands` set to the full budget, gate definition already changed. Do not `RESUME=1` the 2M `latest.pt` into a 20M horizon. Commit `train.log` with the run (M6).
4. **Hold.** No anti-war reward, no heat, no cap, no tip, until the smokes exist. Live fat-tail is still WARN and still not `fat_dom`; this pilot did not produce a greedy policy that keeps v10’s esc5 profit.

---

## Open questions for AD

1. Pool admission versus tip gate. Should `best:` accept a confirm with zero folds on the four composite panels and a non-zero count only on `discrete_v1x5`, given v10’s own 6/167 there? A2 `net2 @ 2M` (LCB +669.6, 4 such folds) is the concrete case.
2. `drop_v10x5` fired at n=4 (Spearman 0.40). Drop it for the next train, or require a larger fresh set first? The 3-panel recomputation on this set still prefers A2.
3. Does `esc5x5` enter the composite? Every saved net is about −2,600 paired versus v10 there, and `mixed5` (which already deals escalators) is negative versus v10 on both seeds.
4. Is A2’s premium all-in rate of 0.79, with sized-raise rate 0.05, acceptable monster play or a size-head failure the aux term is not fixing?
5. Who runs the (d)+war smoke, and on which of the three A2 snapshots first? This note’s order is `net1 @ 2M`, then `net5 @ 500k`, then `net2 @ 1.25M`.

---

## Paste check (coordinator, ~390k and done)

| Paste claim | Repo |
| --- | --- |
| esc3/esc4/esc5 and `v10_live` in the pool | Yes. `best3.json` `pool`, and `latest.pt` `pfsp` hands on each id. Weights are the floor, not a rising war curriculum (issue 3). |
| `illegal=0`, `heat_spots=0` | Yes, all three arms, `latest.pt` `st`. Also `train_cap_hit=0`. |
| League at done only `net5@250000:+58`, `gate_rejects=19` | **A0 only.** Score in json is **+57.7** (filename rounds to `lcb+58`). Rejects 19. A1 rejects 15 and saves nothing. A2 saves three nets and rejects 12. |
| `entered=[]` | The last eval’s new list, on A0. The 250k eval did enter `net5`. |
| dist fold ~0.69, raise ~0.07, all-in ~0.12 | **Not in the push.** No `train.log`. |
| premium all-in 0.15, raise 0.10 | **A0 cumulative** 0.1488 / 0.1031. A1 is 0.48 / 0.29. A2 is 0.79 / 0.05. |
| Mid-train ~390k as a strategy checkpoint | Anneal there is still hot (`eval.csv` near 390k: lr `2.85e-4`, T `1.242`, eps `0.131`). Not a saved league point except by accident of the 250k grid. |

---

## Sources

- Runs: `poker/v11/runs/pilot_m7_A{0,1,2}/{best3.json,panel.csv,eval.csv,latest.pt,panel/confirm_*.npz,panel/ref_confirm.npz}` at `db56e74`.
- Launch and rule: `poker/v11/pilot_m7.sbatch`, `poker/v11/pilot_compare.py`, `poker/v11/train.py` (`_confirm`, `lr_at`, fold/heat counters), `poker/v11/DESIGN.md` (composite, PFSP, gate), `poker/v11/league.py`, `poker/v11/escalators.py`.
- Plan / intent (PR #109, not on this commit): `docs/poker/PLAN_v11_pretrain_2026-10-31.md`, `docs/poker/INTENT_v11.md`.
- MAIN soft-watch: `docs/poker/traces/softwatch_n1021_summary.json` on main `1c8454a`.
