# Round 4180 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.647e-04. entropy 0.0062.

Partition: 4 0 2 3 / 5 6 7 1

PPO: 0:-0.094 1:0.020 2:-0.091 3:-0.033 4:-0.062 5:-0.264 6:-0.794 7:-0.270

Reward terms, mean per network seat: dense +2.44, taken_out -5.72, place -12.50, idle -4.31, star_denied -0.84, total -20.94, idle windows 8.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 494571748  ended tick 1200

4/shield P4 6 (k0 s0 L3 d0) | 0/shield P2 7 (k1 s0 L2 d1) | 2/pierce P3 7 (k1 s0 L2 d1) | 3/cloak P1 10 (k0 s2 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -72.50 |
| 1 | 0 net 0 locked | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 10 | -46.18 |
| 2 | 2 net 2 locked | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 7 | -25.41 |
| 3 | 3 net 3 locked | cloak | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 1 | 53.00 |

Highlights:
- t118 star bot 3 (seat 3)
- t176 star bot 3 (seat 3)
- t918 died bot 0 (seat 1) lives left 2
- t918 kill bot 2 (seat 2) → bot 0 (seat 1)
- t1169 died bot 2 (seat 2) lives left 2
- t1169 kill bot 0 (seat 1) → bot 2 (seat 2)

## Match 2  seed 621834045  ended tick 1200

5/shield P1 14 (k0 s4 L3 d0) | 6/shield P3 9 (k1 s1 L2 d1) | 7/shield P2 10 (k0 s2 L3 d0) | 1/boost P4 7 (k1 s0 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 14 | 0 | 4 | 3 | 0 | 0 | 1 | True | 4 | 54.25 |
| 1 | 6 net 6 free | shield | P3 | 9 | 1 | 1 | 2 | 1 | 0 | 0 | False | 9 | -43.77 |
| 2 | 7 net 7 free | shield | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 3 | -0.25 |
| 3 | 1 net 1 locked | boost | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 11 | -86.65 |

Highlights:
- t66 star bot 6 (seat 1)
- t565 star bot 7 (seat 2)
- t600 star bot 7 (seat 2)
- t731 star bot 5 (seat 0)
- t871 star bot 5 (seat 0)
- t939 died bot 1 (seat 3) lives left 2
- t939 kill bot 6 (seat 1) → bot 1 (seat 3)
- t1010 star bot 5 (seat 0)
- t1063 star bot 5 (seat 0)
- t1192 died bot 6 (seat 1) lives left 2
- t1192 kill bot 1 (seat 3) → bot 6 (seat 1)
