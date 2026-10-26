# Round 4000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.381e-04. entropy 0.0019. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.089 1:-1.086 2:-1.389 3:-1.149 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -13.00, idle_move -32.81, idle_shoot +0.00, idle_ability -3.07, active_move +0.00, active_shoot +0.00, active_ability -14.50, move_star +0.00, move_life -1.12, move_path -1.44, move_unseen +0.00, move_repair -0.25, shoot_kill +3.75, shoot_hit +0.00, shoot_break +0.69, shoot_ricochet -0.75, grass_move -0.09, move_invalid +0.00, total -62.60, idle windows 0.0, shots 54.8, wasted 51.5, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 151065744  ended tick 1200

0/shield P4 3 (k1 s0 L0 d3) | 1/boost P1 10 (k2 s0 L2 d1) | 2/pierce P2 7 (k1 s0 L2 d1) | 3/cloak P3 3 (k1 s0 L0 d3)

m1 tally  kills=5 deaths=8 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P4 | 3 | 1 | 0 | 0 | 3 | 1 | 33 | 30 | 1 | 0 | False | 0 | -29.48 |
| 1 | 1 net 1 boost | boost | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 104 | 100 | 0 | 3 | True | 0 | -97.39 |
| 2 | 2 net 2 pierce | pierce | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 70 | 67 | 0 | 1 | True | 0 | -100.11 |
| 3 | 3 net 3 cloak | cloak | P3 | 3 | 1 | 0 | 0 | 3 | 2 | 12 | 9 | 0 | 0 | False | 0 | -23.40 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -14.95 | +0.00 | -0.41 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.52 | +0.00 | +0.00 | +3.00 | +0.00 | +0.40 | -3.00 | +0.00 | +0.00 | -29.48 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -51.05 | +0.00 | -5.39 | +0.00 | +0.00 | -24.00 | +0.00 | -0.25 | -2.60 | +0.00 | -0.50 | +6.00 | +0.00 | +1.40 | +0.00 | +0.00 | +0.00 | -97.39 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -52.25 | +0.00 | -5.65 | +0.00 | +0.00 | -22.00 | +0.00 | -0.25 | -1.94 | +0.00 | -0.50 | +3.00 | +0.00 | +0.85 | +0.00 | -0.37 | +0.00 | -100.11 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -13.00 | +0.00 | -0.82 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.68 | +0.00 | +0.00 | +3.00 | +0.00 | +0.10 | +0.00 | +0.00 | +0.00 | -23.40 |

Highlights:
- t83 died bot 3 (seat 3) lives left 2 (own_bomb)
- t108 died bot 0 (seat 0) lives left 2 (own_shell)
- t223 died bot 2 (seat 2) lives left 2
- t223 kill bot 3 (seat 3) → bot 2 (seat 2)
- t234 died bot 3 (seat 3) lives left 1 (own_bomb)
- t252 died bot 0 (seat 0) lives left 1
- t252 kill bot 1 (seat 1) → bot 0 (seat 0)
- t260 died bot 1 (seat 1) lives left 2
- t260 kill bot 0 (seat 0) → bot 1 (seat 1)
- t346 died bot 3 (seat 3) lives left 0
- t346 kill bot 2 (seat 2) → bot 3 (seat 3)
- t374 died bot 0 (seat 0) lives left 0
- t374 kill bot 1 (seat 1) → bot 0 (seat 0)
