# Round 3340 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.743e-04. entropy 0.0070.

Partition: 0 7 1 4 / 5 3 2 6

PPO: 0:-0.075 1:0.041 2:-0.015 3:-0.074 4:0.059 5:0.004 6:0.336 7:-0.443

Reward terms, mean per network seat: dense +2.44, taken_out -15.88, place -12.50, idle -5.38, star_denied -0.84, total -32.16, idle windows 10.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 447748207  ended tick 1200

0/shield P3 8 (k0 s2 L2 d1) | 7/shield P1 19 (k1 s5 L3 d0) | 1/boost P4 2 (k0 s0 L1 d2) | 4/shield P2 12 (k2 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 6 | -52.78 |
| 1 | 7 net 7 free | shield | P1 | 19 | 1 | 5 | 3 | 0 | 0 | 2 | True | 5 | 59.50 |
| 2 | 1 net 1 locked | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 1 | True | 8 | -134.12 |
| 3 | 4 net 4 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 10 | -1.75 |

Highlights:
- t443 star bot 7 (seat 1)
- t472 died bot 1 (seat 2) lives left 2
- t472 kill bot 4 (seat 3) → bot 1 (seat 2)
- t511 star bot 7 (seat 1)
- t564 star bot 7 (seat 1)
- t629 star bot 0 (seat 0)
- t653 star bot 0 (seat 0)
- t685 star bot 7 (seat 1)
- t883 died bot 1 (seat 2) lives left 1
- t883 kill bot 4 (seat 3) → bot 1 (seat 2)
- t1073 died bot 0 (seat 0) lives left 2
- t1073 kill bot 7 (seat 1) → bot 0 (seat 0)
- t1151 star bot 7 (seat 1)

## Match 2  seed 1017792416  ended tick 1200

5/shield P1 9 (k1 s0 L3 d0) | 3/cloak P2 8 (k0 s2 L2 d1) | 2/pierce P3 6 (k0 s0 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 20 | 42.50 |
| 1 | 3 net 3 locked | cloak | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 2 | -21.02 |
| 2 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 13 | -47.50 |
| 3 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 22 | -102.11 |

Highlights:
- t225 star bot 3 (seat 1)
- t603 star bot 3 (seat 1)
- t780 died bot 6 (seat 3) lives left 2 (own_bomb)
- t904 died bot 3 (seat 1) lives left 2
- t904 kill bot 5 (seat 0) → bot 3 (seat 1)
