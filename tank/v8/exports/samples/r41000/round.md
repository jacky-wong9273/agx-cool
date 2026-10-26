# Round 41000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.207e-04. entropy 0.0092. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.158 1:-1.451 2:-1.227 3:0.170 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -14.00, idle_move -31.62, idle_shoot +0.00, idle_ability -3.35, active_move +0.75, active_shoot +0.00, active_ability -13.00, move_star +0.00, move_life -1.50, move_path -1.67, move_unseen +0.00, move_repair +0.00, shoot_kill +2.25, shoot_hit +0.00, shoot_break +0.53, shoot_ricochet +0.00, grass_move -0.47, move_invalid +0.00, total -62.09, idle windows 0.0, shots 54.5, wasted 51.0, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 891703226  ended tick 1200

0/shield P2 2 (k0 s0 L1 d2) | 1/boost P1 11 (k3 s0 L1 d2) | 2/pierce P4 0 (k0 s0 L0 d3) | 3/cloak P3 0 (k0 s0 L0 d3)

m1 tally  kills=3 deaths=10 suicides=7

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 2 | 0 | 0 | 1 | 2 | 2 | 79 | 79 | 0 | 3 | True | 0 | -99.33 |
| 1 | 1 net 1 boost | boost | P1 | 11 | 3 | 0 | 1 | 2 | 2 | 101 | 94 | 0 | 3 | True | 0 | -84.79 |
| 2 | 2 net 2 pierce | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 3 | 16 | 13 | 0 | 0 | False | 0 | -43.29 |
| 3 | 3 net 3 cloak | cloak | P3 | 0 | 0 | 0 | 0 | 3 | 0 | 22 | 18 | 0 | 0 | False | 0 | -20.94 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -23.00 | -50.05 | +0.00 | -3.52 | +0.00 | +0.00 | -20.00 | +0.00 | -1.00 | -1.60 | +0.00 | +0.00 | +0.00 | +0.00 | +0.35 | +0.00 | -0.50 | +0.00 | -99.33 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -45.50 | +0.00 | -7.35 | +3.00 | +0.00 | -18.00 | +0.00 | -1.00 | -3.92 | +0.00 | +0.00 | +9.00 | +0.00 | +1.00 | +0.00 | -1.02 | +0.00 | -84.79 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -20.10 | +0.00 | -2.30 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -0.62 | +0.00 | +0.00 | +0.00 | +0.00 | +0.10 | +0.00 | -0.37 | +0.00 | -43.29 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -10.85 | +0.00 | -0.20 | +0.00 | +0.00 | -4.00 | +0.00 | -2.00 | -0.54 | +0.00 | +0.00 | +0.00 | +0.00 | +0.65 | +0.00 | +0.00 | +0.00 | -20.94 |

Highlights:
- t127 died bot 3 (seat 3) lives left 2
- t127 kill bot 1 (seat 1) → bot 3 (seat 3)
- t141 died bot 1 (seat 1) lives left 2 (own_bomb)
- t141 died bot 2 (seat 2) lives left 2 (own_bomb)
- t207 died bot 0 (seat 0) lives left 2 (own_bomb)
- t212 died bot 3 (seat 3) lives left 1
- t212 kill bot 1 (seat 1) → bot 3 (seat 3)
- t296 died bot 1 (seat 1) lives left 1 (own_bomb)
- t296 died bot 2 (seat 2) lives left 1 (own_bomb)
- t296 died bot 3 (seat 3) lives left 0
- t296 kill bot 1 (seat 1) → bot 3 (seat 3)
- t429 died bot 0 (seat 0) lives left 1 (own_bomb)
- t530 died bot 2 (seat 2) lives left 0 (own_bomb)
