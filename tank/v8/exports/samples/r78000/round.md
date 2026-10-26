# Round 78000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.164e-04. entropy 0.0042. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 5 0 1 3

PPO: 0:-1.532 1:-1.279 2:skip 3:-1.083 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -14.75, idle_move -41.41, idle_shoot +0.00, idle_ability -5831.89, active_move +1.00, active_shoot +0.00, active_ability -15.00, move_star +11.50, move_life -0.81, move_path -2.72, move_unseen +0.00, move_repair +0.25, shoot_kill +2.25, shoot_hit +0.00, shoot_break +0.58, shoot_ricochet +0.00, grass_move -15.18, move_invalid +0.00, total -5906.20, idle windows 0.0, shots 69.2, wasted 65.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 471136555  ended tick 1200

5/shield P1 52 (k0 s23 L3 d0) | 0/shield P2 10 (k2 s0 L2 d1) | 1/boost P4 2 (k0 s0 L1 d2) | 3/cloak P3 3 (k1 s0 L0 d3)

m1 tally  kills=3 deaths=6 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 v6 | shield | P1 | 52 | 0 | 23 | 3 | 0 | 0 | 10 | 6 | 0 | 2 | True | 0 | -23358.41 |
| 1 | 0 net 0 shield | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 90 | 80 | 0 | 1 | True | 0 | -93.39 |
| 2 | 1 net 1 boost | boost | P4 | 2 | 0 | 0 | 1 | 2 | 2 | 101 | 100 | 0 | 1 | True | 0 | -101.54 |
| 3 | 3 net 3 cloak | cloak | P3 | 3 | 1 | 0 | 0 | 3 | 1 | 76 | 76 | 0 | 0 | False | 0 | -71.44 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -1.00 | -24.70 | +0.00 | -23318.25 | +4.00 | +0.00 | -2.00 | +46.00 | +0.00 | -2.88 | +0.00 | +0.00 | +0.00 | +0.00 | +0.20 | +0.00 | -59.78 | +0.00 | -23358.41 |
| 1 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -50.40 | +0.00 | -3.32 | +0.00 | +0.00 | -20.00 | +0.00 | -0.25 | -3.70 | +0.00 | -0.50 | +6.00 | +0.00 | +0.55 | +0.00 | -0.77 | +0.00 | -93.39 |
| 2 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -52.85 | +0.00 | -3.08 | +0.00 | +0.00 | -24.00 | +0.00 | -1.00 | -2.04 | +0.00 | +1.50 | +0.00 | +0.00 | +1.05 | +0.00 | -0.12 | +0.00 | -101.54 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -16.00 | -37.70 | +0.00 | -2.92 | +0.00 | +0.00 | -14.00 | +0.00 | -2.00 | -2.26 | +0.00 | +0.00 | +3.00 | +0.00 | +0.50 | +0.00 | -0.06 | +0.00 | -71.44 |

Highlights:
- t62 star bot 5 (seat 0)
- t87 died bot 3 (seat 3) lives left 2 (own_bomb)
- t103 star bot 5 (seat 0)
- t146 died bot 1 (seat 2) lives left 2 (own_bomb)
- t173 star bot 5 (seat 0)
- t175 died bot 3 (seat 3) lives left 1
- t175 kill bot 0 (seat 1) → bot 3 (seat 3)
- t177 died bot 0 (seat 1) lives left 2
- t177 kill bot 3 (seat 3) → bot 0 (seat 1)
- t202 star bot 5 (seat 0)
- t268 star bot 5 (seat 0)
- t317 star bot 5 (seat 0)
- t367 star bot 5 (seat 0)
- t374 died bot 1 (seat 2) lives left 1 (own_bomb)
- t407 star bot 5 (seat 0)
- t914 died bot 3 (seat 3) lives left 0
- t914 kill bot 0 (seat 1) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)
