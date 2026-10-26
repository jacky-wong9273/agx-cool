# Round 31000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.207e-04. entropy 0.0092. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.004 1:-1.241 2:-1.643 3:10281467260635709440.000 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -13.25, idle_move -20.21, idle_shoot +0.00, idle_ability -3.34, active_move +0.00, active_shoot +0.00, active_ability -15.00, move_star +0.00, move_life -1.06, move_path -1.68, move_unseen +0.00, move_repair +0.12, shoot_kill +6.00, shoot_hit +0.00, shoot_break +0.34, shoot_ricochet -0.75, grass_move -136906602404.16, move_invalid +0.00, total -136906602453.00, idle windows 0.0, shots 62.2, wasted 53.5, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 711413468  ended tick 1200

0/shield P4 0 (k0 s0 L0 d3) | 1/boost P2 9 (k3 s0 L0 d3) | 2/pierce P1 19 (k5 s0 L2 d1) | 3/cloak P3 6 (k0 s0 L3 d0)

m1 tally  kills=8 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | False | 0 | -23.09 |
| 1 | 1 net 1 boost | boost | P2 | 9 | 3 | 0 | 0 | 3 | 0 | 54 | 35 | 1 | 0 | False | 0 | -47.30 |
| 2 | 2 net 2 pierce | pierce | P1 | 19 | 5 | 0 | 2 | 1 | 0 | 92 | 81 | 0 | 2 | True | 0 | -84.90 |
| 3 | 3 net 3 cloak | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 103 | 98 | 0 | 3 | True | 0 | -547626409656.70 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -10.00 | +0.00 | -1.27 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.82 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -23.09 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -22.20 | +0.00 | -3.12 | +0.00 | +0.00 | -14.00 | +0.00 | -2.00 | -2.76 | +0.00 | +0.00 | +9.00 | +0.00 | +0.15 | -3.00 | -1.37 | +0.00 | -47.30 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -18.00 | -48.20 | +0.00 | -7.34 | +0.00 | +0.00 | -22.00 | +0.00 | -0.25 | -2.98 | +0.00 | +0.50 | +15.00 | +0.00 | +1.00 | +0.00 | -2.63 | +0.00 | -84.90 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -24.00 | -0.45 | +0.00 | -1.63 | +0.00 | +0.00 | -18.00 | +0.00 | +0.00 | -0.16 | +0.00 | +0.00 | +0.00 | +0.00 | +0.20 | +0.00 | -547626409612.66 | +0.00 | -547626409656.70 |

Highlights:
- t77 died bot 0 (seat 0) lives left 2
- t77 kill bot 1 (seat 1) → bot 0 (seat 0)
- t166 died bot 1 (seat 1) lives left 2
- t166 kill bot 2 (seat 2) → bot 1 (seat 1)
- t183 died bot 0 (seat 0) lives left 1
- t183 kill bot 2 (seat 2) → bot 0 (seat 0)
- t281 died bot 0 (seat 0) lives left 0
- t281 kill bot 1 (seat 1) → bot 0 (seat 0)
- t281 kill bot 2 (seat 2) → bot 0 (seat 0)
- t322 died bot 1 (seat 1) lives left 1
- t322 kill bot 2 (seat 2) → bot 1 (seat 1)
- t382 died bot 2 (seat 2) lives left 2
- t382 kill bot 1 (seat 1) → bot 2 (seat 2)
- t644 died bot 1 (seat 1) lives left 0
- t644 kill bot 2 (seat 2) → bot 1 (seat 1)
