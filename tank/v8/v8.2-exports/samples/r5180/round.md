# Round 5180 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.246e-04. entropy 0.0053.

Partition: 0 4 3 2 / 1 6 5 7

PPO: 0:-0.051 1:0.028 2:-0.081 3:0.000 4:-0.070 5:-0.064 6:0.543 7:-0.222

Reward terms, mean per network seat: dense +3.12, taken_out -22.14, place -12.50, idle -4.31, star_denied -0.88, total -36.71, idle windows 8.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 829487947  ended tick 1200

0/shield P1 18 (k2 s3 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0) | 3/cloak P3 8 (k0 s4 L0 d3) | 2/pierce P2 16 (k2 s3 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 18 | 2 | 3 | 3 | 0 | 0 | 3 | True | 8 | 56.25 |
| 1 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 9 | -68.00 |
| 2 | 3 net 3 locked | cloak | P3 | 8 | 0 | 4 | 0 | 3 | 0 | 0 | False | 1 | -140.77 |
| 3 | 2 net 2 locked | pierce | P2 | 16 | 2 | 3 | 2 | 1 | 0 | 2 | True | 5 | -27.40 |

Highlights:
- t202 died bot 3 (seat 2) lives left 2
- t202 kill bot 2 (seat 3) → bot 3 (seat 2)
- t449 star bot 0 (seat 0)
- t450 star bot 0 (seat 0)
- t549 died bot 3 (seat 2) lives left 1
- t549 kill bot 2 (seat 3) → bot 3 (seat 2)
- t655 star bot 0 (seat 0)
- t679 star bot 2 (seat 3)
- t689 died bot 2 (seat 3) lives left 2
- t689 kill bot 0 (seat 0) → bot 2 (seat 3)
- t796 star bot 3 (seat 2)
- t800 star bot 3 (seat 2)
- t841 star bot 3 (seat 2)
- t854 star bot 3 (seat 2)
- t982 died bot 3 (seat 2) lives left 0
- t982 kill bot 0 (seat 0) → bot 3 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 36557943  ended tick 1200

1/boost P2 6 (k0 s0 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1) | 5/shield P1 9 (k1 s0 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 4 | -23.00 |
| 1 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 6 | -105.73 |
| 2 | 5 net 5 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 15 | 45.50 |
| 3 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -30.50 |

Highlights:
- t451 died bot 6 (seat 1) lives left 2
- t451 kill bot 5 (seat 2) → bot 6 (seat 1)
