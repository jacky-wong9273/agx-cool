# Round 3040 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.100e-04. entropy 0.0073.

Partition: 6 2 4 7 / 5 0 1 3

PPO: 0:-0.007 1:-0.023 2:-0.011 3:0.001 4:0.161 5:0.016 6:-0.044 7:-0.060

Reward terms, mean per network seat: dense +4.19, taken_out -27.82, place -12.50, idle -4.06, star_denied -1.41, total -41.60, idle windows 8.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 602441057  ended tick 1200

6/shield P2 10 (k2 s0 L2 d1) | 2/pierce P3 6 (k0 s3 L0 d3) | 4/shield P4 6 (k0 s0 L3 d0) | 7/cloak P1 27 (k3 s7 L2 d1)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 7 | -34.99 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 0 | 3 | 0 | 3 | 0 | 0 | False | 2 | -129.89 |
| 2 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 9 | -67.50 |
| 3 | 7 net 7 free | cloak | P1 | 27 | 3 | 7 | 2 | 1 | 0 | 3 | True | 5 | 60.79 |

Highlights:
- t258 star bot 2 (seat 1)
- t300 star bot 2 (seat 1)
- t311 died bot 2 (seat 1) lives left 2
- t311 kill bot 7 (seat 3) → bot 2 (seat 1)
- t405 star bot 7 (seat 3)
- t512 star bot 7 (seat 3)
- t584 star bot 7 (seat 3)
- t600 star bot 7 (seat 3)
- t633 star bot 7 (seat 3)
- t690 star bot 7 (seat 3)
- t693 died bot 6 (seat 0) lives left 2
- t693 kill bot 7 (seat 3) → bot 6 (seat 0)
- t786 died bot 2 (seat 1) lives left 1
- t786 kill bot 6 (seat 0) → bot 2 (seat 1)
- t1018 died bot 2 (seat 1) lives left 0
- t1018 kill bot 7 (seat 3) → bot 2 (seat 1)
- t1123 died bot 7 (seat 3) lives left 2
- t1123 kill bot 6 (seat 0) → bot 7 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 998633889  ended tick 1200

5/shield P4 2 (k0 s0 L1 d2) | 0/shield P2 7 (k1 s0 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0) | 3/cloak P1 16 (k0 s5 L3 d0)

m2 tally  kills=1 deaths=3 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 3 | True | 7 | -123.95 |
| 1 | 0 net 0 locked | shield | P2 | 7 | 1 | 0 | 2 | 1 | 1 | 2 | True | 5 | -40.51 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -51.75 |
| 3 | 3 net 3 locked | cloak | P1 | 16 | 0 | 5 | 3 | 0 | 0 | 3 | True | 10 | 55.00 |

Highlights:
- t251 star bot 3 (seat 3)
- t300 star bot 3 (seat 3)
- t324 died bot 5 (seat 0) lives left 2 (own_bomb)
- t350 star bot 3 (seat 3)
- t400 star bot 3 (seat 3)
- t506 star bot 3 (seat 3)
- t565 died bot 0 (seat 1) lives left 2 (own_bomb)
- t1063 died bot 5 (seat 0) lives left 1
- t1063 kill bot 0 (seat 1) → bot 5 (seat 0)
