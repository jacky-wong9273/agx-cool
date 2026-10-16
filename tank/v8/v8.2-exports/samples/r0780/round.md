# Round 780 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.866e-04. entropy 0.0093.

Partition: 4 5 3 0 / 1 2 7 6

PPO: 0:-0.074 1:0.058 2:-0.111 3:-0.163 4:0.103 5:-0.693 6:-0.432 7:-0.006

Reward terms, mean per network seat: dense +1.62, taken_out -26.05, place -12.50, idle -5.06, star_denied -0.19, total -42.18, idle windows 10.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 289339111  ended tick 1200

4/shield P2 9 (k1 s0 L3 d0) | 5/shield P1 13 (k1 s2 L3 d0) | 3/cloak P3 4 (k0 s0 L2 d1) | 0/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 14 | -4.50 |
| 1 | 5 net 5 free | shield | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 1 | True | 9 | 51.50 |
| 2 | 3 net 3 locked | cloak | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 22 | -110.91 |
| 3 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 14 | -86.35 |

Highlights:
- t142 died bot 3 (seat 2) lives left 2
- t142 kill bot 5 (seat 1) → bot 3 (seat 2)
- t323 star bot 5 (seat 1)
- t617 star bot 5 (seat 1)
- t835 died bot 0 (seat 3) lives left 2
- t835 kill bot 4 (seat 0) → bot 0 (seat 3)

## Match 2  seed 568678162  ended tick 1200

1/boost P2 8 (k2 s0 L1 d2) | 2/pierce P3 7 (k1 s0 L2 d1) | 7/shield P4 5 (k1 s0 L1 d2) | 6/shield P1 10 (k2 s0 L2 d1)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 8 | 2 | 0 | 1 | 2 | 0 | 3 | True | 6 | -55.28 |
| 1 | 2 net 2 locked | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 1 | -72.86 |
| 2 | 7 net 7 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 0 | False | 6 | -95.92 |
| 3 | 6 net 6 free | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 9 | 36.91 |

Highlights:
- t469 died bot 1 (seat 0) lives left 2
- t469 kill bot 6 (seat 3) → bot 1 (seat 0)
- t696 died bot 2 (seat 1) lives left 2
- t696 kill bot 6 (seat 3) → bot 2 (seat 1)
- t726 died bot 7 (seat 2) lives left 2
- t726 kill bot 1 (seat 0) → bot 7 (seat 2)
- t1026 died bot 1 (seat 0) lives left 1
- t1026 kill bot 7 (seat 2) → bot 1 (seat 0)
- t1046 died bot 6 (seat 3) lives left 2
- t1046 kill bot 2 (seat 1) → bot 6 (seat 3)
- t1186 died bot 7 (seat 2) lives left 1
- t1186 kill bot 1 (seat 0) → bot 7 (seat 2)
