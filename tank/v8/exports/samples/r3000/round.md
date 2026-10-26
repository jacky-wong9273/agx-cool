# Round 3000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 2.082e-03. entropy 0.0042. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.645 1:-1.416 2:-1.618 3:-1.492 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -22.25, idle_move -51.59, idle_shoot +0.00, idle_ability -4.74, active_move +0.00, active_shoot +0.00, active_ability -21.00, move_star +0.00, move_life -0.38, move_path -2.69, move_unseen +0.00, move_repair -0.25, shoot_kill +0.75, shoot_hit +0.00, shoot_break +0.46, shoot_ricochet -2.25, grass_move -0.14, move_invalid +0.00, total -104.07, idle windows 0.0, shots 88.8, wasted 85.5, self hits 0.75.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 1039407723  ended tick 1200

0/shield P4 2 (k0 s0 L1 d2) | 1/boost P3 4 (k0 s0 L2 d1) | 2/pierce P2 6 (k0 s0 L3 d0) | 3/cloak P1 7 (k1 s0 L2 d1)

m1 tally  kills=1 deaths=4 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P4 | 2 | 0 | 0 | 1 | 2 | 2 | 98 | 95 | 2 | 2 | True | 0 | -104.84 |
| 1 | 1 net 1 boost | boost | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 92 | 88 | 1 | 0 | False | 0 | -109.62 |
| 2 | 2 net 2 pierce | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 103 | 102 | 0 | 3 | True | 0 | -106.10 |
| 3 | 3 net 3 cloak | cloak | P1 | 7 | 1 | 0 | 2 | 1 | 1 | 62 | 57 | 0 | 3 | True | 0 | -95.73 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -22.00 | -51.55 | +0.00 | -3.10 | +0.00 | +0.00 | -20.00 | +0.00 | -1.00 | -1.94 | +0.00 | +0.00 | +0.00 | +0.00 | +0.75 | -6.00 | +0.00 | +0.00 | -104.84 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -23.00 | -49.20 | +0.00 | -6.92 | +0.00 | +0.00 | -24.00 | +0.00 | -0.25 | -3.80 | +0.00 | +0.00 | +0.00 | +0.00 | +0.55 | -3.00 | +0.00 | +0.00 | -109.62 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -23.00 | -52.95 | +0.00 | -4.78 | +0.00 | +0.00 | -22.00 | +0.00 | +0.00 | -2.50 | +0.00 | -0.50 | +0.00 | +0.00 | +0.20 | +0.00 | -0.57 | +0.00 | -106.10 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -52.65 | +0.00 | -4.16 | +0.00 | +0.00 | -18.00 | +0.00 | -0.25 | -2.52 | +0.00 | -0.50 | +3.00 | +0.00 | +0.35 | +0.00 | +0.00 | +0.00 | -95.73 |

Highlights:
- t86 died bot 0 (seat 0) lives left 2 (own_shell)
- t147 died bot 3 (seat 3) lives left 2 (own_bomb)
- t175 died bot 0 (seat 0) lives left 1 (own_shell)
- t1175 died bot 1 (seat 1) lives left 2
- t1175 kill bot 3 (seat 3) → bot 1 (seat 1)
