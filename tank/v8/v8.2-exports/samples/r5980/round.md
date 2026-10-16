# Round 5980 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.137e-04. entropy 0.0046.

Partition: 2 3 6 5 / 4 0 1 7

PPO: 0:-0.057 1:-0.055 2:-0.060 3:-0.025 4:-0.011 5:-0.053 6:-0.446 7:0.021

Reward terms, mean per network seat: dense +4.81, taken_out -29.10, place -12.50, idle -2.81, star_denied -1.78, total -41.38, idle windows 5.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 373124609  ended tick 1200

2/pierce P4 10 (k0 s3 L2 d1) | 3/cloak P2 14 (k0 s6 L1 d2) | 6/shield P1 27 (k3 s6 L3 d0) | 5/shield P3 12 (k0 s3 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 10 | 0 | 3 | 2 | 1 | 0 | 1 | True | 3 | -102.65 |
| 1 | 3 net 3 locked | cloak | P2 | 14 | 0 | 6 | 1 | 2 | 0 | 2 | True | 0 | -82.63 |
| 2 | 6 net 6 free | shield | P1 | 27 | 3 | 6 | 3 | 0 | 0 | 1 | True | 2 | 66.00 |
| 3 | 5 net 5 free | shield | P3 | 12 | 0 | 3 | 3 | 0 | 0 | 3 | True | 8 | -41.75 |

Highlights:
- t208 died bot 3 (seat 1) lives left 2
- t208 kill bot 6 (seat 2) → bot 3 (seat 1)
- t241 star bot 6 (seat 2)
- t297 star bot 6 (seat 2)
- t302 star bot 3 (seat 1)
- t357 star bot 5 (seat 3)
- t388 star bot 6 (seat 2)
- t411 star bot 2 (seat 0)
- t424 star bot 3 (seat 1)
- t446 died bot 3 (seat 1) lives left 1
- t446 kill bot 6 (seat 2) → bot 3 (seat 1)
- t463 died bot 2 (seat 0) lives left 2
- t463 kill bot 6 (seat 2) → bot 2 (seat 0)
- t545 star bot 3 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 65084475  ended tick 1200

4/shield P3 4 (k0 s1 L1 d2) | 0/shield P2 6 (k0 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1) | 7/shield P1 12 (k2 s0 L3 d0)

m2 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 4 | 0 | 1 | 1 | 2 | 1 | 1 | True | 6 | -128.41 |
| 1 | 0 net 0 locked | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 1 | -1.75 |
| 2 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 20 | -92.15 |
| 3 | 7 net 7 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 5 | 52.25 |

Highlights:
- t229 died bot 4 (seat 0) lives left 2 (own_bomb)
- t411 star bot 4 (seat 0)
- t586 died bot 4 (seat 0) lives left 1
- t586 kill bot 7 (seat 3) → bot 4 (seat 0)
- t939 died bot 1 (seat 2) lives left 2
- t939 kill bot 7 (seat 3) → bot 1 (seat 2)
