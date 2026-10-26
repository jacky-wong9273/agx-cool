# Round 14000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.876e-04. entropy 0.0019. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.210 1:-0.396 2:-1.675 3:10.863 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -13.25, idle_move -23.87, idle_shoot +0.00, idle_ability -2.50, active_move +0.75, active_shoot +0.00, active_ability -11.50, move_star +0.00, move_life -1.06, move_path -1.20, move_unseen +0.00, move_repair +0.00, shoot_kill +4.50, shoot_hit +0.00, shoot_break +0.20, shoot_ricochet +0.00, grass_move -119.16, move_invalid +0.00, total -167.09, idle windows 0.0, shots 30.2, wasted 26.2, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 64814130  ended tick 1200

0/shield P2 9 (k3 s0 L0 d3) | 1/boost P1 9 (k3 s0 L0 d3) | 2/pierce P3 6 (k0 s0 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1)

m1 tally  kills=6 deaths=7 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 9 | 3 | 0 | 0 | 3 | 0 | 7 | 5 | 0 | 0 | False | 0 | -13.85 |
| 1 | 1 net 1 boost | boost | P1 | 9 | 3 | 0 | 0 | 3 | 0 | 23 | 10 | 0 | 0 | False | 0 | -3.22 |
| 2 | 2 net 2 pierce | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 7 | 7 | 0 | 3 | True | 0 | -100.07 |
| 3 | 3 net 3 cloak | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 84 | 83 | 0 | 3 | True | 0 | -551.23 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -9.45 | +0.00 | -1.90 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.50 | +0.00 | +0.00 | +9.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -13.85 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -8.75 | +0.00 | -0.41 | +3.00 | +0.00 | +0.00 | +0.00 | -2.00 | -0.86 | +0.00 | +0.00 | +9.00 | +0.00 | +0.20 | +0.00 | -0.40 | +0.00 | -3.22 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -24.00 | -30.55 | +0.00 | -3.52 | +0.00 | +0.00 | -22.00 | +0.00 | +0.00 | -2.06 | +0.00 | +0.00 | +0.00 | +0.00 | +0.15 | +0.00 | -18.09 | +0.00 | -100.07 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -23.00 | -46.75 | +0.00 | -4.17 | +0.00 | +0.00 | -18.00 | +0.00 | -0.25 | -1.36 | +0.00 | +0.00 | +0.00 | +0.00 | +0.45 | +0.00 | -458.15 | +0.00 | -551.23 |

Highlights:
- t67 died bot 0 (seat 0) lives left 2
- t67 kill bot 1 (seat 1) → bot 0 (seat 0)
- t99 died bot 1 (seat 1) lives left 2
- t99 kill bot 0 (seat 0) → bot 1 (seat 1)
- t162 died bot 0 (seat 0) lives left 1
- t162 kill bot 1 (seat 1) → bot 0 (seat 0)
- t206 died bot 1 (seat 1) lives left 1
- t206 kill bot 0 (seat 0) → bot 1 (seat 1)
- t270 died bot 0 (seat 0) lives left 0
- t270 kill bot 1 (seat 1) → bot 0 (seat 0)
- t287 died bot 1 (seat 1) lives left 0
- t287 kill bot 0 (seat 0) → bot 1 (seat 1)
- t1143 died bot 3 (seat 3) lives left 2 (own_bomb)
