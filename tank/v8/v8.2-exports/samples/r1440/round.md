# Round 1440 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.548e-04. entropy 0.0087.

Partition: 3 7 2 6 / 1 5 0 4

PPO: 0:-0.129 1:0.141 2:-0.033 3:-0.050 4:0.091 5:0.005 6:-0.157 7:-0.032

Reward terms, mean per network seat: dense +4.12, taken_out -8.81, place -12.50, idle -4.81, star_denied -1.59, total -23.59, idle windows 9.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 438875143  ended tick 1200

3/cloak P4 8 (k0 s1 L3 d0) | 7/shield P1 14 (k0 s4 L3 d0) | 2/pierce P2 12 (k0 s4 L2 d1) | 6/shield P3 9 (k1 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 19 | -70.50 |
| 1 | 7 net 7 free | shield | P1 | 14 | 0 | 4 | 3 | 0 | 0 | 2 | True | 4 | 54.25 |
| 2 | 2 net 2 locked | pierce | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 2 | True | 6 | -28.62 |
| 3 | 6 net 6 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 11 | -45.75 |

Highlights:
- t63 star bot 3 (seat 0)
- t150 star bot 7 (seat 1)
- t200 star bot 2 (seat 2)
- t300 star bot 2 (seat 2)
- t306 star bot 7 (seat 1)
- t333 star bot 7 (seat 1)
- t354 star bot 7 (seat 1)
- t753 died bot 2 (seat 2) lives left 2
- t753 kill bot 6 (seat 3) → bot 2 (seat 2)
- t1080 star bot 2 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 755278702  ended tick 1200

1/boost P1 17 (k1 s5 L2 d1) | 5/shield P3 6 (k0 s0 L3 d0) | 0/shield P2 13 (k1 s3 L2 d1) | 4/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 17 | 1 | 5 | 2 | 1 | 0 | 3 | True | 4 | 55.38 |
| 1 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 13 | -58.50 |
| 2 | 0 net 0 locked | shield | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 1 | True | 2 | -33.51 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 18 | -61.50 |

Highlights:
- t370 star bot 1 (seat 0)
- t503 star bot 0 (seat 2)
- t543 star bot 1 (seat 0)
- t594 died bot 0 (seat 2) lives left 2
- t594 kill bot 1 (seat 0) → bot 0 (seat 2)
- t677 star bot 1 (seat 0)
- t929 star bot 0 (seat 2)
- t942 star bot 0 (seat 2)
- t1049 star bot 1 (seat 0)
- t1050 star bot 1 (seat 0)
- t1164 died bot 1 (seat 0) lives left 2
- t1164 kill bot 0 (seat 2) → bot 1 (seat 0)
