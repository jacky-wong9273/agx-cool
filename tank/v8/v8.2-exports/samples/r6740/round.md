# Round 6740 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.161e-04. entropy 0.0039.

Partition: 2 1 3 4 / 7 0 5 6

PPO: 0:-0.077 1:-0.108 2:0.050 3:0.042 4:-0.470 5:-0.121 6:-0.074 7:-0.155

Reward terms, mean per network seat: dense +4.75, taken_out -19.11, place -12.50, idle -3.94, star_denied -1.59, total -32.39, idle windows 7.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 25790558  ended tick 1200

2/pierce P4 2 (k0 s0 L1 d2) | 1/boost P2 6 (k0 s0 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0) | 4/shield P1 12 (k2 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 1 | True | 5 | -146.14 |
| 1 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -32.00 |
| 2 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 3 | -21.50 |
| 3 | 4 net 4 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 8 | 51.00 |

Highlights:
- t281 died bot 2 (seat 0) lives left 2
- t281 kill bot 4 (seat 3) → bot 2 (seat 0)
- t660 died bot 2 (seat 0) lives left 1
- t660 kill bot 4 (seat 3) → bot 2 (seat 0)

## Match 2  seed 594741013  ended tick 1200

7/shield P3 9 (k1 s1 L2 d1) | 0/shield P4 9 (k1 s1 L2 d1) | 5/shield P2 15 (k1 s3 L3 d0) | 6/boost P1 28 (k0 s12 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 14 | -83.11 |
| 1 | 0 net 0 locked | shield | P4 | 9 | 1 | 1 | 2 | 1 | 0 | 1 | True | 4 | -90.19 |
| 2 | 5 net 5 free | shield | P2 | 15 | 1 | 3 | 3 | 0 | 0 | 3 | True | 5 | 2.50 |
| 3 | 6 net 6 free | boost | P1 | 28 | 0 | 12 | 2 | 1 | 0 | 3 | True | 0 | 60.30 |

Highlights:
- t158 star bot 7 (seat 0)
- t200 star bot 5 (seat 2)
- t210 star bot 5 (seat 2)
- t230 star bot 5 (seat 2)
- t368 star bot 6 (seat 3)
- t463 star bot 6 (seat 3)
- t594 star bot 6 (seat 3)
- t596 died bot 0 (seat 1) lives left 2
- t596 kill bot 5 (seat 2) → bot 0 (seat 1)
- t616 star bot 6 (seat 3)
- t849 died bot 7 (seat 0) lives left 2
- t849 kill bot 0 (seat 1) → bot 7 (seat 0)
- t1074 died bot 6 (seat 3) lives left 2
- t1074 kill bot 7 (seat 0) → bot 6 (seat 3)
- later star pickups omitted (kept the first 8)
