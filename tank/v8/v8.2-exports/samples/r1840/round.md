# Round 1840 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.270e-04. entropy 0.0083.

Partition: 2 4 0 5 / 1 3 6 7

PPO: 0:-0.102 1:-0.149 2:-0.041 3:-0.148 4:-0.013 5:-0.018 6:-0.026 7:-0.566

Reward terms, mean per network seat: dense +3.38, taken_out -11.19, place -12.50, idle -4.69, star_denied -1.12, total -26.12, idle windows 9.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 337136307  ended tick 1200

2/pierce P4 5 (k1 s0 L1 d2) | 4/shield P1 10 (k2 s0 L2 d1) | 0/shield P3 6 (k0 s0 L3 d0) | 5/shield P2 10 (k0 s2 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 0 | False | 3 | -101.45 |
| 1 | 4 net 4 free | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 1 | 29.71 |
| 2 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -52.50 |
| 3 | 5 net 5 free | shield | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 1 | True | 1 | 2.50 |

Highlights:
- t590 died bot 2 (seat 0) lives left 2
- t590 kill bot 4 (seat 1) → bot 2 (seat 0)
- t805 star bot 5 (seat 3)
- t855 star bot 5 (seat 3)
- t882 died bot 4 (seat 1) lives left 2
- t882 kill bot 2 (seat 0) → bot 4 (seat 1)
- t1173 died bot 2 (seat 0) lives left 1
- t1173 kill bot 4 (seat 1) → bot 2 (seat 0)

## Match 2  seed 175817039  ended tick 1200

1/boost P1 26 (k0 s10 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1) | 6/shield P3 6 (k0 s0 L3 d0) | 7/shield P2 9 (k1 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 26 | 0 | 10 | 3 | 0 | 0 | 1 | True | 4 | 67.00 |
| 1 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 10 | -95.75 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -54.00 |
| 3 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 10 | -4.50 |

Highlights:
- t275 star bot 1 (seat 0)
- t298 star bot 1 (seat 0)
- t300 star bot 1 (seat 0)
- t351 star bot 1 (seat 0)
- t452 star bot 1 (seat 0)
- t567 star bot 1 (seat 0)
- t623 star bot 1 (seat 0)
- t652 star bot 1 (seat 0)
- t837 died bot 3 (seat 1) lives left 2
- t837 kill bot 7 (seat 3) → bot 3 (seat 1)
- later star pickups omitted (kept the first 8)
