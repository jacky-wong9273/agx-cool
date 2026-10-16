# Round 900 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.822e-04. entropy 0.0092.

Partition: 7 1 5 4 / 6 2 0 3

PPO: 0:-0.001 1:0.003 2:0.129 3:-0.131 4:-0.122 5:-0.076 6:-0.072 7:-0.107

Reward terms, mean per network seat: dense +1.81, taken_out -14.42, place -12.50, idle -5.44, star_denied -0.56, total -31.11, idle windows 10.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 444423775  ended tick 1200

7/shield P1 14 (k0 s5 L2 d1) | 1/boost P3 4 (k0 s0 L2 d1) | 5/shield P4 4 (k0 s0 L2 d1) | 4/shield P2 12 (k2 s0 L3 d0)

m1 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 14 | 0 | 5 | 2 | 1 | 0 | 3 | True | 4 | 48.45 |
| 1 | 1 net 1 locked | boost | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 20 | -98.18 |
| 2 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 11 | -85.79 |
| 3 | 4 net 4 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 13 | -2.25 |

Highlights:
- t548 star bot 7 (seat 0)
- t550 star bot 7 (seat 0)
- t603 star bot 7 (seat 0)
- t657 died bot 1 (seat 1) lives left 2
- t657 kill bot 4 (seat 3) → bot 1 (seat 1)
- t812 died bot 5 (seat 2) lives left 2 (own_bomb)
- t861 star bot 7 (seat 0)
- t903 star bot 7 (seat 0)
- t1110 died bot 7 (seat 0) lives left 2
- t1110 kill bot 4 (seat 3) → bot 7 (seat 0)

## Match 2  seed 34067034  ended tick 1200

6/shield P4 4 (k0 s0 L2 d1) | 2/pierce P1 9 (k1 s1 L2 d1) | 0/shield P3 6 (k0 s0 L3 d0) | 3/cloak P2 9 (k1 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 10 | -93.68 |
| 1 | 2 net 2 locked | pierce | P1 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 6 | 32.09 |
| 2 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 8 | -44.25 |
| 3 | 3 net 3 locked | cloak | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 15 | -5.25 |

Highlights:
- t100 star bot 2 (seat 1)
- t824 died bot 6 (seat 0) lives left 2
- t824 kill bot 2 (seat 1) → bot 6 (seat 0)
- t970 died bot 2 (seat 1) lives left 2
- t970 kill bot 3 (seat 3) → bot 2 (seat 1)
