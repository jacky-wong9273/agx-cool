# Round 79000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.876e-04. entropy 0.0019. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 5 2 3 4

PPO: 0:skip 1:skip 2:-1.119 3:-1.562 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -12.50, idle_move -38.81, idle_shoot +0.00, idle_ability -60.23, active_move +0.75, active_shoot +0.00, active_ability -13.50, move_star +11.50, move_life -1.31, move_path -1.66, move_unseen +0.00, move_repair -0.12, shoot_kill +5.25, shoot_hit +0.00, shoot_break +0.38, shoot_ricochet +0.00, grass_move -3.74, move_invalid +0.00, total -114.00, idle windows 0.0, shots 60.0, wasted 41.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 365804309  ended tick 1200

5/shield P1 42 (k4 s14 L1 d2) | 2/pierce P3 7 (k1 s0 L2 d1) | 3/cloak P4 0 (k0 s0 L0 d3) | 4/shield P2 24 (k2 s9 L0 d3)

m1 tally  kills=7 deaths=9 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 v6 | shield | P1 | 42 | 4 | 14 | 1 | 2 | 0 | 45 | 12 | 0 | 1 | True | 0 | -195.22 |
| 1 | 2 net 2 pierce | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 1 | 103 | 97 | 0 | 1 | True | 0 | -100.04 |
| 2 | 3 net 3 cloak | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 55 | 49 | 0 | 0 | False | 0 | -50.06 |
| 3 | 4 v5 | shield | P2 | 24 | 2 | 9 | 0 | 3 | 0 | 37 | 8 | 0 | 0 | False | 0 | -110.67 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -48.15 | +0.00 | -169.03 | +2.00 | +0.00 | -10.00 | +28.00 | -1.00 | -1.24 | +0.00 | +0.00 | +12.00 | +0.00 | +0.20 | +0.00 | +0.00 | +0.00 | -195.22 |
| 1 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -23.00 | -50.85 | +0.00 | -3.31 | +0.00 | +0.00 | -22.00 | +0.00 | -0.25 | -2.28 | +0.00 | +0.00 | +3.00 | +0.00 | +0.70 | +0.00 | -2.05 | +0.00 | -100.04 |
| 2 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -11.00 | -20.75 | +0.00 | -1.87 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -2.10 | +0.00 | -0.50 | +0.00 | +0.00 | +0.50 | +0.00 | -2.34 | +0.00 | -50.06 |
| 3 | 4 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -35.50 | +0.00 | -66.70 | +1.00 | +0.00 | -12.00 | +18.00 | -2.00 | -1.02 | +0.00 | +0.00 | +6.00 | +0.00 | +0.10 | +0.00 | -10.55 | +0.00 | -110.67 |

Highlights:
- t73 star bot 4 (seat 3)
- t121 star bot 5 (seat 0)
- t169 star bot 4 (seat 3)
- t171 died bot 4 (seat 3) lives left 2
- t171 kill bot 5 (seat 0) → bot 4 (seat 3)
- t215 star bot 5 (seat 0)
- t262 star bot 5 (seat 0)
- t266 died bot 2 (seat 1) lives left 2 (own_bomb)
- t268 died bot 3 (seat 2) lives left 2 (own_bomb)
- t290 died bot 5 (seat 0) lives left 2
- t290 kill bot 4 (seat 3) → bot 5 (seat 0)
- t332 star bot 4 (seat 3)
- t361 star bot 4 (seat 3)
- t420 star bot 4 (seat 3)
- t462 died bot 3 (seat 2) lives left 1
- t462 kill bot 5 (seat 0) → bot 3 (seat 2)
- t589 died bot 5 (seat 0) lives left 1
- t589 kill bot 4 (seat 3) → bot 5 (seat 0)
- t628 died bot 3 (seat 2) lives left 0
- t628 kill bot 2 (seat 1) → bot 3 (seat 2)
- t783 died bot 4 (seat 3) lives left 1
- t783 kill bot 5 (seat 0) → bot 4 (seat 3)
- t1016 died bot 4 (seat 3) lives left 0
- t1016 kill bot 5 (seat 0) → bot 4 (seat 3)
- later star pickups omitted (kept the first 8)
