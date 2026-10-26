# Round 77000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.972e-04. entropy 0.0070. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 5 0 3 4

PPO: 0:-1.743 1:skip 2:skip 3:-1.229 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -10.25, idle_move -26.20, idle_shoot +0.00, idle_ability -12445.79, active_move +2.00, active_shoot +0.00, active_ability -7.50, move_star +11.50, move_life -1.31, move_path -1.81, move_unseen +0.00, move_repair -0.12, shoot_kill +5.25, shoot_hit +0.00, shoot_break +0.48, shoot_ricochet +0.00, grass_move -20.61, move_invalid +0.00, total -12494.38, idle windows 0.0, shots 50.2, wasted 36.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 35406797  ended tick 1200

5/shield P2 16 (k2 s5 L0 d3) | 0/shield P3 10 (k2 s0 L2 d1) | 3/cloak P4 0 (k0 s0 L0 d3) | 4/shield P1 47 (k3 s18 L1 d2)

m1 tally  kills=7 deaths=9 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 v6 | shield | P2 | 16 | 2 | 5 | 0 | 3 | 0 | 24 | 3 | 0 | 0 | False | 0 | -112.39 |
| 1 | 0 net 0 shield | shield | P3 | 10 | 2 | 0 | 2 | 1 | 1 | 101 | 93 | 0 | 1 | True | 0 | -88.19 |
| 2 | 3 net 3 cloak | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 45 | 43 | 0 | 0 | False | 0 | -41.78 |
| 3 | 4 v5 | shield | P1 | 47 | 3 | 18 | 1 | 2 | 0 | 31 | 7 | 0 | 2 | True | 0 | -49735.16 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -17.75 | +0.00 | -81.81 | +1.50 | +0.00 | -5.00 | +10.00 | -2.00 | +0.02 | +0.00 | +0.00 | +6.00 | +0.00 | +0.05 | +0.00 | -17.40 | +0.00 | -112.39 |
| 1 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -47.65 | +0.00 | -3.97 | +1.50 | +0.00 | -17.00 | +0.00 | -0.25 | -4.20 | +0.00 | -0.50 | +6.00 | +0.00 | +1.25 | +0.00 | -2.37 | +0.00 | -88.19 |
| 2 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -16.75 | +0.00 | -1.03 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -1.48 | +0.00 | +0.00 | +0.00 | +0.00 | +0.55 | +0.00 | -4.07 | +0.00 | -41.78 |
| 3 | 4 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -22.65 | +0.00 | -49696.36 | +5.00 | +0.00 | +0.00 | +36.00 | -1.00 | -1.60 | +0.00 | +0.00 | +9.00 | +0.00 | +0.05 | +0.00 | -58.60 | +0.00 | -49735.16 |

Highlights:
- t61 star bot 4 (seat 3)
- t83 died bot 3 (seat 2) lives left 2 (own_bomb)
- t118 star bot 4 (seat 3)
- t144 died bot 5 (seat 0) lives left 2
- t144 kill bot 4 (seat 3) → bot 5 (seat 0)
- t177 star bot 4 (seat 3)
- t210 star bot 4 (seat 3)
- t259 died bot 3 (seat 2) lives left 1
- t259 kill bot 0 (seat 1) → bot 3 (seat 2)
- t264 died bot 4 (seat 3) lives left 2
- t264 kill bot 5 (seat 0) → bot 4 (seat 3)
- t286 star bot 5 (seat 0)
- t322 star bot 5 (seat 0)
- t346 died bot 0 (seat 1) lives left 2 (own_bomb)
- t363 star bot 5 (seat 0)
- t398 died bot 5 (seat 0) lives left 1
- t398 kill bot 4 (seat 3) → bot 5 (seat 0)
- t419 star bot 4 (seat 3)
- t482 died bot 4 (seat 3) lives left 1
- t482 kill bot 5 (seat 0) → bot 4 (seat 3)
- t539 died bot 3 (seat 2) lives left 0
- t539 kill bot 0 (seat 1) → bot 3 (seat 2)
- t675 died bot 5 (seat 0) lives left 0
- t675 kill bot 4 (seat 3) → bot 5 (seat 0)
- later star pickups omitted (kept the first 8)
