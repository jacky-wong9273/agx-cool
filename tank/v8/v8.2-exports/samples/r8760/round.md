# Round 8760 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.337e-04. entropy 0.0021.

Partition: 2 1 7 5 / 6 4 3 0

PPO: 0:0.103 1:0.088 2:0.017 3:0.091 4:-0.147 5:0.021 6:-0.119 7:-0.043

Reward terms, mean per network seat: dense +5.88, taken_out -37.76, place -12.50, idle -3.06, star_denied -1.62, total -49.07, idle windows 6.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 590500363  ended tick 1200

2/pierce P3 7 (k1 s0 L2 d1) | 1/boost P1 16 (k2 s2 L3 d0) | 7/shield P2 9 (k1 s0 L3 d0) | 5/shield P4 0 (k0 s0 L0 d3)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 13 | -87.11 |
| 1 | 1 net 1 locked | boost | P1 | 16 | 2 | 2 | 3 | 0 | 0 | 1 | True | 13 | 52.50 |
| 2 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 4 | -0.50 |
| 3 | 5 net 5 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 1 | -184.26 |

Highlights:
- t191 star bot 1 (seat 1)
- t220 star bot 1 (seat 1)
- t394 died bot 5 (seat 3) lives left 2
- t394 kill bot 1 (seat 1) → bot 5 (seat 3)
- t437 died bot 2 (seat 0) lives left 2
- t437 kill bot 7 (seat 2) → bot 2 (seat 0)
- t491 died bot 5 (seat 3) lives left 1
- t491 kill bot 1 (seat 1) → bot 5 (seat 3)
- t617 died bot 5 (seat 3) lives left 0
- t617 kill bot 2 (seat 0) → bot 5 (seat 3)

## Match 2  seed 443961003  ended tick 1200

6/shield P2 13 (k3 s0 L2 d1) | 4/shield P3 9 (k1 s0 L3 d0) | 3/cloak P4 7 (k1 s2 L0 d3) | 0/shield P1 33 (k1 s14 L1 d2)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 13 | 3 | 0 | 2 | 1 | 0 | 1 | True | 4 | -18.43 |
| 1 | 4 net 4 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 9 | -45.50 |
| 2 | 3 net 3 locked | cloak | P4 | 7 | 1 | 2 | 0 | 3 | 0 | 0 | False | 1 | -150.34 |
| 3 | 0 net 0 locked | shield | P1 | 33 | 1 | 14 | 1 | 2 | 0 | 0 | False | 4 | 41.09 |

Highlights:
- t279 star bot 3 (seat 2)
- t309 died bot 3 (seat 2) lives left 2
- t309 kill bot 0 (seat 3) → bot 3 (seat 2)
- t397 star bot 0 (seat 3)
- t400 star bot 0 (seat 3)
- t447 star bot 0 (seat 3)
- t450 star bot 0 (seat 3)
- t565 star bot 3 (seat 2)
- t683 died bot 3 (seat 2) lives left 1
- t683 kill bot 6 (seat 0) → bot 3 (seat 2)
- t684 star bot 0 (seat 3)
- t696 star bot 0 (seat 3)
- t731 died bot 0 (seat 3) lives left 2
- t731 kill bot 4 (seat 1) → bot 0 (seat 3)
- t962 died bot 6 (seat 0) lives left 2
- t962 kill bot 3 (seat 2) → bot 6 (seat 0)
- t1077 died bot 3 (seat 2) lives left 0
- t1077 kill bot 6 (seat 0) → bot 3 (seat 2)
- t1173 died bot 0 (seat 3) lives left 1
- t1173 kill bot 6 (seat 0) → bot 0 (seat 3)
- later star pickups omitted (kept the first 8)
