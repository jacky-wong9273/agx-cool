# Round 240 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.987e-04. entropy 0.0098.

Partition: 7 2 1 3 / 4 5 0 6

PPO: 0:-0.027 1:-0.073 2:-0.127 3:-0.097 4:0.064 5:0.056 6:-0.147 7:-0.155

Reward terms, mean per network seat: dense +2.19, taken_out -25.44, place -12.50, idle -5.75, star_denied -0.56, total -42.06, idle windows 11.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 21067129  ended tick 1200

7/shield P1 14 (k4 s0 L1 d2) | 2/pierce P2 8 (k2 s0 L1 d2) | 1/boost P3 6 (k0 s0 L3 d0) | 3/cloak P4 2 (k0 s0 L1 d2)

m1 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 14 | 4 | 0 | 1 | 2 | 0 | 3 | True | 3 | 1.53 |
| 1 | 2 net 2 locked | pierce | P2 | 8 | 2 | 0 | 1 | 2 | 0 | 3 | True | 4 | -73.30 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 5 | -43.50 |
| 3 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 19 | -112.78 |

Highlights:
- t370 died bot 7 (seat 0) lives left 2
- t370 kill bot 2 (seat 1) → bot 7 (seat 0)
- t423 died bot 2 (seat 1) lives left 2
- t423 kill bot 7 (seat 0) → bot 2 (seat 1)
- t709 died bot 2 (seat 1) lives left 1
- t709 kill bot 7 (seat 0) → bot 2 (seat 1)
- t711 died bot 3 (seat 3) lives left 2
- t711 kill bot 7 (seat 0) → bot 3 (seat 3)
- t1052 died bot 7 (seat 0) lives left 1
- t1052 kill bot 2 (seat 1) → bot 7 (seat 0)
- t1116 died bot 3 (seat 3) lives left 1
- t1116 kill bot 7 (seat 0) → bot 3 (seat 3)

## Match 2  seed 254101981  ended tick 1200

4/shield P4 4 (k0 s0 L2 d1) | 5/shield P1 18 (k0 s6 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0) | 6/shield P2 9 (k1 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 14 | -104.44 |
| 1 | 5 net 5 free | shield | P1 | 18 | 0 | 6 | 3 | 0 | 0 | 2 | True | 9 | 56.50 |
| 2 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 21 | -53.00 |
| 3 | 6 net 6 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 17 | -7.50 |

Highlights:
- t437 star bot 5 (seat 1)
- t450 star bot 5 (seat 1)
- t514 star bot 5 (seat 1)
- t537 star bot 5 (seat 1)
- t559 star bot 5 (seat 1)
- t604 star bot 5 (seat 1)
- t682 died bot 4 (seat 0) lives left 2
- t682 kill bot 6 (seat 3) → bot 4 (seat 0)
