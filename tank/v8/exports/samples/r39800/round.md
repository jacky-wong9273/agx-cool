# Round 39800 / 50000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.036e-04. entropy 0.0010. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:0.191 1:0.311 2:0.069 3:0.073 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.85, wave_move -4.88, idle_move -1.30, idle_shoot -1.30, idle_ability -1.30, active_move +2.25, active_shoot +2.25, active_ability +2.25, move_star +3.00, move_life -5.50, move_path +4.86, move_unseen +1.00, move_repair +0.00, shoot_kill +7.50, shoot_hit +6.50, shoot_break +0.94, shoot_ricochet -2.25, total +14.87, idle windows 0.0, shots 73.5, wasted 66.5, self hits 0.75.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 412283279  ended tick 894

0/shield P2 13 (k3 s2 L0 d3) | 1/boost P4 7 (k1 s2 L0 d3) | 2/pierce P1 13 (k3 s1 L1 d2) | 3/cloak P3 11 (k3 s1 L0 d3)

m1 tally  kills=10 deaths=11 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 13 | 3 | 2 | 0 | 3 | 1 | 79 | 70 | 1 | 0 | False | 0 | 21.50 |
| 1 | 1 net 1 boost | boost | P4 | 7 | 1 | 2 | 0 | 3 | 0 | 60 | 50 | 0 | 0 | False | 0 | 24.51 |
| 2 | 2 net 2 pierce | pierce | P1 | 13 | 3 | 1 | 1 | 2 | 0 | 84 | 81 | 1 | 2 | True | 0 | 4.15 |
| 3 | 3 net 3 cloak | cloak | P3 | 11 | 3 | 1 | 0 | 3 | 0 | 71 | 65 | 1 | 0 | False | 0 | 9.33 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +1.06 | -4.50 | -1.43 | -1.43 | -1.43 | +3.50 | +3.50 | +3.50 | +4.00 | -6.00 | +5.08 | +1.00 | +0.00 | +9.00 | +8.00 | +0.65 | -3.00 | +21.50 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.60 | -3.50 | -1.53 | -1.53 | -1.53 | +5.50 | +5.50 | +5.50 | +4.00 | -6.00 | +4.51 | +1.00 | +0.00 | +3.00 | +8.00 | +1.00 | +0.00 | +24.51 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +1.08 | -7.50 | -1.43 | -1.43 | -1.43 | +0.00 | +0.00 | +0.00 | +2.00 | -4.00 | +5.35 | +1.00 | +0.00 | +9.00 | +3.00 | +1.50 | -3.00 | +4.15 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.66 | -4.00 | -0.82 | -0.82 | -0.82 | +0.00 | +0.00 | +0.00 | +2.00 | -6.00 | +4.52 | +1.00 | +0.00 | +9.00 | +7.00 | +0.60 | -3.00 | +9.33 |

Highlights:
- t77 star bot 1 (seat 1)
- t155 star bot 2 (seat 2)
- t183 died bot 0 (seat 0) lives left 2
- t183 kill bot 2 (seat 2) → bot 0 (seat 0)
- t261 died bot 1 (seat 1) lives left 2
- t261 kill bot 3 (seat 3) → bot 1 (seat 1)
- t273 died bot 3 (seat 3) lives left 2
- t273 kill bot 0 (seat 0) → bot 3 (seat 3)
- t312 died bot 2 (seat 2) lives left 2
- t312 kill bot 1 (seat 1) → bot 2 (seat 2)
- t355 star bot 0 (seat 0)
- t359 died bot 1 (seat 1) lives left 1
- t359 kill bot 3 (seat 3) → bot 1 (seat 1)
- t397 died bot 0 (seat 0) lives left 1 (own_bomb)
- t452 star bot 1 (seat 1)
- t464 died bot 3 (seat 3) lives left 1
- t464 kill bot 2 (seat 2) → bot 3 (seat 3)
- t533 died bot 2 (seat 2) lives left 1
- t533 kill bot 0 (seat 0) → bot 2 (seat 2)
- t610 died bot 1 (seat 1) lives left 0
- t610 kill bot 3 (seat 3) → bot 1 (seat 1)
- t645 star bot 0 (seat 0)
- t709 star bot 3 (seat 3)
- t731 died bot 3 (seat 3) lives left 0
- t731 kill bot 0 (seat 0) → bot 3 (seat 3)
- t894 died bot 0 (seat 0) lives left 0
- t894 kill bot 2 (seat 2) → bot 0 (seat 0)
