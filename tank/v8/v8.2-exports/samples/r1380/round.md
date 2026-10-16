# Round 1380 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.584e-04. entropy 0.0088.

Partition: 7 2 3 4 / 0 1 6 5

PPO: 0:-0.038 1:-0.122 2:-0.010 3:-0.138 4:-0.009 5:-0.085 6:-0.103 7:0.016

Reward terms, mean per network seat: dense +0.81, taken_out -13.15, place -12.50, idle -5.81, star_denied -0.19, total -30.84, idle windows 11.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 203452844  ended tick 1200

7/shield P1 11 (k1 s1 L3 d0) | 2/pierce P2 9 (k1 s0 L3 d0) | 3/cloak P4 5 (k1 s0 L1 d2) | 4/shield P3 6 (k0 s1 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 11 | 1 | 1 | 3 | 0 | 0 | 2 | True | 1 | 53.75 |
| 1 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 13 | -4.50 |
| 2 | 3 net 3 locked | cloak | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 7 | -116.25 |
| 3 | 4 net 4 free | shield | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 0 | False | 10 | -47.11 |

Highlights:
- t236 star bot 7 (seat 0)
- t327 star bot 4 (seat 3)
- t524 died bot 3 (seat 2) lives left 2
- t524 kill bot 7 (seat 0) → bot 3 (seat 2)
- t1045 died bot 3 (seat 2) lives left 1
- t1045 kill bot 2 (seat 1) → bot 3 (seat 2)
- t1175 died bot 4 (seat 3) lives left 2
- t1175 kill bot 3 (seat 2) → bot 4 (seat 3)

## Match 2  seed 984403356  ended tick 1200

0/shield P1 7 (k1 s0 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0) | 6/shield P2 7 (k1 s0 L2 d1) | 5/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 18 | -0.10 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 10 | -55.50 |
| 2 | 6 net 6 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 14 | -15.50 |
| 3 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 20 | -61.50 |

Highlights:
- t668 died bot 6 (seat 2) lives left 2
- t668 kill bot 0 (seat 0) → bot 6 (seat 2)
- t997 died bot 0 (seat 0) lives left 2
- t997 kill bot 6 (seat 2) → bot 0 (seat 0)
