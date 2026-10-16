# Round 5140 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.303e-04. entropy 0.0054.

Partition: 7 0 6 5 / 4 3 2 1

PPO: 0:-0.061 1:0.022 2:-0.056 3:-0.226 4:-0.062 5:-0.160 6:0.018 7:-0.058

Reward terms, mean per network seat: dense +5.31, taken_out -14.14, place -12.50, idle -3.62, star_denied -2.16, total -27.11, idle windows 7.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 447587180  ended tick 1200

7/shield P2 4 (k0 s0 L2 d1) | 0/shield P1 25 (k1 s8 L3 d0) | 6/shield P3 4 (k0 s0 L2 d1) | 5/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=1 deaths=3 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 17 | -65.03 |
| 1 | 0 net 0 locked | shield | P1 | 25 | 1 | 8 | 3 | 0 | 0 | 1 | True | 3 | 66.50 |
| 2 | 6 net 6 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 4 | -71.22 |
| 3 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 5 | -80.56 |

Highlights:
- t451 died bot 5 (seat 3) lives left 2 (own_bomb)
- t473 star bot 0 (seat 1)
- t518 star bot 0 (seat 1)
- t705 star bot 0 (seat 1)
- t719 died bot 6 (seat 2) lives left 2
- t719 kill bot 0 (seat 1) → bot 6 (seat 2)
- t781 star bot 0 (seat 1)
- t840 star bot 0 (seat 1)
- t853 star bot 0 (seat 1)
- t958 died bot 7 (seat 0) lives left 2 (own_bomb)
- t1004 star bot 0 (seat 1)
- t1111 star bot 0 (seat 1)

## Match 2  seed 106616555  ended tick 1200

4/shield P3 8 (k0 s1 L3 d0) | 3/cloak P1 31 (k1 s11 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0) | 1/boost P2 10 (k0 s3 L2 d1)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 17 | -50.00 |
| 1 | 3 net 3 locked | cloak | P1 | 31 | 1 | 11 | 3 | 0 | 0 | 1 | True | 1 | 72.50 |
| 2 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 8 | -68.25 |
| 3 | 1 net 1 locked | boost | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 3 | -20.83 |

Highlights:
- t222 star bot 3 (seat 1)
- t235 star bot 1 (seat 3)
- t282 star bot 1 (seat 3)
- t364 star bot 3 (seat 1)
- t451 star bot 3 (seat 1)
- t486 star bot 1 (seat 3)
- t718 star bot 3 (seat 1)
- t750 star bot 3 (seat 1)
- t932 died bot 1 (seat 3) lives left 2
- t932 kill bot 3 (seat 1) → bot 1 (seat 3)
- later star pickups omitted (kept the first 8)
