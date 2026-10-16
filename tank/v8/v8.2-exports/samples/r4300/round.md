# Round 4300 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.482e-04. entropy 0.0061.

Partition: 7 5 3 0 / 4 6 2 1

PPO: 0:-0.017 1:-0.079 2:0.061 3:0.003 4:-0.426 5:-0.168 6:-0.527 7:-0.073

Reward terms, mean per network seat: dense +0.81, taken_out -15.54, place -12.50, idle -7.00, star_denied -0.19, total -34.41, idle windows 14.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 361784732  ended tick 1200

7/shield P2 9 (k1 s0 L3 d0) | 5/shield P3 9 (k1 s0 L3 d0) | 3/cloak P1 12 (k2 s2 L1 d2) | 0/shield P4 2 (k0 s0 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 11 | -23.00 |
| 1 | 5 net 5 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 5 | -21.00 |
| 2 | 3 net 3 locked | cloak | P1 | 12 | 2 | 2 | 1 | 2 | 0 | 1 | True | 1 | -25.92 |
| 3 | 0 net 0 locked | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 12 | -112.38 |

Highlights:
- t173 died bot 3 (seat 2) lives left 2
- t173 kill bot 7 (seat 0) → bot 3 (seat 2)
- t469 star bot 3 (seat 2)
- t516 star bot 3 (seat 2)
- t667 died bot 3 (seat 2) lives left 1
- t667 kill bot 5 (seat 1) → bot 3 (seat 2)
- t718 died bot 0 (seat 3) lives left 2
- t718 kill bot 3 (seat 2) → bot 0 (seat 3)
- t1074 died bot 0 (seat 3) lives left 1
- t1074 kill bot 3 (seat 2) → bot 0 (seat 3)

## Match 2  seed 24979351  ended tick 1200

4/shield P1 6 (k0 s0 L3 d0) | 6/boost P2 6 (k0 s0 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -23.00 |
| 1 | 6 net 6 free | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 18 | -22.50 |
| 2 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -24.50 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -23.00 |

Highlights: none recorded.
