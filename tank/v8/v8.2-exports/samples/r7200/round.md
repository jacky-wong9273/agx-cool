# Round 7200 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.632e-04. entropy 0.0035.

Partition: 5 7 4 0 / 1 2 6 3

PPO: 0:-0.015 1:-0.052 2:0.083 3:-0.053 4:0.082 5:-0.430 6:0.153 7:-0.026

Reward terms, mean per network seat: dense +3.56, taken_out -20.22, place -12.50, idle -3.38, star_denied -0.84, total -33.38, idle windows 6.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1072196475  ended tick 1200

5/shield P1 18 (k4 s0 L3 d0) | 7/shield P3 7 (k1 s0 L2 d1) | 4/shield P4 0 (k0 s0 L0 d3) | 0/shield P2 18 (k0 s7 L2 d1)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 18 | 4 | 0 | 3 | 0 | 0 | 2 | True | 3 | 58.25 |
| 1 | 7 net 7 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 6 | -64.96 |
| 2 | 4 net 4 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 5 | -137.02 |
| 3 | 0 net 0 locked | shield | P2 | 18 | 0 | 7 | 2 | 1 | 0 | 3 | True | 2 | -19.73 |

Highlights:
- t192 died bot 4 (seat 2) lives left 2
- t192 kill bot 7 (seat 1) → bot 4 (seat 2)
- t420 star bot 0 (seat 3)
- t681 star bot 0 (seat 3)
- t695 star bot 0 (seat 3)
- t722 star bot 0 (seat 3)
- t734 died bot 0 (seat 3) lives left 2
- t734 kill bot 5 (seat 0) → bot 0 (seat 3)
- t866 star bot 0 (seat 3)
- t934 died bot 7 (seat 1) lives left 2
- t934 kill bot 5 (seat 0) → bot 7 (seat 1)
- t966 died bot 4 (seat 2) lives left 1
- t966 kill bot 5 (seat 0) → bot 4 (seat 2)
- t1063 star bot 0 (seat 3)
- t1100 star bot 0 (seat 3)
- t1173 died bot 4 (seat 2) lives left 0
- t1173 kill bot 5 (seat 0) → bot 4 (seat 2)

## Match 2  seed 145146709  ended tick 1200

1/boost P4 5 (k1 s0 L1 d2) | 2/pierce P1 13 (k1 s2 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 3/cloak P2 7 (k1 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 6 | -104.00 |
| 1 | 2 net 2 locked | pierce | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 3 | True | 12 | 51.00 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 15 | -48.00 |
| 3 | 3 net 3 locked | cloak | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 0 | False | 5 | -2.55 |

Highlights:
- t299 star bot 2 (seat 1)
- t300 star bot 2 (seat 1)
- t656 died bot 1 (seat 0) lives left 2
- t656 kill bot 3 (seat 3) → bot 1 (seat 0)
- t1134 died bot 1 (seat 0) lives left 1
- t1134 kill bot 2 (seat 1) → bot 1 (seat 0)
- t1189 died bot 3 (seat 3) lives left 2
- t1189 kill bot 1 (seat 0) → bot 3 (seat 3)
