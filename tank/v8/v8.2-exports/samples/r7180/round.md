# Round 7180 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.654e-04. entropy 0.0035.

Partition: 5 4 3 6 / 0 1 7 2

PPO: 0:-0.053 1:0.023 2:-0.018 3:-0.047 4:-0.126 5:-0.110 6:-0.460 7:0.205

Reward terms, mean per network seat: dense +3.75, taken_out -6.89, place -12.50, idle -4.38, star_denied -1.31, total -21.32, idle windows 8.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 307284594  ended tick 1200

5/shield P2 6 (k0 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 3/cloak P4 6 (k0 s0 L3 d0) | 6/shield P1 12 (k0 s3 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 6 | -37.08 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -42.58 |
| 2 | 3 net 3 locked | cloak | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -44.58 |
| 3 | 6 net 6 free | shield | P1 | 12 | 0 | 3 | 3 | 0 | 0 | 3 | True | 1 | 55.00 |

Highlights:
- t266 star bot 6 (seat 3)
- t371 star bot 6 (seat 3)
- t482 star bot 6 (seat 3)

## Match 2  seed 359562851  ended tick 1200

0/shield P2 12 (k0 s4 L2 d1) | 1/boost P3 9 (k1 s0 L3 d0) | 7/shield P4 7 (k1 s0 L2 d1) | 2/pierce P1 21 (k1 s7 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 4 | -7.89 |
| 1 | 1 net 1 locked | boost | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 13 | -46.25 |
| 2 | 7 net 7 free | shield | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 8 | -74.05 |
| 3 | 2 net 2 locked | pierce | P1 | 21 | 1 | 7 | 2 | 1 | 0 | 3 | True | 3 | 26.85 |

Highlights:
- t107 star bot 2 (seat 3)
- t130 star bot 2 (seat 3)
- t625 died bot 2 (seat 3) lives left 2
- t625 kill bot 1 (seat 1) → bot 2 (seat 3)
- t733 star bot 2 (seat 3)
- t747 star bot 2 (seat 3)
- t750 star bot 2 (seat 3)
- t871 star bot 0 (seat 0)
- t900 star bot 0 (seat 0)
- t989 star bot 2 (seat 3)
- t1078 died bot 0 (seat 0) lives left 2
- t1078 kill bot 7 (seat 2) → bot 0 (seat 0)
- t1101 died bot 7 (seat 2) lives left 2
- t1101 kill bot 2 (seat 3) → bot 7 (seat 2)
- later star pickups omitted (kept the first 8)
