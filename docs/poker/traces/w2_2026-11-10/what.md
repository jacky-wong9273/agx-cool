# What ran

Jacky’s completed Plan A W2 ablation. The log has no start clock. Duration is 3589.0 seconds. Pool: kind `serial`, start_method `spawn`, platform `win32`, workers_requested 1, workers_used 1. n_deals 3000. dev_seed 7700. fresh_seed 15000. Every stored panel has deals 3000.

Output path on the machine that wrote the log: `C:\Users\jackywong\v11a_out\w2_manual\w2_kept.json`. `log["weights"]["sha256"]` is `091ca4c56e547a5e28f52aa0263e67271a9a17f5e9ff5ed8d368628efb578beb`. The stored `w2_kept.json` is that LF file (33,288 bytes, 0 CR). `w2_log.json` is LF, 32,111 bytes, sha256 `742409bb89864e1c61bfa30cf6bd5fa24aa7c66c54e876a1a93b30c052e13a08`. A CRLF re-encode is a different artifact and is not stored.

Kept file: format `v11a-residual-1`, dims `[49, 64, 64, 6]`, n_params 7750, l1_units 23, l2_units 5, trained false, stage `W2_kept`. Array shapes are w1 64×49, b1 64, w2 64×64, b2 64, w3 6×64, b3 6, which sum to 7750. Those arrays stay inside this trace. They are not copied into `weights/` and `weights/MANIFEST.json` is not edited. Registration is a later reviewed step.

Ablation order: M1_HJ, M1_CO, M1_BTN, M1_SB, M2_pair, M2_sbw, M3_wet, M3_mw, M4_tp, M4_2p, M5, M6, M7, M8.

Kept: M1_SB, M4_2p, M5, M6, M8.

| id | l2 | what the kept file stores |
| --- | ---: | --- |
| M1_SB | 0 | first-in open, SB, preflop score >= 7 |
| M4_2p | 1 | flop/turn call down two pair facing <= 1/2 pot |
| M5 | 2 | river thin value R_S, checked to, last to act, heads-up, top pair with both cards >= T |
| M6 | 3 | check back IP, multiway, SPR > 6, pair below top pair |
| M8 | 4 | multiway shrink: no raise postflop with no pair and no draw, 3+ live |

Dropped: M1_HJ, M1_CO, M1_BTN, M2_pair, M2_sbw, M3_wet, M3_mw, M4_tp, M7. M9 stays off and was not tested in this order.

Dev composites are paired against the `vs` list (the kept set at that step). Panel names are h1v7x5, v8x5, v9x5, v10x5, esc5x5, mixed5, base5.

| motif | kept | vs | mbb | se | lcb90 | composite >= 0 | no panel < -1 SE | G2 pass |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | --- |
| M1_HJ | false | (empty) | 2.9989682539682536 | 2.4275742985466358 | -0.9943914671409622 | true | false | false |
| M1_CO | false | (empty) | -1.9971428571428576 | 0.9371829227132372 | -3.5388087650061326 | false | false | false |
| M1_BTN | false | (empty) | -2.3978571428571436 | 0.9489286144927748 | -3.958844713697758 | false | false | false |
| M1_SB | true | (empty) | 0.0 | 0.0 | 0.0 | true | true | false |
| M2_pair | false | M1_SB | 7.454920634920634 | 5.045936413545914 | -0.8456447653623949 | true | false | false |
| M2_sbw | false | M1_SB | 5.012936507936509 | 3.356004455818791 | -0.5076908218854026 | true | false | false |
| M3_wet | false | M1_SB | 0.02706349206349203 | 0.10803857944951281 | -0.15065997113095653 | true | false | false |
| M3_mw | false | M1_SB | 12.72420634920635 | 7.320708338433393 | 0.6816411324834188 | true | false | false |
| M4_tp | false | M1_SB | 11.085238095238097 | 4.221913728850863 | 4.140190011278428 | true | false | true |
| M4_2p | true | M1_SB | 8.846507936507937 | 3.4236579799729414 | 3.214590559452448 | true | true | true |
| M5 | true | M1_SB, M4_2p | 0.2918253968253968 | 0.12683348042039347 | 0.08318432153384955 | true | true | true |
| M6 | true | M1_SB, M4_2p, M5 | 0.0 | 0.0 | 0.0 | true | true | false |
| M7 | false | M1_SB, M4_2p, M5, M6 | -1.7158730158730156 | 1.2403033711595661 | -3.756172061430502 | false | false | false |
| M8 | true | M1_SB, M4_2p, M5, M6 | 0.0 | 0.0 | 0.0 | true | true | false |

Panels with mbb < -1 SE, which is why the keep rule drops the motif:

