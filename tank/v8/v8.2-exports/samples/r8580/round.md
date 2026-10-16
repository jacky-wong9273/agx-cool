# Round 8580 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.440e-04. entropy 0.0023.

Partition: 2 3 4 0 / 5 7 6 1

PPO: 0:0.083 1:0.066 2:0.080 3:-0.124 4:0.038 5:0.026 6:0.029 7:0.956

Reward terms, mean per network seat: dense +4.56, taken_out -26.51, place -12.50, idle -5.38, star_denied -1.41, total -41.23, idle windows 10.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 251791819  ended tick 1200

2/pierce P4 4 (k0 s0 L2 d1) | 3/cloak P2 14 (k0 s6 L1 d2) | 4/shield P3 9 (k1 s0 L3 d0) | 0/shield P1 26 (k2 s7 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 17 | -122.53 |
| 1 | 3 net 3 locked | cloak | P2 | 14 | 0 | 6 | 1 | 2 | 0 | 3 | True | 4 | -48.11 |
| 2 | 4 net 4 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 18 | -50.25 |
| 3 | 0 net 0 locked | shield | P1 | 26 | 2 | 7 | 3 | 0 | 0 | 3 | True | 0 | 68.00 |

Highlights:
- t53 died bot 2 (seat 0) lives left 2
- t53 kill bot 0 (seat 3) → bot 2 (seat 0)
- t273 star bot 0 (seat 3)
- t439 star bot 3 (seat 1)
- t450 star bot 3 (seat 1)
- t460 star bot 3 (seat 1)
- t507 star bot 3 (seat 1)
- t533 died bot 3 (seat 1) lives left 2
- t533 kill bot 0 (seat 3) → bot 3 (seat 1)
- t540 star bot 0 (seat 3)
- t635 star bot 0 (seat 3)
- t659 star bot 0 (seat 3)
- t1026 died bot 3 (seat 1) lives left 1
- t1026 kill bot 4 (seat 2) → bot 3 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 370448529  ended tick 1200

5/shield P2 9 (k1 s0 L3 d0) | 7/shield P3 6 (k0 s2 L1 d2) | 6/shield P4 2 (k0 s0 L1 d2) | 1/boost P1 15 (k3 s0 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 21 | -9.00 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 2 | 1 | 2 | 0 | 2 | True | 4 | -97.39 |
| 2 | 6 net 6 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 10 | -122.08 |
| 3 | 1 net 1 locked | boost | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 2 | True | 12 | 51.50 |

Highlights:
- t101 star bot 7 (seat 1)
- t535 died bot 6 (seat 2) lives left 2
- t535 kill bot 1 (seat 3) → bot 6 (seat 2)
- t605 died bot 7 (seat 1) lives left 2
- t605 kill bot 1 (seat 3) → bot 7 (seat 1)
- t718 star bot 7 (seat 1)
- t953 died bot 7 (seat 1) lives left 1
- t953 kill bot 1 (seat 3) → bot 7 (seat 1)
- t1022 died bot 6 (seat 2) lives left 1
- t1022 kill bot 5 (seat 0) → bot 6 (seat 2)
