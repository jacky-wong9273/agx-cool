# Round 6680 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.234e-04. entropy 0.0040.

Partition: 5 7 4 2 / 1 3 0 6

PPO: 0:-0.083 1:-0.052 2:-0.101 3:0.036 4:0.186 5:0.225 6:0.018 7:-0.330

Reward terms, mean per network seat: dense +6.25, taken_out -20.18, place -12.50, idle -5.06, star_denied -2.06, total -33.55, idle windows 10.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 484327681  ended tick 1200

5/shield P4 4 (k0 s0 L2 d1) | 7/shield P2 6 (k0 s0 L3 d0) | 4/shield P1 15 (k1 s3 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 20 | -101.04 |
| 1 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 19 | -30.75 |
| 2 | 4 net 4 free | shield | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 2 | True | 3 | 56.50 |
| 3 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 8 | -25.25 |

Highlights:
- t603 star bot 4 (seat 2)
- t662 star bot 4 (seat 2)
- t677 star bot 4 (seat 2)
- t797 died bot 5 (seat 0) lives left 2
- t797 kill bot 4 (seat 2) → bot 5 (seat 0)

## Match 2  seed 903826612  ended tick 1200

1/boost P4 4 (k0 s0 L2 d1) | 3/cloak P1 37 (k3 s12 L2 d1) | 0/shield P3 9 (k1 s1 L2 d1) | 6/boost P2 17 (k1 s6 L1 d2)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 21 | -90.65 |
| 1 | 3 net 3 locked | cloak | P1 | 37 | 3 | 12 | 2 | 1 | 0 | 3 | True | 5 | 35.88 |
| 2 | 0 net 0 locked | shield | P3 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 4 | -81.86 |
| 3 | 6 net 6 free | boost | P2 | 17 | 1 | 6 | 1 | 2 | 0 | 3 | True | 1 | -31.24 |

Highlights:
- t336 star bot 3 (seat 1)
- t363 star bot 6 (seat 3)
- t385 star bot 3 (seat 1)
- t396 star bot 3 (seat 1)
- t455 star bot 0 (seat 2)
- t464 died bot 3 (seat 1) lives left 2
- t464 kill bot 6 (seat 3) → bot 3 (seat 1)
- t531 died bot 0 (seat 2) lives left 2
- t531 kill bot 3 (seat 1) → bot 0 (seat 2)
- t569 star bot 6 (seat 3)
- t611 star bot 6 (seat 3)
- t652 star bot 6 (seat 3)
- t666 died bot 6 (seat 3) lives left 2
- t666 kill bot 3 (seat 1) → bot 6 (seat 3)
- t1035 died bot 1 (seat 0) lives left 2
- t1035 kill bot 3 (seat 1) → bot 1 (seat 0)
- t1141 died bot 6 (seat 3) lives left 1
- t1141 kill bot 0 (seat 2) → bot 6 (seat 3)
- later star pickups omitted (kept the first 8)
