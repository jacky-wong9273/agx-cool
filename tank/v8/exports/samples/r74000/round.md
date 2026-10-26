# Round 74000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.876e-04. entropy 0.0019. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 5 0 3 4

PPO: 0:-1.512 1:skip 2:skip 3:-1.123 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -9.75, idle_move -28.24, idle_shoot +0.00, idle_ability -11479.54, active_move +1.25, active_shoot +0.00, active_ability -10.00, move_star +11.50, move_life -1.25, move_path -1.80, move_unseen +0.00, move_repair +1.75, shoot_kill +5.25, shoot_hit +0.00, shoot_break +0.35, shoot_ricochet +0.00, grass_move -21.68, move_invalid +0.00, total -11532.16, idle windows 0.0, shots 54.5, wasted 41.8, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 324995012  ended tick 1200

5/shield P1 57 (k3 s21 L3 d0) | 0/shield P3 8 (k2 s0 L1 d2) | 3/cloak P4 0 (k0 s0 L0 d3) | 4/shield P2 10 (k2 s2 L0 d3)

m1 tally  kills=7 deaths=8 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 v6 | shield | P1 | 57 | 3 | 21 | 3 | 0 | 0 | 28 | 5 | 0 | 3 | True | 0 | -45927.23 |
| 1 | 0 net 0 shield | shield | P3 | 8 | 2 | 0 | 1 | 2 | 1 | 103 | 97 | 0 | 3 | True | 0 | -90.29 |
| 2 | 3 net 3 cloak | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 54 | 50 | 0 | 0 | False | 0 | -50.56 |
| 3 | 4 v5 | shield | P2 | 10 | 2 | 2 | 0 | 3 | 0 | 33 | 15 | 0 | 0 | False | 0 | -60.54 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -2.00 | -25.35 | +0.00 | -45886.01 | +3.50 | +0.00 | -3.00 | +42.00 | +0.00 | -2.66 | +0.00 | +3.00 | +9.00 | +0.00 | +0.10 | +0.00 | -65.82 | +0.00 | -45927.23 |
| 1 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -21.00 | -46.65 | +0.00 | -2.89 | +0.00 | +0.00 | -20.00 | +0.00 | -1.00 | -3.72 | +0.00 | +0.00 | +6.00 | +0.00 | +0.75 | +0.00 | -1.77 | +0.00 | -90.29 |
| 2 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -11.00 | -24.95 | +0.00 | -1.23 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -1.06 | +0.00 | +0.00 | +0.00 | +0.00 | +0.20 | +0.00 | -0.51 | +0.00 | -50.56 |
| 3 | 4 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -16.00 | +0.00 | -28.04 | +1.50 | +0.00 | -7.00 | +4.00 | -2.00 | +0.26 | +0.00 | +4.00 | +6.00 | +0.00 | +0.35 | +0.00 | -18.62 | +0.00 | -60.54 |

Highlights:
- t55 star bot 4 (seat 3)
- t114 star bot 5 (seat 0)
- t161 died bot 4 (seat 3) lives left 2
- t161 kill bot 5 (seat 0) → bot 4 (seat 3)
- t166 star bot 5 (seat 0)
- t187 died bot 3 (seat 2) lives left 2
- t187 kill bot 0 (seat 1) → bot 3 (seat 2)
- t208 died bot 0 (seat 1) lives left 2
- t208 kill bot 4 (seat 3) → bot 0 (seat 1)
- t216 star bot 5 (seat 0)
- t254 star bot 5 (seat 0)
- t317 star bot 5 (seat 0)
- t357 star bot 5 (seat 0)
- t417 star bot 5 (seat 0)
- t474 died bot 4 (seat 3) lives left 1
- t474 kill bot 5 (seat 0) → bot 4 (seat 3)
- t482 died bot 0 (seat 1) lives left 1 (own_bomb)
- t506 died bot 3 (seat 2) lives left 1
- t506 kill bot 4 (seat 3) → bot 3 (seat 2)
- t614 died bot 3 (seat 2) lives left 0
- t614 kill bot 0 (seat 1) → bot 3 (seat 2)
- t668 died bot 4 (seat 3) lives left 0
- t668 kill bot 5 (seat 0) → bot 4 (seat 3)
- later star pickups omitted (kept the first 8)
