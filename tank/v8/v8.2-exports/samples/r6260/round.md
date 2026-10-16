# Round 6260 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.765e-04. entropy 0.0044.

Partition: 0 4 1 6 / 7 2 5 3

PPO: 0:-0.095 1:0.042 2:-0.012 3:-0.024 4:-0.038 5:-0.366 6:-0.451 7:-0.216

Reward terms, mean per network seat: dense +3.62, taken_out -11.11, place -12.50, idle -4.12, star_denied -1.41, total -25.52, idle windows 8.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 45302431  ended tick 1200

0/shield P2 14 (k0 s5 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0) | 6/shield P1 29 (k1 s10 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 14 | 0 | 5 | 2 | 1 | 0 | 1 | True | 5 | -34.16 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 22 | -65.75 |
| 2 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -64.25 |
| 3 | 6 net 6 free | shield | P1 | 29 | 1 | 10 | 3 | 0 | 0 | 2 | True | 2 | 70.25 |

Highlights:
- t199 star bot 6 (seat 3)
- t343 star bot 6 (seat 3)
- t380 star bot 6 (seat 3)
- t398 star bot 0 (seat 0)
- t404 star bot 6 (seat 3)
- t429 star bot 6 (seat 3)
- t468 star bot 0 (seat 0)
- t505 star bot 0 (seat 0)
- t597 died bot 0 (seat 0) lives left 2
- t597 kill bot 6 (seat 3) → bot 0 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 33309050  ended tick 1200

7/shield P2 6 (k0 s0 L3 d0) | 2/pierce P3 4 (k0 s0 L2 d1) | 5/shield P1 12 (k2 s0 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 3 | -2.50 |
| 1 | 2 net 2 locked | pierce | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 4 | -64.30 |
| 2 | 5 net 5 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 2 | 54.00 |
| 3 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 8 | -97.42 |

Highlights:
- t444 died bot 3 (seat 3) lives left 2
- t444 kill bot 5 (seat 2) → bot 3 (seat 3)
- t1076 died bot 2 (seat 1) lives left 2
- t1076 kill bot 5 (seat 2) → bot 2 (seat 1)
