# Round 39540 / 50000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.190e-04. entropy 0.0012. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-0.106 1:-0.277 2:0.023 3:0.061 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +1.05, wave_move -4.50, idle_move -1.30, idle_shoot -1.30, idle_ability -1.30, active_move +4.00, active_shoot +4.00, active_ability +4.00, move_star +4.00, move_life -5.50, move_path +4.66, move_unseen +1.00, move_repair -0.38, shoot_kill +8.25, shoot_hit +7.25, shoot_break +0.55, shoot_ricochet -0.75, total +23.73, idle windows 0.0, shots 70.2, wasted 59.8, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 933720356  ended tick 1064

0/shield P3 11 (k3 s1 L0 d3) | 1/boost P2 14 (k2 s4 L0 d3) | 2/pierce P4 3 (k1 s0 L0 d3) | 3/cloak P1 23 (k5 s3 L1 d2)

m1 tally  kills=11 deaths=11 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 11 | 3 | 1 | 0 | 3 | 0 | 52 | 44 | 0 | 0 | False | 0 | 19.17 |
| 1 | 1 net 1 boost | boost | P2 | 14 | 2 | 4 | 0 | 3 | 0 | 93 | 81 | 0 | 0 | False | 0 | 50.31 |
| 2 | 2 net 2 pierce | pierce | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 43 | 36 | 0 | 0 | False | 0 | 2.38 |
| 3 | 3 net 3 cloak | cloak | P1 | 23 | 5 | 3 | 1 | 2 | 0 | 93 | 78 | 1 | 2 | True | 0 | 23.06 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.63 | -3.50 | -0.82 | -0.82 | -0.82 | +3.50 | +3.50 | +3.50 | +2.00 | -6.00 | +3.14 | +1.00 | -0.50 | +9.00 | +5.00 | +0.35 | +0.00 | +19.17 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +1.75 | -6.00 | -2.04 | -2.04 | -2.04 | +12.50 | +12.50 | +12.50 | +8.00 | -6.00 | +6.99 | +1.00 | -0.50 | +6.00 | +7.00 | +0.70 | +0.00 | +50.31 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.23 | -3.00 | -0.72 | -0.72 | -0.72 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | +2.80 | +1.00 | +0.00 | +3.00 | +6.00 | +0.50 | +0.00 | +2.38 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +1.60 | -5.50 | -1.63 | -1.63 | -1.63 | +0.00 | +0.00 | +0.00 | +6.00 | -4.00 | +5.71 | +1.00 | -0.50 | +15.00 | +11.00 | +0.65 | -3.00 | +23.06 |

Highlights:
- t130 star bot 1 (seat 1)
- t145 died bot 0 (seat 0) lives left 2
- t145 kill bot 2 (seat 2) → bot 0 (seat 0)
- t150 died bot 2 (seat 2) lives left 2
- t150 kill bot 1 (seat 1) → bot 2 (seat 2)
- t217 died bot 3 (seat 3) lives left 2
- t217 kill bot 0 (seat 0) → bot 3 (seat 3)
- t218 star bot 1 (seat 1)
- t267 died bot 1 (seat 1) lives left 2
- t267 kill bot 3 (seat 3) → bot 1 (seat 1)
- t277 star bot 0 (seat 0)
- t322 died bot 2 (seat 2) lives left 1
- t322 kill bot 0 (seat 0) → bot 2 (seat 2)
- t380 star bot 3 (seat 3)
- t386 died bot 3 (seat 3) lives left 1
- t386 kill bot 0 (seat 0) → bot 3 (seat 3)
- t409 died bot 0 (seat 0) lives left 1
- t409 kill bot 1 (seat 1) → bot 0 (seat 0)
- t461 died bot 2 (seat 2) lives left 0
- t461 kill bot 3 (seat 3) → bot 2 (seat 2)
- t557 died bot 1 (seat 1) lives left 1
- t557 kill bot 3 (seat 3) → bot 1 (seat 1)
- t564 died bot 0 (seat 0) lives left 0
- t564 kill bot 3 (seat 3) → bot 0 (seat 0)
- t655 star bot 3 (seat 3)
- t733 star bot 3 (seat 3)
- t836 star bot 1 (seat 1)
- t934 star bot 1 (seat 1)
- t1064 died bot 1 (seat 1) lives left 0
- t1064 kill bot 3 (seat 3) → bot 1 (seat 1)
