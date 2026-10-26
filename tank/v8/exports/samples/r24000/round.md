# Round 24000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.876e-04. entropy 0.0019. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.966 1:548.257 2:-1.828 3:-1.038 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -14.50, idle_move -28.58, idle_shoot +0.00, idle_ability -3.87, active_move +1.12, active_shoot +0.00, active_ability -13.75, move_star +0.00, move_life -1.50, move_path -1.85, move_unseen +0.00, move_repair -0.25, shoot_kill +6.00, shoot_hit +0.00, shoot_break +0.53, shoot_ricochet +0.00, grass_move -676.28, move_invalid +0.00, total -732.92, idle windows 0.0, shots 57.8, wasted 43.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 530690554  ended tick 1200

0/shield P2 12 (k4 s0 L0 d3) | 1/boost P3 6 (k2 s0 L0 d3) | 2/pierce P1 12 (k2 s0 L3 d0) | 3/cloak P4 0 (k0 s0 L0 d3)

m1 tally  kills=8 deaths=9 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 12 | 4 | 0 | 0 | 3 | 1 | 59 | 42 | 0 | 0 | False | 0 | -40.42 |
| 1 | 1 net 1 boost | boost | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 90 | 72 | 0 | 0 | False | 0 | -2767.70 |
| 2 | 2 net 2 pierce | pierce | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 51 | 35 | 0 | 1 | True | 0 | -94.34 |
| 3 | 3 net 3 cloak | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 31 | 25 | 0 | 0 | False | 0 | -29.24 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -27.10 | +0.00 | -3.35 | +1.50 | +0.00 | -9.00 | +0.00 | -2.00 | -0.76 | +0.00 | -0.50 | +12.00 | +0.00 | +0.25 | +0.00 | -2.46 | +0.00 | -40.42 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -32.80 | +0.00 | -7.77 | +3.00 | +0.00 | -18.00 | +0.00 | -2.00 | -3.52 | +0.00 | +0.00 | +6.00 | +0.00 | +1.05 | +0.00 | -2692.66 | +0.00 | -2767.70 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -41.35 | +0.00 | -3.54 | +0.00 | +0.00 | -22.00 | +0.00 | +0.00 | -2.46 | +0.00 | -0.50 | +6.00 | +0.00 | +0.30 | +0.00 | -9.79 | +0.00 | -94.34 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -13.05 | +0.00 | -0.83 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.64 | +0.00 | +0.00 | +0.00 | +0.00 | +0.50 | +0.00 | -0.22 | +0.00 | -29.24 |

Highlights:
- t112 died bot 3 (seat 3) lives left 2
- t112 kill bot 0 (seat 0) → bot 3 (seat 3)
- t153 died bot 0 (seat 0) lives left 2 (own_bomb)
- t217 died bot 3 (seat 3) lives left 1
- t217 kill bot 1 (seat 1) → bot 3 (seat 3)
- t249 died bot 1 (seat 1) lives left 2
- t249 kill bot 0 (seat 0) → bot 1 (seat 1)
- t358 died bot 3 (seat 3) lives left 0
- t358 kill bot 0 (seat 0) → bot 3 (seat 3)
- t439 died bot 0 (seat 0) lives left 1
- t439 kill bot 1 (seat 1) → bot 0 (seat 0)
- t440 died bot 1 (seat 1) lives left 1
- t440 kill bot 0 (seat 0) → bot 1 (seat 1)
- t724 died bot 0 (seat 0) lives left 0
- t724 kill bot 2 (seat 2) → bot 0 (seat 0)
- t1200 died bot 1 (seat 1) lives left 0
- t1200 kill bot 2 (seat 2) → bot 1 (seat 1)
