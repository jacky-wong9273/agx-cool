# Round 1580 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.457e-04. entropy 0.0086.

Partition: 3 5 0 1 / 4 7 2 6

PPO: 0:0.039 1:0.037 2:-0.013 3:-0.079 4:0.020 5:-0.241 6:-0.571 7:1.348

Reward terms, mean per network seat: dense +2.69, taken_out -42.01, place -12.50, idle -3.69, star_denied -0.47, total -55.97, idle windows 7.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 758313801  ended tick 1200

3/cloak P4 5 (k1 s0 L1 d2) | 5/shield P2 9 (k1 s0 L3 d0) | 0/shield P3 7 (k1 s0 L2 d1) | 1/boost P1 13 (k1 s3 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 4 | -141.14 |
| 1 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 12 | -4.25 |
| 2 | 0 net 0 locked | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 1 | -80.93 |
| 3 | 1 net 1 locked | boost | P1 | 13 | 1 | 3 | 2 | 1 | 0 | 2 | True | 1 | 33.63 |

Highlights:
- t224 died bot 3 (seat 0) lives left 2
- t224 kill bot 5 (seat 1) → bot 3 (seat 0)
- t453 died bot 0 (seat 2) lives left 2
- t453 kill bot 3 (seat 0) → bot 0 (seat 2)
- t637 star bot 1 (seat 3)
- t655 star bot 1 (seat 3)
- t718 died bot 3 (seat 0) lives left 1
- t718 kill bot 1 (seat 3) → bot 3 (seat 0)
- t887 star bot 1 (seat 3)
- t898 died bot 1 (seat 3) lives left 2
- t898 kill bot 0 (seat 2) → bot 1 (seat 3)

## Match 2  seed 639799432  ended tick 1200

4/shield P4 2 (k0 s0 L1 d2) | 7/shield P3 6 (k2 s0 L0 d3) | 2/pierce P2 11 (k1 s2 L2 d1) | 6/shield P1 13 (k3 s0 L2 d1)

m2 tally  kills=6 deaths=7 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 3 | True | 16 | -126.82 |
| 1 | 7 net 7 free | shield | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 0 | False | 6 | -134.31 |
| 2 | 2 net 2 locked | pierce | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 3 | True | 2 | -25.94 |
| 3 | 6 net 6 free | shield | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 3 | True | 17 | 31.97 |

Highlights:
- t253 died bot 7 (seat 1) lives left 2
- t253 kill bot 6 (seat 3) → bot 7 (seat 1)
- t512 died bot 7 (seat 1) lives left 1
- t512 kill bot 2 (seat 2) → bot 7 (seat 1)
- t588 died bot 4 (seat 0) lives left 2
- t588 kill bot 7 (seat 1) → bot 4 (seat 0)
- t773 died bot 2 (seat 2) lives left 2
- t773 kill bot 6 (seat 3) → bot 2 (seat 2)
- t971 died bot 4 (seat 0) lives left 1 (own_bomb)
- t978 star bot 2 (seat 2)
- t998 died bot 6 (seat 3) lives left 2
- t998 kill bot 7 (seat 1) → bot 6 (seat 3)
- t1090 star bot 2 (seat 2)
- t1123 died bot 7 (seat 1) lives left 0
- t1123 kill bot 6 (seat 3) → bot 7 (seat 1)
