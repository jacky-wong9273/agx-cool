# Round 63000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.164e-04. entropy 0.0042. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:-2.028 1:-0.913 2:-1.714 3:-0.880 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -6.50, idle_move -18.15, idle_shoot +0.00, idle_ability -1.50, active_move +0.38, active_shoot +0.00, active_ability -8.75, move_star +0.00, move_life -1.75, move_path -1.43, move_unseen +0.00, move_repair -0.25, shoot_kill +4.50, shoot_hit +0.00, shoot_break +0.29, shoot_ricochet -0.75, grass_move -1.06, move_invalid +0.00, total -34.98, idle windows 0.0, shots 40.8, wasted 35.0, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 626351453  ended tick 630

0/shield P1 9 (k3 s0 L0 d3) | 1/boost P3 5 (k1 s0 L1 d2) | 2/pierce P2 6 (k2 s0 L0 d3) | 3/cloak P4 0 (k0 s0 L0 d3)

m1 tally  kills=6 deaths=11 suicides=5

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 9 | 3 | 0 | 0 | 3 | 2 | 38 | 33 | 0 | 0 | False | 0 | -15.81 |
| 1 | 1 net 1 boost | boost | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 50 | 42 | 0 | 2 | True | 0 | -45.86 |
| 2 | 2 net 2 pierce | pierce | P2 | 6 | 2 | 0 | 0 | 3 | 2 | 43 | 38 | 1 | 0 | False | 0 | -48.45 |
| 3 | 3 net 3 cloak | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 32 | 27 | 0 | 0 | False | 0 | -29.79 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -3.00 | -11.90 | +0.00 | -1.89 | +1.50 | +0.00 | -5.00 | +0.00 | -2.00 | -0.78 | +0.00 | +0.00 | +9.00 | +0.00 | +0.25 | +0.00 | -1.99 | +0.00 | -15.81 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -22.05 | +0.00 | -1.44 | +0.00 | +0.00 | -12.00 | +0.00 | -1.00 | -1.92 | +0.00 | -0.50 | +3.00 | +0.00 | +0.40 | +0.00 | -1.35 | +0.00 | -45.86 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -23.75 | +0.00 | -1.65 | +0.00 | +0.00 | -12.00 | +0.00 | -2.00 | -2.06 | +0.00 | -0.50 | +6.00 | +0.00 | +0.40 | -3.00 | -0.89 | +0.00 | -48.45 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -5.00 | -14.90 | +0.00 | -1.03 | +0.00 | +0.00 | -6.00 | +0.00 | -2.00 | -0.96 | +0.00 | +0.00 | +0.00 | +0.00 | +0.10 | +0.00 | +0.00 | +0.00 | -29.79 |

Highlights:
- t142 died bot 3 (seat 3) lives left 2 (own_bomb)
- t145 died bot 0 (seat 0) lives left 2 (own_bomb)
- t200 died bot 1 (seat 1) lives left 2
- t200 kill bot 0 (seat 0) → bot 1 (seat 1)
- t246 died bot 3 (seat 3) lives left 1
- t246 kill bot 0 (seat 0) → bot 3 (seat 3)
- t298 died bot 0 (seat 0) lives left 1 (own_bomb)
- t299 died bot 2 (seat 2) lives left 2 (own_shell)
- t364 died bot 1 (seat 1) lives left 1
- t364 kill bot 0 (seat 0) → bot 1 (seat 1)
- t389 died bot 3 (seat 3) lives left 0
- t389 kill bot 2 (seat 2) → bot 3 (seat 3)
- t415 died bot 0 (seat 0) lives left 0
- t415 kill bot 2 (seat 2) → bot 0 (seat 0)
- t430 died bot 2 (seat 2) lives left 1
- t430 kill bot 1 (seat 1) → bot 2 (seat 2)
- t630 died bot 2 (seat 2) lives left 0 (own_bomb)
