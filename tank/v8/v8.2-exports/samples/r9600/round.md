# Round 9600 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.035e-04. entropy 0.0014.

Partition: 6 3 4 1 / 2 5 0 7

PPO: 0:-0.046 1:-0.079 2:0.055 3:0.043 4:-0.077 5:-0.011 6:0.039 7:-0.193

Reward terms, mean per network seat: dense +4.19, taken_out -18.55, place -12.50, idle -4.38, star_denied -1.31, total -32.55, idle windows 8.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 165317055  ended tick 1200

6/shield P1 9 (k1 s1 L2 d1) | 3/cloak P2 7 (k1 s0 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 9 | 1 | 1 | 2 | 1 | 0 | 1 | True | 1 | 24.51 |
| 1 | 3 net 3 locked | cloak | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 2 | -36.41 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 20 | -61.25 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 19 | -60.75 |

Highlights:
- t111 star bot 6 (seat 0)
- t597 died bot 3 (seat 1) lives left 2
- t597 kill bot 6 (seat 0) → bot 3 (seat 1)
- t813 died bot 6 (seat 0) lives left 2
- t813 kill bot 3 (seat 1) → bot 6 (seat 0)

## Match 2  seed 766960982  ended tick 1200

2/pierce P4 4 (k0 s0 L2 d1) | 5/shield P3 12 (k2 s2 L1 d2) | 0/shield P1 24 (k0 s10 L2 d1) | 7/shield P2 14 (k2 s1 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 19 | -86.97 |
| 1 | 5 net 5 free | shield | P3 | 12 | 2 | 2 | 1 | 2 | 0 | 3 | True | 3 | -90.50 |
| 2 | 0 net 0 locked | shield | P1 | 24 | 0 | 10 | 2 | 1 | 0 | 3 | True | 1 | 48.97 |
| 3 | 7 net 7 free | shield | P2 | 14 | 2 | 1 | 3 | 0 | 0 | 2 | True | 5 | 2.00 |

Highlights:
- t149 star bot 0 (seat 2)
- t462 star bot 0 (seat 2)
- t497 star bot 0 (seat 2)
- t506 star bot 0 (seat 2)
- t550 star bot 0 (seat 2)
- t600 star bot 0 (seat 2)
- t702 star bot 0 (seat 2)
- t718 star bot 7 (seat 3)
- t725 died bot 5 (seat 1) lives left 2
- t725 kill bot 7 (seat 3) → bot 5 (seat 1)
- t919 died bot 5 (seat 1) lives left 1
- t919 kill bot 7 (seat 3) → bot 5 (seat 1)
- t972 died bot 0 (seat 2) lives left 2
- t972 kill bot 5 (seat 1) → bot 0 (seat 2)
- t1051 died bot 2 (seat 0) lives left 2
- t1051 kill bot 5 (seat 1) → bot 2 (seat 0)
- later star pickups omitted (kept the first 8)
