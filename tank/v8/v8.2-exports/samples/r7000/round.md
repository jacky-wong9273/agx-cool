# Round 7000 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.855e-04. entropy 0.0037.

Partition: 5 0 7 6 / 4 1 3 2

PPO: 0:0.111 1:-0.053 2:-0.084 3:0.076 4:0.039 5:0.165 6:0.010 7:-0.145

Reward terms, mean per network seat: dense +6.00, taken_out -26.40, place -12.50, idle -4.50, star_denied -1.75, total -39.15, idle windows 9.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1015891093  ended tick 1200

5/shield P4 9 (k1 s0 L3 d0) | 0/shield P3 9 (k1 s3 L0 d3) | 7/shield P2 13 (k1 s2 L3 d0) | 6/shield P1 25 (k1 s9 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 11 | -66.50 |
| 1 | 0 net 0 locked | shield | P3 | 9 | 1 | 3 | 0 | 3 | 0 | 0 | False | 5 | -118.41 |
| 2 | 7 net 7 free | shield | P2 | 13 | 1 | 2 | 3 | 0 | 0 | 1 | True | 9 | -1.50 |
| 3 | 6 net 6 free | shield | P1 | 25 | 1 | 9 | 2 | 1 | 0 | 3 | True | 9 | 23.20 |

Highlights:
- t252 star bot 6 (seat 3)
- t294 star bot 0 (seat 1)
- t321 star bot 6 (seat 3)
- t396 star bot 6 (seat 3)
- t400 star bot 6 (seat 3)
- t472 star bot 0 (seat 1)
- t475 died bot 6 (seat 3) lives left 2
- t475 kill bot 0 (seat 1) → bot 6 (seat 3)
- t507 star bot 0 (seat 1)
- t644 died bot 0 (seat 1) lives left 2
- t644 kill bot 5 (seat 0) → bot 0 (seat 1)
- t849 died bot 0 (seat 1) lives left 1
- t849 kill bot 6 (seat 3) → bot 0 (seat 1)
- t963 died bot 0 (seat 1) lives left 0
- t963 kill bot 7 (seat 2) → bot 0 (seat 1)
- t980 star bot 6 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 989910112  ended tick 1200

4/shield P3 10 (k0 s3 L2 d1) | 1/boost P4 9 (k1 s0 L3 d0) | 3/cloak P2 10 (k0 s4 L1 d2) | 2/pierce P1 12 (k2 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 10 | 0 | 3 | 2 | 1 | 0 | 2 | True | 3 | -52.90 |
| 1 | 1 net 1 locked | boost | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 21 | -69.25 |
| 2 | 3 net 3 locked | cloak | P2 | 10 | 0 | 4 | 1 | 2 | 0 | 2 | True | 10 | -78.60 |
| 3 | 2 net 2 locked | pierce | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 4 | 50.75 |

Highlights:
- t270 died bot 3 (seat 2) lives left 2
- t270 kill bot 1 (seat 1) → bot 3 (seat 2)
- t352 star bot 3 (seat 2)
- t365 star bot 3 (seat 2)
- t398 star bot 4 (seat 0)
- t400 star bot 4 (seat 0)
- t590 star bot 4 (seat 0)
- t721 died bot 3 (seat 2) lives left 1
- t721 kill bot 2 (seat 3) → bot 3 (seat 2)
- t849 star bot 3 (seat 2)
- t850 star bot 3 (seat 2)
- t1035 died bot 4 (seat 0) lives left 2
- t1035 kill bot 2 (seat 3) → bot 4 (seat 0)
