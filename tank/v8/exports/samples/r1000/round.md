# Round 1000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.603e-03. entropy 0.0092. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.869 1:-0.865 2:-1.161 3:-1.378 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -8.00, idle_move -16.86, idle_shoot +0.00, idle_ability -1.88, active_move +0.62, active_shoot +0.00, active_ability -8.25, move_star +0.50, move_life -1.50, move_path -0.23, move_unseen +0.00, move_repair +0.00, shoot_kill +1.50, shoot_hit +0.00, shoot_break +0.29, shoot_ricochet -0.75, grass_move -3.18, move_invalid +0.00, total -37.74, idle windows 0.0, shots 36.2, wasted 33.2, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 84671935  ended tick 563

0/shield P4 0 (k0 s0 L0 d3) | 1/boost P1 6 (k0 s0 L3 d0) | 2/pierce P3 3 (k1 s0 L0 d3) | 3/cloak P2 5 (k1 s1 L0 d3)

m1 tally  kills=2 deaths=9 suicides=7

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P4 | 0 | 0 | 0 | 0 | 3 | 2 | 20 | 19 | 0 | 0 | False | 0 | -46.39 |
| 1 | 1 net 1 boost | boost | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 45 | 41 | 0 | 2 | True | 0 | -49.99 |
| 2 | 2 net 2 pierce | pierce | P3 | 3 | 1 | 0 | 0 | 3 | 3 | 37 | 34 | 0 | 0 | False | 0 | -27.78 |
| 3 | 3 net 3 cloak | cloak | P2 | 5 | 1 | 1 | 0 | 3 | 2 | 43 | 39 | 1 | 0 | False | 0 | -26.79 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -10.00 | -24.10 | +0.00 | -1.02 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | +0.68 | +0.00 | +0.00 | +0.00 | +0.00 | +0.05 | +0.00 | +0.00 | +0.00 | -46.39 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -11.00 | -14.05 | +0.00 | -4.43 | +0.00 | +0.00 | -12.00 | +0.00 | +0.00 | -1.76 | +0.00 | +0.00 | +0.00 | +0.00 | +0.15 | +0.00 | -6.90 | +0.00 | -49.99 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -16.25 | +0.00 | -0.82 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -0.06 | +0.00 | +0.00 | +3.00 | +0.00 | +0.35 | +0.00 | +0.00 | +0.00 | -27.78 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -13.05 | +0.00 | -1.24 | +2.50 | +0.00 | -3.00 | +2.00 | -2.00 | +0.24 | +0.00 | +0.00 | +3.00 | +0.00 | +0.60 | -3.00 | -5.84 | +0.00 | -26.79 |

Highlights:
- t82 died bot 2 (seat 2) lives left 2 (own_bomb)
- t203 died bot 0 (seat 0) lives left 2 (own_bomb)
- t204 died bot 3 (seat 3) lives left 2 (own_bomb)
- t232 died bot 2 (seat 2) lives left 1 (own_bomb)
- t295 died bot 0 (seat 0) lives left 1
- t295 kill bot 3 (seat 3) → bot 0 (seat 0)
- t314 died bot 3 (seat 3) lives left 1
- t314 kill bot 2 (seat 2) → bot 3 (seat 3)
- t387 died bot 2 (seat 2) lives left 0 (own_bomb)
- t425 star bot 3 (seat 3)
- t448 died bot 3 (seat 3) lives left 0 (own_bomb)
- t563 died bot 0 (seat 0) lives left 0 (own_bomb)
