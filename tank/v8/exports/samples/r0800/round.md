# Round 800 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.750e-03. entropy 0.0095. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:4.424 1:-1.375 2:-1.283 3:-1.085 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -11.75, idle_move -17.86, idle_shoot +0.00, idle_ability -2.72, active_move +0.00, active_shoot +0.00, active_ability -12.00, move_star +0.00, move_life -1.56, move_path -0.36, move_unseen +0.00, move_repair +0.00, shoot_kill +0.75, shoot_hit +0.00, shoot_break +0.31, shoot_ricochet +0.00, grass_move -142.66, move_invalid +0.00, total -187.85, idle windows 0.0, shots 51.5, wasted 49.8, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 1039240848  ended tick 704

0/shield P3 0 (k0 s0 L0 d3) | 1/boost P1 4 (k0 s0 L2 d1) | 2/pierce P2 3 (k1 s0 L0 d3) | 3/cloak P4 0 (k0 s0 L0 d3)

m1 tally  kills=1 deaths=10 suicides=9

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 0 | 0 | 0 | 0 | 3 | 3 | 51 | 51 | 0 | 0 | False | 0 | -585.48 |
| 1 | 1 net 1 boost | boost | P1 | 4 | 0 | 0 | 2 | 1 | 0 | 59 | 57 | 0 | 3 | True | 0 | -59.41 |
| 2 | 2 net 2 pierce | pierce | P2 | 3 | 1 | 0 | 0 | 3 | 3 | 62 | 57 | 0 | 0 | False | 0 | -56.79 |
| 3 | 3 net 3 cloak | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 3 | 34 | 34 | 0 | 0 | False | 0 | -49.73 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -11.00 | -7.65 | +0.00 | -1.02 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | +1.04 | +0.00 | +0.00 | +0.00 | +0.00 | +0.10 | +0.00 | -554.95 | +0.00 | -585.48 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -13.00 | -19.25 | +0.00 | -4.41 | +0.00 | +0.00 | -14.00 | +0.00 | -0.25 | -2.26 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.24 | +0.00 | -59.41 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -12.00 | -24.10 | +0.00 | -3.35 | +0.00 | +0.00 | -14.00 | +0.00 | -2.00 | +0.06 | +0.00 | +0.00 | +3.00 | +0.00 | +0.70 | +0.00 | -5.10 | +0.00 | -56.79 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -11.00 | -20.45 | +0.00 | -2.09 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -0.28 | +0.00 | +0.00 | +0.00 | +0.00 | +0.45 | +0.00 | -4.35 | +0.00 | -49.73 |

Highlights:
- t151 died bot 2 (seat 2) lives left 2 (own_bomb)
- t202 died bot 0 (seat 0) lives left 2 (own_bomb)
- t341 died bot 3 (seat 3) lives left 2 (own_bomb)
- t352 died bot 0 (seat 0) lives left 1 (own_bomb)
- t376 died bot 2 (seat 2) lives left 1 (own_bomb)
- t485 died bot 1 (seat 1) lives left 2
- t485 kill bot 2 (seat 2) → bot 1 (seat 1)
- t497 died bot 3 (seat 3) lives left 1 (own_bomb)
- t565 died bot 0 (seat 0) lives left 0 (own_bomb)
- t654 died bot 3 (seat 3) lives left 0 (own_bomb)
- t704 died bot 2 (seat 2) lives left 0 (own_bomb)
