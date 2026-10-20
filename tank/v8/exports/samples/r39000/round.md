# Round 39000 / 50000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.876e-04. entropy 0.0019. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 0 1 2 3

PPO: 0:0.390 1:-0.296 2:0.032 3:0.036 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.70, wave_move -3.25, idle_move -1.52, idle_shoot -1.52, idle_ability -1.52, active_move +2.00, active_shoot +2.00, active_ability +2.00, move_star +4.50, move_life -5.50, move_path +4.29, move_unseen +1.00, move_repair -0.12, shoot_kill +5.25, shoot_hit +6.00, shoot_break +0.55, shoot_ricochet +0.00, total +14.87, idle windows 0.0, shots 61.8, wasted 55.5, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 86546857  ended tick 740

0/shield P1 18 (k4 s3 L0 d3) | 1/boost P3 9 (k1 s3 L0 d3) | 2/pierce P4 0 (k0 s0 L0 d3) | 3/cloak P2 14 (k2 s3 L1 d2)

m1 tally  kills=7 deaths=11 suicides=4

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 18 | 4 | 3 | 0 | 3 | 1 | 67 | 64 | 0 | 0 | False | 0 | 33.07 |
| 1 | 1 net 1 boost | boost | P3 | 9 | 1 | 3 | 0 | 3 | 1 | 51 | 45 | 0 | 0 | False | 0 | 12.01 |
| 2 | 2 net 2 pierce | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 66 | 62 | 0 | 0 | False | 0 | -7.08 |
| 3 | 3 net 3 cloak | cloak | P2 | 14 | 2 | 3 | 1 | 2 | 2 | 63 | 51 | 0 | 0 | False | 0 | 21.49 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.74 | -4.50 | -1.23 | -1.23 | -1.23 | +5.50 | +5.50 | +5.50 | +6.00 | -6.00 | +4.57 | +1.00 | +0.00 | +12.00 | +6.00 | +0.45 | +0.00 | +33.07 |
| 1 | 1 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +1.20 | -2.50 | -1.54 | -1.54 | -1.54 | +2.50 | +2.50 | +2.50 | +6.00 | -6.00 | +4.33 | +1.00 | -1.50 | +3.00 | +3.00 | +0.60 | +0.00 | +12.01 |
| 2 | 2 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.07 | -5.00 | -1.75 | -1.75 | -1.75 | +0.00 | +0.00 | +0.00 | +0.00 | -6.00 | +4.45 | +1.00 | +1.00 | +0.00 | +2.00 | +0.65 | +0.00 | -7.08 |
| 3 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.79 | -1.00 | -1.54 | -1.54 | -1.54 | +0.00 | +0.00 | +0.00 | +6.00 | -4.00 | +3.82 | +1.00 | +0.00 | +6.00 | +13.00 | +0.50 | +0.00 | +21.49 |

Highlights:
- t97 star bot 1 (seat 1)
- t127 star bot 1 (seat 1)
- t143 died bot 1 (seat 1) lives left 2
- t143 kill bot 0 (seat 0) → bot 1 (seat 1)
- t192 died bot 0 (seat 0) lives left 2
- t192 kill bot 1 (seat 1) → bot 0 (seat 0)
- t203 died bot 2 (seat 2) lives left 2
- t203 kill bot 3 (seat 3) → bot 2 (seat 2)
- t205 star bot 3 (seat 3)
- t307 star bot 0 (seat 0)
- t381 star bot 1 (seat 1)
- t388 died bot 3 (seat 3) lives left 2 (own_bomb)
- t407 died bot 0 (seat 0) lives left 1 (own_bomb)
- t418 died bot 1 (seat 1) lives left 1 (own_bomb)
- t468 star bot 3 (seat 3)
- t506 star bot 0 (seat 0)
- t552 died bot 1 (seat 1) lives left 0
- t552 kill bot 0 (seat 0) → bot 1 (seat 1)
- t585 died bot 2 (seat 2) lives left 1
- t585 kill bot 0 (seat 0) → bot 2 (seat 2)
- t668 star bot 3 (seat 3)
- t721 died bot 0 (seat 0) lives left 0
- t721 kill bot 3 (seat 3) → bot 0 (seat 0)
- t721 died bot 3 (seat 3) lives left 1 (own_bomb)
- t740 died bot 2 (seat 2) lives left 0
- t740 kill bot 0 (seat 0) → bot 2 (seat 2)
- later star pickups omitted (kept the first 8)
