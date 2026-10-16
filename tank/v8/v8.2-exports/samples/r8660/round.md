# Round 8660 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.393e-04. entropy 0.0022.

Partition: 0 5 4 7 / 3 6 2 1

PPO: 0:-0.009 1:-0.052 2:-0.001 3:-0.013 4:0.423 5:-0.127 6:-0.069 7:-0.325

Reward terms, mean per network seat: dense +2.06, taken_out -14.49, place -12.50, idle -5.19, star_denied -0.56, total -30.67, idle windows 10.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 329229619  ended tick 1200

0/shield P3 6 (k0 s0 L3 d0) | 5/shield P2 7 (k1 s0 L2 d1) | 4/shield P4 4 (k0 s0 L2 d1) | 7/shield P1 9 (k1 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 11 | -45.50 |
| 1 | 5 net 5 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 1 | -36.32 |
| 2 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 6 | -98.54 |
| 3 | 7 net 7 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 6 | 49.50 |

Highlights:
- t578 died bot 5 (seat 1) lives left 2
- t578 kill bot 7 (seat 3) → bot 5 (seat 1)
- t667 died bot 4 (seat 2) lives left 2
- t667 kill bot 5 (seat 1) → bot 4 (seat 2)

## Match 2  seed 627964997  ended tick 1200

3/cloak P1 14 (k0 s6 L1 d2) | 6/shield P2 9 (k1 s0 L3 d0) | 2/pierce P3 9 (k1 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 14 | 0 | 6 | 1 | 2 | 0 | 1 | True | 9 | 8.98 |
| 1 | 6 net 6 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 7 | -22.00 |
| 2 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 21 | -29.00 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -72.50 |

Highlights:
- t678 star bot 3 (seat 0)
- t726 star bot 3 (seat 0)
- t758 star bot 3 (seat 0)
- t847 died bot 3 (seat 0) lives left 2
- t847 kill bot 2 (seat 2) → bot 3 (seat 0)
- t961 star bot 3 (seat 0)
- t964 died bot 3 (seat 0) lives left 1
- t964 kill bot 6 (seat 1) → bot 3 (seat 0)
- t1062 star bot 3 (seat 0)
- t1158 star bot 3 (seat 0)
