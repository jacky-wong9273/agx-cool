# Round 3560 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.468e-04. entropy 0.0068.

Partition: 4 2 1 0 / 6 7 3 5

PPO: 0:0.073 1:-0.040 2:-0.015 3:-0.104 4:-0.123 5:-0.062 6:-0.082 7:0.099

Reward terms, mean per network seat: dense +4.12, taken_out -22.64, place -12.50, idle -3.88, star_denied -1.41, total -36.30, idle windows 7.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 571178668  ended tick 1200

4/shield P2 8 (k2 s0 L1 d2) | 2/pierce P4 6 (k0 s0 L3 d0) | 1/boost P3 7 (k1 s1 L1 d2) | 0/shield P1 23 (k1 s8 L2 d1)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 8 | 2 | 0 | 1 | 2 | 1 | 3 | True | 9 | -37.20 |
| 1 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -74.25 |
| 2 | 1 net 1 locked | boost | P3 | 7 | 1 | 1 | 1 | 2 | 0 | 3 | True | 0 | -98.84 |
| 3 | 0 net 0 locked | shield | P1 | 23 | 1 | 8 | 2 | 1 | 0 | 3 | True | 1 | 21.52 |

Highlights:
- t171 died bot 1 (seat 2) lives left 2
- t171 kill bot 4 (seat 0) → bot 1 (seat 2)
- t246 star bot 1 (seat 2)
- t309 died bot 0 (seat 3) lives left 2
- t309 kill bot 1 (seat 2) → bot 0 (seat 3)
- t461 star bot 0 (seat 3)
- t664 star bot 0 (seat 3)
- t839 died bot 4 (seat 0) lives left 2
- t839 kill bot 0 (seat 3) → bot 4 (seat 0)
- t937 star bot 0 (seat 3)
- t953 star bot 0 (seat 3)
- t998 star bot 0 (seat 3)
- t1000 star bot 0 (seat 3)
- t1068 died bot 1 (seat 2) lives left 1
- t1068 kill bot 4 (seat 0) → bot 1 (seat 2)
- t1119 died bot 4 (seat 0) lives left 1 (own_bomb)
- t1197 star bot 0 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 81136669  ended tick 1200

6/shield P2 10 (k0 s3 L2 d1) | 7/shield P3 9 (k1 s0 L3 d0) | 3/cloak P1 12 (k0 s3 L3 d0) | 5/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 1 | True | 2 | -42.85 |
| 1 | 7 net 7 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 6 | -41.50 |
| 2 | 3 net 3 locked | cloak | P1 | 12 | 0 | 3 | 3 | 0 | 0 | 2 | True | 2 | 53.75 |
| 3 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 19 | -71.00 |

Highlights:
- t194 star bot 3 (seat 2)
- t226 star bot 3 (seat 2)
- t337 died bot 6 (seat 0) lives left 2
- t337 kill bot 7 (seat 1) → bot 6 (seat 0)
- t420 star bot 3 (seat 2)
- t576 star bot 6 (seat 0)
- t600 star bot 6 (seat 0)
- t886 star bot 6 (seat 0)
