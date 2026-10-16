# Round 9280 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.115e-04. entropy 0.0016.

Partition: 7 1 2 0 / 6 4 5 3

PPO: 0:-0.067 1:-0.047 2:0.071 3:0.067 4:-0.023 5:-0.042 6:0.007 7:0.021

Reward terms, mean per network seat: dense +8.31, taken_out -16.07, place -12.50, idle -4.88, star_denied -2.97, total -28.11, idle windows 9.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 493972139  ended tick 1200

7/shield P2 17 (k1 s4 L3 d0) | 1/boost P3 12 (k0 s3 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0) | 0/shield P1 24 (k0 s10 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 17 | 1 | 4 | 3 | 0 | 0 | 2 | True | 6 | 3.75 |
| 1 | 1 net 1 locked | boost | P3 | 12 | 0 | 3 | 3 | 0 | 0 | 3 | True | 17 | -46.00 |
| 2 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 20 | -75.25 |
| 3 | 0 net 0 locked | shield | P1 | 24 | 0 | 10 | 2 | 1 | 0 | 1 | True | 1 | 32.01 |

Highlights:
- t172 star bot 0 (seat 3)
- t234 star bot 0 (seat 3)
- t350 star bot 1 (seat 1)
- t360 star bot 1 (seat 1)
- t373 star bot 1 (seat 1)
- t454 star bot 0 (seat 3)
- t598 star bot 0 (seat 3)
- t600 star bot 0 (seat 3)
- t699 died bot 0 (seat 3) lives left 2
- t699 kill bot 7 (seat 0) → bot 0 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 103062194  ended tick 1200

6/shield P2 20 (k0 s7 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0) | 5/shield P1 27 (k3 s6 L3 d0) | 3/cloak P3 6 (k0 s3 L0 d3)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 20 | 0 | 7 | 3 | 0 | 0 | 2 | True | 3 | 9.75 |
| 1 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -76.00 |
| 2 | 5 net 5 free | shield | P1 | 27 | 3 | 6 | 3 | 0 | 0 | 1 | True | 5 | 65.00 |
| 3 | 3 net 3 locked | cloak | P3 | 6 | 0 | 3 | 0 | 3 | 0 | 0 | False | 3 | -138.11 |

Highlights:
- t145 star bot 3 (seat 3)
- t249 star bot 3 (seat 3)
- t250 star bot 3 (seat 3)
- t312 died bot 3 (seat 3) lives left 2
- t312 kill bot 5 (seat 2) → bot 3 (seat 3)
- t314 star bot 6 (seat 0)
- t394 star bot 6 (seat 0)
- t420 star bot 6 (seat 0)
- t513 star bot 6 (seat 0)
- t773 star bot 5 (seat 2)
- t789 died bot 3 (seat 3) lives left 1
- t789 kill bot 5 (seat 2) → bot 3 (seat 3)
- t904 died bot 3 (seat 3) lives left 0
- t904 kill bot 5 (seat 2) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)
