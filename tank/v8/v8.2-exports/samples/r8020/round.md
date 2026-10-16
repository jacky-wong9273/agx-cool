# Round 8020 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.843e-04. entropy 0.0028.

Partition: 1 6 2 0 / 7 5 3 4

PPO: 0:-0.185 1:-0.096 2:0.044 3:-0.038 4:-0.034 5:0.001 6:0.037 7:-0.161

Reward terms, mean per network seat: dense +0.81, taken_out -14.89, place -12.50, idle -6.88, star_denied -0.19, total -33.64, idle windows 13.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 435085384  ended tick 1200

1/boost P1 7 (k1 s0 L2 d1) | 6/shield P2 7 (k1 s0 L2 d1) | 2/pierce P4 6 (k0 s0 L3 d0) | 0/shield P3 7 (k1 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 7 | -39.34 |
| 1 | 6 net 6 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 13 | -31.76 |
| 2 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 12 | -67.00 |
| 3 | 0 net 0 locked | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 10 | -26.62 |

Highlights:
- t471 died bot 1 (seat 0) lives left 2
- t471 kill bot 6 (seat 1) → bot 1 (seat 0)
- t759 died bot 6 (seat 1) lives left 2
- t759 kill bot 0 (seat 3) → bot 6 (seat 1)
- t852 died bot 0 (seat 3) lives left 2
- t852 kill bot 1 (seat 0) → bot 0 (seat 3)

## Match 2  seed 125559978  ended tick 1200

7/shield P1 9 (k1 s0 L3 d0) | 5/shield P2 8 (k0 s1 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1) | 4/shield P3 8 (k0 s1 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 17 | 43.50 |
| 1 | 5 net 5 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 13 | -24.75 |
| 2 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 22 | -95.93 |
| 3 | 4 net 4 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 16 | -27.25 |

Highlights:
- t160 star bot 4 (seat 3)
- t243 star bot 5 (seat 1)
- t897 died bot 3 (seat 2) lives left 2
- t897 kill bot 7 (seat 0) → bot 3 (seat 2)
