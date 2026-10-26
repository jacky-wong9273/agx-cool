# Round 18000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.164e-04. entropy 0.0042. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-0.946 1:-0.903 2:-1.107 3:-1.262 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -6.50, idle_move -19.71, idle_shoot +0.00, idle_ability -1.62, active_move +0.38, active_shoot +0.00, active_ability -8.25, move_star +0.00, move_life -1.75, move_path -1.71, move_unseen +0.00, move_repair -0.12, shoot_kill +6.00, shoot_hit +0.00, shoot_break +0.36, shoot_ricochet +0.00, grass_move -0.18, move_invalid +0.00, total -33.10, idle windows 0.0, shots 31.8, wasted 23.0, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 346457616  ended tick 550

0/shield P3 3 (k1 s0 L0 d3) | 1/boost P1 12 (k4 s0 L0 d3) | 2/pierce P2 11 (k3 s0 L1 d2) | 3/cloak P4 0 (k0 s0 L0 d3)

m1 tally  kills=8 deaths=11 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 3 | 1 | 0 | 0 | 3 | 1 | 33 | 27 | 0 | 0 | False | 0 | -34.35 |
| 1 | 1 net 1 boost | boost | P1 | 12 | 4 | 0 | 0 | 3 | 2 | 19 | 6 | 0 | 0 | False | 0 | -21.64 |
| 2 | 2 net 2 pierce | pierce | P2 | 11 | 3 | 0 | 1 | 2 | 0 | 26 | 15 | 0 | 1 | True | 0 | -34.61 |
| 3 | 3 net 3 cloak | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 49 | 44 | 0 | 0 | False | 0 | -41.80 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -17.90 | +0.00 | -1.25 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -1.18 | +0.00 | +0.00 | +3.00 | +0.00 | +0.25 | +0.00 | -0.27 | +0.00 | -34.35 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -17.40 | +0.00 | -2.09 | +1.50 | +0.00 | -7.00 | +0.00 | -2.00 | -1.70 | +0.00 | +0.00 | +12.00 | +0.00 | +0.05 | +0.00 | +0.00 | +0.00 | -21.64 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -22.55 | +0.00 | -1.45 | +0.00 | +0.00 | -10.00 | +0.00 | -1.00 | -1.76 | +0.00 | +0.00 | +9.00 | +0.00 | +0.15 | +0.00 | +0.00 | +0.00 | -34.61 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -21.00 | +0.00 | -1.67 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -2.18 | +0.00 | -0.50 | +0.00 | +0.00 | +1.00 | +0.00 | -0.45 | +0.00 | -41.80 |

Highlights:
- t99 died bot 0 (seat 0) lives left 2
- t99 kill bot 1 (seat 1) → bot 0 (seat 0)
- t159 died bot 1 (seat 1) lives left 2 (own_bomb)
- t233 died bot 2 (seat 2) lives left 2
- t233 kill bot 1 (seat 1) → bot 2 (seat 2)
- t233 died bot 3 (seat 3) lives left 2
- t233 kill bot 0 (seat 0) → bot 3 (seat 3)
- t302 died bot 0 (seat 0) lives left 1 (own_bomb)
- t335 died bot 1 (seat 1) lives left 1 (own_bomb)
- t371 died bot 2 (seat 2) lives left 1
- t371 kill bot 1 (seat 1) → bot 2 (seat 2)
- t385 died bot 3 (seat 3) lives left 1
- t385 kill bot 1 (seat 1) → bot 3 (seat 3)
- t473 died bot 1 (seat 1) lives left 0
- t473 kill bot 2 (seat 2) → bot 1 (seat 1)
- t478 died bot 0 (seat 0) lives left 0
- t478 kill bot 2 (seat 2) → bot 0 (seat 0)
- t550 died bot 3 (seat 3) lives left 0
- t550 kill bot 2 (seat 2) → bot 3 (seat 3)
