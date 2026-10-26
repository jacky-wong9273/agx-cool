# Round 16000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.207e-04. entropy 0.0092. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-0.992 1:-0.788 2:-1.578 3:-0.827 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -6.50, idle_move -19.45, idle_shoot +0.00, idle_ability -1.98, active_move +1.12, active_shoot +0.00, active_ability -8.25, move_star +0.00, move_life -1.75, move_path -1.36, move_unseen +0.00, move_repair +0.00, shoot_kill +8.25, shoot_hit +0.00, shoot_break +0.40, shoot_ricochet +0.00, grass_move -1.23, move_invalid +0.00, total -30.74, idle windows 0.0, shots 43.2, wasted 31.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 3088670  ended tick 694

0/shield P4 3 (k1 s0 L0 d3) | 1/boost P2 11 (k3 s0 L1 d2) | 2/pierce P1 15 (k5 s0 L0 d3) | 3/cloak P3 6 (k2 s0 L0 d3)

m1 tally  kills=11 deaths=11 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 34 | 21 | 0 | 0 | False | 0 | -32.26 |
| 1 | 1 net 1 boost | boost | P2 | 11 | 3 | 0 | 1 | 2 | 0 | 59 | 49 | 0 | 2 | True | 0 | -31.38 |
| 2 | 2 net 2 pierce | pierce | P1 | 15 | 5 | 0 | 0 | 3 | 0 | 54 | 39 | 0 | 0 | False | 0 | -40.35 |
| 3 | 3 net 3 cloak | cloak | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 26 | 17 | 0 | 0 | False | 0 | -18.97 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -15.75 | +0.00 | -1.03 | +0.00 | +0.00 | -8.00 | +0.00 | -2.00 | -0.84 | +0.00 | +0.00 | +3.00 | +0.00 | +0.20 | +0.00 | -0.84 | +0.00 | -32.26 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -22.15 | +0.00 | -2.92 | +4.50 | +0.00 | -5.00 | +0.00 | -1.00 | -2.22 | +0.00 | +0.00 | +9.00 | +0.00 | +0.65 | +0.00 | -3.24 | +0.00 | -31.38 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -27.05 | +0.00 | -3.35 | +0.00 | +0.00 | -14.00 | +0.00 | -2.00 | -1.66 | +0.00 | +0.00 | +15.00 | +0.00 | +0.55 | +0.00 | -0.84 | +0.00 | -40.35 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -12.85 | +0.00 | -0.62 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.70 | +0.00 | +0.00 | +6.00 | +0.00 | +0.20 | +0.00 | +0.00 | +0.00 | -18.97 |

Highlights:
- t75 died bot 3 (seat 3) lives left 2
- t75 kill bot 2 (seat 2) → bot 3 (seat 3)
- t125 died bot 2 (seat 2) lives left 2
- t125 kill bot 3 (seat 3) → bot 2 (seat 2)
- t188 died bot 1 (seat 1) lives left 2
- t188 kill bot 2 (seat 2) → bot 1 (seat 1)
- t214 died bot 3 (seat 3) lives left 1
- t214 kill bot 2 (seat 2) → bot 3 (seat 3)
- t268 died bot 0 (seat 0) lives left 2
- t268 kill bot 2 (seat 2) → bot 0 (seat 0)
- t271 died bot 2 (seat 2) lives left 1
- t271 kill bot 3 (seat 3) → bot 2 (seat 2)
- t343 died bot 3 (seat 3) lives left 0
- t343 kill bot 0 (seat 0) → bot 3 (seat 3)
- t346 died bot 0 (seat 0) lives left 1
- t346 kill bot 1 (seat 1) → bot 0 (seat 0)
- t448 died bot 0 (seat 0) lives left 0
- t448 kill bot 1 (seat 1) → bot 0 (seat 0)
- t524 died bot 1 (seat 1) lives left 1
- t524 kill bot 2 (seat 2) → bot 1 (seat 1)
- t694 died bot 2 (seat 2) lives left 0
- t694 kill bot 1 (seat 1) → bot 2 (seat 2)
