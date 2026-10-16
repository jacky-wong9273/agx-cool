# Round 8120 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.762e-04. entropy 0.0027.

Partition: 5 1 7 4 / 0 3 2 6

PPO: 0:0.021 1:-0.059 2:0.125 3:0.103 4:-0.116 5:-0.135 6:-0.005 7:0.087

Reward terms, mean per network seat: dense +3.44, taken_out -12.36, place -12.50, idle -4.94, star_denied -1.12, total -27.48, idle windows 9.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 893368813  ended tick 1200

5/shield P1 18 (k0 s6 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1) | 7/shield P2 15 (k1 s3 L3 d0) | 4/shield P3 8 (k0 s1 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 18 | 0 | 6 | 3 | 0 | 0 | 3 | True | 6 | 58.00 |
| 1 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 22 | -96.20 |
| 2 | 7 net 7 free | shield | P2 | 15 | 1 | 3 | 3 | 0 | 0 | 2 | True | 4 | 4.25 |
| 3 | 4 net 4 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 15 | -47.75 |

Highlights:
- t151 star bot 4 (seat 3)
- t393 star bot 5 (seat 0)
- t403 star bot 5 (seat 0)
- t455 star bot 5 (seat 0)
- t465 star bot 7 (seat 2)
- t500 star bot 5 (seat 0)
- t556 star bot 5 (seat 0)
- t656 star bot 7 (seat 2)
- t926 died bot 1 (seat 1) lives left 2
- t926 kill bot 7 (seat 2) → bot 1 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 677342187  ended tick 1200

0/shield P2 10 (k0 s2 L3 d0) | 3/cloak P1 10 (k2 s0 L2 d1) | 2/pierce P3 9 (k1 s0 L3 d0) | 6/shield P4 2 (k0 s0 L1 d2)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 6 | 0.50 |
| 1 | 3 net 3 locked | cloak | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 5 | 47.14 |
| 2 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 18 | -47.00 |
| 3 | 6 net 6 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 3 | -138.81 |

Highlights:
- t464 died bot 6 (seat 3) lives left 2
- t464 kill bot 3 (seat 1) → bot 6 (seat 3)
- t706 died bot 6 (seat 3) lives left 1
- t706 kill bot 3 (seat 1) → bot 6 (seat 3)
- t802 star bot 0 (seat 0)
- t850 star bot 0 (seat 0)
- t1153 died bot 3 (seat 1) lives left 2
- t1153 kill bot 2 (seat 2) → bot 3 (seat 1)
