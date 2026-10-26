# Round 64000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.876e-04. entropy 0.0019. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.765 1:-0.839 2:-0.919 3:-1.350 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -4.50, idle_move -13.41, idle_shoot +0.00, idle_ability -1.35, active_move +0.38, active_shoot +0.00, active_ability -7.25, move_star +0.50, move_life -1.75, move_path -0.89, move_unseen +0.00, move_repair -0.12, shoot_kill +4.50, shoot_hit +0.00, shoot_break +0.49, shoot_ricochet +0.00, grass_move -0.79, move_invalid +0.00, total -24.20, idle windows 0.0, shots 35.2, wasted 30.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 196830460  ended tick 496

0/shield P2 7 (k1 s1 L1 d2) | 1/boost P1 12 (k4 s0 L0 d3) | 2/pierce P3 3 (k1 s0 L0 d3) | 3/cloak P4 0 (k0 s0 L0 d3)

m1 tally  kills=6 deaths=11 suicides=5

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 7 | 1 | 1 | 1 | 2 | 1 | 45 | 40 | 0 | 2 | True | 0 | -27.24 |
| 1 | 1 net 1 boost | boost | P1 | 12 | 4 | 0 | 0 | 3 | 2 | 43 | 37 | 0 | 0 | False | 0 | -25.61 |
| 2 | 2 net 2 pierce | pierce | P3 | 3 | 1 | 0 | 0 | 3 | 1 | 27 | 21 | 0 | 0 | False | 0 | -19.21 |
| 3 | 3 net 3 cloak | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 26 | 24 | 0 | 0 | False | 0 | -24.73 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -17.70 | +0.00 | -1.44 | +1.50 | +0.00 | -7.00 | +2.00 | -1.00 | -1.20 | +0.00 | -0.50 | +3.00 | +0.00 | +0.70 | +0.00 | -0.60 | +0.00 | -27.24 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -14.90 | +0.00 | -2.08 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -1.52 | +0.00 | +0.00 | +12.00 | +0.00 | +0.60 | +0.00 | -1.71 | +0.00 | -25.61 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -9.05 | +0.00 | -1.04 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.54 | +0.00 | +0.00 | +3.00 | +0.00 | +0.10 | +0.00 | -0.69 | +0.00 | -19.21 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -12.00 | +0.00 | -0.82 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.30 | +0.00 | +0.00 | +0.00 | +0.00 | +0.55 | +0.00 | -0.16 | +0.00 | -24.73 |

Highlights:
- t77 star bot 0 (seat 0)
- t78 died bot 2 (seat 2) lives left 2
- t78 kill bot 1 (seat 1) → bot 2 (seat 2)
- t95 died bot 1 (seat 1) lives left 2 (own_bomb)
- t141 died bot 3 (seat 3) lives left 2 (own_bomb)
- t146 died bot 0 (seat 0) lives left 2 (own_bomb)
- t169 died bot 2 (seat 2) lives left 1 (own_bomb)
- t227 died bot 3 (seat 3) lives left 1
- t227 kill bot 2 (seat 2) → bot 3 (seat 3)
- t284 died bot 2 (seat 2) lives left 0
- t284 kill bot 1 (seat 1) → bot 2 (seat 2)
- t340 died bot 0 (seat 0) lives left 1
- t340 kill bot 1 (seat 1) → bot 0 (seat 0)
- t340 died bot 1 (seat 1) lives left 1 (own_bomb)
- t340 died bot 3 (seat 3) lives left 0
- t340 kill bot 1 (seat 1) → bot 3 (seat 3)
- t496 died bot 1 (seat 1) lives left 0
- t496 kill bot 0 (seat 0) → bot 1 (seat 1)
