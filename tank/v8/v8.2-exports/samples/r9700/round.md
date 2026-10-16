# Round 9700 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.020e-04. entropy 0.0013.

Partition: 2 6 0 5 / 7 4 1 3

PPO: 0:-0.045 1:-0.122 2:0.002 3:-0.077 4:-0.094 5:-0.088 6:0.683 7:-0.018

Reward terms, mean per network seat: dense +8.00, taken_out -27.37, place -12.50, idle -4.31, star_denied -2.53, total -38.71, idle windows 8.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 320250302  ended tick 1200

2/pierce P3 13 (k3 s0 L2 d1) | 6/shield P4 13 (k3 s0 L2 d1) | 0/shield P2 14 (k0 s7 L0 d3) | 5/shield P1 14 (k2 s4 L0 d3)

m1 tally  kills=8 deaths=8 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 13 | 3 | 0 | 2 | 1 | 0 | 2 | True | 9 | -99.97 |
| 1 | 6 net 6 free | shield | P4 | 13 | 3 | 0 | 2 | 1 | 0 | 3 | True | 2 | -86.86 |
| 2 | 0 net 0 locked | shield | P2 | 14 | 0 | 7 | 0 | 3 | 0 | 0 | False | 1 | -57.15 |
| 3 | 5 net 5 free | shield | P1 | 14 | 2 | 4 | 0 | 3 | 0 | 0 | False | 0 | -3.21 |

Highlights:
- t57 died bot 2 (seat 0) lives left 2
- t57 kill bot 5 (seat 3) → bot 2 (seat 0)
- t150 star bot 0 (seat 2)
- t200 star bot 0 (seat 2)
- t279 died bot 0 (seat 2) lives left 2
- t279 kill bot 6 (seat 1) → bot 0 (seat 2)
- t473 died bot 6 (seat 1) lives left 2
- t473 kill bot 5 (seat 3) → bot 6 (seat 1)
- t536 star bot 5 (seat 3)
- t550 star bot 5 (seat 3)
- t584 star bot 0 (seat 2)
- t640 star bot 0 (seat 2)
- t650 star bot 0 (seat 2)
- t661 died bot 5 (seat 3) lives left 2
- t661 kill bot 6 (seat 1) → bot 5 (seat 3)
- t700 star bot 0 (seat 2)
- t845 died bot 5 (seat 3) lives left 1
- t845 kill bot 2 (seat 0) → bot 5 (seat 3)
- t1010 died bot 0 (seat 2) lives left 1
- t1010 kill bot 6 (seat 1) → bot 0 (seat 2)
- t1156 died bot 0 (seat 2) lives left 0
- t1156 kill bot 2 (seat 0) → bot 0 (seat 2)
- t1191 died bot 5 (seat 3) lives left 0
- t1191 kill bot 2 (seat 0) → bot 5 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 380798276  ended tick 1200

7/shield P2 9 (k1 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0) | 3/cloak P1 36 (k0 s16 L2 d1)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 17 | -10.00 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -64.50 |
| 2 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 19 | -65.00 |
| 3 | 3 net 3 locked | cloak | P1 | 36 | 0 | 16 | 2 | 1 | 0 | 3 | True | 1 | 77.00 |

Highlights:
- t326 star bot 3 (seat 3)
- t384 star bot 3 (seat 3)
- t400 star bot 3 (seat 3)
- t459 star bot 3 (seat 3)
- t502 star bot 3 (seat 3)
- t535 star bot 3 (seat 3)
- t611 star bot 3 (seat 3)
- t651 star bot 3 (seat 3)
- t1168 died bot 3 (seat 3) lives left 2
- t1168 kill bot 7 (seat 0) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)
