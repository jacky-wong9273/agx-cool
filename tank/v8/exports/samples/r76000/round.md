# Round 76000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.207e-04. entropy 0.0092. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 5 2 3 4

PPO: 0:skip 1:skip 2:-1.870 3:-1.373 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -11.00, idle_move -27.71, idle_shoot +0.00, idle_ability -33.27, active_move +1.88, active_shoot +0.00, active_ability -9.75, move_star +11.50, move_life -1.25, move_path -1.68, move_unseen +0.00, move_repair +1.25, shoot_kill +5.25, shoot_hit +0.00, shoot_break +0.45, shoot_ricochet +0.00, grass_move -21.30, move_invalid +0.00, total -85.63, idle windows 0.0, shots 53.8, wasted 44.0, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 759825511  ended tick 1200

5/shield P1 56 (k4 s19 L3 d0) | 2/pierce P4 3 (k1 s0 L0 d3) | 3/cloak P3 5 (k1 s0 L1 d2) | 4/shield P2 11 (k1 s4 L0 d3)

m1 tally  kills=7 deaths=8 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 v6 | shield | P1 | 56 | 4 | 19 | 3 | 0 | 0 | 27 | 10 | 0 | 3 | True | 0 | -109.82 |
| 1 | 2 net 2 pierce | pierce | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 67 | 64 | 0 | 0 | False | 0 | -55.72 |
| 2 | 3 net 3 cloak | cloak | P3 | 5 | 1 | 0 | 1 | 2 | 1 | 101 | 95 | 0 | 3 | True | 0 | -96.56 |
| 3 | 4 v5 | shield | P2 | 11 | 1 | 4 | 0 | 3 | 0 | 20 | 7 | 0 | 0 | False | 0 | -80.42 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -24.45 | +0.00 | -74.75 | +6.50 | +0.00 | -3.00 | +38.00 | +0.00 | -2.68 | +0.00 | +5.00 | +12.00 | +0.00 | +0.15 | +0.00 | -62.60 | +0.00 | -109.82 |
| 1 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -12.00 | -27.05 | +0.00 | -2.07 | +0.00 | +0.00 | -14.00 | +0.00 | -2.00 | -0.96 | +0.00 | +0.00 | +3.00 | +0.00 | +0.95 | +0.00 | -1.59 | +0.00 | -55.72 |
| 2 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -22.00 | -48.75 | +0.00 | -5.23 | +0.00 | +0.00 | -18.00 | +0.00 | -1.00 | -3.26 | +0.00 | +0.00 | +3.00 | +0.00 | +0.55 | +0.00 | -1.86 | +0.00 | -96.56 |
| 3 | 4 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | -10.60 | +0.00 | -51.03 | +1.00 | +0.00 | -4.00 | +8.00 | -2.00 | +0.20 | +0.00 | +0.00 | +3.00 | +0.00 | +0.15 | +0.00 | -19.14 | +0.00 | -80.42 |

Highlights:
- t66 star bot 4 (seat 3)
- t104 died bot 2 (seat 1) lives left 2
- t104 kill bot 4 (seat 3) → bot 2 (seat 1)
- t111 star bot 4 (seat 3)
- t152 star bot 4 (seat 3)
- t193 died bot 4 (seat 3) lives left 2
- t193 kill bot 5 (seat 0) → bot 4 (seat 3)
- t208 star bot 5 (seat 0)
- t242 died bot 2 (seat 1) lives left 1
- t242 kill bot 3 (seat 2) → bot 2 (seat 1)
- t242 died bot 3 (seat 2) lives left 2 (own_bomb)
- t269 star bot 5 (seat 0)
- t316 star bot 5 (seat 0)
- t354 died bot 4 (seat 3) lives left 1
- t354 kill bot 5 (seat 0) → bot 4 (seat 3)
- t379 star bot 5 (seat 0)
- t403 star bot 5 (seat 0)
- t450 died bot 3 (seat 2) lives left 1
- t450 kill bot 2 (seat 1) → bot 3 (seat 2)
- t507 died bot 4 (seat 3) lives left 0
- t507 kill bot 5 (seat 0) → bot 4 (seat 3)
- t735 died bot 2 (seat 1) lives left 0
- t735 kill bot 5 (seat 0) → bot 2 (seat 1)
- later star pickups omitted (kept the first 8)
