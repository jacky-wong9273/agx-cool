# Round 34000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.876e-04. entropy 0.0019. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-0.513 1:-2.743 2:-1.092 3:-1.395 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -12.50, idle_move -31.49, idle_shoot +0.00, idle_ability -2.54, active_move +0.38, active_shoot +0.00, active_ability -12.25, move_star +0.50, move_life -1.25, move_path -1.18, move_unseen +0.00, move_repair -0.25, shoot_kill +4.50, shoot_hit +0.00, shoot_break +0.34, shoot_ricochet -0.75, grass_move -0.74, move_invalid +0.00, total -57.23, idle windows 0.0, shots 53.2, wasted 47.0, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 535014529  ended tick 1200

0/shield P4 0 (k0 s0 L0 d3) | 1/boost P2 9 (k3 s0 L0 d3) | 2/pierce P1 13 (k3 s1 L1 d2) | 3/cloak P3 6 (k0 s0 L3 d0)

m1 tally  kills=6 deaths=8 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 3 | 3 | 0 | 0 | False | 0 | -24.88 |
| 1 | 1 net 1 boost | boost | P2 | 9 | 3 | 0 | 0 | 3 | 1 | 25 | 15 | 0 | 0 | False | 0 | -14.55 |
| 2 | 2 net 2 pierce | pierce | P1 | 13 | 3 | 1 | 1 | 2 | 1 | 101 | 88 | 1 | 2 | True | 0 | -88.75 |
| 3 | 3 net 3 cloak | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 84 | 82 | 0 | 3 | True | 0 | -100.74 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -11.30 | +0.00 | -0.82 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.76 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -24.88 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -2.00 | -10.80 | +0.00 | -1.24 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.88 | +0.00 | -0.50 | +9.00 | +0.00 | +0.15 | +0.00 | -0.28 | +0.00 | -14.55 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -49.90 | +0.00 | -4.36 | +1.50 | +0.00 | -19.00 | +2.00 | -1.00 | -0.92 | +0.00 | +0.00 | +9.00 | +0.00 | +0.60 | -3.00 | -2.67 | +0.00 | -88.75 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -23.00 | -53.95 | +0.00 | -3.73 | +0.00 | +0.00 | -18.00 | +0.00 | +0.00 | -2.16 | +0.00 | -0.50 | +0.00 | +0.00 | +0.60 | +0.00 | +0.00 | +0.00 | -100.74 |

Highlights:
- t72 star bot 2 (seat 2)
- t84 died bot 0 (seat 0) lives left 2
- t84 kill bot 2 (seat 2) → bot 0 (seat 0)
- t93 died bot 1 (seat 1) lives left 2 (own_bomb)
- t160 died bot 2 (seat 2) lives left 2 (own_bomb)
- t183 died bot 0 (seat 0) lives left 1
- t183 kill bot 1 (seat 1) → bot 0 (seat 0)
- t226 died bot 1 (seat 1) lives left 1
- t226 kill bot 2 (seat 2) → bot 1 (seat 1)
- t311 died bot 0 (seat 0) lives left 0
- t311 kill bot 1 (seat 1) → bot 0 (seat 0)
- t331 died bot 1 (seat 1) lives left 0
- t331 kill bot 2 (seat 2) → bot 1 (seat 1)
- t331 died bot 2 (seat 2) lives left 1
- t331 kill bot 1 (seat 1) → bot 2 (seat 2)
