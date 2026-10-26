# Round 43000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.164e-04. entropy 0.0042. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.917 1:-1.123 2:-1.742 3:-1.322 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -9.00, idle_move -23.55, idle_shoot +0.00, idle_ability -2.40, active_move +0.75, active_shoot +0.00, active_ability -10.00, move_star +0.00, move_life -1.75, move_path -0.94, move_unseen +0.00, move_repair +0.25, shoot_kill +3.75, shoot_hit +0.00, shoot_break +0.51, shoot_ricochet +0.00, grass_move -0.19, move_invalid +0.00, total -42.56, idle windows 0.0, shots 48.0, wasted 40.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 1030457881  ended tick 732

0/shield P1 8 (k2 s0 L1 d2) | 1/boost P4 0 (k0 s0 L0 d3) | 2/pierce P2 6 (k2 s0 L0 d3) | 3/cloak P3 3 (k1 s0 L0 d3)

m1 tally  kills=5 deaths=11 suicides=6

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 8 | 2 | 0 | 1 | 2 | 1 | 70 | 59 | 0 | 1 | True | 0 | -43.37 |
| 1 | 1 net 1 boost | boost | P4 | 0 | 0 | 0 | 0 | 3 | 2 | 39 | 38 | 0 | 0 | False | 0 | -39.14 |
| 2 | 2 net 2 pierce | pierce | P2 | 6 | 2 | 0 | 0 | 3 | 2 | 44 | 30 | 0 | 0 | False | 0 | -54.96 |
| 3 | 3 net 3 cloak | cloak | P3 | 3 | 1 | 0 | 0 | 3 | 1 | 39 | 35 | 0 | 0 | False | 0 | -32.78 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -12.00 | -28.25 | +0.00 | -3.12 | +3.00 | +0.00 | -8.00 | +0.00 | -1.00 | -0.58 | +0.00 | +0.00 | +6.00 | +0.00 | +0.85 | +0.00 | -0.27 | +0.00 | -43.37 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -16.80 | +0.00 | -2.29 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -1.28 | +0.00 | +0.00 | +0.00 | +0.00 | +0.40 | +0.00 | -0.16 | +0.00 | -39.14 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -10.00 | -30.25 | +0.00 | -3.56 | +0.00 | +0.00 | -14.00 | +0.00 | -2.00 | -1.20 | +0.00 | +0.00 | +6.00 | +0.00 | +0.05 | +0.00 | +0.00 | +0.00 | -54.96 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -18.90 | +0.00 | -0.61 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -0.68 | +0.00 | +1.00 | +3.00 | +0.00 | +0.75 | +0.00 | -0.34 | +0.00 | -32.78 |

Highlights:
- t145 died bot 1 (seat 1) lives left 2 (own_bomb)
- t150 died bot 2 (seat 2) lives left 2 (own_bomb)
- t173 died bot 0 (seat 0) lives left 2
- t173 kill bot 3 (seat 3) → bot 0 (seat 0)
- t202 died bot 3 (seat 3) lives left 2
- t202 kill bot 2 (seat 2) → bot 3 (seat 3)
- t299 died bot 1 (seat 1) lives left 1 (own_bomb)
- t398 died bot 3 (seat 3) lives left 1 (own_bomb)
- t400 died bot 2 (seat 2) lives left 1 (own_bomb)
- t471 died bot 1 (seat 1) lives left 0
- t471 kill bot 2 (seat 2) → bot 1 (seat 1)
- t503 died bot 3 (seat 3) lives left 0
- t503 kill bot 0 (seat 0) → bot 3 (seat 3)
- t520 died bot 0 (seat 0) lives left 1 (own_bomb)
- t732 died bot 2 (seat 2) lives left 0
- t732 kill bot 0 (seat 0) → bot 2 (seat 2)
