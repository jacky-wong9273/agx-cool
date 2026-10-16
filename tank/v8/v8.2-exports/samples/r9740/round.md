# Round 9740 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.015e-04. entropy 0.0012.

Partition: 1 4 0 3 / 6 2 7 5

PPO: 0:-0.008 1:-0.040 2:-0.004 3:-0.051 4:0.029 5:0.094 6:3.620 7:0.015

Reward terms, mean per network seat: dense +7.94, taken_out -32.61, place -12.50, idle -4.38, star_denied -2.59, total -44.14, idle windows 8.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 356855296  ended tick 1200

1/boost P4 4 (k0 s0 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 0/shield P1 33 (k1 s12 L3 d0) | 3/cloak P2 22 (k0 s8 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 20 | -123.07 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 22 | -56.50 |
| 2 | 0 net 0 locked | shield | P1 | 33 | 1 | 12 | 3 | 0 | 0 | 1 | True | 1 | 73.00 |
| 3 | 3 net 3 locked | cloak | P2 | 22 | 0 | 8 | 3 | 0 | 0 | 2 | True | 3 | 11.00 |

Highlights:
- t225 star bot 0 (seat 2)
- t236 star bot 3 (seat 3)
- t244 died bot 1 (seat 0) lives left 2
- t244 kill bot 0 (seat 2) → bot 1 (seat 0)
- t250 star bot 3 (seat 3)
- t268 star bot 3 (seat 3)
- t380 star bot 0 (seat 2)
- t423 star bot 0 (seat 2)
- t439 star bot 3 (seat 3)
- t495 star bot 0 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 114708258  ended tick 1200

6/shield P3 8 (k2 s1 L0 d3) | 2/pierce P4 4 (k0 s0 L2 d1) | 7/shield P2 11 (k1 s1 L3 d0) | 5/shield P1 25 (k3 s7 L1 d2)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P3 | 8 | 2 | 1 | 0 | 3 | 0 | 0 | False | 1 | -164.11 |
| 1 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 18 | -81.38 |
| 2 | 7 net 7 free | shield | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 4 | 0.00 |
| 3 | 5 net 5 free | shield | P1 | 25 | 3 | 7 | 1 | 2 | 0 | 1 | True | 1 | -12.06 |

Highlights:
- t119 died bot 6 (seat 0) lives left 2
- t119 kill bot 5 (seat 3) → bot 6 (seat 0)
- t367 star bot 5 (seat 3)
- t372 died bot 6 (seat 0) lives left 1
- t372 kill bot 5 (seat 3) → bot 6 (seat 0)
- t400 star bot 5 (seat 3)
- t412 star bot 5 (seat 3)
- t444 died bot 5 (seat 3) lives left 2
- t444 kill bot 6 (seat 0) → bot 5 (seat 3)
- t532 star bot 7 (seat 2)
- t538 died bot 5 (seat 3) lives left 1
- t538 kill bot 6 (seat 0) → bot 5 (seat 3)
- t550 star bot 6 (seat 0)
- t654 died bot 6 (seat 0) lives left 0
- t654 kill bot 5 (seat 3) → bot 6 (seat 0)
- t888 star bot 5 (seat 3)
- t911 star bot 5 (seat 3)
- t933 star bot 5 (seat 3)
- t1103 died bot 2 (seat 1) lives left 2
- t1103 kill bot 7 (seat 2) → bot 2 (seat 1)
- later star pickups omitted (kept the first 8)
