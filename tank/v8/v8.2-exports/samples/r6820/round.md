# Round 6820 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.065e-04. entropy 0.0039.

Partition: 2 7 0 4 / 6 1 3 5

PPO: 0:-0.052 1:0.040 2:0.010 3:0.036 4:-0.088 5:0.139 6:-0.442 7:-0.161

Reward terms, mean per network seat: dense +5.44, taken_out -19.96, place -12.50, idle -3.44, star_denied -1.97, total -32.42, idle windows 6.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 319454275  ended tick 1200

2/pierce P4 4 (k0 s0 L2 d1) | 7/shield P1 20 (k2 s5 L2 d1) | 0/shield P2 19 (k1 s6 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 5 | -103.17 |
| 1 | 7 net 7 free | shield | P1 | 20 | 2 | 5 | 2 | 1 | 0 | 2 | True | 1 | 45.47 |
| 2 | 0 net 0 locked | shield | P2 | 19 | 1 | 6 | 2 | 1 | 0 | 2 | True | 1 | -37.97 |
| 3 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 7 | -47.25 |

Highlights:
- t91 died bot 0 (seat 2) lives left 2
- t91 kill bot 7 (seat 1) → bot 0 (seat 2)
- t209 star bot 0 (seat 2)
- t267 star bot 0 (seat 2)
- t400 star bot 7 (seat 1)
- t532 star bot 0 (seat 2)
- t631 died bot 2 (seat 0) lives left 2
- t631 kill bot 7 (seat 1) → bot 2 (seat 0)
- t724 star bot 7 (seat 1)
- t756 star bot 7 (seat 1)
- t800 star bot 7 (seat 1)
- t922 star bot 0 (seat 2)
- t998 died bot 7 (seat 1) lives left 2
- t998 kill bot 0 (seat 2) → bot 7 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 283028415  ended tick 1200

6/shield P1 22 (k2 s5 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 3/cloak P2 12 (k0 s5 L1 d2) | 5/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 22 | 2 | 5 | 3 | 0 | 0 | 1 | True | 3 | 62.25 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -63.50 |
| 2 | 3 net 3 locked | cloak | P2 | 12 | 0 | 5 | 1 | 2 | 0 | 1 | True | 1 | -54.72 |
| 3 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -60.50 |

Highlights:
- t131 star bot 3 (seat 2)
- t337 star bot 6 (seat 0)
- t350 star bot 6 (seat 0)
- t402 star bot 6 (seat 0)
- t542 died bot 3 (seat 2) lives left 2
- t542 kill bot 6 (seat 0) → bot 3 (seat 2)
- t693 star bot 3 (seat 2)
- t704 star bot 3 (seat 2)
- t774 star bot 6 (seat 0)
- t938 died bot 3 (seat 2) lives left 1
- t938 kill bot 6 (seat 0) → bot 3 (seat 2)
- t1057 star bot 6 (seat 0)
- later star pickups omitted (kept the first 8)
