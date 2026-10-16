# Round 6440 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.533e-04. entropy 0.0042.

Partition: 4 0 1 5 / 6 7 2 3

PPO: 0:-0.065 1:0.119 2:-0.057 3:-0.132 4:0.294 5:-0.114 6:-0.218 7:-0.263

Reward terms, mean per network seat: dense +4.50, taken_out -28.66, place -12.50, idle -2.81, star_denied -1.59, total -41.07, idle windows 5.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 994303786  ended tick 1200

4/shield P4 8 (k0 s1 L3 d0) | 0/shield P2 10 (k0 s3 L2 d1) | 1/boost P1 16 (k2 s4 L1 d2) | 5/shield P3 8 (k2 s0 L1 d2)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 4 | -62.25 |
| 1 | 0 net 0 locked | shield | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 1 | True | 3 | -41.21 |
| 2 | 1 net 1 locked | boost | P1 | 16 | 2 | 4 | 1 | 2 | 1 | 2 | True | 3 | -16.75 |
| 3 | 5 net 5 free | shield | P3 | 8 | 2 | 0 | 1 | 2 | 0 | 3 | True | 8 | -89.77 |

Highlights:
- t318 star bot 1 (seat 2)
- t363 star bot 0 (seat 1)
- t419 died bot 1 (seat 2) lives left 2 (own_bomb)
- t419 died bot 5 (seat 3) lives left 2
- t419 kill bot 1 (seat 2) → bot 5 (seat 3)
- t424 died bot 0 (seat 1) lives left 2
- t424 kill bot 5 (seat 3) → bot 0 (seat 1)
- t499 star bot 1 (seat 2)
- t500 star bot 1 (seat 2)
- t588 star bot 0 (seat 1)
- t701 died bot 1 (seat 2) lives left 1
- t701 kill bot 5 (seat 3) → bot 1 (seat 2)
- t867 star bot 4 (seat 0)
- t1057 star bot 1 (seat 2)
- t1155 died bot 5 (seat 3) lives left 1
- t1155 kill bot 1 (seat 2) → bot 5 (seat 3)
- t1155 star bot 0 (seat 1)

## Match 2  seed 537180323  ended tick 1200

6/boost P1 13 (k1 s4 L1 d2) | 7/shield P2 12 (k2 s0 L3 d0) | 2/pierce P3 12 (k0 s4 L2 d1) | 3/cloak P4 8 (k0 s1 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | boost | P1 | 13 | 1 | 4 | 1 | 2 | 0 | 2 | True | 3 | 18.12 |
| 1 | 7 net 7 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 11 | -2.75 |
| 2 | 2 net 2 locked | pierce | P3 | 12 | 0 | 4 | 2 | 1 | 0 | 1 | True | 2 | -67.43 |
| 3 | 3 net 3 locked | cloak | P4 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 11 | -66.50 |

Highlights:
- t224 star bot 3 (seat 3)
- t238 star bot 2 (seat 2)
- t300 star bot 2 (seat 2)
- t397 star bot 6 (seat 0)
- t420 star bot 6 (seat 0)
- t454 star bot 6 (seat 0)
- t500 star bot 2 (seat 2)
- t768 died bot 2 (seat 2) lives left 2
- t768 kill bot 6 (seat 0) → bot 2 (seat 2)
- t806 died bot 6 (seat 0) lives left 2
- t806 kill bot 7 (seat 1) → bot 6 (seat 0)
- t1057 star bot 2 (seat 2)
- t1101 died bot 6 (seat 0) lives left 1
- t1101 kill bot 7 (seat 1) → bot 6 (seat 0)
- later star pickups omitted (kept the first 8)
