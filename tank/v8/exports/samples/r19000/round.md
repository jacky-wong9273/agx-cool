# Round 19000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.876e-04. entropy 0.0019. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-0.334 1:-0.595 2:-1.364 3:-1.416 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -13.25, idle_move -31.54, idle_shoot +0.00, idle_ability -3.14, active_move +0.00, active_shoot +0.00, active_ability -13.00, move_star +0.00, move_life -1.06, move_path -1.36, move_unseen +0.00, move_repair -0.25, shoot_kill +4.50, shoot_hit +0.00, shoot_break +0.24, shoot_ricochet +0.00, grass_move -0.57, move_invalid +0.00, total -59.42, idle windows 0.0, shots 37.5, wasted 34.8, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 1020625804  ended tick 1200

0/shield P3 6 (k2 s0 L0 d3) | 1/boost P2 6 (k2 s0 L0 d3) | 2/pierce P4 4 (k0 s0 L2 d1) | 3/cloak P1 12 (k2 s0 L3 d0)

m1 tally  kills=6 deaths=7 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 12 | 11 | 0 | 0 | False | 0 | -18.75 |
| 1 | 1 net 1 boost | boost | P2 | 6 | 2 | 0 | 0 | 3 | 1 | 23 | 16 | 0 | 0 | False | 0 | -16.09 |
| 2 | 2 net 2 pierce | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 43 | 42 | 0 | 3 | True | 0 | -107.13 |
| 3 | 3 net 3 cloak | cloak | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 72 | 70 | 0 | 3 | True | 0 | -95.73 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -12.45 | +0.00 | -0.62 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.68 | +0.00 | +0.00 | +6.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -18.75 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -9.60 | +0.00 | -0.62 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.04 | +0.00 | -0.50 | +6.00 | +0.00 | +0.15 | +0.00 | -0.48 | +0.00 | -16.09 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -24.00 | -50.45 | +0.00 | -6.93 | +0.00 | +0.00 | -22.00 | +0.00 | -0.25 | -2.24 | +0.00 | +0.00 | +0.00 | +0.00 | +0.25 | +0.00 | -1.51 | +0.00 | -107.13 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -23.00 | -53.65 | +0.00 | -4.39 | +0.00 | +0.00 | -18.00 | +0.00 | +0.00 | -2.46 | +0.00 | -0.50 | +6.00 | +0.00 | +0.55 | +0.00 | -0.28 | +0.00 | -95.73 |

Highlights:
- t79 died bot 0 (seat 0) lives left 2
- t79 kill bot 1 (seat 1) → bot 0 (seat 0)
- t88 died bot 1 (seat 1) lives left 2
- t88 kill bot 0 (seat 0) → bot 1 (seat 1)
- t171 died bot 0 (seat 0) lives left 1
- t171 kill bot 1 (seat 1) → bot 0 (seat 0)
- t171 died bot 1 (seat 1) lives left 1 (own_bomb)
- t215 died bot 2 (seat 2) lives left 2
- t215 kill bot 0 (seat 0) → bot 2 (seat 2)
- t315 died bot 1 (seat 1) lives left 0
- t315 kill bot 3 (seat 3) → bot 1 (seat 1)
- t336 died bot 0 (seat 0) lives left 0
- t336 kill bot 3 (seat 3) → bot 0 (seat 0)
