# Round 400 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.945e-03. entropy 0.0099. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.481 1:99.362 2:-1.689 3:-0.095 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -9.50, idle_move -22.50, idle_shoot +0.00, idle_ability -2.07, active_move +0.75, active_shoot +0.00, active_ability -11.00, move_star +0.00, move_life -1.75, move_path -1.30, move_unseen +0.00, move_repair -0.25, shoot_kill +6.75, shoot_hit +0.00, shoot_break +0.58, shoot_ricochet -0.75, grass_move -308.67, move_invalid +0.00, total -349.72, idle windows 0.0, shots 45.2, wasted 35.5, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 9803810  ended tick 789

0/shield P1 17 (k5 s0 L1 d2) | 1/boost P2 9 (k3 s0 L0 d3) | 2/pierce P4 0 (k0 s0 L0 d3) | 3/cloak P3 3 (k1 s0 L0 d3)

m1 tally  kills=9 deaths=11 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 17 | 5 | 0 | 1 | 2 | 1 | 63 | 46 | 0 | 1 | True | 0 | -37.29 |
| 1 | 1 net 1 boost | boost | P2 | 9 | 3 | 0 | 0 | 3 | 1 | 44 | 33 | 0 | 0 | False | 0 | -1271.49 |
| 2 | 2 net 2 pierce | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 35 | 29 | 1 | 0 | False | 0 | -61.56 |
| 3 | 3 net 3 cloak | cloak | P3 | 3 | 1 | 0 | 0 | 3 | 0 | 39 | 34 | 0 | 0 | False | 0 | -28.52 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -10.00 | -33.00 | +0.00 | -1.84 | +3.00 | +0.00 | -8.00 | +0.00 | -1.00 | -1.80 | +0.00 | +0.00 | +15.00 | +0.00 | +0.35 | +0.00 | +0.00 | +0.00 | -37.29 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -11.00 | -21.25 | +0.00 | -2.05 | +0.00 | +0.00 | -16.00 | +0.00 | -2.00 | -0.80 | +0.00 | +0.00 | +9.00 | +0.00 | +0.60 | +0.00 | -1227.99 | +0.00 | -1271.49 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -11.00 | -23.15 | +0.00 | -2.71 | +0.00 | +0.00 | -14.00 | +0.00 | -2.00 | -1.54 | +0.00 | -0.50 | +0.00 | +0.00 | +0.75 | -3.00 | -4.41 | +0.00 | -61.56 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -12.60 | +0.00 | -1.69 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -1.06 | +0.00 | -0.50 | +3.00 | +0.00 | +0.60 | +0.00 | -2.28 | +0.00 | -28.52 |

Highlights:
- t205 died bot 3 (seat 3) lives left 2
- t205 kill bot 0 (seat 0) → bot 3 (seat 3)
- t234 died bot 0 (seat 0) lives left 2 (own_bomb)
- t291 died bot 3 (seat 3) lives left 1
- t291 kill bot 1 (seat 1) → bot 3 (seat 3)
- t371 died bot 1 (seat 1) lives left 2 (own_bomb)
- t371 died bot 2 (seat 2) lives left 2
- t371 kill bot 1 (seat 1) → bot 2 (seat 2)
- t385 died bot 0 (seat 0) lives left 1
- t385 kill bot 3 (seat 3) → bot 0 (seat 0)
- t426 died bot 3 (seat 3) lives left 0
- t426 kill bot 0 (seat 0) → bot 3 (seat 3)
- t492 died bot 2 (seat 2) lives left 1
- t492 kill bot 1 (seat 1) → bot 2 (seat 2)
- t592 died bot 1 (seat 1) lives left 1
- t592 kill bot 0 (seat 0) → bot 1 (seat 1)
- t744 died bot 2 (seat 2) lives left 0
- t744 kill bot 0 (seat 0) → bot 2 (seat 2)
- t789 died bot 1 (seat 1) lives left 0
- t789 kill bot 0 (seat 0) → bot 1 (seat 1)
