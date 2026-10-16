# Round 4440 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.288e-04. entropy 0.0060.

Partition: 7 6 5 2 / 3 1 4 0

PPO: 0:-0.028 1:0.032 2:0.061 3:0.028 4:-0.049 5:-0.122 6:-0.387 7:-0.070

Reward terms, mean per network seat: dense +2.19, taken_out -15.83, place -12.50, idle -4.19, star_denied -0.66, total -30.98, idle windows 8.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 911641330  ended tick 1200

7/shield P2 8 (k0 s1 L3 d0) | 6/shield P1 9 (k1 s1 L2 d1) | 5/shield P3 7 (k1 s0 L2 d1) | 2/pierce P4 6 (k0 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 9 | -2.75 |
| 1 | 6 net 6 free | shield | P1 | 9 | 1 | 1 | 2 | 1 | 0 | 2 | True | 5 | 11.80 |
| 2 | 5 net 5 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 6 | -84.58 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 18 | -69.50 |

Highlights:
- t189 star bot 7 (seat 0)
- t400 died bot 5 (seat 2) lives left 2
- t400 kill bot 6 (seat 1) → bot 5 (seat 2)
- t544 died bot 6 (seat 1) lives left 2
- t544 kill bot 5 (seat 2) → bot 6 (seat 1)
- t652 star bot 6 (seat 1)

## Match 2  seed 257885371  ended tick 1200

3/cloak P1 16 (k0 s5 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 4/shield P4 2 (k0 s0 L1 d2) | 0/shield P2 12 (k2 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 16 | 0 | 5 | 3 | 0 | 0 | 1 | True | 1 | 58.50 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 19 | -51.25 |
| 2 | 4 net 4 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 5 | -112.33 |
| 3 | 0 net 0 locked | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 4 | 2.25 |

Highlights:
- t169 star bot 3 (seat 0)
- t218 star bot 3 (seat 0)
- t616 died bot 4 (seat 2) lives left 2
- t616 kill bot 0 (seat 3) → bot 4 (seat 2)
- t967 star bot 3 (seat 0)
- t1002 star bot 3 (seat 0)
- t1091 died bot 4 (seat 2) lives left 1
- t1091 kill bot 0 (seat 3) → bot 4 (seat 2)
- t1103 star bot 3 (seat 0)
