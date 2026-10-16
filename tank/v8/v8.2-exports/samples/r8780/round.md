# Round 8780 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.327e-04. entropy 0.0021.

Partition: 0 6 3 7 / 4 5 2 1

PPO: 0:-0.041 1:-0.046 2:-0.111 3:0.100 4:-0.225 5:-0.377 6:-0.383 7:-0.054

Reward terms, mean per network seat: dense +4.38, taken_out -23.09, place -12.50, idle -4.69, star_denied -1.31, total -37.21, idle windows 9.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 128814432  ended tick 1200

0/shield P1 21 (k1 s8 L1 d2) | 6/shield P2 15 (k3 s0 L3 d0) | 3/cloak P3 14 (k0 s5 L2 d1) | 7/shield P4 6 (k0 s1 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 21 | 1 | 8 | 1 | 2 | 0 | 3 | True | 3 | 17.69 |
| 1 | 6 net 6 free | shield | P2 | 15 | 3 | 0 | 3 | 0 | 0 | 2 | True | 8 | 1.00 |
| 2 | 3 net 3 locked | cloak | P3 | 14 | 0 | 5 | 2 | 1 | 0 | 3 | True | 2 | -69.72 |
| 3 | 7 net 7 free | shield | P4 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 7 | -95.60 |

Highlights:
- t263 star bot 3 (seat 2)
- t300 star bot 3 (seat 2)
- t351 star bot 3 (seat 2)
- t502 star bot 0 (seat 0)
- t556 star bot 0 (seat 0)
- t563 star bot 7 (seat 3)
- t570 star bot 3 (seat 2)
- t643 died bot 3 (seat 2) lives left 2
- t643 kill bot 0 (seat 0) → bot 3 (seat 2)
- t651 star bot 0 (seat 0)
- t697 died bot 0 (seat 0) lives left 2
- t697 kill bot 6 (seat 1) → bot 0 (seat 0)
- t775 died bot 7 (seat 3) lives left 2
- t775 kill bot 6 (seat 1) → bot 7 (seat 3)
- t1054 died bot 0 (seat 0) lives left 1
- t1054 kill bot 6 (seat 1) → bot 0 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 349071937  ended tick 1200

4/shield P2 6 (k0 s0 L3 d0) | 5/shield P1 12 (k2 s0 L3 d0) | 2/pierce P4 2 (k0 s0 L1 d2) | 1/boost P3 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -31.50 |
| 1 | 5 net 5 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 4 | 53.00 |
| 2 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 4 | -140.58 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -32.00 |

Highlights:
- t489 died bot 2 (seat 2) lives left 2
- t489 kill bot 5 (seat 1) → bot 2 (seat 2)
- t644 died bot 2 (seat 2) lives left 1
- t644 kill bot 5 (seat 1) → bot 2 (seat 2)
