# Round 58000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.164e-04. entropy 0.0042. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-0.459 1:-0.874 2:-1.742 3:-1.364 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -7.75, idle_move -18.50, idle_shoot +0.00, idle_ability -1.66, active_move +0.75, active_shoot +0.00, active_ability -7.50, move_star +0.00, move_life -1.75, move_path -1.69, move_unseen +0.00, move_repair +0.12, shoot_kill +4.50, shoot_hit +0.00, shoot_break +0.53, shoot_ricochet +0.00, grass_move -0.82, move_invalid +0.00, total -33.77, idle windows 0.0, shots 44.8, wasted 31.2, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 660979015  ended tick 705

0/shield P4 0 (k0 s0 L0 d3) | 1/boost P1 11 (k3 s0 L1 d2) | 2/pierce P2 6 (k2 s0 L0 d3) | 3/cloak P3 3 (k1 s0 L0 d3)

m1 tally  kills=6 deaths=11 suicides=5

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 18 | 6 | 0 | 0 | False | 0 | -17.56 |
| 1 | 1 net 1 boost | boost | P1 | 11 | 3 | 0 | 1 | 2 | 2 | 63 | 41 | 0 | 2 | True | 0 | -38.65 |
| 2 | 2 net 2 pierce | pierce | P2 | 6 | 2 | 0 | 0 | 3 | 1 | 59 | 45 | 0 | 0 | False | 0 | -52.43 |
| 3 | 3 net 3 cloak | cloak | P3 | 3 | 1 | 0 | 0 | 3 | 1 | 39 | 33 | 0 | 0 | False | 0 | -26.45 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -7.70 | +0.00 | -0.20 | +0.00 | +0.00 | -4.00 | +0.00 | -2.00 | -0.76 | +0.00 | +0.00 | +0.00 | +0.00 | +0.10 | +0.00 | +0.00 | +0.00 | -17.56 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -11.00 | -25.50 | +0.00 | -2.50 | +3.00 | +0.00 | -8.00 | +0.00 | -1.00 | -1.92 | +0.00 | +0.00 | +9.00 | +0.00 | +0.40 | +0.00 | -1.14 | +0.00 | -38.65 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -11.00 | -25.65 | +0.00 | -2.90 | +0.00 | +0.00 | -14.00 | +0.00 | -2.00 | -2.42 | +0.00 | +0.50 | +6.00 | +0.00 | +0.75 | +0.00 | -1.71 | +0.00 | -52.43 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -15.15 | +0.00 | -1.04 | +0.00 | +0.00 | -4.00 | +0.00 | -2.00 | -1.66 | +0.00 | +0.00 | +3.00 | +0.00 | +0.85 | +0.00 | -0.45 | +0.00 | -26.45 |

Highlights:
- t82 died bot 0 (seat 0) lives left 2 (own_bomb)
- t143 died bot 3 (seat 3) lives left 2 (own_bomb)
- t147 died bot 1 (seat 1) lives left 2 (own_bomb)
- t157 died bot 0 (seat 0) lives left 1
- t157 kill bot 2 (seat 2) → bot 0 (seat 0)
- t229 died bot 0 (seat 0) lives left 0
- t229 kill bot 1 (seat 1) → bot 0 (seat 0)
- t242 died bot 1 (seat 1) lives left 1 (own_bomb)
- t260 died bot 2 (seat 2) lives left 2
- t260 kill bot 3 (seat 3) → bot 2 (seat 2)
- t315 died bot 3 (seat 3) lives left 1
- t315 kill bot 1 (seat 1) → bot 3 (seat 3)
- t416 died bot 3 (seat 3) lives left 0
- t416 kill bot 2 (seat 2) → bot 3 (seat 3)
- t462 died bot 2 (seat 2) lives left 1 (own_bomb)
- t705 died bot 2 (seat 2) lives left 0
- t705 kill bot 1 (seat 1) → bot 2 (seat 2)
