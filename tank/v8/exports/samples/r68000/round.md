# Round 68000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.164e-04. entropy 0.0042. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.208 1:-1.079 2:-1.346 3:-1.165 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -9.00, idle_move -21.99, idle_shoot +0.00, idle_ability -2.35, active_move +0.38, active_shoot +0.00, active_ability -9.75, move_star +0.00, move_life -1.75, move_path -0.99, move_unseen +0.00, move_repair +0.00, shoot_kill +5.25, shoot_hit +0.00, shoot_break +0.48, shoot_ricochet +0.00, grass_move -0.58, move_invalid +0.00, total -40.31, idle windows 0.0, shots 41.8, wasted 37.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 638134454  ended tick 637

0/shield P3 3 (k1 s0 L0 d3) | 1/boost P2 9 (k3 s0 L0 d3) | 2/pierce P4 0 (k0 s0 L0 d3) | 3/cloak P1 11 (k3 s0 L1 d2)

m1 tally  kills=7 deaths=11 suicides=4

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 3 | 1 | 0 | 0 | 3 | 1 | 55 | 50 | 0 | 0 | False | 0 | -41.91 |
| 1 | 1 net 1 boost | boost | P2 | 9 | 3 | 0 | 0 | 3 | 0 | 28 | 22 | 0 | 0 | False | 0 | -36.94 |
| 2 | 2 net 2 pierce | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 2 | 23 | 22 | 0 | 0 | False | 0 | -44.69 |
| 3 | 3 net 3 cloak | cloak | P1 | 11 | 3 | 0 | 1 | 2 | 1 | 61 | 56 | 0 | 2 | True | 0 | -37.68 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -24.35 | +0.00 | -3.15 | +1.50 | +0.00 | -7.00 | +0.00 | -2.00 | -0.96 | +0.00 | +0.00 | +3.00 | +0.00 | +0.65 | +0.00 | -0.60 | +0.00 | -41.91 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -20.85 | +0.00 | -2.07 | +0.00 | +0.00 | -12.00 | +0.00 | -2.00 | -1.32 | +0.00 | +0.00 | +9.00 | +0.00 | +0.30 | +0.00 | +0.00 | +0.00 | -36.94 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -10.00 | -19.70 | +0.00 | -2.09 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -0.78 | +0.00 | +0.00 | +0.00 | +0.00 | +0.20 | +0.00 | -0.32 | +0.00 | -44.69 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -23.05 | +0.00 | -2.08 | +0.00 | +0.00 | -10.00 | +0.00 | -1.00 | -0.90 | +0.00 | +0.00 | +9.00 | +0.00 | +0.75 | +0.00 | -1.40 | +0.00 | -37.68 |

Highlights:
- t167 died bot 3 (seat 3) lives left 2 (own_bomb)
- t206 died bot 2 (seat 2) lives left 2 (own_bomb)
- t244 died bot 0 (seat 0) lives left 2 (own_bomb)
- t360 died bot 2 (seat 2) lives left 1 (own_bomb)
- t387 died bot 3 (seat 3) lives left 1
- t387 kill bot 1 (seat 1) → bot 3 (seat 3)
- t399 died bot 1 (seat 1) lives left 2
- t399 kill bot 0 (seat 0) → bot 1 (seat 1)
- t474 died bot 1 (seat 1) lives left 1
- t474 kill bot 3 (seat 3) → bot 1 (seat 1)
- t513 died bot 2 (seat 2) lives left 0
- t513 kill bot 1 (seat 1) → bot 2 (seat 2)
- t527 died bot 0 (seat 0) lives left 1
- t527 kill bot 1 (seat 1) → bot 0 (seat 0)
- t542 died bot 1 (seat 1) lives left 0
- t542 kill bot 3 (seat 3) → bot 1 (seat 1)
- t637 died bot 0 (seat 0) lives left 0
- t637 kill bot 3 (seat 3) → bot 0 (seat 0)
