# Round 9200 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.141e-04. entropy 0.0017.

Partition: 5 3 4 6 / 1 0 7 2

PPO: 0:-0.005 1:0.027 2:0.060 3:0.074 4:1.256 5:0.708 6:0.051 7:0.132

Reward terms, mean per network seat: dense +2.69, taken_out -25.95, place -12.50, idle -5.88, star_denied -0.75, total -42.39, idle windows 11.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 261555995  ended tick 1200

5/shield P3 4 (k0 s0 L2 d1) | 3/cloak P2 16 (k0 s5 L3 d0) | 4/shield P4 0 (k0 s0 L0 d3) | 6/shield P1 18 (k4 s0 L3 d0)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 13 | -94.94 |
| 1 | 3 net 3 locked | cloak | P2 | 16 | 0 | 5 | 3 | 0 | 0 | 3 | True | 3 | 8.50 |
| 2 | 4 net 4 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 5 | -155.24 |
| 3 | 6 net 6 free | shield | P1 | 18 | 4 | 0 | 3 | 0 | 0 | 3 | True | 17 | 52.25 |

Highlights:
- t263 died bot 5 (seat 0) lives left 2
- t263 kill bot 6 (seat 3) → bot 5 (seat 0)
- t484 died bot 4 (seat 2) lives left 2
- t484 kill bot 6 (seat 3) → bot 4 (seat 2)
- t736 died bot 4 (seat 2) lives left 1
- t736 kill bot 6 (seat 3) → bot 4 (seat 2)
- t819 star bot 3 (seat 1)
- t850 star bot 3 (seat 1)
- t921 star bot 3 (seat 1)
- t950 star bot 3 (seat 1)
- t1005 star bot 3 (seat 1)
- t1012 died bot 4 (seat 2) lives left 0
- t1012 kill bot 6 (seat 3) → bot 4 (seat 2)

## Match 2  seed 118742974  ended tick 1200

1/boost P2 9 (k1 s0 L3 d0) | 0/shield P3 8 (k0 s2 L2 d1) | 7/shield P1 9 (k1 s1 L2 d1) | 2/pierce P4 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 14 | -5.75 |
| 1 | 0 net 0 locked | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 1 | True | 18 | -90.76 |
| 2 | 7 net 7 free | shield | P1 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 7 | 17.06 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 17 | -70.25 |

Highlights:
- t231 star bot 0 (seat 1)
- t322 star bot 0 (seat 1)
- t403 died bot 0 (seat 1) lives left 2
- t403 kill bot 7 (seat 2) → bot 0 (seat 1)
- t706 died bot 7 (seat 2) lives left 2
- t706 kill bot 1 (seat 0) → bot 7 (seat 2)
- t865 star bot 7 (seat 2)
