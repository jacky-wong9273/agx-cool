# Round 37000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.972e-04. entropy 0.0070. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.039 1:-2.846 2:-2.440 3:-1.209 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -7.50, idle_move -16.29, idle_shoot +0.00, idle_ability -1.50, active_move +1.50, active_shoot +0.00, active_ability -7.00, move_star +0.00, move_life -1.50, move_path -0.95, move_unseen +0.00, move_repair -0.12, shoot_kill +6.75, shoot_hit +0.00, shoot_break +0.45, shoot_ricochet +0.00, grass_move -2.61, move_invalid +0.00, total -28.78, idle windows 0.0, shots 35.5, wasted 24.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 1052770261  ended tick 569

0/shield P3 6 (k2 s0 L0 d3) | 1/boost P1 12 (k4 s0 L0 d3) | 2/pierce P2 9 (k1 s0 L3 d0) | 3/cloak P4 6 (k2 s0 L0 d3)

m1 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 41 | 27 | 0 | 0 | False | 0 | -24.70 |
| 1 | 1 net 1 boost | boost | P1 | 12 | 4 | 0 | 0 | 3 | 0 | 51 | 39 | 0 | 0 | False | 0 | -18.95 |
| 2 | 2 net 2 pierce | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 18 | 12 | 0 | 3 | True | 0 | -43.58 |
| 3 | 3 net 3 cloak | cloak | P4 | 6 | 2 | 0 | 0 | 3 | 0 | 32 | 20 | 0 | 0 | False | 0 | -27.89 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -15.80 | +0.00 | -0.61 | +1.50 | +0.00 | -5.00 | +0.00 | -2.00 | -0.66 | +0.00 | +0.00 | +6.00 | +0.00 | +0.10 | +0.00 | -1.22 | +0.00 | -24.70 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -18.75 | +0.00 | -2.71 | +4.50 | +0.00 | -3.00 | +0.00 | -2.00 | -1.44 | +0.00 | -0.50 | +12.00 | +0.00 | +1.00 | +0.00 | -1.05 | +0.00 | -18.95 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -11.00 | -14.00 | +0.00 | -1.87 | +0.00 | +0.00 | -12.00 | +0.00 | +0.00 | -1.08 | +0.00 | +0.00 | +3.00 | +0.00 | +0.40 | +0.00 | -7.03 | +0.00 | -43.58 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -16.60 | +0.00 | -0.82 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -0.62 | +0.00 | +0.00 | +6.00 | +0.00 | +0.30 | +0.00 | -1.15 | +0.00 | -27.89 |

Highlights:
- t106 died bot 0 (seat 0) lives left 2
- t106 kill bot 1 (seat 1) → bot 0 (seat 0)
- t137 died bot 3 (seat 3) lives left 2
- t137 kill bot 1 (seat 1) → bot 3 (seat 3)
- t164 died bot 1 (seat 1) lives left 2
- t164 kill bot 0 (seat 0) → bot 1 (seat 1)
- t308 died bot 0 (seat 0) lives left 1
- t308 kill bot 3 (seat 3) → bot 0 (seat 0)
- t317 died bot 3 (seat 3) lives left 1
- t317 kill bot 1 (seat 1) → bot 3 (seat 3)
- t357 died bot 1 (seat 1) lives left 1
- t357 kill bot 3 (seat 3) → bot 1 (seat 1)
- t450 died bot 3 (seat 3) lives left 0
- t450 kill bot 0 (seat 0) → bot 3 (seat 3)
- t460 died bot 0 (seat 0) lives left 0
- t460 kill bot 1 (seat 1) → bot 0 (seat 0)
- t569 died bot 1 (seat 1) lives left 0
- t569 kill bot 2 (seat 2) → bot 1 (seat 1)
