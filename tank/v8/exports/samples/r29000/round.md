# Round 29000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.876e-04. entropy 0.0019. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-1.313 1:-0.732 2:-1.057 3:-1.920 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -11.00, idle_move -28.08, idle_shoot +0.00, idle_ability -2.98, active_move +0.38, active_shoot +0.00, active_ability -11.75, move_star +0.00, move_life -1.50, move_path -1.75, move_unseen +0.00, move_repair +0.38, shoot_kill +6.00, shoot_hit +0.00, shoot_break +0.48, shoot_ricochet -0.75, grass_move -0.40, move_invalid +0.00, total -50.97, idle windows 0.0, shots 55.0, wasted 49.0, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 618071836  ended tick 894

0/shield P3 6 (k2 s0 L0 d3) | 1/boost P1 12 (k4 s0 L0 d3) | 2/pierce P4 3 (k1 s0 L0 d3) | 3/cloak P2 9 (k1 s0 L3 d0)

m1 tally  kills=8 deaths=9 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 51 | 46 | 1 | 0 | False | 0 | -51.30 |
| 1 | 1 net 1 boost | boost | P1 | 12 | 4 | 0 | 0 | 3 | 1 | 69 | 56 | 0 | 0 | False | 0 | -55.53 |
| 2 | 2 net 2 pierce | pierce | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 23 | 18 | 0 | 0 | False | 0 | -23.76 |
| 3 | 3 net 3 cloak | cloak | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 77 | 76 | 0 | 1 | True | 0 | -73.29 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -11.00 | -25.20 | +0.00 | -2.07 | +0.00 | +0.00 | -12.00 | +0.00 | -2.00 | -1.38 | +0.00 | +0.00 | +6.00 | +0.00 | +0.65 | -3.00 | -1.30 | +0.00 | -51.30 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -12.00 | -34.65 | +0.00 | -4.39 | +1.50 | +0.00 | -15.00 | +0.00 | -2.00 | -3.00 | +0.00 | +1.50 | +12.00 | +0.00 | +0.80 | +0.00 | -0.29 | +0.00 | -55.53 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -4.00 | -12.45 | +0.00 | -1.69 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.72 | +0.00 | +0.00 | +3.00 | +0.00 | +0.10 | +0.00 | +0.00 | +0.00 | -23.76 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -17.00 | -40.00 | +0.00 | -3.76 | +0.00 | +0.00 | -14.00 | +0.00 | +0.00 | -1.88 | +0.00 | +0.00 | +3.00 | +0.00 | +0.35 | +0.00 | +0.00 | +0.00 | -73.29 |

Highlights:
- t161 died bot 1 (seat 1) lives left 2
- t161 kill bot 2 (seat 2) → bot 1 (seat 1)
- t188 died bot 2 (seat 2) lives left 2
- t188 kill bot 0 (seat 0) → bot 2 (seat 2)
- t275 died bot 2 (seat 2) lives left 1
- t275 kill bot 0 (seat 0) → bot 2 (seat 2)
- t290 died bot 0 (seat 0) lives left 2
- t290 kill bot 1 (seat 1) → bot 0 (seat 0)
- t334 died bot 2 (seat 2) lives left 0
- t334 kill bot 1 (seat 1) → bot 2 (seat 2)
- t429 died bot 1 (seat 1) lives left 1 (own_bomb)
- t557 died bot 0 (seat 0) lives left 1
- t557 kill bot 1 (seat 1) → bot 0 (seat 0)
- t697 died bot 0 (seat 0) lives left 0
- t697 kill bot 1 (seat 1) → bot 0 (seat 0)
- t894 died bot 1 (seat 1) lives left 0
- t894 kill bot 3 (seat 3) → bot 1 (seat 1)
