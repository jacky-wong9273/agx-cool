# Round 3760 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.210e-04. entropy 0.0066.

Partition: 5 7 2 6 / 3 0 1 4

PPO: 0:0.030 1:0.036 2:-0.169 3:-0.002 4:0.824 5:-0.098 6:0.022 7:0.020

Reward terms, mean per network seat: dense +3.81, taken_out -19.99, place -12.50, idle -3.94, star_denied -1.41, total -34.02, idle windows 7.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 449965503  ended tick 1200

5/shield P2 9 (k1 s0 L3 d0) | 7/shield P4 6 (k0 s0 L3 d0) | 2/pierce P3 6 (k0 s1 L2 d1) | 6/shield P1 16 (k0 s5 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 18 | -8.00 |
| 1 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 8 | -65.50 |
| 2 | 2 net 2 locked | pierce | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 2 | True | 8 | -82.67 |
| 3 | 6 net 6 free | shield | P1 | 16 | 0 | 5 | 3 | 0 | 0 | 1 | True | 2 | 57.75 |

Highlights:
- t511 star bot 6 (seat 3)
- t575 died bot 2 (seat 2) lives left 2
- t575 kill bot 5 (seat 0) → bot 2 (seat 2)
- t734 star bot 6 (seat 3)
- t750 star bot 6 (seat 3)
- t770 star bot 2 (seat 2)
- t928 star bot 6 (seat 3)
- t967 star bot 6 (seat 3)

## Match 2  seed 467083730  ended tick 1200

3/cloak P1 15 (k1 s5 L1 d2) | 0/shield P3 12 (k0 s4 L2 d1) | 1/boost P2 12 (k2 s0 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 15 | 1 | 5 | 1 | 2 | 0 | 3 | True | 0 | 22.61 |
| 1 | 0 net 0 locked | shield | P3 | 12 | 0 | 4 | 2 | 1 | 0 | 1 | True | 2 | -77.13 |
| 2 | 1 net 1 locked | boost | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 8 | -0.75 |
| 3 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 17 | -118.44 |

Highlights:
- t227 star bot 3 (seat 0)
- t263 died bot 4 (seat 3) lives left 2 (own_bomb)
- t328 star bot 3 (seat 0)
- t359 star bot 3 (seat 0)
- t481 died bot 0 (seat 1) lives left 2
- t481 kill bot 3 (seat 0) → bot 0 (seat 1)
- t822 died bot 3 (seat 0) lives left 2
- t822 kill bot 1 (seat 2) → bot 3 (seat 0)
- t845 star bot 0 (seat 1)
- t869 star bot 0 (seat 1)
- t953 star bot 0 (seat 1)
- t988 star bot 3 (seat 0)
- t1003 star bot 0 (seat 1)
- t1094 died bot 3 (seat 0) lives left 1
- t1094 kill bot 1 (seat 2) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)
