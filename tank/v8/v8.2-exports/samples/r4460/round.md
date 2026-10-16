# Round 4460 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.261e-04. entropy 0.0060.

Partition: 6 0 5 1 / 4 7 3 2

PPO: 0:0.013 1:0.023 2:0.083 3:0.075 4:-0.072 5:-0.078 6:0.361 7:-0.111

Reward terms, mean per network seat: dense +1.94, taken_out -49.61, place -12.50, idle -5.12, star_denied -0.28, total -65.57, idle windows 10.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 822161842  ended tick 1200

6/shield P3 5 (k1 s0 L1 d2) | 0/shield P1 12 (k2 s1 L2 d1) | 5/shield P2 11 (k3 s0 L1 d2) | 1/boost P4 5 (k1 s0 L1 d2)

m1 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 0 | False | 3 | -89.65 |
| 1 | 0 net 0 locked | shield | P1 | 12 | 2 | 1 | 2 | 1 | 0 | 3 | True | 11 | 16.33 |
| 2 | 5 net 5 free | shield | P2 | 11 | 3 | 0 | 1 | 2 | 0 | 3 | True | 11 | -41.04 |
| 3 | 1 net 1 locked | boost | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 1 | True | 12 | -133.92 |

Highlights:
- t392 died bot 1 (seat 3) lives left 2
- t392 kill bot 5 (seat 2) → bot 1 (seat 3)
- t646 died bot 6 (seat 0) lives left 2
- t646 kill bot 0 (seat 1) → bot 6 (seat 0)
- t651 died bot 0 (seat 1) lives left 2
- t651 kill bot 1 (seat 3) → bot 0 (seat 1)
- t671 died bot 1 (seat 3) lives left 1
- t671 kill bot 5 (seat 2) → bot 1 (seat 3)
- t812 died bot 5 (seat 2) lives left 2
- t812 kill bot 6 (seat 0) → bot 5 (seat 2)
- t1037 died bot 5 (seat 2) lives left 1
- t1037 kill bot 0 (seat 1) → bot 5 (seat 2)
- t1173 died bot 6 (seat 0) lives left 1
- t1173 kill bot 5 (seat 2) → bot 6 (seat 0)
- t1182 star bot 0 (seat 1)

## Match 2  seed 717444060  ended tick 1200

4/cloak P4 2 (k0 s0 L1 d2) | 7/shield P1 10 (k2 s0 L2 d1) | 3/cloak P3 8 (k0 s2 L2 d1) | 2/pierce P2 8 (k2 s0 L1 d2)

m2 tally  kills=4 deaths=6 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 1 | True | 21 | -151.43 |
| 1 | 7 net 7 free | shield | P1 | 10 | 2 | 0 | 2 | 1 | 1 | 2 | True | 11 | 12.76 |
| 2 | 3 net 3 locked | cloak | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 1 | -65.32 |
| 3 | 2 net 2 locked | pierce | P2 | 8 | 2 | 0 | 1 | 2 | 0 | 2 | True | 12 | -72.33 |

Highlights:
- t96 died bot 4 (seat 0) lives left 2 (own_bomb)
- t190 star bot 3 (seat 2)
- t566 star bot 3 (seat 2)
- t578 died bot 2 (seat 3) lives left 2
- t578 kill bot 7 (seat 1) → bot 2 (seat 3)
- t636 died bot 7 (seat 1) lives left 2 (own_bomb)
- t739 died bot 2 (seat 3) lives left 1
- t739 kill bot 7 (seat 1) → bot 2 (seat 3)
- t807 died bot 4 (seat 0) lives left 1
- t807 kill bot 2 (seat 3) → bot 4 (seat 0)
- t826 died bot 3 (seat 2) lives left 2
- t826 kill bot 2 (seat 3) → bot 3 (seat 2)
