# Round 6580 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.357e-04. entropy 0.0041.

Partition: 2 7 4 1 / 3 0 5 6

PPO: 0:-0.018 1:0.009 2:-0.121 3:-0.001 4:0.031 5:0.143 6:-0.019 7:-0.398

Reward terms, mean per network seat: dense +4.75, taken_out -10.28, place -12.50, idle -3.88, star_denied -1.59, total -23.50, idle windows 7.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 698448304  ended tick 1200

2/pierce P2 6 (k0 s0 L3 d0) | 7/shield P1 9 (k1 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 10 | -26.00 |
| 1 | 7 net 7 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 8 | 48.50 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 6 | -23.50 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 19 | -91.08 |

Highlights:
- t944 died bot 1 (seat 3) lives left 2
- t944 kill bot 7 (seat 1) → bot 1 (seat 3)

## Match 2  seed 460905334  ended tick 1200

3/cloak P1 24 (k2 s7 L2 d1) | 0/shield P3 12 (k0 s4 L2 d1) | 5/shield P4 2 (k0 s0 L1 d2) | 6/boost P2 24 (k2 s6 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 24 | 2 | 7 | 2 | 1 | 0 | 3 | True | 2 | 31.24 |
| 1 | 0 net 0 locked | shield | P3 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 3 | -41.16 |
| 2 | 5 net 5 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 11 | -98.75 |
| 3 | 6 net 6 free | boost | P2 | 24 | 2 | 6 | 3 | 0 | 0 | 1 | True | 3 | 12.75 |

Highlights:
- t260 star bot 6 (seat 3)
- t284 star bot 6 (seat 3)
- t300 star bot 3 (seat 0)
- t303 star bot 6 (seat 3)
- t358 star bot 3 (seat 0)
- t364 star bot 0 (seat 1)
- t504 star bot 6 (seat 3)
- t527 star bot 6 (seat 3)
- t674 died bot 3 (seat 0) lives left 2
- t674 kill bot 6 (seat 3) → bot 3 (seat 0)
- t977 died bot 5 (seat 2) lives left 2
- t977 kill bot 3 (seat 0) → bot 5 (seat 2)
- t1116 died bot 5 (seat 2) lives left 1
- t1116 kill bot 6 (seat 3) → bot 5 (seat 2)
- t1169 died bot 0 (seat 1) lives left 2
- t1169 kill bot 3 (seat 0) → bot 0 (seat 1)
- later star pickups omitted (kept the first 8)
