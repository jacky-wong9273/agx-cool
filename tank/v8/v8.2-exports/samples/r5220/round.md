# Round 5220 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.190e-04. entropy 0.0053.

Partition: 5 0 2 7 / 1 6 4 3

PPO: 0:-0.101 1:-0.048 2:0.009 3:-0.002 4:0.020 5:-0.021 6:0.102 7:-0.068

Reward terms, mean per network seat: dense +2.25, taken_out -9.80, place -12.50, idle -4.81, star_denied -1.03, total -25.90, idle windows 9.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 832598662  ended tick 1200

5/shield P1 13 (k1 s2 L3 d0) | 0/shield P2 7 (k1 s0 L2 d1) | 2/pierce P4 4 (k0 s0 L2 d1) | 7/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 3 | True | 11 | 51.00 |
| 1 | 0 net 0 locked | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 4 | -43.48 |
| 2 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 16 | -77.97 |
| 3 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 13 | -48.00 |

Highlights:
- t317 star bot 5 (seat 0)
- t350 star bot 5 (seat 0)
- t404 died bot 0 (seat 1) lives left 2
- t404 kill bot 5 (seat 0) → bot 0 (seat 1)
- t1117 died bot 2 (seat 2) lives left 2
- t1117 kill bot 0 (seat 1) → bot 2 (seat 2)

## Match 2  seed 905660653  ended tick 1200

1/boost P2 8 (k0 s1 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 3/cloak P1 22 (k0 s8 L3 d0)

m2 tally  kills=0 deaths=1 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 6 | -3.50 |
| 1 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 1 | True | 3 | -94.73 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 13 | -49.75 |
| 3 | 3 net 3 locked | cloak | P1 | 22 | 0 | 8 | 3 | 0 | 0 | 1 | True | 11 | 59.25 |

Highlights:
- t674 star bot 3 (seat 3)
- t793 died bot 6 (seat 1) lives left 2 (own_bomb)
- t806 star bot 3 (seat 3)
- t864 star bot 3 (seat 3)
- t899 star bot 3 (seat 3)
- t931 star bot 3 (seat 3)
- t933 star bot 1 (seat 0)
- t1097 star bot 3 (seat 3)
- t1100 star bot 3 (seat 3)
- later star pickups omitted (kept the first 8)
