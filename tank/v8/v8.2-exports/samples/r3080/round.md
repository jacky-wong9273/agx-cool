# Round 3080 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.054e-04. entropy 0.0072.

Partition: 2 5 3 4 / 1 0 6 7

PPO: 0:0.074 1:0.010 2:-0.153 3:0.039 4:0.222 5:-0.124 6:0.955 7:0.255

Reward terms, mean per network seat: dense +1.50, taken_out -36.93, place -12.50, idle -4.62, star_denied -0.28, total -52.83, idle windows 9.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 119915969  ended tick 1200

2/pierce P2 8 (k2 s0 L1 d2) | 5/shield P3 8 (k0 s2 L2 d1) | 3/cloak P4 6 (k0 s0 L3 d0) | 4/shield P1 11 (k3 s0 L1 d2)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 8 | 2 | 0 | 1 | 2 | 0 | 3 | True | 3 | -54.46 |
| 1 | 5 net 5 free | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 6 | -81.38 |
| 2 | 3 net 3 locked | cloak | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -72.50 |
| 3 | 4 net 4 free | shield | P1 | 11 | 3 | 0 | 1 | 2 | 0 | 3 | True | 9 | -3.69 |

Highlights:
- t481 died bot 5 (seat 1) lives left 2
- t481 kill bot 4 (seat 3) → bot 5 (seat 1)
- t585 died bot 4 (seat 3) lives left 2
- t585 kill bot 2 (seat 0) → bot 4 (seat 3)
- t716 died bot 2 (seat 0) lives left 2
- t716 kill bot 4 (seat 3) → bot 2 (seat 0)
- t888 died bot 2 (seat 0) lives left 1
- t888 kill bot 4 (seat 3) → bot 2 (seat 0)
- t932 star bot 5 (seat 1)
- t976 star bot 5 (seat 1)
- t982 died bot 4 (seat 3) lives left 1
- t982 kill bot 2 (seat 0) → bot 4 (seat 3)

## Match 2  seed 619677353  ended tick 1200

1/boost P3 4 (k0 s0 L2 d1) | 0/shield P1 10 (k2 s1 L1 d2) | 6/shield P4 2 (k0 s0 L1 d2) | 7/cloak P2 7 (k1 s0 L2 d1)

m2 tally  kills=3 deaths=6 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 18 | -68.30 |
| 1 | 0 net 0 locked | shield | P1 | 10 | 2 | 1 | 1 | 2 | 2 | 3 | True | 4 | 19.01 |
| 2 | 6 net 6 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 3 | True | 6 | -118.04 |
| 3 | 7 net 7 free | cloak | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 4 | -43.29 |

Highlights:
- t327 died bot 6 (seat 2) lives left 2 (own_bomb)
- t421 died bot 7 (seat 3) lives left 2
- t421 kill bot 0 (seat 1) → bot 7 (seat 3)
- t769 died bot 0 (seat 1) lives left 2 (own_bomb)
- t909 star bot 0 (seat 1)
- t983 died bot 1 (seat 0) lives left 2
- t983 kill bot 0 (seat 1) → bot 1 (seat 0)
- t1123 died bot 6 (seat 2) lives left 1
- t1123 kill bot 7 (seat 3) → bot 6 (seat 2)
- t1153 died bot 0 (seat 1) lives left 1 (own_bomb)
