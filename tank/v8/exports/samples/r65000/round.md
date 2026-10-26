# Round 65000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.000e-04. entropy 0.0010. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.013 1:-1.652 2:-1.154 3:-1.138 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -7.75, idle_move -18.99, idle_shoot +0.00, idle_ability -1.56, active_move +0.38, active_shoot +0.00, active_ability -8.75, move_star +0.00, move_life -2.00, move_path -1.34, move_unseen +0.00, move_repair +0.25, shoot_kill +3.75, shoot_hit +0.00, shoot_break +0.41, shoot_ricochet +0.00, grass_move -0.47, move_invalid +0.00, total -36.06, idle windows 0.0, shots 39.2, wasted 31.0, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 510042729  ended tick 611

0/shield P1 6 (k2 s0 L0 d3) | 1/boost P2 3 (k1 s0 L0 d3) | 2/pierce P3 3 (k1 s0 L0 d3) | 3/cloak P4 3 (k1 s0 L0 d3)

m1 tally  kills=5 deaths=12 suicides=7

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 6 | 2 | 0 | 0 | 3 | 2 | 38 | 28 | 0 | 0 | False | 0 | -29.47 |
| 1 | 1 net 1 boost | boost | P2 | 3 | 1 | 0 | 0 | 3 | 2 | 23 | 12 | 0 | 0 | False | 0 | -21.00 |
| 2 | 2 net 2 pierce | pierce | P3 | 3 | 1 | 0 | 0 | 3 | 1 | 49 | 43 | 0 | 0 | False | 0 | -47.95 |
| 3 | 3 net 3 cloak | cloak | P4 | 3 | 1 | 0 | 0 | 3 | 2 | 47 | 41 | 0 | 0 | False | 0 | -45.82 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -16.05 | +0.00 | -1.46 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -1.06 | +0.00 | +0.00 | +6.00 | +0.00 | +0.10 | +0.00 | +0.00 | +0.00 | -29.47 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -11.80 | +0.00 | -1.25 | +1.50 | +0.00 | -5.00 | +0.00 | -2.00 | -1.06 | +0.00 | -0.50 | +3.00 | +0.00 | +0.15 | +0.00 | -1.04 | +0.00 | -21.00 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -11.00 | -23.25 | +0.00 | -2.29 | +0.00 | +0.00 | -12.00 | +0.00 | -2.00 | -2.08 | +0.00 | +1.50 | +3.00 | +0.00 | +1.00 | +0.00 | -0.83 | +0.00 | -47.95 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -10.00 | -24.85 | +0.00 | -1.23 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -1.14 | +0.00 | +0.00 | +3.00 | +0.00 | +0.40 | +0.00 | +0.00 | +0.00 | -45.82 |

Highlights:
- t144 died bot 1 (seat 1) lives left 2 (own_bomb)
- t145 died bot 3 (seat 3) lives left 2 (own_bomb)
- t205 died bot 2 (seat 2) lives left 2
- t205 kill bot 1 (seat 1) → bot 2 (seat 2)
- t207 died bot 0 (seat 0) lives left 2 (own_bomb)
- t283 died bot 1 (seat 1) lives left 1
- t283 kill bot 0 (seat 0) → bot 1 (seat 1)
- t301 died bot 0 (seat 0) lives left 1 (own_bomb)
- t302 died bot 3 (seat 3) lives left 1 (own_bomb)
- t384 died bot 1 (seat 1) lives left 0 (own_bomb)
- t408 died bot 2 (seat 2) lives left 1
- t408 kill bot 0 (seat 0) → bot 2 (seat 2)
- t420 died bot 0 (seat 0) lives left 0
- t420 kill bot 3 (seat 3) → bot 0 (seat 0)
- t611 died bot 2 (seat 2) lives left 0 (own_bomb)
- t611 died bot 3 (seat 3) lives left 0
- t611 kill bot 2 (seat 2) → bot 3 (seat 3)
