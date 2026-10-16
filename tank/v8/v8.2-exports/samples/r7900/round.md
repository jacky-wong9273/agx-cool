# Round 7900 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.944e-04. entropy 0.0029.

Partition: 6 7 5 4 / 3 0 1 2

PPO: 0:0.151 1:-0.093 2:0.001 3:0.030 4:-0.004 5:-0.049 6:-0.359 7:0.009

Reward terms, mean per network seat: dense +3.44, taken_out -10.31, place -12.50, idle -5.25, star_denied -1.41, total -26.03, idle windows 10.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 258599440  ended tick 1200

6/shield P1 14 (k0 s4 L3 d0) | 7/shield P3 6 (k0 s1 L2 d1) | 5/shield P2 13 (k1 s2 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 14 | 0 | 4 | 3 | 0 | 0 | 3 | True | 6 | 53.75 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 1 | True | 9 | -84.59 |
| 2 | 5 net 5 free | shield | P2 | 13 | 1 | 2 | 3 | 0 | 0 | 2 | True | 8 | 0.25 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 9 | -67.25 |

Highlights:
- t213 star bot 7 (seat 1)
- t555 died bot 7 (seat 1) lives left 2
- t555 kill bot 5 (seat 2) → bot 7 (seat 1)
- t576 star bot 5 (seat 2)
- t728 star bot 5 (seat 2)
- t775 star bot 6 (seat 0)
- t832 star bot 6 (seat 0)
- t857 star bot 6 (seat 0)
- t1175 star bot 6 (seat 0)

## Match 2  seed 992916929  ended tick 1200

3/cloak P2 9 (k1 s0 L3 d0) | 0/shield P1 20 (k0 s8 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 13 | -6.50 |
| 1 | 0 net 0 locked | shield | P1 | 20 | 0 | 8 | 2 | 1 | 0 | 2 | True | 3 | 18.08 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 19 | -61.50 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 17 | -60.50 |

Highlights:
- t323 died bot 0 (seat 1) lives left 2
- t323 kill bot 3 (seat 0) → bot 0 (seat 1)
- t560 star bot 0 (seat 1)
- t582 star bot 0 (seat 1)
- t618 star bot 0 (seat 1)
- t727 star bot 0 (seat 1)
- t750 star bot 0 (seat 1)
- t974 star bot 0 (seat 1)
- t1009 star bot 0 (seat 1)
- t1051 star bot 0 (seat 1)
