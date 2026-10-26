# Round 48000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.164e-04. entropy 0.0042. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.107 1:-1.169 2:-1.753 3:-1.623 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -13.50, idle_move -30.96, idle_shoot +0.00, idle_ability -2.56, active_move +0.38, active_shoot +0.00, active_ability -12.75, move_star +0.00, move_life -1.31, move_path -1.25, move_unseen +0.00, move_repair +0.00, shoot_kill +1.50, shoot_hit +0.00, shoot_break +0.28, shoot_ricochet +0.00, grass_move -0.74, move_invalid +0.00, total -60.92, idle windows 0.0, shots 55.2, wasted 53.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 264924607  ended tick 1200

0/shield P1 10 (k2 s0 L2 d1) | 1/boost P3 0 (k0 s0 L0 d3) | 2/pierce P4 0 (k0 s0 L0 d3) | 3/cloak P2 2 (k0 s0 L1 d2)

m1 tally  kills=2 deaths=9 suicides=7

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 10 | 2 | 0 | 2 | 1 | 1 | 88 | 82 | 0 | 1 | True | 0 | -87.71 |
| 1 | 1 net 1 boost | boost | P3 | 0 | 0 | 0 | 0 | 3 | 3 | 31 | 30 | 0 | 0 | False | 0 | -35.76 |
| 2 | 2 net 2 pierce | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 18 | 18 | 0 | 0 | False | 0 | -23.11 |
| 3 | 3 net 3 cloak | cloak | P2 | 2 | 0 | 0 | 1 | 2 | 2 | 84 | 84 | 0 | 3 | True | 0 | -97.10 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -50.40 | +0.00 | -4.39 | +1.50 | +0.00 | -17.00 | +0.00 | -0.25 | -1.88 | +0.00 | +0.00 | +6.00 | +0.00 | +0.65 | +0.00 | -0.94 | +0.00 | -87.71 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -13.75 | +0.00 | -1.02 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -0.62 | +0.00 | +0.00 | +0.00 | +0.00 | +0.10 | +0.00 | -1.47 | +0.00 | -35.76 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -9.75 | +0.00 | -1.05 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.36 | +0.00 | +0.00 | +0.00 | +0.00 | +0.05 | +0.00 | +0.00 | +0.00 | -23.11 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -22.00 | -49.95 | +0.00 | -3.77 | +0.00 | +0.00 | -18.00 | +0.00 | -1.00 | -2.12 | +0.00 | +0.00 | +0.00 | +0.00 | +0.30 | +0.00 | -0.56 | +0.00 | -97.10 |

Highlights:
- t143 died bot 1 (seat 1) lives left 2 (own_bomb)
- t143 died bot 2 (seat 2) lives left 2 (own_bomb)
- t209 died bot 2 (seat 2) lives left 1
- t209 kill bot 0 (seat 0) → bot 2 (seat 2)
- t275 died bot 2 (seat 2) lives left 0
- t275 kill bot 0 (seat 0) → bot 2 (seat 2)
- t296 died bot 1 (seat 1) lives left 1 (own_bomb)
- t296 died bot 3 (seat 3) lives left 2 (own_bomb)
- t334 died bot 0 (seat 0) lives left 2 (own_bomb)
- t451 died bot 1 (seat 1) lives left 0 (own_bomb)
- t475 died bot 3 (seat 3) lives left 1 (own_bomb)
