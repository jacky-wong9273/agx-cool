# Round 7140 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.698e-04. entropy 0.0036.

Partition: 1 2 6 4 / 7 0 3 5

PPO: 0:-0.030 1:-0.029 2:0.005 3:0.003 4:-0.028 5:0.054 6:-0.065 7:-0.434

Reward terms, mean per network seat: dense +3.25, taken_out -9.55, place -12.50, idle -2.94, star_denied -1.22, total -22.96, idle windows 5.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 333263043  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 2/pierce P2 8 (k0 s1 L3 d0) | 6/shield P1 18 (k0 s6 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 16 | -60.75 |
| 1 | 2 net 2 locked | pierce | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 7 | -3.00 |
| 2 | 6 net 6 free | shield | P1 | 18 | 0 | 6 | 3 | 0 | 0 | 1 | True | 2 | 59.75 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 6 | -54.75 |

Highlights:
- t524 star bot 6 (seat 2)
- t634 star bot 6 (seat 2)
- t1036 star bot 6 (seat 2)
- t1042 star bot 2 (seat 1)
- t1100 star bot 6 (seat 2)
- t1197 star bot 6 (seat 2)
- t1200 star bot 6 (seat 2)

## Match 2  seed 349872166  ended tick 1200

7/shield P1 17 (k1 s4 L3 d0) | 0/shield P2 9 (k1 s1 L2 d1) | 3/cloak P3 9 (k1 s1 L2 d1) | 5/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 1 | True | 2 | 58.50 |
| 1 | 0 net 0 locked | shield | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 3 | -32.64 |
| 2 | 3 net 3 locked | cloak | P3 | 9 | 1 | 1 | 2 | 1 | 0 | 1 | True | 10 | -49.47 |
| 3 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 1 | -101.32 |

Highlights:
- t311 star bot 0 (seat 1)
- t578 died bot 5 (seat 3) lives left 2
- t578 kill bot 0 (seat 1) → bot 5 (seat 3)
- t801 star bot 7 (seat 0)
- t847 died bot 3 (seat 2) lives left 2
- t847 kill bot 7 (seat 0) → bot 3 (seat 2)
- t851 star bot 7 (seat 0)
- t932 star bot 3 (seat 2)
- t961 star bot 7 (seat 0)
- t1042 died bot 0 (seat 1) lives left 2
- t1042 kill bot 3 (seat 2) → bot 0 (seat 1)
- t1059 star bot 7 (seat 0)
