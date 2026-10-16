# Round 3980 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.918e-04. entropy 0.0064.

Partition: 5 7 6 0 / 2 1 3 4

PPO: 0:-0.039 1:-0.047 2:-0.094 3:-0.053 4:0.212 5:-0.083 6:-0.069 7:-0.352

Reward terms, mean per network seat: dense +0.94, taken_out -14.81, place -12.50, idle -4.62, star_denied -0.28, total -31.28, idle windows 9.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 222769576  ended tick 1200

5/shield P1 13 (k1 s2 L3 d0) | 7/shield P2 6 (k0 s0 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1) | 0/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 2 | True | 3 | 54.50 |
| 1 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 17 | -30.00 |
| 2 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 10 | -95.92 |
| 3 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 9 | -25.00 |

Highlights:
- t784 died bot 6 (seat 2) lives left 2
- t784 kill bot 5 (seat 0) → bot 6 (seat 2)
- t879 star bot 5 (seat 0)
- t1130 star bot 5 (seat 0)

## Match 2  seed 1014097978  ended tick 1200

2/pierce P2 7 (k1 s0 L2 d1) | 1/boost P4 4 (k0 s0 L2 d1) | 3/cloak P1 11 (k1 s1 L3 d0) | 4/shield P3 7 (k1 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 8 | -35.54 |
| 1 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 12 | -116.31 |
| 2 | 3 net 3 locked | cloak | P1 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 8 | 49.50 |
| 3 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 7 | -51.46 |

Highlights:
- t163 died bot 1 (seat 1) lives left 2
- t163 kill bot 3 (seat 2) → bot 1 (seat 1)
- t729 star bot 3 (seat 2)
- t778 died bot 4 (seat 3) lives left 2
- t778 kill bot 2 (seat 0) → bot 4 (seat 3)
- t1050 died bot 2 (seat 0) lives left 2
- t1050 kill bot 4 (seat 3) → bot 2 (seat 0)
