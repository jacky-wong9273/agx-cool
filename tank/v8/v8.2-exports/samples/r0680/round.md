# Round 680 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.898e-04. entropy 0.0094.

Partition: 1 2 4 5 / 0 7 6 3

PPO: 0:-0.050 1:-0.196 2:-0.120 3:-0.080 4:-0.080 5:-0.423 6:-0.008 7:-0.059

Reward terms, mean per network seat: dense +0.81, taken_out -26.38, place -12.50, idle -6.75, star_denied +0.00, total -44.82, idle windows 13.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 7842525  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 2/pierce P4 2 (k0 s0 L1 d2) | 4/shield P1 9 (k1 s0 L3 d0) | 5/shield P2 9 (k1 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 12 | -47.50 |
| 1 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 9 | -122.09 |
| 2 | 4 net 4 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 11 | 21.50 |
| 3 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 20 | 17.50 |

Highlights:
- t630 died bot 2 (seat 1) lives left 2
- t630 kill bot 5 (seat 3) → bot 2 (seat 1)
- t959 died bot 2 (seat 1) lives left 1
- t959 kill bot 4 (seat 2) → bot 2 (seat 1)

## Match 2  seed 1027346555  ended tick 1200

0/shield P2 9 (k1 s0 L3 d0) | 7/cloak P4 2 (k0 s0 L1 d2) | 6/shield P3 8 (k2 s0 L1 d2) | 3/cloak P1 11 (k3 s0 L1 d2)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 21 | -8.50 |
| 1 | 7 net 7 free | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 0 | False | 10 | -97.56 |
| 2 | 6 net 6 free | shield | P3 | 8 | 2 | 0 | 1 | 2 | 0 | 2 | True | 13 | -116.11 |
| 3 | 3 net 3 locked | cloak | P1 | 11 | 3 | 0 | 1 | 2 | 0 | 2 | True | 12 | -5.81 |

Highlights:
- t222 died bot 6 (seat 2) lives left 2
- t222 kill bot 3 (seat 3) → bot 6 (seat 2)
- t372 died bot 3 (seat 3) lives left 2
- t372 kill bot 6 (seat 2) → bot 3 (seat 3)
- t791 died bot 7 (seat 1) lives left 2
- t791 kill bot 3 (seat 3) → bot 7 (seat 1)
- t849 died bot 6 (seat 2) lives left 1
- t849 kill bot 3 (seat 3) → bot 6 (seat 2)
- t1060 died bot 3 (seat 3) lives left 1
- t1060 kill bot 6 (seat 2) → bot 3 (seat 3)
- t1195 died bot 7 (seat 1) lives left 1
- t1195 kill bot 0 (seat 0) → bot 7 (seat 1)
