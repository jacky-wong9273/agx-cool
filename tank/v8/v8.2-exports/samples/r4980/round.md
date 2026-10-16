# Round 4980 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.529e-04. entropy 0.0055.

Partition: 6 2 0 1 / 3 7 5 4

PPO: 0:-0.047 1:-0.087 2:0.019 3:0.070 4:-0.246 5:-0.109 6:0.040 7:-0.468

Reward terms, mean per network seat: dense +3.06, taken_out -13.41, place -12.50, idle -4.25, star_denied -1.12, total -28.23, idle windows 8.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 405027388  ended tick 1200

6/boost P2 10 (k0 s3 L2 d1) | 2/pierce P1 12 (k2 s0 L3 d0) | 0/shield P4 6 (k0 s0 L3 d0) | 1/boost P3 8 (k0 s2 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | boost | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 3 | -11.09 |
| 1 | 2 net 2 locked | pierce | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 5 | 51.25 |
| 2 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 6 | -64.75 |
| 3 | 1 net 1 locked | boost | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 1 | True | 8 | -79.94 |

Highlights:
- t369 star bot 6 (seat 0)
- t394 star bot 1 (seat 3)
- t503 star bot 1 (seat 3)
- t596 died bot 1 (seat 3) lives left 2
- t596 kill bot 2 (seat 1) → bot 1 (seat 3)
- t938 star bot 6 (seat 0)
- t1019 star bot 6 (seat 0)
- t1046 died bot 6 (seat 0) lives left 2
- t1046 kill bot 2 (seat 1) → bot 6 (seat 0)

## Match 2  seed 444046784  ended tick 1200

3/cloak P1 16 (k0 s7 L1 d2) | 7/shield P2 12 (k2 s0 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 16 | 0 | 7 | 1 | 2 | 0 | 3 | True | 1 | 2.97 |
| 1 | 7 net 7 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 9 | -1.25 |
| 2 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 24 | -64.75 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 12 | -58.25 |

Highlights:
- t263 star bot 3 (seat 0)
- t391 star bot 3 (seat 0)
- t413 star bot 3 (seat 0)
- t452 died bot 3 (seat 0) lives left 2
- t452 kill bot 7 (seat 1) → bot 3 (seat 0)
- t645 star bot 3 (seat 0)
- t657 star bot 3 (seat 0)
- t1001 died bot 3 (seat 0) lives left 1
- t1001 kill bot 7 (seat 1) → bot 3 (seat 0)
- t1122 star bot 3 (seat 0)
- t1157 star bot 3 (seat 0)
