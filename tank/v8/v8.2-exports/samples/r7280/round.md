# Round 7280 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.546e-04. entropy 0.0034.

Partition: 2 6 1 7 / 5 0 4 3

PPO: 0:-0.060 1:0.018 2:-0.135 3:0.043 4:-0.104 5:1.147 6:-0.077 7:0.034

Reward terms, mean per network seat: dense +4.56, taken_out -31.54, place -12.50, idle -3.19, star_denied -1.31, total -43.98, idle windows 6.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 56452631  ended tick 1200

2/pierce P4 11 (k1 s2 L2 d1) | 6/shield P2 14 (k2 s3 L1 d2) | 1/boost P3 12 (k2 s2 L1 d2) | 7/shield P1 17 (k1 s5 L2 d1)

m1 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 11 | 1 | 2 | 2 | 1 | 0 | 2 | True | 6 | -80.58 |
| 1 | 6 net 6 free | shield | P2 | 14 | 2 | 3 | 1 | 2 | 0 | 2 | True | 2 | -59.23 |
| 2 | 1 net 1 locked | boost | P3 | 12 | 2 | 2 | 1 | 2 | 0 | 1 | True | 4 | -108.22 |
| 3 | 7 net 7 free | shield | P1 | 17 | 1 | 5 | 2 | 1 | 0 | 2 | True | 3 | 36.13 |

Highlights:
- t159 star bot 2 (seat 0)
- t262 star bot 7 (seat 3)
- t310 star bot 2 (seat 0)
- t374 star bot 1 (seat 2)
- t402 star bot 7 (seat 3)
- t452 died bot 6 (seat 1) lives left 2
- t452 kill bot 2 (seat 0) → bot 6 (seat 1)
- t488 star bot 1 (seat 2)
- t503 died bot 1 (seat 2) lives left 2
- t503 kill bot 7 (seat 3) → bot 1 (seat 2)
- t520 star bot 7 (seat 3)
- t624 star bot 6 (seat 1)
- t772 died bot 1 (seat 2) lives left 1
- t772 kill bot 6 (seat 1) → bot 1 (seat 2)
- t891 died bot 6 (seat 1) lives left 1
- t891 kill bot 1 (seat 2) → bot 6 (seat 1)
- t919 died bot 7 (seat 3) lives left 2
- t919 kill bot 1 (seat 2) → bot 7 (seat 3)
- t944 died bot 2 (seat 0) lives left 2
- t944 kill bot 6 (seat 1) → bot 2 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 862385440  ended tick 1200

5/shield P4 5 (k1 s0 L1 d2) | 0/shield P1 11 (k1 s2 L2 d1) | 4/shield P2 9 (k1 s0 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 2 | -112.95 |
| 1 | 0 net 0 locked | shield | P1 | 11 | 1 | 2 | 2 | 1 | 0 | 1 | True | 2 | 28.05 |
| 2 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 12 | -4.50 |
| 3 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -50.50 |

Highlights:
- t223 died bot 5 (seat 0) lives left 2
- t223 kill bot 0 (seat 1) → bot 5 (seat 0)
- t852 died bot 0 (seat 1) lives left 2
- t852 kill bot 5 (seat 0) → bot 0 (seat 1)
- t956 star bot 0 (seat 1)
- t1006 star bot 0 (seat 1)
- t1146 died bot 5 (seat 0) lives left 1
- t1146 kill bot 4 (seat 2) → bot 5 (seat 0)
