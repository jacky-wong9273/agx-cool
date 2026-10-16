# Round 1060 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.753e-04. entropy 0.0090.

Partition: 5 6 7 1 / 2 4 3 0

PPO: 0:-0.080 1:-0.011 2:0.019 3:-0.035 4:-0.058 5:-0.016 6:0.739 7:-0.163

Reward terms, mean per network seat: dense +3.88, taken_out -22.21, place -12.50, idle -4.44, star_denied -1.31, total -36.59, idle windows 8.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 543710566  ended tick 1200

5/shield P1 22 (k0 s8 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1) | 7/shield P2 10 (k2 s0 L2 d1) | 1/boost P3 9 (k1 s1 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 22 | 0 | 8 | 3 | 0 | 0 | 3 | True | 2 | 64.75 |
| 1 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 14 | -116.84 |
| 2 | 7 net 7 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 5 | -37.23 |
| 3 | 1 net 1 locked | boost | P3 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 6 | -47.18 |

Highlights:
- t292 died bot 6 (seat 1) lives left 2
- t292 kill bot 7 (seat 2) → bot 6 (seat 1)
- t308 star bot 1 (seat 3)
- t454 star bot 5 (seat 0)
- t509 star bot 5 (seat 0)
- t602 died bot 7 (seat 2) lives left 2
- t602 kill bot 1 (seat 3) → bot 7 (seat 2)
- t678 star bot 5 (seat 0)
- t690 star bot 5 (seat 0)
- t703 star bot 5 (seat 0)
- t1082 star bot 5 (seat 0)
- t1101 star bot 5 (seat 0)
- t1138 died bot 1 (seat 3) lives left 2
- t1138 kill bot 7 (seat 2) → bot 1 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 413126342  ended tick 1200

2/pierce P4 2 (k0 s0 L1 d2) | 4/shield P1 18 (k2 s3 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0) | 0/shield P2 10 (k0 s2 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 14 | -161.69 |
| 1 | 4 net 4 free | shield | P1 | 18 | 2 | 3 | 3 | 0 | 0 | 2 | True | 3 | 59.00 |
| 2 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 24 | -53.75 |
| 3 | 0 net 0 locked | shield | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 1 | True | 3 | 0.25 |

Highlights:
- t204 star bot 0 (seat 3)
- t241 died bot 2 (seat 0) lives left 2
- t241 kill bot 4 (seat 1) → bot 2 (seat 0)
- t328 died bot 2 (seat 0) lives left 1
- t328 kill bot 4 (seat 1) → bot 2 (seat 0)
- t352 star bot 0 (seat 3)
- t658 star bot 4 (seat 1)
- t830 star bot 4 (seat 1)
- t1043 star bot 4 (seat 1)
