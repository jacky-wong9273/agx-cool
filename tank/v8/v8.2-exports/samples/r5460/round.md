# Round 5460 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.853e-04. entropy 0.0051.

Partition: 1 2 4 0 / 7 5 6 3

PPO: 0:-0.046 1:0.037 2:0.018 3:-0.034 4:-0.372 5:0.052 6:0.792 7:-0.058

Reward terms, mean per network seat: dense +4.00, taken_out -21.54, place -12.50, idle -3.38, star_denied -1.31, total -34.73, idle windows 6.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 958310432  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0) | 4/shield P2 9 (k1 s0 L3 d0) | 0/shield P1 12 (k0 s4 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 13 | -57.50 |
| 1 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 12 | -58.00 |
| 2 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 6 | -2.00 |
| 3 | 0 net 0 locked | shield | P1 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 5 | 32.92 |

Highlights:
- t559 star bot 0 (seat 3)
- t625 star bot 0 (seat 3)
- t655 star bot 0 (seat 3)
- t700 star bot 0 (seat 3)
- t928 died bot 0 (seat 3) lives left 2
- t928 kill bot 4 (seat 2) → bot 0 (seat 3)

## Match 2  seed 700422003  ended tick 1200

7/shield P3 7 (k1 s0 L2 d1) | 5/shield P2 13 (k3 s0 L2 d1) | 6/shield P4 5 (k1 s0 L1 d2) | 3/cloak P1 24 (k0 s10 L2 d1)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 7 | -68.58 |
| 1 | 5 net 5 free | shield | P2 | 13 | 3 | 0 | 2 | 1 | 0 | 2 | True | 4 | -34.16 |
| 2 | 6 net 6 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 5 | -115.36 |
| 3 | 3 net 3 locked | cloak | P1 | 24 | 0 | 10 | 2 | 1 | 0 | 1 | True | 2 | 24.83 |

Highlights:
- t243 star bot 3 (seat 3)
- t257 star bot 3 (seat 3)
- t405 star bot 3 (seat 3)
- t435 died bot 3 (seat 3) lives left 2
- t435 kill bot 7 (seat 0) → bot 3 (seat 3)
- t551 star bot 3 (seat 3)
- t564 died bot 6 (seat 2) lives left 2
- t564 kill bot 5 (seat 1) → bot 6 (seat 2)
- t574 star bot 3 (seat 3)
- t597 died bot 5 (seat 1) lives left 2
- t597 kill bot 6 (seat 2) → bot 5 (seat 1)
- t635 star bot 3 (seat 3)
- t709 star bot 3 (seat 3)
- t751 star bot 3 (seat 3)
- t903 died bot 7 (seat 0) lives left 2
- t903 kill bot 5 (seat 1) → bot 7 (seat 0)
- t1053 died bot 6 (seat 2) lives left 1
- t1053 kill bot 5 (seat 1) → bot 6 (seat 2)
- later star pickups omitted (kept the first 8)
