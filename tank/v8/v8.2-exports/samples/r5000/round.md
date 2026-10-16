# Round 5000 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.501e-04. entropy 0.0055.

Partition: 2 5 6 0 / 4 7 3 1

PPO: 0:-0.077 1:0.052 2:0.009 3:0.012 4:-0.099 5:0.051 6:0.062 7:-0.044

Reward terms, mean per network seat: dense +4.06, taken_out -15.15, place -12.50, idle -4.94, star_denied -1.41, total -29.93, idle windows 9.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 179268716  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 5/cloak P4 6 (k0 s0 L3 d0) | 6/shield P1 20 (k0 s7 L3 d0) | 0/shield P2 8 (k0 s1 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 18 | -61.50 |
| 1 | 5 net 5 free | cloak | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -60.00 |
| 2 | 6 net 6 free | shield | P1 | 20 | 0 | 7 | 3 | 0 | 0 | 3 | True | 1 | 63.25 |
| 3 | 0 net 0 locked | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 16 | -8.75 |

Highlights:
- t190 star bot 0 (seat 3)
- t379 star bot 6 (seat 2)
- t540 star bot 6 (seat 2)
- t555 star bot 6 (seat 2)
- t1000 star bot 6 (seat 2)
- t1073 star bot 6 (seat 2)
- t1150 star bot 6 (seat 2)
- t1185 star bot 6 (seat 2)

## Match 2  seed 959641494  ended tick 1200

4/shield P3 9 (k1 s0 L3 d0) | 7/shield P4 7 (k1 s0 L2 d1) | 3/cloak P2 12 (k0 s6 L0 d3) | 1/boost P1 14 (k2 s1 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 10 | -44.75 |
| 1 | 7 net 7 free | shield | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 3 | -96.49 |
| 2 | 3 net 3 locked | cloak | P2 | 12 | 0 | 6 | 0 | 3 | 0 | 0 | False | 4 | -81.23 |
| 3 | 1 net 1 locked | boost | P1 | 14 | 2 | 1 | 3 | 0 | 0 | 2 | True | 12 | 50.00 |

Highlights:
- t70 star bot 1 (seat 3)
- t289 died bot 3 (seat 2) lives left 2
- t289 kill bot 7 (seat 1) → bot 3 (seat 2)
- t596 died bot 3 (seat 2) lives left 1
- t596 kill bot 1 (seat 3) → bot 3 (seat 2)
- t649 died bot 7 (seat 1) lives left 2
- t649 kill bot 4 (seat 0) → bot 7 (seat 1)
- t859 star bot 3 (seat 2)
- t942 star bot 3 (seat 2)
- t954 star bot 3 (seat 2)
- t1025 star bot 3 (seat 2)
- t1052 star bot 3 (seat 2)
- t1123 star bot 3 (seat 2)
- t1150 died bot 3 (seat 2) lives left 0
- t1150 kill bot 1 (seat 3) → bot 3 (seat 2)
