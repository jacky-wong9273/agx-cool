# Round 7840 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.997e-04. entropy 0.0029.

Partition: 6 5 4 1 / 2 7 0 3

PPO: 0:-0.087 1:-0.031 2:-0.059 3:-0.042 4:-0.229 5:-0.030 6:0.004 7:0.038

Reward terms, mean per network seat: dense +5.56, taken_out -25.91, place -12.50, idle -2.19, star_denied -1.59, total -36.63, idle windows 4.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 555777344  ended tick 1200

6/shield P3 6 (k0 s2 L1 d2) | 5/shield P1 24 (k2 s6 L3 d0) | 4/shield P2 9 (k1 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P3 | 6 | 0 | 2 | 1 | 2 | 0 | 3 | True | 0 | -83.58 |
| 1 | 5 net 5 free | shield | P1 | 24 | 2 | 6 | 3 | 0 | 0 | 3 | True | 1 | 67.00 |
| 2 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 5 | -2.50 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 5 | -93.44 |

Highlights:
- t331 star bot 5 (seat 1)
- t379 star bot 5 (seat 1)
- t455 star bot 5 (seat 1)
- t507 star bot 5 (seat 1)
- t521 star bot 6 (seat 0)
- t540 died bot 6 (seat 0) lives left 2
- t540 kill bot 5 (seat 1) → bot 6 (seat 0)
- t607 star bot 5 (seat 1)
- t668 star bot 6 (seat 0)
- t697 star bot 5 (seat 1)
- t814 died bot 1 (seat 3) lives left 2
- t814 kill bot 5 (seat 1) → bot 1 (seat 3)
- t1157 died bot 6 (seat 0) lives left 1
- t1157 kill bot 4 (seat 2) → bot 6 (seat 0)

## Match 2  seed 386973903  ended tick 1200

2/pierce P4 9 (k1 s0 L3 d0) | 7/shield P1 15 (k3 s1 L2 d1) | 0/shield P2 12 (k2 s2 L1 d2) | 3/cloak P3 12 (k0 s6 L0 d3)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 17 | -68.75 |
| 1 | 7 net 7 free | shield | P1 | 15 | 3 | 1 | 2 | 1 | 0 | 2 | True | 1 | 16.18 |
| 2 | 0 net 0 locked | shield | P2 | 12 | 2 | 2 | 1 | 2 | 0 | 0 | False | 1 | -17.55 |
| 3 | 3 net 3 locked | cloak | P3 | 12 | 0 | 6 | 0 | 3 | 0 | 0 | False | 5 | -110.41 |

Highlights:
- t140 star bot 0 (seat 2)
- t483 died bot 7 (seat 1) lives left 2
- t483 kill bot 0 (seat 2) → bot 7 (seat 1)
- t518 died bot 3 (seat 3) lives left 2
- t518 kill bot 7 (seat 1) → bot 3 (seat 3)
- t635 star bot 7 (seat 1)
- t715 star bot 3 (seat 3)
- t750 star bot 3 (seat 3)
- t800 star bot 3 (seat 3)
- t845 star bot 0 (seat 2)
- t852 star bot 3 (seat 3)
- t862 died bot 3 (seat 3) lives left 1
- t862 kill bot 0 (seat 2) → bot 3 (seat 3)
- t922 died bot 0 (seat 2) lives left 2
- t922 kill bot 2 (seat 0) → bot 0 (seat 2)
- t964 star bot 3 (seat 3)
- t1080 died bot 3 (seat 3) lives left 0
- t1080 kill bot 7 (seat 1) → bot 3 (seat 3)
- t1191 died bot 0 (seat 2) lives left 1
- t1191 kill bot 7 (seat 1) → bot 0 (seat 2)
- later star pickups omitted (kept the first 8)
