# Round 40000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.000e-04. entropy 0.0010. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.246 1:-0.202 2:-1.140 3:-1.119 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -10.50, idle_move -27.25, idle_shoot +0.00, idle_ability -2.40, active_move +0.38, active_shoot +0.00, active_ability -10.75, move_star +0.50, move_life -1.75, move_path -1.44, move_unseen +0.00, move_repair +0.25, shoot_kill +6.00, shoot_hit +0.00, shoot_break +0.44, shoot_ricochet +0.00, grass_move -0.40, move_invalid +0.00, total -46.92, idle windows 0.0, shots 58.2, wasted 54.2, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 694214443  ended tick 1087

0/shield P2 9 (k3 s0 L0 d3) | 1/boost P1 9 (k3 s0 L0 d3) | 2/pierce P4 3 (k1 s0 L0 d3) | 3/cloak P3 7 (k1 s1 L1 d2)

m1 tally  kills=8 deaths=11 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 9 | 3 | 0 | 0 | 3 | 1 | 91 | 88 | 0 | 0 | False | 0 | -78.28 |
| 1 | 1 net 1 boost | boost | P1 | 9 | 3 | 0 | 0 | 3 | 1 | 18 | 13 | 0 | 0 | False | 0 | -6.15 |
| 2 | 2 net 2 pierce | pierce | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 31 | 24 | 0 | 0 | False | 0 | -20.97 |
| 3 | 3 net 3 cloak | cloak | P3 | 7 | 1 | 1 | 1 | 2 | 1 | 93 | 92 | 0 | 3 | True | 0 | -82.29 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -18.00 | -44.75 | +0.00 | -3.53 | +0.00 | +0.00 | -18.00 | +0.00 | -2.00 | -2.44 | +0.00 | +1.50 | +9.00 | +0.00 | +0.35 | +0.00 | -0.41 | +0.00 | -78.28 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -1.00 | -9.75 | +0.00 | -0.41 | +1.50 | +0.00 | -3.00 | +0.00 | -2.00 | -0.64 | +0.00 | +0.00 | +9.00 | +0.00 | +0.15 | +0.00 | +0.00 | +0.00 | -6.15 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -10.35 | +0.00 | -0.83 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.84 | +0.00 | +0.00 | +3.00 | +0.00 | +0.60 | +0.00 | -0.55 | +0.00 | -20.97 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -19.00 | -44.15 | +0.00 | -4.82 | +0.00 | +0.00 | -16.00 | +2.00 | -1.00 | -1.84 | +0.00 | -0.50 | +3.00 | +0.00 | +0.65 | +0.00 | -0.63 | +0.00 | -82.29 |

Highlights:
- t75 died bot 1 (seat 1) lives left 2
- t75 kill bot 2 (seat 2) → bot 1 (seat 1)
- t84 died bot 2 (seat 2) lives left 2
- t84 kill bot 1 (seat 1) → bot 2 (seat 2)
- t108 died bot 0 (seat 0) lives left 2
- t108 kill bot 1 (seat 1) → bot 0 (seat 0)
- t178 died bot 2 (seat 2) lives left 1
- t178 kill bot 1 (seat 1) → bot 2 (seat 2)
- t228 died bot 1 (seat 1) lives left 1 (own_bomb)
- t297 died bot 1 (seat 1) lives left 0
- t297 kill bot 0 (seat 0) → bot 1 (seat 1)
- t322 died bot 2 (seat 2) lives left 0
- t322 kill bot 0 (seat 0) → bot 2 (seat 2)
- t467 died bot 0 (seat 0) lives left 1 (own_bomb)
- t467 died bot 3 (seat 3) lives left 2
- t467 kill bot 0 (seat 0) → bot 3 (seat 3)
- t901 died bot 3 (seat 3) lives left 1 (own_bomb)
- t1006 star bot 3 (seat 3)
- t1087 died bot 0 (seat 0) lives left 0
- t1087 kill bot 3 (seat 3) → bot 0 (seat 0)
