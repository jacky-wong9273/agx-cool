# Round 8700 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.370e-04. entropy 0.0022.

Partition: 2 5 7 1 / 0 4 3 6

PPO: 0:-0.066 1:0.104 2:0.008 3:-0.014 4:0.041 5:0.143 6:-0.064 7:-0.289

Reward terms, mean per network seat: dense +4.75, taken_out -42.38, place -12.50, idle -2.50, star_denied -1.12, total -53.76, idle windows 5.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 604552497  ended tick 1200

2/pierce P3 3 (k1 s0 L0 d3) | 5/shield P2 15 (k3 s0 L3 d0) | 7/shield P1 17 (k3 s2 L2 d1) | 1/boost P4 0 (k0 s0 L0 d3)

m1 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 3 | 1 | 0 | 0 | 3 | 0 | 0 | False | 5 | -129.97 |
| 1 | 5 net 5 free | shield | P2 | 15 | 3 | 0 | 3 | 0 | 0 | 1 | True | 7 | 4.00 |
| 2 | 7 net 7 free | shield | P1 | 17 | 3 | 2 | 2 | 1 | 0 | 2 | True | 1 | 32.46 |
| 3 | 1 net 1 locked | boost | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 9 | -161.87 |

Highlights:
- t134 star bot 7 (seat 2)
- t178 star bot 7 (seat 2)
- t397 died bot 2 (seat 0) lives left 2
- t397 kill bot 7 (seat 2) → bot 2 (seat 0)
- t612 died bot 1 (seat 3) lives left 2
- t612 kill bot 5 (seat 1) → bot 1 (seat 3)
- t734 died bot 1 (seat 3) lives left 1
- t734 kill bot 5 (seat 1) → bot 1 (seat 3)
- t802 died bot 2 (seat 0) lives left 1
- t802 kill bot 7 (seat 2) → bot 2 (seat 0)
- t802 died bot 7 (seat 2) lives left 2
- t802 kill bot 5 (seat 1) → bot 7 (seat 2)
- t860 died bot 1 (seat 3) lives left 0
- t860 kill bot 2 (seat 0) → bot 1 (seat 3)
- t1023 died bot 2 (seat 0) lives left 0
- t1023 kill bot 7 (seat 2) → bot 2 (seat 0)

## Match 2  seed 64497932  ended tick 1200

0/shield P3 10 (k2 s1 L1 d2) | 4/shield P4 9 (k1 s0 L3 d0) | 3/cloak P1 18 (k0 s7 L2 d1) | 6/shield P2 12 (k2 s2 L1 d2)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 10 | 2 | 1 | 1 | 2 | 0 | 2 | True | 1 | -103.78 |
| 1 | 4 net 4 free | shield | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 13 | -67.00 |
| 2 | 3 net 3 locked | cloak | P1 | 18 | 0 | 7 | 2 | 1 | 0 | 2 | True | 1 | 43.47 |
| 3 | 6 net 6 free | shield | P2 | 12 | 2 | 2 | 1 | 2 | 0 | 3 | True | 3 | -47.37 |

Highlights:
- t247 star bot 3 (seat 2)
- t250 star bot 3 (seat 2)
- t327 star bot 3 (seat 2)
- t363 died bot 6 (seat 3) lives left 2
- t363 kill bot 0 (seat 0) → bot 6 (seat 3)
- t490 star bot 6 (seat 3)
- t494 star bot 3 (seat 2)
- t504 star bot 6 (seat 3)
- t547 died bot 0 (seat 0) lives left 2
- t547 kill bot 6 (seat 3) → bot 0 (seat 0)
- t581 star bot 3 (seat 2)
- t630 star bot 3 (seat 2)
- t819 died bot 0 (seat 0) lives left 1
- t819 kill bot 6 (seat 3) → bot 0 (seat 0)
- t987 died bot 3 (seat 2) lives left 2
- t987 kill bot 0 (seat 0) → bot 3 (seat 2)
- t1124 died bot 6 (seat 3) lives left 1
- t1124 kill bot 4 (seat 1) → bot 6 (seat 3)
- later star pickups omitted (kept the first 8)
