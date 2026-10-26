# Round 200 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.990e-03. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.798 1:-1.427 2:-0.050 3:-1.736 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -5.75, idle_move -16.48, idle_shoot +0.00, idle_ability -1.62, active_move +0.75, active_shoot +0.00, active_ability -7.00, move_star +0.00, move_life -1.75, move_path -0.47, move_unseen +0.00, move_repair +0.00, shoot_kill +3.75, shoot_hit +0.00, shoot_break +0.46, shoot_ricochet +0.00, grass_move -0.12, move_invalid +0.00, total -28.22, idle windows 0.0, shots 35.8, wasted 32.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 179930193  ended tick 443

0/shield P3 0 (k0 s0 L0 d3) | 1/boost P2 6 (k2 s0 L0 d3) | 2/pierce P4 0 (k0 s0 L0 d3) | 3/cloak P1 11 (k3 s0 L1 d2)

m1 tally  kills=5 deaths=11 suicides=6

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 0 | 0 | 0 | 0 | 3 | 2 | 35 | 34 | 0 | 0 | False | 0 | -35.71 |
| 1 | 1 net 1 boost | boost | P2 | 6 | 2 | 0 | 0 | 3 | 0 | 41 | 36 | 0 | 0 | False | 0 | -21.44 |
| 2 | 2 net 2 pierce | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 3 | 37 | 36 | 0 | 0 | False | 0 | -31.90 |
| 3 | 3 net 3 cloak | cloak | P1 | 11 | 3 | 0 | 1 | 2 | 1 | 30 | 24 | 0 | 1 | True | 0 | -23.83 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -16.95 | +0.00 | -2.11 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -1.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.35 | +0.00 | +0.00 | +0.00 | -35.71 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -14.15 | +0.00 | -2.72 | +3.00 | +0.00 | -4.00 | +0.00 | -2.00 | -0.62 | +0.00 | +0.00 | +6.00 | +0.00 | +0.55 | +0.00 | -0.49 | +0.00 | -21.44 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -16.40 | +0.00 | -0.82 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | +0.12 | +0.00 | +0.00 | +0.00 | +0.00 | +0.20 | +0.00 | +0.00 | +0.00 | -31.90 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -18.40 | +0.00 | -0.82 | +0.00 | +0.00 | -8.00 | +0.00 | -1.00 | -0.36 | +0.00 | +0.00 | +9.00 | +0.00 | +0.75 | +0.00 | +0.00 | +0.00 | -23.83 |

Highlights:
- t85 died bot 0 (seat 0) lives left 2 (own_bomb)
- t89 died bot 2 (seat 2) lives left 2 (own_bomb)
- t156 died bot 1 (seat 1) lives left 2
- t156 kill bot 3 (seat 3) → bot 1 (seat 1)
- t156 died bot 3 (seat 3) lives left 2 (own_bomb)
- t240 died bot 2 (seat 2) lives left 1 (own_bomb)
- t243 died bot 0 (seat 0) lives left 1 (own_bomb)
- t267 died bot 1 (seat 1) lives left 1
- t267 kill bot 3 (seat 3) → bot 1 (seat 1)
- t332 died bot 3 (seat 3) lives left 1
- t332 kill bot 1 (seat 1) → bot 3 (seat 3)
- t390 died bot 2 (seat 2) lives left 0 (own_bomb)
- t435 died bot 0 (seat 0) lives left 0
- t435 kill bot 1 (seat 1) → bot 0 (seat 0)
- t443 died bot 1 (seat 1) lives left 0
- t443 kill bot 3 (seat 3) → bot 1 (seat 1)
