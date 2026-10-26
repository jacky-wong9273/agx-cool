# Round 32000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.972e-04. entropy 0.0070. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.280 1:-0.650 2:-1.879 3:183262724096.000 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -17.00, idle_move -42.05, idle_shoot +0.00, idle_ability -3.27, active_move +0.38, active_shoot +0.00, active_ability -16.25, move_star +0.00, move_life -1.25, move_path -1.45, move_unseen +0.00, move_repair -0.12, shoot_kill +4.50, shoot_hit +0.00, shoot_break +0.39, shoot_ricochet -0.75, grass_move -0.45, move_invalid +0.00, total -77.33, idle windows 0.0, shots 61.5, wasted 55.5, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 574543683  ended tick 1200

0/shield P1 11 (k3 s0 L1 d2) | 1/boost P4 0 (k0 s0 L0 d3) | 2/pierce P3 6 (k2 s0 L0 d3) | 3/cloak P2 9 (k1 s0 L3 d0)

m1 tally  kills=6 deaths=8 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 11 | 3 | 0 | 1 | 2 | 0 | 84 | 76 | 0 | 1 | True | 0 | -85.09 |
| 1 | 1 net 1 boost | boost | P4 | 0 | 0 | 0 | 0 | 3 | 2 | 12 | 11 | 0 | 0 | False | 0 | -32.54 |
| 2 | 2 net 2 pierce | pierce | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 47 | 36 | 1 | 0 | False | 0 | -92.60 |
| 3 | 3 net 3 cloak | cloak | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 103 | 99 | 0 | 1 | True | 0 | -99.07 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -20.00 | -48.20 | +0.00 | -6.28 | +1.50 | +0.00 | -17.00 | +0.00 | -1.00 | -2.04 | +0.00 | -0.50 | +9.00 | +0.00 | +0.75 | +0.00 | -1.32 | +0.00 | -85.09 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -14.00 | +0.00 | -1.46 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -1.08 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -32.54 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -19.00 | -46.75 | +0.00 | -3.30 | +0.00 | +0.00 | -22.00 | +0.00 | -2.00 | -2.44 | +0.00 | +0.00 | +6.00 | +0.00 | +0.35 | -3.00 | -0.46 | +0.00 | -92.60 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -23.00 | -59.25 | +0.00 | -2.05 | +0.00 | +0.00 | -18.00 | +0.00 | +0.00 | -0.22 | +0.00 | +0.00 | +3.00 | +0.00 | +0.45 | +0.00 | +0.00 | +0.00 | -99.07 |

Highlights:
- t210 died bot 1 (seat 1) lives left 2
- t210 kill bot 0 (seat 0) → bot 1 (seat 1)
- t261 died bot 0 (seat 0) lives left 2
- t261 kill bot 2 (seat 2) → bot 0 (seat 0)
- t279 died bot 1 (seat 1) lives left 1 (own_bomb)
- t300 died bot 2 (seat 2) lives left 2
- t300 kill bot 3 (seat 3) → bot 2 (seat 2)
- t387 died bot 1 (seat 1) lives left 0 (own_bomb)
- t661 died bot 0 (seat 0) lives left 1
- t661 kill bot 2 (seat 2) → bot 0 (seat 0)
- t948 died bot 2 (seat 2) lives left 1
- t948 kill bot 0 (seat 0) → bot 2 (seat 2)
- t1123 died bot 2 (seat 2) lives left 0
- t1123 kill bot 0 (seat 0) → bot 2 (seat 2)
