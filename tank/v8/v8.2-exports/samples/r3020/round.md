# Round 3020 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.123e-04. entropy 0.0073.

Partition: 1 7 5 3 / 0 6 4 2

PPO: 0:0.062 1:0.007 2:0.033 3:0.060 4:-0.432 5:0.006 6:0.060 7:-0.039

Reward terms, mean per network seat: dense +0.44, taken_out -28.98, place -12.50, idle -5.62, star_denied -0.19, total -46.85, idle windows 11.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 868473032  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 7/pierce P2 8 (k0 s2 L2 d1) | 5/shield P1 10 (k2 s0 L2 d1) | 3/cloak P4 4 (k0 s0 L2 d1)

m1 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -53.00 |
| 1 | 7 net 7 free | pierce | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 7 | -26.62 |
| 2 | 5 net 5 free | shield | P1 | 10 | 2 | 0 | 2 | 1 | 1 | 3 | True | 6 | 17.02 |
| 3 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 13 | -90.18 |

Highlights:
- t563 star bot 7 (seat 1)
- t640 star bot 7 (seat 1)
- t681 died bot 5 (seat 2) lives left 2 (own_bomb)
- t858 died bot 7 (seat 1) lives left 2
- t858 kill bot 5 (seat 2) → bot 7 (seat 1)
- t918 died bot 3 (seat 3) lives left 2
- t918 kill bot 5 (seat 2) → bot 3 (seat 3)

## Match 2  seed 46692791  ended tick 1200

0/shield P2 7 (k1 s0 L2 d1) | 6/shield P4 0 (k0 s0 L0 d3) | 4/shield P1 10 (k2 s0 L2 d1) | 2/pierce P3 6 (k0 s0 L3 d0)

m2 tally  kills=3 deaths=5 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 10 | -15.84 |
| 1 | 6 net 6 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 2 | 0 | False | 10 | -177.87 |
| 2 | 4 net 4 free | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 1 | True | 6 | 19.67 |
| 3 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -48.00 |

Highlights:
- t316 died bot 6 (seat 1) lives left 2 (own_bomb)
- t542 died bot 6 (seat 1) lives left 1 (own_bomb)
- t743 died bot 4 (seat 2) lives left 2
- t743 kill bot 0 (seat 0) → bot 4 (seat 2)
- t855 died bot 6 (seat 1) lives left 0
- t855 kill bot 4 (seat 2) → bot 6 (seat 1)
- t1056 died bot 0 (seat 0) lives left 2
- t1056 kill bot 4 (seat 2) → bot 0 (seat 0)
