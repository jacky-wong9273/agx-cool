# Round 3240 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.864e-04. entropy 0.0071.

Partition: 4 5 6 2 / 3 0 1 7

PPO: 0:-0.070 1:-0.025 2:-0.100 3:-0.048 4:1.628 5:0.270 6:-0.290 7:-0.021

Reward terms, mean per network seat: dense +2.38, taken_out -18.41, place -12.50, idle -5.00, star_denied -0.62, total -34.16, idle windows 10.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 283022993  ended tick 1200

4/shield P4 0 (k0 s0 L0 d3) | 5/shield P3 13 (k1 s2 L3 d0) | 6/shield P1 16 (k0 s6 L2 d1) | 2/pierce P2 15 (k3 s0 L3 d0)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 2 | -173.87 |
| 1 | 5 net 5 free | shield | P3 | 13 | 1 | 2 | 3 | 0 | 0 | 2 | True | 7 | -38.50 |
| 2 | 6 net 6 free | shield | P1 | 16 | 0 | 6 | 2 | 1 | 0 | 2 | True | 4 | 17.62 |
| 3 | 2 net 2 locked | pierce | P2 | 15 | 3 | 0 | 3 | 0 | 0 | 3 | True | 7 | 3.50 |

Highlights:
- t243 died bot 4 (seat 0) lives left 2
- t243 kill bot 2 (seat 3) → bot 4 (seat 0)
- t248 star bot 6 (seat 2)
- t250 star bot 6 (seat 2)
- t350 star bot 6 (seat 2)
- t498 died bot 6 (seat 2) lives left 2
- t498 kill bot 5 (seat 1) → bot 6 (seat 2)
- t602 died bot 4 (seat 0) lives left 1
- t602 kill bot 2 (seat 3) → bot 4 (seat 0)
- t656 star bot 6 (seat 2)
- t864 died bot 4 (seat 0) lives left 0
- t864 kill bot 2 (seat 3) → bot 4 (seat 0)
- t1024 star bot 6 (seat 2)
- t1066 star bot 5 (seat 1)
- t1077 star bot 6 (seat 2)
- t1119 star bot 5 (seat 1)

## Match 2  seed 276960866  ended tick 1200

3/cloak P1 6 (k0 s0 L3 d0) | 0/shield P2 6 (k0 s0 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 7/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 9 | -17.50 |
| 1 | 0 net 0 locked | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 9 | -17.00 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 21 | -24.00 |
| 3 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -23.50 |

Highlights: none recorded.
