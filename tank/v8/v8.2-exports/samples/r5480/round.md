# Round 5480 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.825e-04. entropy 0.0051.

Partition: 2 6 4 1 / 0 7 5 3

PPO: 0:0.034 1:-0.103 2:-0.084 3:-0.044 4:0.031 5:-0.047 6:0.083 7:-0.053

Reward terms, mean per network seat: dense +3.88, taken_out -17.58, place -12.50, idle -4.56, star_denied -1.31, total -32.08, idle windows 9.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 720838647  ended tick 1200

2/pierce P2 7 (k1 s0 L2 d1) | 6/shield P1 20 (k2 s4 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0) | 1/boost P3 6 (k0 s2 L1 d2)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 10 | -16.69 |
| 1 | 6 net 6 free | shield | P1 | 20 | 2 | 4 | 3 | 0 | 0 | 1 | True | 3 | 61.00 |
| 2 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 8 | -66.50 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 0 | 2 | 1 | 2 | 0 | 2 | True | 11 | -111.46 |

Highlights:
- t266 star bot 6 (seat 1)
- t361 star bot 6 (seat 1)
- t450 star bot 1 (seat 3)
- t457 star bot 6 (seat 1)
- t572 died bot 1 (seat 3) lives left 2
- t572 kill bot 2 (seat 0) → bot 1 (seat 3)
- t650 star bot 6 (seat 1)
- t800 star bot 1 (seat 3)
- t804 died bot 1 (seat 3) lives left 1
- t804 kill bot 6 (seat 1) → bot 1 (seat 3)
- t1071 died bot 2 (seat 0) lives left 2
- t1071 kill bot 6 (seat 1) → bot 2 (seat 0)

## Match 2  seed 72345603  ended tick 1200

0/shield P1 16 (k0 s5 L3 d0) | 7/shield P3 9 (k1 s1 L2 d1) | 5/shield P4 6 (k0 s0 L3 d0) | 3/cloak P2 11 (k1 s2 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 16 | 0 | 5 | 3 | 0 | 0 | 2 | True | 4 | 56.75 |
| 1 | 7 net 7 free | shield | P3 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 11 | -68.32 |
| 2 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -74.00 |
| 3 | 3 net 3 locked | cloak | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 2 | True | 3 | -37.42 |

Highlights:
- t256 star bot 0 (seat 0)
- t311 star bot 0 (seat 0)
- t350 star bot 0 (seat 0)
- t402 star bot 0 (seat 0)
- t434 star bot 3 (seat 3)
- t513 died bot 3 (seat 3) lives left 2
- t513 kill bot 7 (seat 1) → bot 3 (seat 3)
- t533 star bot 0 (seat 0)
- t868 died bot 7 (seat 1) lives left 2
- t868 kill bot 3 (seat 3) → bot 7 (seat 1)
- t956 star bot 7 (seat 1)
- t988 star bot 3 (seat 3)
