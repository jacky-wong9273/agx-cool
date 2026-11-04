# REVIEW — v11 M7 pilot locks, second opinion

**Status:** Analysis only. **No MAIN tip. No TEST tip.** No `train.py` change. No 2M→20M resume. No new training paradigm.

**Reads:** [PR #113](https://github.com/jacky-wong9273/agx-cool/pull/113) `docs/poker/DIG_v11_pilot_2m_train.md` @ `d38db85`. Runs at `db56e74` (`pilot: train result 261103`), now on `train/poker-v11`. Code on this branch: `poker/v11/train.py`, `league.py`, `escalators.py`, `panel_eval.py`, `reward_xform.py`, `gae.py`, `pilot_compare.py`, `pilot_m7.sbatch`. Locked INTENT is `docs/poker/INTENT_v11.md` @ `a355908` (V11-M5, H1, H3).

**What was recomputed.** Confirm composites, the premium-fold split, the top-3 counterfactual, and the A2−A0 paired gaps were rebuilt from `panel/*.npz` and from `panel.csv`. PFSP weights were rebuilt from each `latest.pt`. The fresh seed (`91129001`) was **not** rerun; fresh Spearman and fresh `mixed5` below are the DIG’s.

**File hazard on `f111a25`.** `league_best` and `gate_rejects` match `db56e74`. `panel.csv` is the `db56e74` body appended twice, and `eval.csv` is the same copy twice with a second header. `wall_s` was rewritten (A2 **7621.4 → 7851.6**, A0 **31334.2 → 29248.4**, A1 **34721.8 → 31703.4**). Clocks below are `db56e74`. A re-rank that does not dedupe inserts each confirm twice and can fill two of the three `best:` slots with one net.

---

## Verdict

| Lock | Call | The number that decides it |
| --- | --- | --- |
| 1. Split the premium gate | **Agree** | v10 is **6/167** on `discrete_v1x5` and **0** on every other confirm panel. A2 `net2@2M` is **4/167** there, **0** elsewhere, LCB **+669.6**. It becomes `best:` #1. Composite folds stay a veto. |
| 2. `esc5x5` into C, keep `v10x5`, tip = (d)+war | **Agree** the three decisions. **Counter** “esc5 changes who A2 saves.” | Across A2’s 18 confirms, `esc5x5` paired spans **−2783 to −2491** (292 mbb, inside one SE of ~307). Same top 3, same order. LCB **+669.6 → −18.2**. “War-weighted” has no coefficient. |
| 3. Esc floor ~0.20, make loss bite, soft size/SPR | **Counter-with-numbers.** Size/SPR is **unsafe to code** as the current flags. | A2 esc5 raw weight is already **0.388**. The 0.40 floor adds **+0.012**. End draw share **25.8% → 25.1%**. Explored esc5 is **−114**; explored `v10_live` is **−469**; greedy esc5 is **−2594**. A scale cut hunts v10. `--spr-jam-cap-bb` skips premiums. `size_shortfall_loss` never sees an all-in. |
| 4. Smoke order | **Agree**, with a readout gap | The three files are the **old** league. The split-gate #1 and #2 were never written to `snapshots/`. |
| 5. No 2M→20M resume | **Agree** | `--resume` at `--hands 20000000` puts update 977 at cosine **t = 0.053**, lr **3.0e-5 → 2.98e-4**, ε **0.05 → 0.14**, and reloads Adam. |

Adopt-A2 still holds after the split. Paired against A0’s old best (`net5@250k`) A2 `net1` is **+533.4 ± 85.1**, LCB90 **+393.4** (npz, matches the DIG). Paired against A0’s split-gate best (`net5@500k`, LCB +319.6) A2 `net2@2M` is **+352.2 ± 76.2**, LCB90 **+226.8**. Both clear the M7 rule. Neither is a tip. On that second pair, `mixed5` is **−379 ± 189** and `esc5x5` is **+28 ± 67**.

---

## Lock 1 — split the gate

**Agree.**

The screen already ignores diagnostics. `panel_eval` in `train.py` scores `panels` only, and a net needs `premium_folds == 0` on that screen before a non-final confirm (`train.py` around the `close = [...]` filter). The confirm then builds behaviour on `panels + diag_panels` and sets `gate = premium_fold_count(beh) == 0`. `panel_eval.premium_folds` sums every panel in the dict. `discrete_v1x5` (1,000 deals) is inside that sum and outside C. DESIGN says diagnostics are reported and never enter C. The confirm gate does not follow that sentence.

Deduped confirms (identical to the DIG’s table):

| Arm | Screen fail | Confirm fail | Clean | Diag-only | Composite fail |
| --- | ---: | ---: | ---: | ---: | ---: |
| A0 | 14/48 | 19/20 | 1 | 10 | 9 |
| A1 | 27/48 | 15/15 | 0 | 5 | 10 |
| A2 | 21/48 | 12/18 | 6 | 4 | 8 |

Every diag-only reject, all three arms, is `discrete_v1x5` and nothing else. **Zero** confirms have a premium fold on `esc3x5`, `esc4x5`, or `esc5x5`. On this pilot, “waive `discrete_v1x5`” and “gate the four composite panels only” are the same predicate.

MAIN v10 on the shared confirm deals (`best3.json` `reference_confirm`): **6/167** on `discrete_v1x5`, **0** on `h1v7x5` (482 premiums), `v8x5` (428), `v10x5` (471), `mixed5` (453), and all three esc panels. v10 fails the gate that is in the code today and passes the split. A2 `net2@2,000,000` is **4/167** on that same discrete deal set (fewer than v10; two folds is inside the sampling noise of 167 premiums) and **0** on the four composite panels. Composite **+829.8**, SE **97.3**, LCB **+669.6**. Saved #1 is `net1@2M` at **+584.7**.

Time-ordered `league_insert` (k = 3, score = 4-panel LCB90), admitting `c_pf == 0`:

| Arm | League the code saved | League under the split |
| --- | --- | --- |
| A0 | `net5@250000` **+57.7** | `net5@500000` **+319.6**, `net5@1000000` **+250.2**, `net3@2000000` **+153.3** |
| A1 | empty | `net4@1250000` **+570.5** (22 discrete), `net2@1000000` **+540.6** (7), `net3@1500000` **+231.7** (12) |
| A2 | `net1@2M` **+584.7**, `net5@500224` **+578.0**, `net2@1250560` **+565.2** | `net2@2M` **+669.6**, `net5@2M` **+620.8**, `net1@2M` **+584.7** |

`confirm_*.npz` stores per-deal mbb only (`shape (3000,)` or `(1000,)`). It cannot see the fold split. The split is `panel.csv` `*_pf`, and for the final six also `final_confirm.behaviour`. `gate_rejects` stores a total count and no per-panel split. Sorting rejects by LCB and admitting the top would take A2 `net0@1,750,784` at LCB **+656.5** with **14** composite folds (h1v7 1, v10x5 6, mixed5 7).

Composite folds stay a hard veto. The sharp cases are A1, which the written rule could not adopt because the league is empty:

- `net4@1,750,000` LCB **+857.3**, composite folds **3** (v10x5 **1**, mixed5 **2**), discrete 20.
- `net5@2,000,000` LCB **+761.4**, composite folds **1** (v10x5 only), discrete 17.

v10’s composite count is 0. One fold on `v10x5` is the live failure mode (soft-watch **1/6096**), measured on a smaller sample. The split does not waive it.

**Missing, not a counter.** `snapshots/` has no `net2_h2000000` and no `net5_h2000000`. Those weights are the final live nets inside `latest.pt` only. A0’s and A1’s split-gate leaders are mid-run and are gone. Re-rank the saved confirms. Do not write a `best:` path that was never saved. Do not expect the re-rank to rebuild the PFSP those nets would have produced for the rest of the 2M.

## Lock 2 — promote `esc5x5`, keep `v10x5`, tip is (d)+war

**Agree** on keeping `v10x5`, and **agree** that composite **+585** is not a tip. **Counter** the hope that putting `esc5x5` into C changes which A2 net gets saved.

`pilot_compare.py` sets `drop_v10x5` when the fresh per-panel Spearman is under 0.5. The DIG’s fresh figure is **0.40 on n = 4**. With four points the only perfect rank correlation is a significant one; 0.40 is one or two rank swaps. INTENT’s M2 falsifier (“drop it”) is the wrong automatic action on this sample. Dropping it is also unnecessary for the adoption: the DIG’s fresh 3-panel LCB still has A2 `net1` at **+361** against A0 at **+38**. Confirm-side, A2 `net2@2M` without `v10x5` is still **+649.8** (LCB **+459.7**) on the mean of h1v7, v8, and mixed5. Keep the four panels.

`esc5x5` on the confirm deals, A2 final six, from the npz (v10 absolute **+2713**):

| Net | 4-panel LCB | esc5 paired | 5-panel mean | 5-panel LCB90 |
| --- | ---: | ---: | ---: | ---: |
| `net2@2M` (split #1) | +669.6 | **−2594 ± 307** | +144.9 | **−18.2** |
| `net5@2M` | +620.8 | −2606 ± 310 | +103.7 | **−60.2** |
| `net1@2M` (saved #1) | +584.7 | −2585 ± 308 | +79.2 | **−84.4** |

Pearson of 4-panel LCB vs equal-weight 5-panel LCB on A2’s 18 confirms is **0.991**. The split-gate top 3 is the same three nets in the same order. Their esc5 values span **21 mbb** (−2585 to −2606). The full-confirm range is **292 mbb** (−2783 to −2491), which moves a five-panel mean by about **60**. The least-bad esc5 is `net3@2M` at **−2491**, 4-panel LCB **+498.4**, with **5** composite folds, so the split rejects it and it does not overtake `net2`. The LCB gap from #1 to #2 is **49** before the edit and **42** after, against a 5-panel SE of **99**. Equal-weight esc5 does not pick a war-capable A2 net. It flips the sign of LCB90, so the current pre-tip line “composite LCB90 > 0” (`INTENT_v11.md` gates) would reject every A2 confirm. That is a label change. The policy is the same net, absolute esc5 about **+120** against v10’s **+2713**.

`mixed5` is already in C and already deals esc3/esc4/esc5 (`panel_eval.MIXED_POOL`). It is negative for every gate-clean net on both seeds the DIG reports (A2 `net1` confirm **−195**, fresh **−558**, fresh LCB **−966**). The war is diluted inside C, not absent from it. On saved `net1`, h1v7 **+706**, v8 **+1385**, and v10x5 **+1086** carry the 4-panel **+745**. Spread across five panels, that `v10x5` term is **+217** of the **+79** mean. Remove it and the mean of the other four is **−172** (LCB **−364**). Keeping `v10x5` is what keeps `net1`’s five-panel mean positive. The same pattern holds for `net2@2M`: five-panel mean **+145**, and without `v10x5` the other four average **−161**.

A1 is the arm where esc5 actually reorders confirms: split-gate #1 moves from `net4@1.25M` (LCB4 **+570.5**, esc5 **−2074**) to `net2@1M` (LCB5 **+52.9**, esc5 **−1686**). The least-bad esc5 in the whole A1 confirm set is `net0@2M` at **−11**, and that net has **10** `mixed5` premium folds, so the split still rejects it. A1 is not the next batch, and those mid-run weights were not saved.

“Or war-weighted C” is not implementable. No coefficient is locked. A heavier weight large enough to beat a 292 mbb band is a different objective, and V11-H2 still holds “no trimmed or winsorised selection metric.” The only formula already defined is `panel_eval.composite`: the unweighted mean, SEs in quadrature. Screen deals for esc5 were never run (diagnostics are confirm-only, 1,000 deals, seed `91119008`). A confirm-npz re-rank is not a screen re-rank.

**Tip bar.** Agree, and it overrides the current pre-tip sentence that treats composite LCB90 > 0 as the go. `+584.7` and the DIG’s fresh **+681.5** are one confirm seed plus one fresh seed, and esc5 was not on the fresh seed. Platform (d) and war are the bar. MAIN stays the v10 tip, soft-watch n=1021, premium **1/6096**, recommend **ROLLBACK**. This review does not flip that.

## Lock 3 — floor, loss→weight, size/SPR

**Counter-with-numbers.** The diagnosis (escalators were seated and not hunted; A2’s explored premiums jam) is right. The three knobs do not do what the sentence needs, and two of them are unsafe to wire to the existing functions.

End of A2, from `latest.pt` `pfsp`, formula in `league.pfsp_weight` (`raw = 0.05 + loss_rate + max(0, −mean_mbb) / scale`, then `escalators.adjust_escalator_weights` clamps esc ids to `[floor, 1.50]`):

| Opponent | Hands | Mean mbb | Loss rate | Raw @ scale 10,000 | After floor 0.40 |
| --- | ---: | ---: | ---: | ---: | ---: |
| esc3 | 1,501,890 | **+285** | 0.331 | 0.381 | 0.400 |
| esc4 | 1,542,022 | **−104** | 0.323 | 0.384 | 0.400 |
| esc5 | 1,583,000 | **−114** | 0.327 | **0.388** | 0.400 |
| v8 | 1,774,935 | **−461** | 0.353 | 0.449 | 0.449 |
| v10_live | 1,832,175 | **−469** | 0.355 | 0.452 | 0.452 |

The mbb term on esc5 is **114 / 10,000 = 0.011**. The loss-rate term is **0.327**. The floor’s whole contribution is **+0.012**. Loss rate, not the clamp, sets the weight. The same shape is in A0 and A1: every escalator raw weight is 0.33–0.38, and the floor lifts it to 0.40.

End-of-run frozen draw share of the three escalators, A2 pool including the just-admitted `best:net1` at unseen weight **1.0** (it has no PFSP rows): **1.20 / 4.65 = 25.8%**. Floor 0.20 leaves the raw weights unclamped and the share is **25.1%**. Drop the zero-hand snapshot and the 0.40-floor share is **32.9%**, which is the neighborhood of the DIG’s cumulative **31.6%**. That 31.6% is not in the pushed files (`train.log` is absent). Either way the floor edit is about one percentage point.

Cutting `--pfsp-mbb-scale` so the explored **−114** becomes visible makes the explored **−469** on `v10_live` several times larger. `v10_live` is not under the escalator cap.

| Edit | esc5 weight | v10_live weight | Esc draw share |
| --- | ---: | ---: | ---: |
| Now (floor 0.40, scale 10,000, power 1) | 0.400 | 0.452 | 25.8% |
| Floor 0.20 only | 0.388 | 0.452 | 25.1% |
| Floor 0.20, scale 1,000 | 0.491 | 0.874 | 23.0% |
| Floor 0.20, scale 500 | 0.606 | 1.344 | 21.5% |
| Floor 0.20, scale 200 | 0.949 | **2.75** | 19.3% |

To push esc5’s raw weight to the cap 1.50 from mean −114 and loss rate 0.327 takes scale ≈ **100**. The same scale puts `v10_live` near **5**, uncapped. The greedy gap the DIG wants hunted, **−2594** on `esc5x5`, is not in `pfsp`. `observe_table` records explored chip delta. Greedy panel mbb never enters the weight.

**Power is the wrong disjunct.** `raw ** power` runs before the esc clamp. Unseen opponents return weight 1 (`pfsp_weight` early-out). Power 2 turns a raw 0.39 into 0.15 and a raw 0.45 into 0.20, then the floor props the escalators back up, and a new `best:` with zero hands stays at 1 and takes the table. Leave `--pfsp-power` at 1.

**Size / SPR, unsafe against the cited counter.** A2 `premium_allin / premium_spots` = **70,491 / 89,542 = 0.787**, raise **4,168 / 89,542 = 0.0465**. A0 is **0.149 / 0.103** on 176,285 spots, A1 **0.478 / 0.293**. The counter increments on every explored decision with `step["premium"]`, any street (`train.py` in the trajectory loop), across the whole anneal. It is not a greedy-hand rate. The greedy all-in **class** on the h1v7 confirm deals is:

| Policy | h1v7 all-in | VPIP | PFR | Commit / VPIP |
| --- | ---: | ---: | ---: | ---: |
| MAIN v10 | **0.0%** | 25.0 | 23.4 | 12.5% |
| A2 `net1@2M` | 9.7% | 15.5 | 7.7 | 63% |
| A2 `net2@2M` (rejected) | 11.5% | 18.4 | 9.0 | 63% |
| A2 `net5@500224` | 8.3% | 8.3 | 8.2 | **99.9%** |
| A0 `net5@250k` | **18.4%** | 18.4 | 18.4 | **100%** |

Two existing knobs do not move 0.787:

- `reward_xform.train_chip_delta` returns the raw delta whenever `premium` is true. `--reward-cap-bb` and `--spr-jam-cap-bb` are defined to skip AA/KK/QQ. Turning them on leaves the cited rate unchanged, and V11-H1 still says those caps stay off. `train_cap_hit` is 0 on all three arms.
- `gae.size_shortfall_loss` is a hinge on the size mean, and only where a **taken postflop raise** has pot fraction under `--min-post-potfrac` (0.25). An all-in is a different class. The size head is not evaluated. `--size-aux-coef` 0.03 anneals to a fifth of that (`schedule.aux_coef`). Raising it does not move premium mass from all-in onto raise.

Heat stays off, as the lock says. `heat_fold_loss` is also skipped on premiums, so it is not a back door for this counter. V11-H1 holds it.

The greedy symptom that is real is the **9–12% all-in class and ~60% commit/VPIP** against v10’s ~0% and 12%, and the esc5 absolute of about **+120 vs +2713**. No pushed artifact splits that all-in class into premium vs the rest. A penalty fit to the explore rate 0.79 would be aimed at a different number from the greedy panel.

## Lock 4 — smoke order

**Agree.** Smoke what was saved, in the DIG’s order, and read the three results as three policies.

1. `pilot_m7_A2/snapshots/net1_h2000000_lcb+585.pt` — old #1, confirm LCB +584.7, discrete folds 0/167. DIG fresh LCB **+682**, and the **worst** fresh `mixed5` of the gate-clean set (**−558**, LCB **−966**). This is the “does the composite winner survive a war?” smoke.
2. `net5_h500224_lcb+578.pt` — tight jam. h1v7 VPIP = PFR = all-in class **8.3%**, commit/VPIP **99.9%**.
3. `net2_h1250560_lcb+565.pt` — the caller. h1v7 PFR/VPIP **7.4/18.3 = 0.40**, commit/VPIP **58%**, all-in **10.6%**.

Optional control: `pilot_m7_A0/snapshots/net5_h250000_lcb+58.pt` (all-in **18.4%**, commit/VPIP **100%**). It is a control, not a candidate.

Do not smoke `export_net0.pt`. `train.py` writes it after the final confirm as “end-of-run net0 for export --check; not a pick gate winner.” A2 final `net0` failed the gate: **7** premium folds, **2** of them on `v10x5`, h1v7 all-in **14.8%**.

**Missing.** This list is the old gate’s league. Under lock 1 the final A2 `best:` is `net2@2M`, `net5@2M`, `net1@2M`. The first two files do not exist. A clean or dirty (d) result on `net1` says nothing about whether 4 discrete folds show up live. Extracting `nets[2]` from `latest.pt` and smoking it is outside this lock. These smokes do not write MAIN.

## Lock 5 — budget

**Agree. Resume is unsafe.**

A2 ended `st["upd"] = 977`, `st["hands"] = 2,000,000`, lr **3.00e-5**, T **1.000**, ε **0.050**, ent **0.0080** (`eval.csv` last row; nominal `total_updates` at tables 128 / accum 16 is **976**, so the last step is already past the cosine). `lr_at` uses `st["upd"]` against `total_updates` from the **new** `--hands`. `explore_schedule` uses `st["hands"] / target`. `--resume` reloads nets, Adam (`opts.load_state_dict`), `pfsp`, the league, and the RNG (`train.py` resume block).

`RESUME=1 HANDS=20000000` on that checkpoint:

| Clock | End of the 2M | Same checkpoint, target 20M |
| --- | ---: | ---: |
| Updates in the horizon | 976 | **9,765** |
| Cosine position of update 977 | t ≥ 1, lr at the floor | **t = 0.053** |
| Learning rate | 3.0e-5 | **2.98e-4** |
| `frac` | 1.0 | **0.1** |
| ε | 0.050 | **0.140** |
| Temperature | 1.00 | **1.27** |
| Entropy coef | 0.0080 | **0.0188** |

`pilot_m7.sbatch` still has `RESUME="${RESUME:-0}"` and appends `--resume` when that is 1. The next launch leaves it unset.

A longer run is a new `--out`, A2’s batch (`--tables 128 --accum 16`), `--hands` equal to the budget, after the INTENT pins below and a Jacky yes. A2’s measured wall is **7,621 s** for 2M, of which the panel was **392 s**. Ten times the updates is the same shape inside a 48 h Slurm wall. A0’s **31,334 s** does not scale into that wall. Commit `train.log`. `poker/v11/.gitignore` ignores `runs/slurm/` and does not ignore `train.log`. The windowed `dist[f,c,r,a]` line exists only in that tee. It is not in `db56e74` or on this branch.

**Missing.** `--init-from` of the 2M `latest.pt` is not `--resume`: optimiser moments reset, and the schedule still starts at `frac = 0` (`train.py` help text: weights only). That is a hot explore on a finished policy, and the lock does not authorize it. Default remains Gaussian until a later yes names a file.

Among gate-clean A2 nets the LCB path is **+578 → +565 → +585**. The 500k-to-2M move is **+7** against an SE of ~95. More hands on this objective and this gate did not move the saved frontier. A1’s screen mean did rise (**+466 → +980**) and the gate kept none of it.

---

## INTENT deltas before any code

These amend `INTENT_v11.md` @ `a355908`. They are the locks, with the blanks the numbers force. They are not a new paradigm.

1. **V11-M5.** `best:` and the tip-side panel gate sum premium first-action folds on `--panels` only (h1v7x5, v8x5, v10x5, mixed5), the sum the screen already uses. `discrete_v1x5` and the esc diagnostics do not veto `best:`. One composite fold still rejects. The pre-tip sentence “premium folds 0 on all panels” becomes “on the four composite panels.” Live (d) remains the tip bar.
2. **V11-M2 falsifier.** Do not drop `v10x5` on this fresh Spearman **0.40, n = 4**. The four-panel list stays.
3. **If `esc5x5` joins C,** it joins as a fifth equal member of `--panels` (`composite`: unweighted mean). No war-weight until a coefficient is written in this INTENT. Record the pilot arithmetic: A2 top-3 unchanged, best LCB **+669.6 → −18.2**, so “LCB90 > 0” is not a reading of the old +585. The confirm npz can re-rank confirms. It cannot re-rank screens.
4. **V11-H3 floor 0.40 → 0.20** can be written. On A2 it changes the esc draw share from **25.8% to 25.1%**. `--pfsp-power` stays **1**. `--pfsp-mbb-scale` stays **10,000** unless this INTENT names the new number and shows it against explored esc5 **−114** and explored `v10_live` **−469**. Do not ship the size/SPR clause on `--reward-cap-bb`, `--spr-jam-cap-bb`, `--size-aux-coef`, or `--heat-fold-bias`. Those flags do not hit the all-in class, and H1 still holds the caps and the heat. A size term waits for a sentence that names the action class.
5. **Next launch, only after a Jacky yes.** New `--out`. `--tables 128 --accum 16`. `--hands` = the full budget. `RESUME` unset. No `--init-from` of the 2M checkpoint unless that yes names the file. Commit `train.log` with the run.
6. **Re-rank procedure.** Dedupe `panel.csv` or read `db56e74`. Join `*_pf` to the npz. Do not admit on LCB alone. Do not invent snapshot paths for `net2@2M` or `net5@2M`.

---

## Red flags

- **Do not tip MAIN.** Do not treat +585, fresh +682, or a 5-panel LCB of −18 as a tip go. Soft-watch stays ROLLBACK.
- **Do not `RESUME=1`.** lr and ε reopen as in the table above, and Adam comes with them. The sbatch will do it if the variable is set.
- **Do not flip the reward cap, the SPR jam cap, the size aux, or heat** to satisfy lock 3. Premiums are exempt from the caps. The size loss is a postflop short-raise hinge. Heat is off and skips premiums.
- **Do not raise `--pfsp-power`.** Unseen weight stays 1, and power above 1 hands the pool to a new `best:` that has no rows yet.
- **Do not cut `--pfsp-mbb-scale` without a number in the INTENT.** Every cut that makes −114 matter makes −469 matter more, and the escalator cap does not apply to `v10_live`.
- **Do not waive a composite-panel fold.** A1 `net5@2M` is one `v10x5` fold at LCB **+761**. A1 `net4@1.75M` is three composite folds at LCB **+857**.
- **Do not re-rank the raw `panel.csv` on current `train/poker-v11`.** It is the `db56e74` file twice. The npz has no fold columns. `gate_rejects` has no per-panel split.
- **Do not smoke `export_net0.pt`.** Do not smoke a `latest.pt` slice as if it were a saved snapshot. Do not average the three A2 smokes into one “A2” result: one is the composite winner, one is a jam, one is a caller.
- **Do not resume, extend, or retip from this note.** The next train is a new process after the INTENT text above and a Jacky yes.
