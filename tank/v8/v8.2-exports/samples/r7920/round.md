# Round 7920 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.927e-04. entropy 0.0029.

Partition: 2 7 6 1 / 5 4 3 0

PPO: 0:0.009 1:0.010 2:-0.009 3:0.075 4:-0.314 5:0.630 6:0.068 7:0.111

Reward terms, mean per network seat: dense +3.25, taken_out -12.03, place -12.50, idle -4.75, star_denied -1.22, total -27.25, idle windows 9.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 469357445  ended tick 1200

2/pierce P3 9 (k1 s0 L3 d0) | 7/shield P2 10 (k0 s2 L3 d0) | 6/shield P1 14 (k0 s5 L2 d1) | 1/boost P4 8 (k0 s1 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 19 | -49.00 |
| 1 | 7 net 7 free | shield | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 3 | True | 9 | -2.00 |
| 2 | 6 net 6 free | shield | P1 | 14 | 0 | 5 | 2 | 1 | 0 | 3 | True | 2 | 42.92 |
| 3 | 1 net 1 locked | boost | P4 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 14 | -67.75 |

Highlights:
- t103 star bot 1 (seat 3)
- t277 star bot 7 (seat 1)
- t314 star bot 6 (seat 2)
- t352 star bot 6 (seat 2)
- t992 star bot 6 (seat 2)
- t1008 star bot 6 (seat 2)
- t1036 died bot 6 (seat 2) lives left 2
- t1036 kill bot 2 (seat 0) → bot 6 (seat 2)
- t1177 star bot 7 (seat 1)
- t1200 star bot 6 (seat 2)

## Match 2  seed 971094098  ended tick 1200

5/shield P3 6 (k0 s1 L2 d1) | 4/shield P2 7 (k1 s0 L2 d1) | 3/cloak P4 4 (k0 s0 L2 d1) | 0/shield P1 17 (k1 s4 L3 d0)

m2 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 2 | True | 3 | -83.90 |
| 1 | 4 net 4 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 1 | 3 | True | 20 | -20.23 |
| 2 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 5 | -95.76 |
| 3 | 0 net 0 locked | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 1 | True | 4 | 57.75 |

Highlights:
- t185 star bot 0 (seat 3)
- t273 star bot 0 (seat 3)
- t378 star bot 5 (seat 0)
- t382 star bot 0 (seat 3)
- t421 star bot 0 (seat 3)
- t445 died bot 5 (seat 0) lives left 2
- t445 kill bot 0 (seat 3) → bot 5 (seat 0)
- t750 died bot 3 (seat 2) lives left 2
- t750 kill bot 4 (seat 1) → bot 3 (seat 2)
- t1080 died bot 4 (seat 1) lives left 2 (own_bomb)
