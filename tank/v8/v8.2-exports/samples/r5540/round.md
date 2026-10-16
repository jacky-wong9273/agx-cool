# Round 5540 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.741e-04. entropy 0.0050.

Partition: 4 2 6 7 / 1 3 0 5

PPO: 0:-0.077 1:-0.074 2:-0.017 3:-0.029 4:-0.013 5:0.080 6:-0.539 7:-0.235

Reward terms, mean per network seat: dense +1.19, taken_out -9.03, place -12.50, idle -5.69, star_denied -0.38, total -26.41, idle windows 11.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 810049149  ended tick 1200

4/shield P4 4 (k0 s0 L2 d1) | 2/pierce P2 6 (k0 s0 L3 d0) | 6/shield P1 13 (k1 s2 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 11 | -88.94 |
| 1 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 22 | -32.50 |
| 2 | 6 net 6 free | shield | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 2 | True | 12 | 50.00 |
| 3 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 16 | -29.00 |

Highlights:
- t810 star bot 6 (seat 2)
- t922 died bot 4 (seat 0) lives left 2
- t922 kill bot 6 (seat 2) → bot 4 (seat 0)
- t993 star bot 6 (seat 2)

## Match 2  seed 195518981  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 3/cloak P2 10 (k0 s2 L3 d0) | 0/shield P1 12 (k2 s0 L3 d0) | 5/shield P4 2 (k0 s0 L1 d2)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -50.50 |
| 1 | 3 net 3 locked | cloak | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 1 | 3.00 |
| 2 | 0 net 0 locked | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 2 | 54.50 |
| 3 | 5 net 5 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 7 | -117.81 |

Highlights:
- t101 star bot 3 (seat 1)
- t118 star bot 3 (seat 1)
- t290 died bot 5 (seat 3) lives left 2
- t290 kill bot 0 (seat 2) → bot 5 (seat 3)
- t1138 died bot 5 (seat 3) lives left 1
- t1138 kill bot 0 (seat 2) → bot 5 (seat 3)
