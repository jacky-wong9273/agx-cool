# Round 3280 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.816e-04. entropy 0.0070.

Partition: 0 7 4 3 / 2 6 5 1

PPO: 0:-0.078 1:-0.031 2:0.040 3:-0.019 4:-0.258 5:-0.554 6:0.004 7:0.694

Reward terms, mean per network seat: dense +4.62, taken_out -27.28, place -12.50, idle -5.88, star_denied -1.09, total -42.12, idle windows 11.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 431630899  ended tick 1200

0/shield P1 18 (k0 s6 L3 d0) | 7/shield P4 2 (k0 s0 L1 d2) | 4/cloak P2 12 (k2 s0 L3 d0) | 3/cloak P3 12 (k0 s3 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 18 | 0 | 6 | 3 | 0 | 0 | 3 | True | 8 | 57.25 |
| 1 | 7 net 7 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 0 | False | 16 | -108.88 |
| 2 | 4 net 4 free | cloak | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 17 | -5.75 |
| 3 | 3 net 3 locked | cloak | P3 | 12 | 0 | 3 | 3 | 0 | 0 | 2 | True | 6 | -39.00 |

Highlights:
- t272 star bot 3 (seat 3)
- t570 star bot 3 (seat 3)
- t584 star bot 0 (seat 0)
- t617 star bot 3 (seat 3)
- t677 died bot 7 (seat 1) lives left 2
- t677 kill bot 4 (seat 2) → bot 7 (seat 1)
- t678 star bot 0 (seat 0)
- t756 star bot 0 (seat 0)
- t800 star bot 0 (seat 0)
- t1110 star bot 0 (seat 0)
- t1179 died bot 7 (seat 1) lives left 1
- t1179 kill bot 4 (seat 2) → bot 7 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 727572000  ended tick 1200

2/pierce P4 3 (k1 s0 L0 d3) | 6/shield P2 12 (k0 s4 L2 d1) | 5/shield P1 18 (k4 s0 L3 d0) | 1/boost P3 6 (k2 s0 L0 d3)

m2 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 0 | False | 6 | -150.96 |
| 1 | 6 net 6 free | shield | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 15 | -11.40 |
| 2 | 5 net 5 free | shield | P1 | 18 | 4 | 0 | 3 | 0 | 0 | 2 | True | 19 | 50.50 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 0 | False | 7 | -128.71 |

Highlights:
- t142 star bot 6 (seat 1)
- t155 star bot 6 (seat 1)
- t273 died bot 1 (seat 3) lives left 2
- t273 kill bot 2 (seat 0) → bot 1 (seat 3)
- t538 died bot 1 (seat 3) lives left 1
- t538 kill bot 5 (seat 2) → bot 1 (seat 3)
- t614 died bot 2 (seat 0) lives left 2
- t614 kill bot 1 (seat 3) → bot 2 (seat 0)
- t778 died bot 2 (seat 0) lives left 1
- t778 kill bot 5 (seat 2) → bot 2 (seat 0)
- t934 died bot 2 (seat 0) lives left 0
- t934 kill bot 5 (seat 2) → bot 2 (seat 0)
- t1081 died bot 6 (seat 1) lives left 2
- t1081 kill bot 1 (seat 3) → bot 6 (seat 1)
- t1178 died bot 1 (seat 3) lives left 0
- t1178 kill bot 5 (seat 2) → bot 1 (seat 3)
- t1199 star bot 6 (seat 1)
- t1200 star bot 6 (seat 1)
