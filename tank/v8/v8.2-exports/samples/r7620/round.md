# Round 7620 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.201e-04. entropy 0.0031.

Partition: 1 2 5 4 / 3 6 7 0

PPO: 0:-0.093 1:0.028 2:-0.010 3:-0.138 4:-0.063 5:-0.033 6:0.155 7:0.051

Reward terms, mean per network seat: dense +8.69, taken_out -17.20, place -12.50, idle -3.81, star_denied -2.91, total -27.73, idle windows 7.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 198564455  ended tick 1200

1/boost P3 9 (k1 s0 L3 d0) | 2/pierce P1 20 (k0 s8 L2 d1) | 5/shield P2 19 (k1 s7 L1 d2) | 4/shield P4 9 (k1 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 21 | -61.75 |
| 1 | 2 net 2 locked | pierce | P1 | 20 | 0 | 8 | 2 | 1 | 0 | 2 | True | 1 | 48.29 |
| 2 | 5 net 5 free | shield | P2 | 19 | 1 | 7 | 1 | 2 | 0 | 3 | True | 1 | -31.12 |
| 3 | 4 net 4 free | shield | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 23 | -63.25 |

Highlights:
- t146 star bot 5 (seat 2)
- t155 star bot 5 (seat 2)
- t270 star bot 5 (seat 2)
- t344 star bot 2 (seat 1)
- t353 star bot 2 (seat 1)
- t518 star bot 5 (seat 2)
- t541 star bot 2 (seat 1)
- t661 star bot 2 (seat 1)
- t702 died bot 5 (seat 2) lives left 2
- t702 kill bot 1 (seat 0) → bot 5 (seat 2)
- t1041 died bot 2 (seat 1) lives left 2
- t1041 kill bot 5 (seat 2) → bot 2 (seat 1)
- t1086 died bot 5 (seat 2) lives left 1
- t1086 kill bot 4 (seat 3) → bot 5 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 276729557  ended tick 1200

3/cloak P3 15 (k1 s4 L2 d1) | 6/shield P4 8 (k0 s1 L3 d0) | 7/shield P1 19 (k1 s6 L2 d1) | 0/shield P2 18 (k2 s5 L1 d2)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 15 | 1 | 4 | 2 | 1 | 0 | 0 | False | 6 | -37.08 |
| 1 | 6 net 6 free | shield | P4 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 4 | -64.25 |
| 2 | 7 net 7 free | shield | P1 | 19 | 1 | 6 | 2 | 1 | 0 | 3 | True | 2 | 40.23 |
| 3 | 0 net 0 locked | shield | P2 | 18 | 2 | 5 | 1 | 2 | 0 | 2 | True | 3 | -52.95 |

Highlights:
- t167 star bot 7 (seat 2)
- t258 star bot 7 (seat 2)
- t378 star bot 6 (seat 1)
- t435 star bot 0 (seat 3)
- t449 star bot 0 (seat 3)
- t450 star bot 0 (seat 3)
- t461 star bot 0 (seat 3)
- t569 star bot 0 (seat 3)
- t590 died bot 0 (seat 3) lives left 2
- t590 kill bot 7 (seat 2) → bot 0 (seat 3)
- t873 died bot 0 (seat 3) lives left 1
- t873 kill bot 3 (seat 0) → bot 0 (seat 3)
- t949 died bot 7 (seat 2) lives left 2
- t949 kill bot 0 (seat 3) → bot 7 (seat 2)
- t1194 died bot 3 (seat 0) lives left 2
- t1194 kill bot 0 (seat 3) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)
