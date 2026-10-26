# Round 59000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.876e-04. entropy 0.0019. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-0.449 1:-1.048 2:-1.136 3:-1.282 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -11.00, idle_move -29.57, idle_shoot +0.00, idle_ability -2.55, active_move +1.12, active_shoot +0.00, active_ability -11.75, move_star +0.50, move_life -1.31, move_path -1.21, move_unseen +0.00, move_repair +0.00, shoot_kill +5.25, shoot_hit +0.00, shoot_break +0.29, shoot_ricochet -0.75, grass_move -1.20, move_invalid +0.00, total -52.18, idle windows 0.0, shots 61.0, wasted 50.2, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 297392631  ended tick 1200

0/shield P3 6 (k2 s0 L0 d3) | 1/boost P1 11 (k3 s0 L1 d2) | 2/pierce P2 9 (k1 s1 L2 d1) | 3/cloak P4 3 (k1 s0 L0 d3)

m1 tally  kills=7 deaths=9 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 6 | 2 | 0 | 0 | 3 | 1 | 20 | 10 | 0 | 0 | False | 0 | -4.68 |
| 1 | 1 net 1 boost | boost | P1 | 11 | 3 | 0 | 1 | 2 | 1 | 103 | 82 | 0 | 3 | True | 0 | -82.25 |
| 2 | 2 net 2 pierce | pierce | P2 | 9 | 1 | 1 | 2 | 1 | 1 | 91 | 84 | 0 | 1 | True | 0 | -97.65 |
| 3 | 3 net 3 cloak | cloak | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 30 | 25 | 1 | 0 | False | 0 | -24.14 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | +0.00 | -0.62 | +1.50 | +0.00 | -1.00 | +0.00 | -2.00 | -0.56 | +0.00 | +0.00 | +6.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.68 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -19.00 | -47.50 | +0.00 | -3.94 | +3.00 | +0.00 | -18.00 | +0.00 | -1.00 | -1.96 | +0.00 | +0.00 | +9.00 | +0.00 | +0.30 | +0.00 | -3.15 | +0.00 | -82.25 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -53.25 | +0.00 | -4.37 | +0.00 | +0.00 | -22.00 | +2.00 | -0.25 | -1.58 | +0.00 | +0.00 | +3.00 | +0.00 | +0.65 | +0.00 | -0.84 | +0.00 | -97.65 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -9.55 | +0.00 | -1.25 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.74 | +0.00 | +0.00 | +3.00 | +0.00 | +0.20 | -3.00 | -0.79 | +0.00 | -24.14 |

Highlights:
- t50 died bot 0 (seat 0) lives left 2
- t50 kill bot 2 (seat 2) → bot 0 (seat 0)
- t95 died bot 3 (seat 3) lives left 2
- t95 kill bot 0 (seat 0) → bot 3 (seat 3)
- t95 kill bot 1 (seat 1) → bot 3 (seat 3)
- t124 died bot 1 (seat 1) lives left 2
- t124 kill bot 0 (seat 0) → bot 1 (seat 1)
- t172 died bot 0 (seat 0) lives left 1 (own_bomb)
- t218 died bot 3 (seat 3) lives left 1
- t218 kill bot 1 (seat 1) → bot 3 (seat 3)
- t237 died bot 0 (seat 0) lives left 0
- t237 kill bot 3 (seat 3) → bot 0 (seat 0)
- t313 died bot 3 (seat 3) lives left 0
- t313 kill bot 1 (seat 1) → bot 3 (seat 3)
- t385 died bot 2 (seat 2) lives left 2 (own_bomb)
- t435 died bot 1 (seat 1) lives left 1 (own_bomb)
- t470 star bot 2 (seat 2)
