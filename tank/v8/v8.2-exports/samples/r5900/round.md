# Round 5900 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.245e-04. entropy 0.0047.

Partition: 1 4 3 5 / 2 6 0 7

PPO: 0:-0.109 1:-0.088 2:0.014 3:0.007 4:-0.049 5:-0.267 6:0.017 7:-0.087

Reward terms, mean per network seat: dense +5.38, taken_out -4.80, place -12.50, idle -4.00, star_denied -2.16, total -18.08, idle windows 8.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 194716003  ended tick 1200

1/boost P3 9 (k1 s0 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1) | 3/cloak P1 14 (k0 s4 L3 d0) | 5/shield P2 10 (k0 s2 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 6 | -41.50 |
| 1 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 6 | -90.33 |
| 2 | 3 net 3 locked | cloak | P1 | 14 | 0 | 4 | 3 | 0 | 0 | 1 | True | 4 | 54.50 |
| 3 | 5 net 5 free | shield | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 9 | -2.50 |

Highlights:
- t157 star bot 5 (seat 3)
- t250 star bot 5 (seat 3)
- t286 star bot 3 (seat 2)
- t400 star bot 3 (seat 2)
- t476 star bot 3 (seat 2)
- t542 star bot 3 (seat 2)
- t890 died bot 4 (seat 1) lives left 2
- t890 kill bot 1 (seat 0) → bot 4 (seat 1)

## Match 2  seed 916228806  ended tick 1200

2/pierce P3 9 (k1 s0 L3 d0) | 6/shield P2 16 (k0 s5 L3 d0) | 0/shield P1 30 (k0 s12 L3 d0) | 7/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 14 | -48.25 |
| 1 | 6 net 6 free | shield | P2 | 16 | 0 | 5 | 3 | 0 | 0 | 1 | True | 4 | 3.50 |
| 2 | 0 net 0 locked | shield | P1 | 30 | 0 | 12 | 3 | 0 | 0 | 2 | True | 2 | 70.75 |
| 3 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 19 | -90.81 |

Highlights:
- t243 star bot 0 (seat 2)
- t255 star bot 0 (seat 2)
- t290 star bot 0 (seat 2)
- t349 star bot 6 (seat 1)
- t427 star bot 0 (seat 2)
- t450 star bot 0 (seat 2)
- t571 star bot 0 (seat 2)
- t593 star bot 6 (seat 1)
- t1019 died bot 7 (seat 3) lives left 2
- t1019 kill bot 2 (seat 0) → bot 7 (seat 3)
- later star pickups omitted (kept the first 8)
