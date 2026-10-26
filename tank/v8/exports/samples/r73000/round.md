# Round 73000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.164e-04. entropy 0.0042. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 5 2 3 4

PPO: 0:skip 1:skip 2:-1.129 3:-1.122 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -12.75, idle_move -35.82, idle_shoot +0.00, idle_ability -6844.39, active_move +1.00, active_shoot +0.00, active_ability -11.50, move_star +11.50, move_life -1.06, move_path -1.07, move_unseen +0.00, move_repair +1.38, shoot_kill +3.75, shoot_hit +0.00, shoot_break +0.25, shoot_ricochet -2.25, grass_move -21.51, move_invalid +0.00, total -6912.49, idle windows 0.0, shots 61.2, wasted 48.5, self hits 0.75.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 753074512  ended tick 1200

5/shield P1 46 (k4 s15 L2 d1) | 2/pierce P4 0 (k0 s0 L0 d3) | 3/cloak P3 6 (k0 s0 L3 d0) | 4/shield P2 19 (k1 s8 L0 d3)

m1 tally  kills=5 deaths=7 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 v6 | shield | P1 | 46 | 4 | 15 | 2 | 1 | 0 | 38 | 12 | 0 | 3 | True | 0 | -27376.75 |
| 1 | 2 net 2 pierce | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 2 | 70 | 70 | 0 | 0 | False | 0 | -69.57 |
| 2 | 3 net 3 cloak | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 102 | 99 | 0 | 3 | True | 0 | -104.22 |
| 3 | 4 v5 | shield | P2 | 19 | 1 | 8 | 0 | 3 | 0 | 35 | 13 | 3 | 0 | False | 0 | -99.41 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -25.40 | +0.00 | -27299.41 | +1.00 | +0.00 | -8.00 | +30.00 | -0.25 | -1.36 | +0.00 | +2.00 | +12.00 | +0.00 | +0.20 | +0.00 | -79.53 | +0.00 | -27376.75 |
| 1 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -14.00 | -34.25 | +0.00 | -1.84 | +0.00 | +0.00 | -16.00 | +0.00 | -2.00 | -1.68 | +0.00 | +0.00 | +0.00 | +0.00 | +0.20 | +0.00 | +0.00 | +0.00 | -69.57 |
| 2 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -24.00 | -57.95 | +0.00 | -3.10 | +0.00 | +0.00 | -18.00 | +0.00 | +0.00 | -1.52 | +0.00 | +0.00 | +0.00 | +0.00 | +0.35 | +0.00 | +0.00 | +0.00 | -104.22 |
| 3 | 4 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -25.70 | +0.00 | -73.20 | +3.00 | +0.00 | -4.00 | +16.00 | -2.00 | +0.26 | +0.00 | +3.50 | +3.00 | +0.00 | +0.25 | -9.00 | -6.52 | +0.00 | -99.41 |

Highlights:
- t70 star bot 4 (seat 3)
- t116 star bot 4 (seat 3)
- t144 died bot 2 (seat 1) lives left 2 (own_bomb)
- t152 died bot 5 (seat 0) lives left 2
- t152 kill bot 4 (seat 3) → bot 5 (seat 0)
- t156 star bot 4 (seat 3)
- t207 star bot 4 (seat 3)
- t257 star bot 5 (seat 0)
- t309 died bot 4 (seat 3) lives left 2
- t309 kill bot 5 (seat 0) → bot 4 (seat 3)
- t314 star bot 5 (seat 0)
- t360 star bot 5 (seat 0)
- t366 died bot 2 (seat 1) lives left 1 (own_bomb)
- t408 star bot 5 (seat 0)
- t477 died bot 4 (seat 3) lives left 1
- t477 kill bot 5 (seat 0) → bot 4 (seat 3)
- t782 died bot 4 (seat 3) lives left 0
- t782 kill bot 5 (seat 0) → bot 4 (seat 3)
- t796 died bot 2 (seat 1) lives left 0
- t796 kill bot 5 (seat 0) → bot 2 (seat 1)
- later star pickups omitted (kept the first 8)