- M1_HJ: v8x5 mbb -2.736111111111112 se 0.8692901727355719; v10x5 mbb -1.833333333333334 se 0.6864830210315283; esc5x5 mbb -2.75 se 0.7484423081504299; mixed5 mbb -1.222222222222222 se 0.6582465058086373.
- M1_CO: v8x5 mbb -7.472222222222221 se 1.3320729619972806; v9x5 mbb -3.0 se 1.03956412237125; v10x5 mbb -5.41666666666667 se 1.1354561955924247; esc5x5 mbb -5.75 se 1.211872674194565.
- M1_BTN: v8x5 mbb -6.804444444444445 se 1.3124945563654302; v9x5 mbb -5.416666666666667 se 1.4570078846196406; v10x5 mbb -4.916666666666669 se 1.1177222411718448; esc5x5 mbb -7.749999999999999 se 1.6462227015385922; mixed5 mbb -2.833333333333334 se 1.4796661457007827.
- M2_pair: h1v7x5 mbb -12.583333333333334 se 7.862794517843336.
- M2_sbw: h1v7x5 mbb -7.222222222222222 se 5.593135466530683; mixed5 mbb -0.9816666666666667 se 0.33669997691116316.
- M3_wet: mixed5 mbb -0.05555555555555558 se 0.05555555555555557; base5 mbb -0.37055555555555564 se 0.2869968276484421.
- M3_mw: v8x5 mbb -0.5833333333333334 se 0.23794623308705087. Its composite lcb90 is positive, and `composite_lcb90_gt_0` is true. `no_panel_below_minus_2se` is false, so dev G2 pass is false. The keep rule drops it on v8x5.
- M4_tp: v9x5 mbb -0.4927777777777778 se 0.46566325103837064. Dev G2 pass is true (`composite_lcb90_gt_0`, `no_panel_below_minus_2se`, `esc5x5_ge_minus_1se`, `premium_folds_0`, and `all_main_panels_present` are all true). The keep rule still drops it. G2 is not the keep rule.
- M7: v8x5 mbb -4.128333333333333 se 1.1017843911089744; v9x5 mbb -4.383333333333332 se 1.1743178535021643; v10x5 mbb -6.016666666666667 se 1.9116118772838033; mixed5 mbb -0.9733333333333334 se 0.6611239222913414.

Vacuous keeps, all seven dev panels mbb 0, se 0, lcb90 0, abs equal to ref_abs:

- M1_SB versus the empty set. Dev G2 pass is false because `composite_lcb90_gt_0` is false (lcb90 is 0). The keep rule accepts it.
- M6 versus M1_SB, M4_2p, M5. Same zero panels. Dev G2 pass is false for the same check. The keep rule accepts it.
- M8 versus M1_SB, M4_2p, M5, M6. Same zero panels. Dev G2 pass is false for the same check. The keep rule accepts it.

M4_2p and M5 are the non-zero keeps. M4_2p moves v8x5 (mbb 27.037222222222223, se 15.340983338585795), v9x5 (mbb 2.473333333333333, se 2.850846351638854), mixed5 (mbb 5.533333333333333, se 6.090190768604007), and base5 (mbb 26.881666666666668, se 17.140208455977973). h1v7x5, v10x5, and esc5x5 stay at 0. No panel is below -1 SE. M5 moves only base5 (mbb 2.042777777777778, se 0.8878343629427542, lcb90 0.5822902507369472). The other six panels stay at 0. That is a real base5 delta, so M5 is not in the vacuous list.

Every dev step has premium_first_action_folds 0 and faults 0. The G2 note on every step, and on both fresh comparisons, is: fat_dom (core-job mean positive) needs live jobs; not computable offline. This archive does not fill in a fat_dom value.

Fresh confirmation, seed 15000, faults 0, premium_first_action_folds 0.

Versus W0: composite mbb 1.374206349206349, se 3.1568348692649164, lcb90 -3.8187870107344386, panels 7. G2 pass false. Checks: `composite_lcb90_gt_0` false; `no_panel_below_minus_2se` true; `esc5x5_ge_minus_1se` true; `premium_folds_0` true; `all_main_panels_present` true.

| panel | mbb | se | lcb90 |
| --- | ---: | ---: | ---: |
| h1v7x5 | 0.0 | 0.0 | 0.0 |
| v8x5 | 8.654444444444445 | 16.203961530538656 | -18.001072273291648 |
| v9x5 | -0.1111111111111111 | 0.1111111111111111 | -0.29388888888888887 |
| v10x5 | 0.0 | 0.0 | 0.0 |
| esc5x5 | 0.0 | 0.0 | 0.0 |
| mixed5 | 3.5311111111111115 | 5.804157861071755 | -6.016728570351925 |
| base5 | -2.4550000000000023 | 13.858057214490971 | -25.25150411783765 |

Versus v10 LIVE: composite mbb -41.65460317460319, se 78.40774392668591, lcb90 -170.6353419340015, panels 7. G2 pass false. Checks: `composite_lcb90_gt_0` false; `no_panel_below_minus_2se` false; `esc5x5_ge_minus_1se` false; `premium_folds_0` true; `all_main_panels_present` true. esc5x5, mixed5, and base5 are the panels below -2 SE.

| panel | mbb | se | lcb90 |
| --- | ---: | ---: | ---: |
| h1v7x5 | 587.245 | 124.80648097201363 | 381.9383388010376 |
| v8x5 | 1220.043888888889 | 213.75877214445322 | 868.4107087112634 |
| v9x5 | 1826.1244444444444 | 231.26412805902237 | 1445.6949537873527 |
| v10x5 | 766.1883333333334 | 125.86449586036622 | 559.141237643031 |
| esc5x5 | -2021.7683333333334 | 185.44320452993367 | -2326.8224047850745 |
| mixed5 | -852.7455555555555 | 172.3642610424341 | -1136.2847649703594 |
| base5 | -1816.67 | 326.41673039003945 | -2353.625521491615 |

The untrained residual is not a tip candidate. This archive does not tip. W3 is not started. `poker/runscript.js`, `tank/runscript.js`, poker v11a source, train scripts, and `SEED_REGISTRY` are unchanged. LIVE, TEST, and MAIN versions are unchanged. No submission bot is compiled.
