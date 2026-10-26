# Round 44000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.876e-04. entropy 0.0019. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.242 1:-0.609 2:-1.977 3:-0.880 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -6.50, idle_move -17.75, idle_shoot +0.00, idle_ability -2.20, active_move +0.00, active_shoot +0.00, active_ability -9.00, move_star +0.00, move_life -1.75, move_path -1.16, move_unseen +0.00, move_repair +0.38, shoot_kill +7.50, shoot_hit +0.00, shoot_break +0.35, shoot_ricochet +0.00, grass_move -0.71, move_invalid +0.00, total -30.84, idle windows 0.0, shots 41.5, wasted 36.2, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 168481058  ended tick 596

0/shield P3 5 (k1 s0 L1 d2) | 1/boost P4 3 (k1 s0 L0 d3) | 2/pierce P1 18 (k6 s0 L0 d3) | 3/cloak P2 6 (k2 s0 L0 d3)

m1 tally  kills=10 deaths=11 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 47 | 42 | 0 | 3 | True | 0 | -43.18 |
| 1 | 1 net 1 boost | boost | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 35 | 34 | 0 | 0 | False | 0 | -28.17 |
| 2 | 2 net 2 pierce | pierce | P1 | 18 | 6 | 0 | 0 | 3 | 1 | 51 | 40 | 0 | 0 | False | 0 | -28.50 |
| 3 | 3 net 3 cloak | cloak | P2 | 6 | 2 | 0 | 0 | 3 | 0 | 33 | 29 | 0 | 0 | False | 0 | -23.51 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -10.00 | -21.10 | +0.00 | -2.09 | +0.00 | +0.00 | -10.00 | +0.00 | -1.00 | -1.38 | +0.00 | +0.00 | +3.00 | +0.00 | +0.50 | +0.00 | -1.10 | +0.00 | -43.18 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -12.00 | +0.00 | -1.66 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -1.34 | +0.00 | +0.00 | +3.00 | +0.00 | +0.35 | +0.00 | -0.51 | +0.00 | -28.17 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -24.20 | +0.00 | -3.58 | +0.00 | +0.00 | -12.00 | +0.00 | -2.00 | -1.32 | +0.00 | +1.50 | +18.00 | +0.00 | +0.10 | +0.00 | +0.00 | +0.00 | -28.50 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -13.70 | +0.00 | -1.47 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.58 | +0.00 | +0.00 | +6.00 | +0.00 | +0.45 | +0.00 | -1.22 | +0.00 | -23.51 |

Highlights:
- t50 died bot 3 (seat 3) lives left 2
- t50 kill bot 2 (seat 2) → bot 3 (seat 3)
- t129 died bot 1 (seat 1) lives left 2
- t129 kill bot 2 (seat 2) → bot 1 (seat 1)
- t208 died bot 3 (seat 3) lives left 1
- t208 kill bot 2 (seat 2) → bot 3 (seat 3)
- t229 died bot 0 (seat 0) lives left 2
- t229 kill bot 2 (seat 2) → bot 0 (seat 0)
- t229 died bot 2 (seat 2) lives left 2 (own_bomb)
- t270 died bot 1 (seat 1) lives left 1
- t270 kill bot 2 (seat 2) → bot 1 (seat 1)
- t338 died bot 2 (seat 2) lives left 1
- t338 kill bot 3 (seat 3) → bot 2 (seat 2)
- t364 died bot 0 (seat 0) lives left 1
- t364 kill bot 1 (seat 1) → bot 0 (seat 0)
- t374 died bot 1 (seat 1) lives left 0
- t374 kill bot 3 (seat 3) → bot 1 (seat 1)
- t417 died bot 3 (seat 3) lives left 0
- t417 kill bot 2 (seat 2) → bot 3 (seat 3)
- t596 died bot 2 (seat 2) lives left 0
- t596 kill bot 0 (seat 0) → bot 2 (seat 2)
