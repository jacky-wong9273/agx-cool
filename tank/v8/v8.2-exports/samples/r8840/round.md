# Round 8840 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.296e-04. entropy 0.0020.

Partition: 6 3 7 1 / 4 5 2 0

PPO: 0:-0.012 1:0.012 2:0.023 3:0.033 4:-0.057 5:1.225 6:-0.093 7:-0.098

Reward terms, mean per network seat: dense +6.31, taken_out -20.70, place -12.50, idle -4.62, star_denied -2.06, total -33.58, idle windows 9.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 270584034  ended tick 1200

6/shield P4 6 (k0 s0 L3 d0) | 3/cloak P1 22 (k0 s10 L1 d2) | 7/shield P2 14 (k0 s4 L3 d0) | 1/boost P3 12 (k2 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 8 | -67.50 |
| 1 | 3 net 3 locked | cloak | P1 | 22 | 0 | 10 | 1 | 2 | 0 | 3 | True | 4 | 3.85 |
| 2 | 7 net 7 free | shield | P2 | 14 | 0 | 4 | 3 | 0 | 0 | 2 | True | 2 | 3.50 |
| 3 | 1 net 1 locked | boost | P3 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 20 | -48.00 |

Highlights:
- t208 star bot 7 (seat 2)
- t575 star bot 3 (seat 1)
- t605 star bot 3 (seat 1)
- t613 star bot 7 (seat 2)
- t626 star bot 3 (seat 1)
- t650 died bot 3 (seat 1) lives left 2
- t650 kill bot 1 (seat 3) → bot 3 (seat 1)
- t747 star bot 3 (seat 1)
- t750 star bot 3 (seat 1)
- t757 star bot 3 (seat 1)
- t852 died bot 3 (seat 1) lives left 1
- t852 kill bot 1 (seat 3) → bot 3 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 476296444  ended tick 1200

4/shield P4 4 (k0 s0 L2 d1) | 5/shield P3 5 (k1 s0 L1 d2) | 2/pierce P2 12 (k2 s0 L3 d0) | 0/shield P1 23 (k1 s8 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 22 | -91.71 |
| 1 | 5 net 5 free | shield | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 3 | -122.24 |
| 2 | 2 net 2 locked | pierce | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 15 | -4.50 |
| 3 | 0 net 0 locked | shield | P1 | 23 | 1 | 8 | 2 | 1 | 0 | 3 | True | 0 | 57.97 |

Highlights:
- t166 star bot 0 (seat 3)
- t250 star bot 0 (seat 3)
- t393 star bot 0 (seat 3)
- t403 star bot 0 (seat 3)
- t449 died bot 5 (seat 1) lives left 2
- t449 kill bot 2 (seat 2) → bot 5 (seat 1)
- t550 star bot 0 (seat 3)
- t574 died bot 5 (seat 1) lives left 1
- t574 kill bot 2 (seat 2) → bot 5 (seat 1)
- t695 star bot 0 (seat 3)
- t716 star bot 0 (seat 3)
- t988 died bot 4 (seat 0) lives left 2
- t988 kill bot 0 (seat 3) → bot 4 (seat 0)
- t1053 star bot 0 (seat 3)
- t1092 died bot 0 (seat 3) lives left 2
- t1092 kill bot 5 (seat 1) → bot 0 (seat 3)
