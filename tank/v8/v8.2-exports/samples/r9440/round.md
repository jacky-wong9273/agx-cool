# Round 9440 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.069e-04. entropy 0.0015.

Partition: 0 5 1 3 / 7 6 2 4

PPO: 0:0.022 1:-0.020 2:0.053 3:-0.003 4:0.265 5:0.327 6:-0.046 7:-0.389

Reward terms, mean per network seat: dense +3.75, taken_out -18.98, place -12.50, idle -3.88, star_denied -1.22, total -32.83, idle windows 7.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 78997959  ended tick 1200

0/shield P2 13 (k1 s3 L2 d1) | 5/shield P3 7 (k1 s0 L2 d1) | 1/boost P4 6 (k0 s0 L3 d0) | 3/cloak P1 25 (k1 s9 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 3 | True | 1 | -34.37 |
| 1 | 5 net 5 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 4 | -74.06 |
| 2 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 22 | -75.00 |
| 3 | 3 net 3 locked | cloak | P1 | 25 | 1 | 9 | 2 | 1 | 0 | 2 | True | 1 | 39.32 |

Highlights:
- t150 star bot 3 (seat 3)
- t252 star bot 3 (seat 3)
- t300 star bot 0 (seat 0)
- t350 star bot 3 (seat 3)
- t402 star bot 0 (seat 0)
- t523 died bot 0 (seat 0) lives left 2
- t523 kill bot 3 (seat 3) → bot 0 (seat 0)
- t577 star bot 3 (seat 3)
- t749 died bot 5 (seat 1) lives left 2
- t749 kill bot 0 (seat 0) → bot 5 (seat 1)
- t763 star bot 3 (seat 3)
- t774 star bot 3 (seat 3)
- t794 died bot 3 (seat 3) lives left 2
- t794 kill bot 5 (seat 1) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 845695659  ended tick 1200

7/shield P1 11 (k1 s1 L3 d0) | 6/shield P2 9 (k1 s0 L3 d0) | 2/pierce P3 4 (k0 s0 L2 d1) | 4/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 6 | 51.00 |
| 1 | 6 net 6 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 3 | 0.75 |
| 2 | 2 net 2 locked | pierce | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 18 | -78.66 |
| 3 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 7 | -91.59 |

Highlights:
- t537 star bot 7 (seat 0)
- t606 died bot 4 (seat 3) lives left 2
- t606 kill bot 7 (seat 0) → bot 4 (seat 3)
- t985 died bot 2 (seat 2) lives left 2
- t985 kill bot 6 (seat 1) → bot 2 (seat 2)
