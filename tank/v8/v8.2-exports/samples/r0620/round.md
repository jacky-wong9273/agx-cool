# Round 620 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.915e-04. entropy 0.0094.

Partition: 3 0 6 2 / 1 7 5 4

PPO: 0:-0.041 1:-0.068 2:0.004 3:-0.101 4:-0.063 5:-0.169 6:-0.043 7:-0.460

Reward terms, mean per network seat: dense +1.81, taken_out -21.12, place -12.50, idle -4.88, star_denied -0.47, total -37.15, idle windows 9.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1073738020  ended tick 1200

3/cloak P4 4 (k0 s0 L2 d1) | 0/shield P1 13 (k1 s4 L1 d2) | 6/shield P3 6 (k0 s0 L3 d0) | 2/pierce P2 10 (k2 s0 L2 d1)

m1 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 10 | -77.59 |
| 1 | 0 net 0 locked | shield | P1 | 13 | 1 | 4 | 1 | 2 | 0 | 3 | True | 5 | -3.86 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 16 | -49.50 |
| 3 | 2 net 2 locked | pierce | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 6 | -43.58 |

Highlights:
- t223 star bot 0 (seat 1)
- t380 died bot 2 (seat 3) lives left 2
- t380 kill bot 0 (seat 1) → bot 2 (seat 3)
- t549 died bot 0 (seat 1) lives left 2
- t549 kill bot 2 (seat 3) → bot 0 (seat 1)
- t657 star bot 0 (seat 1)
- t670 star bot 0 (seat 1)
- t928 died bot 0 (seat 1) lives left 1
- t928 kill bot 2 (seat 3) → bot 0 (seat 1)
- t1032 star bot 0 (seat 1)
- t1085 died bot 3 (seat 0) lives left 2 (own_bomb)

## Match 2  seed 957044663  ended tick 1200

1/boost P2 9 (k1 s0 L3 d0) | 7/shield P3 7 (k1 s0 L2 d1) | 5/cloak P1 11 (k1 s1 L3 d0) | 4/cloak P4 2 (k0 s0 L1 d2)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 16 | -5.25 |
| 1 | 7 net 7 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 15 | -65.88 |
| 2 | 5 net 5 free | cloak | P1 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 6 | 51.00 |
| 3 | 4 net 4 free | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 4 | -102.56 |

Highlights:
- t644 star bot 5 (seat 2)
- t748 died bot 4 (seat 3) lives left 2
- t748 kill bot 1 (seat 0) → bot 4 (seat 3)
- t959 died bot 7 (seat 1) lives left 2
- t959 kill bot 5 (seat 2) → bot 7 (seat 1)
- t1126 died bot 4 (seat 3) lives left 1
- t1126 kill bot 7 (seat 1) → bot 4 (seat 3)
