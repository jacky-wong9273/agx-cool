# Round 2360 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.820e-04. entropy 0.0079.

Partition: 0 4 1 6 / 5 3 2 7

PPO: 0:-0.098 1:-0.052 2:-0.110 3:-0.045 4:0.061 5:0.127 6:-0.003 7:-0.114

Reward terms, mean per network seat: dense +3.44, taken_out -15.12, place -12.50, idle -6.12, star_denied -1.12, total -31.44, idle windows 12.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 576017802  ended tick 1200

0/shield P2 15 (k1 s3 L3 d0) | 4/shield P1 18 (k0 s7 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 15 | 1 | 3 | 3 | 0 | 0 | 1 | True | 4 | 3.75 |
| 1 | 4 net 4 free | shield | P1 | 18 | 0 | 7 | 2 | 1 | 0 | 2 | True | 2 | 26.41 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 12 | -59.50 |
| 3 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -63.00 |

Highlights:
- t290 star bot 4 (seat 1)
- t349 star bot 4 (seat 1)
- t350 star bot 4 (seat 1)
- t480 star bot 4 (seat 1)
- t641 star bot 4 (seat 1)
- t672 died bot 4 (seat 1) lives left 2
- t672 kill bot 0 (seat 0) → bot 4 (seat 1)
- t719 star bot 0 (seat 0)
- t804 star bot 0 (seat 0)
- t843 star bot 4 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 269576840  ended tick 1200

5/pierce P2 9 (k1 s0 L3 d0) | 3/cloak P3 4 (k0 s0 L2 d1) | 2/pierce P1 17 (k3 s2 L2 d1) | 7/shield P4 2 (k0 s0 L1 d2)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 15 | -5.50 |
| 1 | 3 net 3 locked | cloak | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 21 | -94.91 |
| 2 | 2 net 2 locked | pierce | P1 | 17 | 3 | 2 | 2 | 1 | 0 | 3 | True | 2 | 40.17 |
| 3 | 7 net 7 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 21 | -98.90 |

Highlights:
- t426 died bot 3 (seat 1) lives left 2
- t426 kill bot 2 (seat 2) → bot 3 (seat 1)
- t922 died bot 7 (seat 3) lives left 2
- t922 kill bot 2 (seat 2) → bot 7 (seat 3)
- t940 died bot 2 (seat 2) lives left 2
- t940 kill bot 5 (seat 0) → bot 2 (seat 2)
- t1053 star bot 2 (seat 2)
- t1062 star bot 2 (seat 2)
- t1163 died bot 7 (seat 3) lives left 1
- t1163 kill bot 2 (seat 2) → bot 7 (seat 3)
