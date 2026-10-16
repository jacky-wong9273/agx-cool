# Round 6200 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.844e-04. entropy 0.0044.

Partition: 0 6 1 4 / 7 5 2 3

PPO: 0:-0.147 1:0.065 2:-0.107 3:0.066 4:-0.066 5:0.503 6:-0.073 7:-0.067

Reward terms, mean per network seat: dense +3.00, taken_out -15.25, place -12.50, idle -5.62, star_denied -0.75, total -31.13, idle windows 11.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 746401989  ended tick 1200

0/shield P4 4 (k0 s0 L2 d1) | 6/shield P1 9 (k1 s0 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 4/shield P2 7 (k1 s0 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 20 | -71.69 |
| 1 | 6 net 6 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 7 | 49.00 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 19 | -49.50 |
| 3 | 4 net 4 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 6 | -29.88 |

Highlights:
- t795 died bot 4 (seat 3) lives left 2
- t795 kill bot 6 (seat 1) → bot 4 (seat 3)
- t1198 died bot 0 (seat 0) lives left 2
- t1198 kill bot 4 (seat 3) → bot 0 (seat 0)

## Match 2  seed 650726983  ended tick 1200

7/shield P3 12 (k2 s0 L3 d0) | 5/shield P2 13 (k1 s4 L1 d2) | 2/pierce P4 4 (k0 s0 L2 d1) | 3/cloak P1 15 (k1 s4 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 16 | -44.00 |
| 1 | 5 net 5 free | shield | P2 | 13 | 1 | 4 | 1 | 2 | 0 | 3 | True | 7 | -44.77 |
| 2 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 13 | -71.52 |
| 3 | 3 net 3 locked | cloak | P1 | 15 | 1 | 4 | 2 | 1 | 0 | 3 | True | 2 | 13.34 |

Highlights:
- t159 star bot 3 (seat 3)
- t356 died bot 3 (seat 3) lives left 2
- t356 kill bot 7 (seat 0) → bot 3 (seat 3)
- t662 star bot 3 (seat 3)
- t677 died bot 5 (seat 1) lives left 2
- t677 kill bot 3 (seat 3) → bot 5 (seat 1)
- t826 star bot 5 (seat 1)
- t944 star bot 5 (seat 1)
- t962 star bot 5 (seat 1)
- t981 star bot 3 (seat 3)
- t1000 star bot 5 (seat 1)
- t1025 died bot 5 (seat 1) lives left 1
- t1025 kill bot 7 (seat 0) → bot 5 (seat 1)
- t1161 star bot 3 (seat 3)
- t1184 died bot 2 (seat 2) lives left 2
- t1184 kill bot 5 (seat 1) → bot 2 (seat 2)
