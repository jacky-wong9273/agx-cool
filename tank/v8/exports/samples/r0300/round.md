# Round 300 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.972e-03. entropy 0.0099. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-0.154 1:-0.586 2:-1.761 3:-1.225 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -12.75, idle_move -28.10, idle_shoot +0.00, idle_ability -3.40, active_move +0.00, active_shoot +0.00, active_ability -13.50, move_star +0.00, move_life -1.56, move_path -2.04, move_unseen +0.00, move_repair -0.12, shoot_kill +3.00, shoot_hit +0.00, shoot_break +0.28, shoot_ricochet +0.00, grass_move -1.54, move_invalid +0.00, total -59.75, idle windows 0.0, shots 51.5, wasted 46.8, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 266931141  ended tick 825

0/shield P2 6 (k2 s0 L0 d3) | 1/boost P3 3 (k1 s0 L0 d3) | 2/pierce P1 7 (k1 s0 L2 d1) | 3/cloak P4 0 (k0 s0 L0 d3)

m1 tally  kills=4 deaths=10 suicides=6

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 6 | 2 | 0 | 0 | 3 | 2 | 50 | 43 | 0 | 0 | False | 0 | -40.76 |
| 1 | 1 net 1 boost | boost | P3 | 3 | 1 | 0 | 0 | 3 | 3 | 58 | 52 | 0 | 0 | False | 0 | -68.81 |
| 2 | 2 net 2 pierce | pierce | P1 | 7 | 1 | 0 | 2 | 1 | 0 | 34 | 33 | 0 | 2 | True | 0 | -67.96 |
| 3 | 3 net 3 cloak | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 64 | 59 | 0 | 0 | False | 0 | -61.48 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -21.10 | +0.00 | -2.31 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -1.72 | +0.00 | +0.00 | +6.00 | +0.00 | +0.05 | +0.00 | -0.68 | +0.00 | -40.76 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -14.00 | -32.10 | +0.00 | -5.06 | +0.00 | +0.00 | -16.00 | +0.00 | -2.00 | -2.80 | +0.00 | +0.00 | +3.00 | +0.00 | +0.15 | +0.00 | +0.00 | +0.00 | -68.81 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -15.00 | -32.80 | +0.00 | -3.74 | +0.00 | +0.00 | -16.00 | +0.00 | -0.25 | -2.02 | +0.00 | +0.00 | +3.00 | +0.00 | +0.25 | +0.00 | -1.40 | +0.00 | -67.96 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -13.00 | -26.40 | +0.00 | -2.51 | +0.00 | +0.00 | -12.00 | +0.00 | -2.00 | -1.62 | +0.00 | -0.50 | +0.00 | +0.00 | +0.65 | +0.00 | -4.10 | +0.00 | -61.48 |

Highlights:
- t93 died bot 3 (seat 3) lives left 2
- t93 kill bot 0 (seat 0) → bot 3 (seat 3)
- t159 died bot 0 (seat 0) lives left 2 (own_bomb)
- t359 died bot 2 (seat 2) lives left 2
- t359 kill bot 1 (seat 1) → bot 2 (seat 2)
- t457 died bot 0 (seat 0) lives left 1 (own_bomb)
- t488 died bot 1 (seat 1) lives left 2 (own_bomb)
- t549 died bot 3 (seat 3) lives left 1
- t549 kill bot 0 (seat 0) → bot 3 (seat 3)
- t562 died bot 0 (seat 0) lives left 0
- t562 kill bot 2 (seat 2) → bot 0 (seat 0)
- t652 died bot 1 (seat 1) lives left 1 (own_bomb)
- t796 died bot 3 (seat 3) lives left 0 (own_bomb)
- t825 died bot 1 (seat 1) lives left 0 (own_bomb)
