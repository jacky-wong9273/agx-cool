# Round 9360 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.091e-04. entropy 0.0016.

Partition: 0 6 1 3 / 7 2 4 5

PPO: 0:0.037 1:0.026 2:0.042 3:-0.032 4:-0.447 5:0.723 6:-0.173 7:-0.172

Reward terms, mean per network seat: dense +4.44, taken_out -22.14, place -12.50, idle -4.88, star_denied -1.31, total -36.39, idle windows 9.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 147853296  ended tick 1200

0/shield P1 19 (k1 s5 L3 d0) | 6/shield P2 11 (k1 s1 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0) | 3/cloak P3 8 (k0 s3 L1 d2)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 19 | 1 | 5 | 3 | 0 | 0 | 3 | True | 1 | 61.50 |
| 1 | 6 net 6 free | shield | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 2 | True | 11 | -3.00 |
| 2 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -72.25 |
| 3 | 3 net 3 locked | cloak | P3 | 8 | 0 | 3 | 1 | 2 | 0 | 2 | True | 2 | -125.25 |

Highlights:
- t151 died bot 3 (seat 3) lives left 2
- t151 kill bot 0 (seat 0) → bot 3 (seat 3)
- t243 star bot 3 (seat 3)
- t348 star bot 0 (seat 0)
- t350 star bot 0 (seat 0)
- t350 star bot 3 (seat 3)
- t406 star bot 3 (seat 3)
- t413 star bot 0 (seat 0)
- t503 star bot 0 (seat 0)
- t538 star bot 0 (seat 0)
- t573 died bot 3 (seat 3) lives left 1
- t573 kill bot 6 (seat 1) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 238540336  ended tick 1200

7/shield P3 7 (k1 s0 L2 d1) | 2/pierce P4 6 (k0 s0 L3 d0) | 4/shield P1 15 (k3 s0 L3 d0) | 5/shield P2 10 (k0 s5 L0 d3)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 0 | False | 3 | -43.42 |
| 1 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -71.75 |
| 2 | 4 net 4 free | shield | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 2 | True | 18 | 48.25 |
| 3 | 5 net 5 free | shield | P2 | 10 | 0 | 5 | 0 | 3 | 0 | 0 | False | 2 | -85.18 |

Highlights:
- t238 star bot 5 (seat 3)
- t332 star bot 5 (seat 3)
- t350 star bot 5 (seat 3)
- t589 died bot 5 (seat 3) lives left 2
- t589 kill bot 4 (seat 2) → bot 5 (seat 3)
- t717 died bot 5 (seat 3) lives left 1
- t717 kill bot 7 (seat 0) → bot 5 (seat 3)
- t846 star bot 5 (seat 3)
- t850 star bot 5 (seat 3)
- t933 died bot 5 (seat 3) lives left 0
- t933 kill bot 4 (seat 2) → bot 5 (seat 3)
- t1177 died bot 7 (seat 0) lives left 2
- t1177 kill bot 4 (seat 2) → bot 7 (seat 0)
