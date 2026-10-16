# Round 700 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.892e-04. entropy 0.0094.

Partition: 6 0 4 7 / 1 3 5 2

PPO: 0:-0.108 1:-0.097 2:-0.062 3:-0.096 4:0.069 5:-0.136 6:-0.033 7:-0.116

Reward terms, mean per network seat: dense +5.88, taken_out -22.95, place -12.50, idle -4.44, star_denied -1.97, total -35.98, idle windows 8.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 607044083  ended tick 1200

6/shield P3 6 (k0 s0 L3 d0) | 0/shield P2 12 (k0 s3 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0) | 7/shield P1 34 (k0 s14 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 13 | -61.25 |
| 1 | 0 net 0 locked | shield | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 2 | True | 12 | -4.00 |
| 2 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 10 | -60.25 |
| 3 | 7 net 7 free | shield | P1 | 34 | 0 | 14 | 3 | 0 | 0 | 1 | True | 2 | 75.25 |

Highlights:
- t242 star bot 7 (seat 3)
- t260 star bot 7 (seat 3)
- t432 star bot 7 (seat 3)
- t452 star bot 7 (seat 3)
- t528 star bot 0 (seat 1)
- t550 star bot 0 (seat 1)
- t610 star bot 0 (seat 1)
- t665 star bot 7 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 682321448  ended tick 1200

1/boost P3 7 (k1 s0 L2 d1) | 3/cloak P4 5 (k1 s0 L1 d2) | 5/shield P2 11 (k1 s2 L2 d1) | 2/pierce P1 15 (k3 s2 L1 d2)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 12 | -66.70 |
| 1 | 3 net 3 locked | cloak | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 17 | -154.17 |
| 2 | 5 net 5 free | shield | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 1 | True | 3 | -33.70 |
| 3 | 2 net 2 locked | pierce | P1 | 15 | 3 | 2 | 1 | 2 | 0 | 3 | True | 2 | 16.97 |

Highlights:
- t134 died bot 3 (seat 1) lives left 2
- t134 kill bot 2 (seat 3) → bot 3 (seat 1)
- t219 star bot 2 (seat 3)
- t257 star bot 2 (seat 3)
- t598 died bot 3 (seat 1) lives left 1
- t598 kill bot 2 (seat 3) → bot 3 (seat 1)
- t610 died bot 5 (seat 2) lives left 2
- t610 kill bot 2 (seat 3) → bot 5 (seat 2)
- t706 star bot 5 (seat 2)
- t720 died bot 2 (seat 3) lives left 2
- t720 kill bot 3 (seat 1) → bot 2 (seat 3)
- t734 star bot 5 (seat 2)
- t926 died bot 1 (seat 0) lives left 2
- t926 kill bot 5 (seat 2) → bot 1 (seat 0)
- t1090 died bot 2 (seat 3) lives left 1
- t1090 kill bot 1 (seat 0) → bot 2 (seat 3)
