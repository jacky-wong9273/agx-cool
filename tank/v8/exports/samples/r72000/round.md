# Round 72000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.972e-04. entropy 0.0070. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 5 0 1 3

PPO: 0:-1.423 1:-1.111 2:skip 3:-1.374 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -8.75, idle_move -26.44, idle_shoot +0.00, idle_ability -66887240789.12, active_move +0.38, active_shoot +0.00, active_ability -8.25, move_star +11.50, move_life -1.25, move_path -2.15, move_unseen +0.00, move_repair -0.12, shoot_kill +2.25, shoot_hit +0.00, shoot_break +0.46, shoot_ricochet -1.50, grass_move -20.13, move_invalid +0.00, total -66887240843.13, idle windows 0.0, shots 41.5, wasted 38.8, self hits 0.50.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 385169865  ended tick 1200

5/shield P1 52 (k0 s23 L3 d0) | 0/shield P2 6 (k2 s0 L0 d3) | 1/boost P3 3 (k1 s0 L0 d3) | 3/cloak P4 2 (k0 s0 L1 d2)

m1 tally  kills=3 deaths=8 suicides=5

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 v6 | shield | P1 | 52 | 0 | 23 | 3 | 0 | 0 | 1 | 1 | 0 | 3 | True | 0 | -267548963209.87 |
| 1 | 0 net 0 shield | shield | P2 | 6 | 2 | 0 | 0 | 3 | 3 | 52 | 49 | 0 | 0 | False | 0 | -39.54 |
| 2 | 1 net 1 boost | boost | P3 | 3 | 1 | 0 | 0 | 3 | 1 | 34 | 27 | 0 | 0 | False | 0 | -20.69 |
| 3 | 3 net 3 cloak | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 79 | 78 | 2 | 1 | True | 0 | -102.40 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -1.00 | -24.75 | +0.00 | -267548963149.83 | +0.00 | +0.00 | +0.00 | +46.00 | +0.00 | -2.72 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -77.57 | +0.00 | -267548963209.87 |
| 1 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -20.70 | +0.00 | -2.30 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -1.76 | +0.00 | -0.50 | +6.00 | +0.00 | +0.80 | +0.00 | -1.08 | +0.00 | -39.54 |
| 2 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -12.95 | +0.00 | -1.03 | +1.50 | +0.00 | -5.00 | +0.00 | -2.00 | -0.96 | +0.00 | +0.00 | +3.00 | +0.00 | +0.75 | +0.00 | +0.00 | +0.00 | -20.69 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -22.00 | -47.35 | +0.00 | -3.31 | +0.00 | +0.00 | -18.00 | +0.00 | -1.00 | -3.16 | +0.00 | +0.00 | +0.00 | +0.00 | +0.30 | -6.00 | -1.88 | +0.00 | -102.40 |

Highlights:
- t71 star bot 5 (seat 0)
- t81 died bot 1 (seat 2) lives left 2 (own_bomb)
- t108 star bot 5 (seat 0)
- t167 star bot 5 (seat 0)
- t177 died bot 1 (seat 2) lives left 1
- t177 kill bot 0 (seat 1) → bot 1 (seat 2)
- t207 star bot 5 (seat 0)
- t208 died bot 0 (seat 1) lives left 2 (own_bomb)
- t228 died bot 3 (seat 3) lives left 2
- t228 kill bot 1 (seat 2) → bot 3 (seat 3)
- t264 star bot 5 (seat 0)
- t327 star bot 5 (seat 0)
- t338 died bot 3 (seat 3) lives left 1 (own_bomb)
- t360 died bot 1 (seat 2) lives left 0
- t360 kill bot 0 (seat 1) → bot 1 (seat 2)
- t363 died bot 0 (seat 1) lives left 1 (own_bomb)
- t379 star bot 5 (seat 0)
- t413 star bot 5 (seat 0)
- t575 died bot 0 (seat 1) lives left 0 (own_bomb)
- later star pickups omitted (kept the first 8)
