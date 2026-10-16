# Round 1800 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.300e-04. entropy 0.0084.

Partition: 5 3 7 1 / 2 0 6 4

PPO: 0:0.069 1:0.019 2:-0.134 3:-0.036 4:0.059 5:-0.036 6:-0.038 7:0.077

Reward terms, mean per network seat: dense +3.69, taken_out -7.97, place -12.50, idle -5.19, star_denied -1.41, total -23.38, idle windows 10.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 19088270  ended tick 1200

5/pierce P2 12 (k0 s4 L2 d1) | 3/cloak P4 11 (k1 s1 L3 d0) | 7/shield P3 12 (k0 s4 L2 d1) | 1/boost P1 15 (k1 s3 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | pierce | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 2 | True | 9 | -47.89 |
| 1 | 3 net 3 locked | cloak | P4 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 5 | -61.75 |
| 2 | 7 net 7 free | shield | P3 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 6 | -54.87 |
| 3 | 1 net 1 locked | boost | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 3 | True | 11 | 51.25 |

Highlights:
- t293 star bot 5 (seat 0)
- t313 star bot 1 (seat 3)
- t366 star bot 7 (seat 2)
- t375 star bot 1 (seat 3)
- t435 star bot 1 (seat 3)
- t455 star bot 3 (seat 1)
- t556 star bot 7 (seat 2)
- t605 died bot 7 (seat 2) lives left 2
- t605 kill bot 3 (seat 1) → bot 7 (seat 2)
- t815 died bot 5 (seat 0) lives left 2
- t815 kill bot 1 (seat 3) → bot 5 (seat 0)
- t847 star bot 7 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 831757869  ended tick 1200

2/pierce P2 8 (k0 s1 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0) | 6/shield P1 10 (k0 s2 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 5 | -1.50 |
| 1 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 18 | -60.75 |
| 2 | 6 net 6 free | shield | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 3 | True | 11 | 48.25 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 18 | -59.75 |

Highlights:
- t441 star bot 2 (seat 0)
- t521 star bot 6 (seat 2)
- t567 star bot 6 (seat 2)
