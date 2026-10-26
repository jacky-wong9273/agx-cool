# Round 75000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.000e-04. entropy 0.0010. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 5 0 1 3

PPO: 0:-1.304 1:-0.943 2:skip 3:-1.383 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -9.00, idle_move -33.22, idle_shoot +0.00, idle_ability -861565.19, active_move +0.50, active_shoot +0.00, active_ability -9.50, move_star +11.50, move_life -1.25, move_path -2.54, move_unseen +0.00, move_repair -0.12, shoot_kill +3.75, shoot_hit +0.00, shoot_break +0.22, shoot_ricochet +0.00, grass_move -0.79, move_invalid +0.00, total -861605.64, idle windows 0.0, shots 46.2, wasted 42.8, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 623002283  ended tick 1200

5/shield P1 52 (k0 s23 L3 d0) | 0/shield P3 6 (k2 s0 L0 d3) | 1/boost P4 0 (k0 s0 L0 d3) | 3/cloak P2 11 (k3 s0 L1 d2)

m1 tally  kills=5 deaths=8 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 v6 | shield | P1 | 52 | 0 | 23 | 3 | 0 | 0 | 1 | 1 | 0 | 3 | True | 0 | -3446259.54 |
| 1 | 0 net 0 shield | shield | P3 | 6 | 2 | 0 | 0 | 3 | 2 | 50 | 48 | 0 | 0 | False | 0 | -35.46 |
| 2 | 1 net 1 boost | boost | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 44 | 42 | 0 | 0 | False | 0 | -38.74 |
| 3 | 3 net 3 cloak | cloak | P2 | 11 | 3 | 0 | 1 | 2 | 0 | 90 | 80 | 0 | 3 | True | 0 | -88.84 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -1.00 | -48.75 | +0.00 | -3446253.89 | +2.00 | +0.00 | +0.00 | +46.00 | +0.00 | -3.90 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3446259.54 |
| 1 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -17.80 | +0.00 | -1.02 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -1.34 | +0.00 | -0.50 | +6.00 | +0.00 | +0.35 | +0.00 | -2.15 | +0.00 | -35.46 |
| 2 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -7.00 | -16.05 | +0.00 | -2.08 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -1.50 | +0.00 | +0.00 | +0.00 | +0.00 | +0.40 | +0.00 | -0.51 | +0.00 | -38.74 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -50.30 | +0.00 | -3.76 | +0.00 | +0.00 | -18.00 | +0.00 | -1.00 | -3.44 | +0.00 | +0.00 | +9.00 | +0.00 | +0.15 | +0.00 | -0.48 | +0.00 | -88.84 |

Highlights:
- t74 star bot 5 (seat 0)
- t117 star bot 5 (seat 0)
- t133 died bot 1 (seat 2) lives left 2
- t133 kill bot 3 (seat 3) → bot 1 (seat 2)
- t167 star bot 5 (seat 0)
- t187 died bot 0 (seat 1) lives left 2
- t187 kill bot 3 (seat 3) → bot 0 (seat 1)
- t203 died bot 3 (seat 3) lives left 2
- t203 kill bot 0 (seat 1) → bot 3 (seat 3)
- t219 star bot 5 (seat 0)
- t266 star bot 5 (seat 0)
- t287 died bot 1 (seat 2) lives left 1 (own_bomb)
- t318 star bot 5 (seat 0)
- t342 died bot 0 (seat 1) lives left 1 (own_bomb)
- t367 star bot 5 (seat 0)
- t420 star bot 5 (seat 0)
- t468 died bot 1 (seat 2) lives left 0
- t468 kill bot 3 (seat 3) → bot 1 (seat 2)
- t558 died bot 0 (seat 1) lives left 0 (own_bomb)
- t558 died bot 3 (seat 3) lives left 1
- t558 kill bot 0 (seat 1) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)
