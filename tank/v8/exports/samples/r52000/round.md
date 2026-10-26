# Round 52000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.972e-04. entropy 0.0070. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-2.783 1:-0.856 2:-2.174 3:-1.547 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -6.75, idle_move -19.56, idle_shoot +0.00, idle_ability -1.98, active_move +0.38, active_shoot +0.00, active_ability -9.75, move_star +0.00, move_life -1.75, move_path -1.61, move_unseen +0.00, move_repair +0.00, shoot_kill +8.25, shoot_hit +0.00, shoot_break +0.32, shoot_ricochet +0.00, grass_move -1.21, move_invalid +0.00, total -33.66, idle windows 0.0, shots 42.0, wasted 33.0, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 851436219  ended tick 673

0/shield P4 3 (k1 s0 L0 d3) | 1/boost P1 18 (k6 s0 L0 d3) | 2/pierce P2 8 (k2 s0 L1 d2) | 3/cloak P3 6 (k2 s0 L0 d3)

m1 tally  kills=11 deaths=11 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 29 | 23 | 0 | 0 | False | 0 | -15.30 |
| 1 | 1 net 1 boost | boost | P1 | 18 | 6 | 0 | 0 | 3 | 0 | 48 | 31 | 0 | 0 | False | 0 | -23.11 |
| 2 | 2 net 2 pierce | pierce | P2 | 8 | 2 | 0 | 1 | 2 | 0 | 50 | 44 | 0 | 1 | True | 0 | -49.80 |
| 3 | 3 net 3 cloak | cloak | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 41 | 34 | 0 | 0 | False | 0 | -46.43 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -10.40 | +0.00 | -1.27 | +1.50 | +0.00 | -3.00 | +0.00 | -2.00 | -0.28 | +0.00 | +0.00 | +3.00 | +0.00 | +0.15 | +0.00 | +0.00 | +0.00 | -15.30 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -18.85 | +0.00 | -2.28 | +0.00 | +0.00 | -12.00 | +0.00 | -2.00 | -2.32 | +0.00 | +0.00 | +18.00 | +0.00 | +0.25 | +0.00 | -0.91 | +0.00 | -23.11 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -10.00 | -26.45 | +0.00 | -2.28 | +0.00 | +0.00 | -14.00 | +0.00 | -1.00 | -2.14 | +0.00 | +0.00 | +6.00 | +0.00 | +0.50 | +0.00 | -0.43 | +0.00 | -49.80 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -11.00 | -22.55 | +0.00 | -2.09 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -1.70 | +0.00 | +0.00 | +6.00 | +0.00 | +0.40 | +0.00 | -3.49 | +0.00 | -46.43 |

Highlights:
- t91 died bot 0 (seat 0) lives left 2
- t91 kill bot 1 (seat 1) → bot 0 (seat 0)
- t145 died bot 2 (seat 2) lives left 2
- t145 kill bot 1 (seat 1) → bot 2 (seat 2)
- t192 died bot 0 (seat 0) lives left 1
- t192 kill bot 1 (seat 1) → bot 0 (seat 0)
- t226 died bot 1 (seat 1) lives left 2
- t226 kill bot 3 (seat 3) → bot 1 (seat 1)
- t250 died bot 3 (seat 3) lives left 2
- t250 kill bot 0 (seat 0) → bot 3 (seat 3)
- t287 died bot 2 (seat 2) lives left 1
- t287 kill bot 1 (seat 1) → bot 2 (seat 2)
- t301 died bot 0 (seat 0) lives left 0
- t301 kill bot 1 (seat 1) → bot 0 (seat 0)
- t393 died bot 1 (seat 1) lives left 1
- t393 kill bot 3 (seat 3) → bot 1 (seat 1)
- t397 died bot 3 (seat 3) lives left 1
- t397 kill bot 1 (seat 1) → bot 3 (seat 3)
- t543 died bot 1 (seat 1) lives left 0
- t543 kill bot 2 (seat 2) → bot 1 (seat 1)
- t673 died bot 3 (seat 3) lives left 0
- t673 kill bot 2 (seat 2) → bot 3 (seat 3)
