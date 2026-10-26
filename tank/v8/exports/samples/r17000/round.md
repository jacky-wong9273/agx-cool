# Round 17000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.972e-04. entropy 0.0070. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.346 1:-0.939 2:-1.626 3:-1.197 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -19.25, idle_move -45.54, idle_shoot +0.00, idle_ability -4.66, active_move +0.38, active_shoot +0.00, active_ability -18.25, move_star +0.00, move_life -0.75, move_path -2.46, move_unseen +0.00, move_repair +0.25, shoot_kill +3.75, shoot_hit +0.00, shoot_break +0.61, shoot_ricochet +0.00, grass_move -0.54, move_invalid +0.00, total -86.46, idle windows 0.0, shots 67.8, wasted 61.2, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 426098159  ended tick 1200

0/shield P3 6 (k0 s0 L3 d0) | 1/boost P2 8 (k2 s0 L1 d2) | 2/pierce P1 9 (k1 s0 L3 d0) | 3/cloak P4 6 (k2 s0 L0 d3)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 60 | 58 | 0 | 2 | True | 0 | -105.57 |
| 1 | 1 net 1 boost | boost | P2 | 8 | 2 | 0 | 1 | 2 | 0 | 103 | 91 | 0 | 1 | True | 0 | -89.55 |
| 2 | 2 net 2 pierce | pierce | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 75 | 70 | 0 | 3 | True | 0 | -102.27 |
| 3 | 3 net 3 cloak | cloak | P4 | 6 | 2 | 0 | 0 | 3 | 0 | 33 | 26 | 0 | 0 | False | 0 | -48.43 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -24.00 | -53.70 | +0.00 | -5.66 | +0.00 | +0.00 | -20.00 | +0.00 | +0.00 | -2.46 | +0.00 | +0.00 | +0.00 | +0.00 | +0.25 | +0.00 | +0.00 | +0.00 | -105.57 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -20.00 | -44.90 | +0.00 | -6.71 | +1.50 | +0.00 | -21.00 | +0.00 | -1.00 | -3.64 | +0.00 | +1.00 | +6.00 | +0.00 | +1.30 | +0.00 | -2.10 | +0.00 | -89.55 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -23.00 | -53.85 | +0.00 | -4.80 | +0.00 | +0.00 | -22.00 | +0.00 | +0.00 | -2.26 | +0.00 | +0.00 | +3.00 | +0.00 | +0.70 | +0.00 | -0.06 | +0.00 | -102.27 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -10.00 | -29.70 | +0.00 | -1.45 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -1.48 | +0.00 | +0.00 | +6.00 | +0.00 | +0.20 | +0.00 | +0.00 | +0.00 | -48.43 |

Highlights:
- t117 died bot 1 (seat 1) lives left 2
- t117 kill bot 3 (seat 3) → bot 1 (seat 1)
- t282 died bot 3 (seat 3) lives left 2
- t282 kill bot 1 (seat 1) → bot 3 (seat 3)
- t368 died bot 1 (seat 1) lives left 1
- t368 kill bot 3 (seat 3) → bot 1 (seat 1)
- t532 died bot 3 (seat 3) lives left 1
- t532 kill bot 1 (seat 1) → bot 3 (seat 3)
- t717 died bot 3 (seat 3) lives left 0
- t717 kill bot 2 (seat 2) → bot 3 (seat 3)
