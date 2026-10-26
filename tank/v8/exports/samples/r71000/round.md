# Round 71000 / 80000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.207e-04. entropy 0.0092. Engine platform. Shells platform. Fire guard on. Wasted shot 0. Breadcrumb star (full 0.1). Place key points.

Partition: 5 0 3 4

PPO: 0:-1.343 1:skip 2:skip 3:-1.153 4:skip 5:skip 6:skip 7:skip 8:skip 9:skip 10:skip 11:skip

Reward terms, mean per network seat: dense +0.00, taken_out +0.00, place +0.00, idle +0.00, star_denied +0.00, wasted +0.00, wall_fire +0.00, move_wall +0.00, self_bomb +0.00, ability +0.00, rank_move +0.00, wave_move -9.25, idle_move -26.75, idle_shoot +0.00, idle_ability -30.54, active_move +1.12, active_shoot +0.00, active_ability -11.25, move_star +11.00, move_life -1.75, move_path -1.44, move_unseen +0.00, move_repair +1.25, shoot_kill +6.00, shoot_hit +0.00, shoot_break +0.28, shoot_ricochet -1.50, grass_move -17.72, move_invalid +0.00, total -80.56, idle windows 0.0, shots 56.8, wasted 32.2, self hits 0.50.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 1015270722  ended tick 1109

5/shield P1 32 (k2 s12 L1 d2) | 0/shield P3 6 (k2 s0 L0 d3) | 3/cloak P4 3 (k1 s0 L0 d3) | 4/shield P2 29 (k3 s10 L0 d3)

m1 tally  kills=8 deaths=11 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 v6 | shield | P1 | 32 | 2 | 12 | 1 | 2 | 0 | 58 | 18 | 0 | 2 | True | 0 | -120.12 |
| 1 | 0 net 0 shield | shield | P3 | 6 | 2 | 0 | 0 | 3 | 2 | 57 | 47 | 0 | 0 | False | 0 | -44.85 |
| 2 | 3 net 3 cloak | cloak | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 58 | 52 | 0 | 0 | False | 0 | -45.80 |
| 3 | 4 v5 | shield | P2 | 29 | 3 | 10 | 0 | 3 | 1 | 54 | 12 | 2 | 0 | False | 0 | -111.44 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | wall | move | bomb | ability | rank_m | wave_m | idle_m | idle_s | idle_a | act_m | act_s | act_a | mv_star | mv_life | mv_path | mv_hide | mv_kit | sh_kill | sh_hit | sh_brk | sh_rico | grass | inv | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -26.60 | +0.00 | -54.14 | +1.00 | +0.00 | -14.00 | +24.00 | -1.00 | -1.02 | +0.00 | +3.00 | +6.00 | +0.00 | +0.30 | +0.00 | -48.67 | +0.00 | -120.12 |
| 1 | 0 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -23.40 | +0.00 | -2.07 | +0.00 | +0.00 | -12.00 | +0.00 | -2.00 | -1.92 | +0.00 | +0.00 | +6.00 | +0.00 | +0.20 | +0.00 | -0.66 | +0.00 | -44.85 |
| 2 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -11.00 | -22.10 | +0.00 | -1.65 | +0.00 | +0.00 | -10.00 | +0.00 | -2.00 | -1.66 | +0.00 | +0.00 | +3.00 | +0.00 | +0.45 | +0.00 | -0.84 | +0.00 | -45.80 |
| 3 | 4 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | -8.00 | -34.90 | +0.00 | -64.29 | +3.50 | +0.00 | -9.00 | +20.00 | -2.00 | -1.18 | +0.00 | +2.00 | +9.00 | +0.00 | +0.15 | -6.00 | -20.72 | +0.00 | -111.44 |

Highlights:
- t66 star bot 4 (seat 3)
- t116 star bot 4 (seat 3)
- t164 died bot 5 (seat 0) lives left 2
- t164 kill bot 4 (seat 3) → bot 5 (seat 0)
- t164 died bot 3 (seat 2) lives left 2
- t164 kill bot 0 (seat 1) → bot 3 (seat 2)
- t165 died bot 0 (seat 1) lives left 2
- t165 kill bot 3 (seat 2) → bot 0 (seat 1)
- t171 star bot 4 (seat 3)
- t210 star bot 4 (seat 3)
- t259 star bot 5 (seat 0)
- t284 died bot 0 (seat 1) lives left 1 (own_bomb)
- t308 star bot 5 (seat 0)
- t354 died bot 3 (seat 2) lives left 1
- t354 kill bot 0 (seat 1) → bot 3 (seat 2)
- t355 star bot 4 (seat 3)
- t405 died bot 4 (seat 3) lives left 2 (own_shell)
- t417 star bot 5 (seat 0)
- t601 died bot 3 (seat 2) lives left 0
- t601 kill bot 4 (seat 3) → bot 3 (seat 2)
- t620 died bot 0 (seat 1) lives left 0 (own_bomb)
- t769 died bot 5 (seat 0) lives left 1
- t769 kill bot 4 (seat 3) → bot 5 (seat 0)
- t956 died bot 4 (seat 3) lives left 1
- t956 kill bot 5 (seat 0) → bot 4 (seat 3)
- t1109 died bot 4 (seat 3) lives left 0
- t1109 kill bot 5 (seat 0) → bot 4 (seat 3)
- later star pickups omitted (kept the first 8)
