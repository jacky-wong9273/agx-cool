# Why W2

Plan A W2 is the greedy motif ablation on development seeds. The log’s keep rule is: keep iff paired composite >= 0 and no panel < -1 SE (vs the current kept set, dev seeds). A motif that passes that rule stays kept. The kept set is M1_SB, M4_2p, M5, M6, and M8. The dropped set is M1_HJ, M1_CO, M1_BTN, M2_pair, M2_sbw, M3_wet, M3_mw, M4_tp, and M7. G2 is a separate fresh-confirmation check. A dev G2 pass does not override a failed keep rule, and a failed dev G2 does not override a passed keep rule.

M9 stays off. The log’s reason is: escalator call-down of a 4-bet jam, panel-specific by the plan’s own warning. M9 is not in the ablation order.

The fresh pass (seed 15000) scores the kept set against W0 and against v10 LIVE. Both fresh G2 results fail. The kept file is `trained` false and `stage` `W2_kept`: authored and selected, not fitted. The note on that file is “W2 kept motif set (greedy ablation on development seeds). Authored and selected, not fitted.”

Fresh versus W0 has composite mbb +1.374206349206349, se 3.1568348692649164, lcb90 -3.8187870107344386. Rounded to four decimal places those are +1.3742, 3.1568, and -3.8188. G2 pass is false because `composite_lcb90_gt_0` is false. `no_panel_below_minus_2se`, `esc5x5_ge_minus_1se`, `premium_folds_0`, and `all_main_panels_present` are true. faults are 0. premium_first_action_folds are 0.

Fresh versus v10 LIVE has composite mbb -41.65460317460319, se 78.40774392668591, lcb90 -170.6353419340015. Rounded to four decimal places those are -41.6546, 78.4077, and -170.6353. G2 pass is false. `composite_lcb90_gt_0`, `no_panel_below_minus_2se`, and `esc5x5_ge_minus_1se` are false. `premium_folds_0` and `all_main_panels_present` are true. faults are 0. premium_first_action_folds are 0. The untrained residual is not a tip candidate.

Three accepts are vacuous on the 3000-deal dev panels. M1_SB (versus the empty set), M6, and M8 each have mbb 0, se 0, and lcb90 0 on all seven panels, and abs equals ref_abs on each of those panels. The log marks them kept. This archive keeps that label.

This directory stores the finished run. W3 is not opened. The kept arrays are not registered. Nothing is posted.
