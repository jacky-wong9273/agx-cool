# Round 820 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.852e-04. entropy 0.0093.

Partition: 3 0 5 1 / 6 2 7 4

PPO: 0:-0.017 1:0.018 2:-0.007 3:-0.046 4:-0.930 5:-0.072 6:-0.088 7:-0.048

Reward terms, mean per network seat: dense +0.94, taken_out -39.07, place -12.50, idle -5.12, star_denied -0.38, total -56.13, idle windows 10.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 732180744  ended tick 1200

3/cloak P2 12 (k2 s0 L3 d0) | 0/shield P1 13 (k1 s4 L1 d2) | 5/shield P3 9 (k1 s0 L3 d0) | 1/boost P4 0 (k0 s0 L0 d3)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 12 | -1.50 |
| 1 | 0 net 0 locked | shield | P1 | 13 | 1 | 4 | 1 | 2 | 0 | 3 | True | 7 | 11.17 |
| 2 | 5 net 5 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 11 | -44.50 |
| 3 | 1 net 1 locked | boost | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | False | 10 | -163.15 |

Highlights:
- t400 star bot 0 (seat 1)
- t511 died bot 1 (seat 3) lives left 2 (own_bomb)
- t686 died bot 1 (seat 3) lives left 1
- t686 kill bot 0 (seat 1) → bot 1 (seat 3)
- t695 died bot 0 (seat 1) lives left 2
- t695 kill bot 3 (seat 0) → bot 0 (seat 1)
- t897 star bot 0 (seat 1)
- t908 star bot 0 (seat 1)
- t933 star bot 0 (seat 1)
- t947 died bot 1 (seat 3) lives left 0
- t947 kill bot 3 (seat 0) → bot 1 (seat 3)
- t1087 died bot 0 (seat 1) lives left 1
- t1087 kill bot 5 (seat 2) → bot 0 (seat 1)

## Match 2  seed 787200279  ended tick 1200

6/pierce P4 2 (k0 s0 L1 d2) | 2/pierce P2 5 (k1 s0 L1 d2) | 7/shield P3 4 (k0 s0 L2 d1) | 4/pierce P1 9 (k1 s0 L3 d0)

m2 tally  kills=2 deaths=5 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 1 | True | 9 | -155.05 |
| 1 | 2 net 2 locked | pierce | P2 | 5 | 1 | 0 | 1 | 2 | 2 | 3 | True | 8 | -60.86 |
| 2 | 7 net 7 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 6 | -78.68 |
| 3 | 4 net 4 free | pierce | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 19 | 43.50 |

Highlights:
- t293 died bot 6 (seat 0) lives left 2
- t293 kill bot 2 (seat 1) → bot 6 (seat 0)
- t442 died bot 6 (seat 0) lives left 1 (own_bomb)
- t552 died bot 2 (seat 1) lives left 2 (own_bomb)
- t676 died bot 7 (seat 2) lives left 2
- t676 kill bot 4 (seat 3) → bot 7 (seat 2)
- t966 died bot 2 (seat 1) lives left 1 (own_bomb)
