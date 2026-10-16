# Round 3740 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.236e-04. entropy 0.0066.

Partition: 6 5 0 7 / 3 2 4 1

PPO: 0:-0.082 1:-0.001 2:-0.055 3:-0.003 4:-0.121 5:-0.064 6:-0.378 7:-0.012

Reward terms, mean per network seat: dense +2.12, taken_out -15.40, place -12.50, idle -5.44, star_denied -1.22, total -32.43, idle windows 10.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 562676750  ended tick 1200

6/shield P1 20 (k0 s7 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0) | 0/shield P2 8 (k0 s1 L3 d0) | 7/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 20 | 0 | 7 | 3 | 0 | 0 | 2 | True | 3 | 61.75 |
| 1 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 15 | -60.50 |
| 2 | 0 net 0 locked | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 13 | -7.25 |
| 3 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 8 | -56.00 |

Highlights:
- t192 star bot 6 (seat 0)
- t211 star bot 6 (seat 0)
- t303 star bot 6 (seat 0)
- t391 star bot 6 (seat 0)
- t410 star bot 0 (seat 2)
- t554 star bot 6 (seat 0)
- t1013 star bot 6 (seat 0)
- t1158 star bot 6 (seat 0)

## Match 2  seed 363625080  ended tick 1200

3/cloak P1 14 (k0 s5 L2 d1) | 2/pierce P3 4 (k0 s0 L2 d1) | 4/shield P4 2 (k0 s0 L1 d2) | 1/boost P2 9 (k1 s0 L3 d0)

m2 tally  kills=1 deaths=4 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 14 | 0 | 5 | 2 | 1 | 0 | 1 | True | 2 | 11.58 |
| 1 | 2 net 2 locked | pierce | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 0 | False | 19 | -54.08 |
| 2 | 4 net 4 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 2 | 1 | True | 8 | -146.16 |
| 3 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 19 | -8.75 |

Highlights:
- t156 star bot 3 (seat 0)
- t300 died bot 3 (seat 0) lives left 2
- t300 kill bot 1 (seat 3) → bot 3 (seat 0)
- t343 died bot 4 (seat 2) lives left 2 (own_bomb)
- t694 died bot 4 (seat 2) lives left 1 (own_bomb)
- t1015 star bot 3 (seat 0)
- t1052 star bot 3 (seat 0)
- t1149 star bot 3 (seat 0)
- t1150 star bot 3 (seat 0)
- t1186 died bot 2 (seat 1) lives left 2 (own_bomb)
