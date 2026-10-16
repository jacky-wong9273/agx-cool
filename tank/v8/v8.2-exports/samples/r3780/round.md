# Round 3780 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.184e-04. entropy 0.0066.

Partition: 0 6 3 1 / 5 2 4 7

PPO: 0:-0.088 1:-0.052 2:-0.062 3:-0.070 4:0.071 5:-0.059 6:-0.295 7:0.014

Reward terms, mean per network seat: dense +3.31, taken_out -29.58, place -12.50, idle -4.12, star_denied -0.75, total -43.64, idle windows 8.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 127866370  ended tick 1200

0/shield P3 9 (k1 s1 L2 d1) | 6/shield P2 11 (k1 s1 L3 d0) | 3/cloak P1 19 (k1 s6 L2 d1) | 1/boost P4 4 (k0 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 13 | -72.39 |
| 1 | 6 net 6 free | shield | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 2 | True | 9 | -2.25 |
| 2 | 3 net 3 locked | cloak | P1 | 19 | 1 | 6 | 2 | 1 | 0 | 1 | True | 2 | 20.33 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 18 | -83.14 |

Highlights:
- t129 star bot 3 (seat 2)
- t471 died bot 3 (seat 2) lives left 2
- t471 kill bot 0 (seat 0) → bot 3 (seat 2)
- t552 star bot 3 (seat 2)
- t712 star bot 0 (seat 0)
- t714 star bot 3 (seat 2)
- t791 star bot 3 (seat 2)
- t801 star bot 3 (seat 2)
- t810 died bot 0 (seat 0) lives left 2
- t810 kill bot 3 (seat 2) → bot 0 (seat 0)
- t828 star bot 3 (seat 2)
- t885 star bot 6 (seat 1)
- t1078 died bot 1 (seat 3) lives left 2
- t1078 kill bot 6 (seat 1) → bot 1 (seat 3)

## Match 2  seed 1027684974  ended tick 1200

5/shield P1 13 (k3 s0 L2 d1) | 2/pierce P3 6 (k2 s0 L0 d3) | 4/shield P2 7 (k1 s0 L2 d1) | 7/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 2 | True | 5 | 32.58 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 0 | False | 4 | -119.05 |
| 2 | 4 net 4 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 6 | -40.71 |
| 3 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 9 | -84.48 |

Highlights:
- t503 died bot 2 (seat 1) lives left 2
- t503 kill bot 5 (seat 0) → bot 2 (seat 1)
- t536 died bot 4 (seat 2) lives left 2
- t536 kill bot 2 (seat 1) → bot 4 (seat 2)
- t831 died bot 2 (seat 1) lives left 1
- t831 kill bot 5 (seat 0) → bot 2 (seat 1)
- t914 died bot 5 (seat 0) lives left 2
- t914 kill bot 2 (seat 1) → bot 5 (seat 0)
- t969 died bot 7 (seat 3) lives left 2
- t969 kill bot 5 (seat 0) → bot 7 (seat 3)
- t1057 died bot 2 (seat 1) lives left 0
- t1057 kill bot 4 (seat 2) → bot 2 (seat 1)
