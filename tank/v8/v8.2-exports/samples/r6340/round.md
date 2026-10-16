# Round 6340 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.662e-04. entropy 0.0043.

Partition: 2 1 5 6 / 3 0 7 4

PPO: 0:0.054 1:-0.059 2:0.053 3:-0.008 4:-0.132 5:-0.036 6:0.003 7:0.001

Reward terms, mean per network seat: dense +4.31, taken_out -16.02, place -12.50, idle -2.88, star_denied -1.50, total -28.58, idle windows 5.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 237817492  ended tick 1200

2/pierce P1 17 (k1 s4 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 5/shield P4 6 (k0 s0 L3 d0) | 6/shield P2 6 (k0 s1 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 3 | True | 4 | 58.75 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 15 | -59.75 |
| 2 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 9 | -56.25 |
| 3 | 6 net 6 free | shield | P2 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 5 | -29.46 |

Highlights:
- t298 star bot 2 (seat 0)
- t300 star bot 2 (seat 0)
- t490 star bot 2 (seat 0)
- t670 star bot 6 (seat 3)
- t686 star bot 2 (seat 0)
- t833 died bot 6 (seat 3) lives left 2
- t833 kill bot 2 (seat 0) → bot 6 (seat 3)

## Match 2  seed 571465657  ended tick 1200

3/cloak P2 16 (k0 s6 L2 d1) | 0/shield P3 10 (k0 s3 L2 d1) | 7/shield P1 16 (k2 s2 L3 d0) | 4/shield P4 5 (k1 s0 L1 d2)

m2 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 16 | 0 | 6 | 2 | 1 | 0 | 3 | True | 0 | -5.09 |
| 1 | 0 net 0 locked | shield | P3 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 5 | -45.92 |
| 2 | 7 net 7 free | shield | P1 | 16 | 2 | 2 | 3 | 0 | 0 | 3 | True | 3 | 56.25 |
| 3 | 4 net 4 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 1 | 3 | True | 5 | -147.21 |

Highlights:
- t226 star bot 7 (seat 2)
- t347 died bot 4 (seat 3) lives left 2 (own_bomb)
- t493 star bot 0 (seat 1)
- t535 star bot 7 (seat 2)
- t555 died bot 4 (seat 3) lives left 1
- t555 kill bot 7 (seat 2) → bot 4 (seat 3)
- t722 star bot 3 (seat 0)
- t753 star bot 3 (seat 0)
- t811 star bot 3 (seat 0)
- t882 star bot 3 (seat 0)
- t916 star bot 3 (seat 0)
- t1029 died bot 3 (seat 0) lives left 2
- t1029 kill bot 7 (seat 2) → bot 3 (seat 0)
- t1141 died bot 0 (seat 1) lives left 2
- t1141 kill bot 4 (seat 3) → bot 0 (seat 1)
- later star pickups omitted (kept the first 8)
