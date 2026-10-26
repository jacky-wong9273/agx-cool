# Round 62000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.972e-04. entropy 0.0070. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-0.405 1:-1.286 2:-1.881 3:-1.704 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -9.00, idle_move -23.09, idle_shoot +0.00, idle_ability -2.19, active_move +0.38, active_shoot +0.00, active_ability -9.75, move_star +0.00, move_life -1.75, move_path -0.52, move_unseen +0.00, move_repair -0.12, shoot_kill +4.50, shoot_hit +0.00, shoot_break +0.54, shoot_ricochet -0.75, grass_move -0.67, move_invalid +0.00, total -42.43, idle windows 0.0, shots 47.2, wasted 40.2, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 194378207  ended tick 751

0/shield P2 6 (k2 s0 L0 d3) | 1/boost P3 3 (k1 s0 L0 d3) | 2/pierce P1 9 (k3 s0 L0 d3) | 3/cloak P4 2 (k0 s0 L1 d2)

m1 tally  kills=6 deaths=11 suicides=5

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 6 | 2 | 0 | 0 | 3 | 2 | 34 | 26 | 0 | 0 | False | 0 | -14.34 |
| 1 | 1 net 1 boost | boost | P3 | 3 | 1 | 0 | 0 | 3 | 0 | 48 | 37 | 0 | 0 | False | 0 | -44.99 |
| 2 | 2 net 2 pierce | pierce | P1 | 9 | 3 | 0 | 0 | 3 | 2 | 40 | 35 | 1 | 0 | False | 0 | -52.90 |
| 3 | 3 net 3 cloak | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 67 | 63 | 0 | 3 | True | 0 | -57.48 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -11.65 | +0.00 | -1.05 | +1.50 | +0.00 | -3.00 | +0.00 | -2.00 | -0.30 | +0.00 | +0.00 | +6.00 | +0.00 | +0.15 | +0.00 | -1.00 | +0.00 | -14.34 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -20.60 | +0.00 | -3.37 | +0.00 | +0.00 | -12.00 | +0.00 | -2.00 | -1.16 | +0.00 | +0.00 | +3.00 | +0.00 | +0.45 | +0.00 | -0.31 | +0.00 | -44.99 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -11.00 | -29.15 | +0.00 | -1.85 | +0.00 | +0.00 | -14.00 | +0.00 | -2.00 | -0.78 | +0.00 | -0.50 | +9.00 | +0.00 | +0.85 | -3.00 | -0.47 | +0.00 | -52.90 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -13.00 | -30.95 | +0.00 | -2.50 | +0.00 | +0.00 | -10.00 | +0.00 | -1.00 | +0.18 | +0.00 | +0.00 | +0.00 | +0.00 | +0.70 | +0.00 | -0.91 | +0.00 | -57.48 |

Highlights:
- t144 died bot 0 (seat 0) lives left 2 (own_bomb)
- t148 died bot 3 (seat 3) lives left 2 (own_bomb)
- t234 died bot 0 (seat 0) lives left 1 (own_bomb)
- t287 died bot 3 (seat 3) lives left 1
- t287 kill bot 1 (seat 1) → bot 3 (seat 3)
- t291 died bot 1 (seat 1) lives left 2
- t291 kill bot 0 (seat 0) → bot 1 (seat 1)
- t323 died bot 2 (seat 2) lives left 2
- t323 kill bot 0 (seat 0) → bot 2 (seat 2)
- t371 died bot 0 (seat 0) lives left 0
- t371 kill bot 2 (seat 2) → bot 0 (seat 0)
- t474 died bot 1 (seat 1) lives left 1
- t474 kill bot 2 (seat 2) → bot 1 (seat 1)
- t476 died bot 2 (seat 2) lives left 1 (own_shell)
- t582 died bot 1 (seat 1) lives left 0
- t582 kill bot 2 (seat 2) → bot 1 (seat 1)
- t751 died bot 2 (seat 2) lives left 0 (own_bomb)
