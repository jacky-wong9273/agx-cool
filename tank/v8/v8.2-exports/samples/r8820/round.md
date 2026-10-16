# Round 8820 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.306e-04. entropy 0.0021.

Partition: 4 0 6 3 / 5 2 1 7

PPO: 0:-0.058 1:0.019 2:-0.037 3:0.015 4:0.745 5:0.052 6:0.022 7:0.056

Reward terms, mean per network seat: dense +3.75, taken_out -13.03, place -12.50, idle -5.25, star_denied -1.31, total -28.35, idle windows 10.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 669502725  ended tick 1200

4/shield P4 4 (k0 s0 L2 d1) | 0/shield P1 30 (k2 s9 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 3/cloak P2 14 (k0 s5 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 22 | -118.43 |
| 1 | 0 net 0 locked | shield | P1 | 30 | 2 | 9 | 3 | 0 | 0 | 1 | True | 5 | 68.75 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 12 | -49.50 |
| 3 | 3 net 3 locked | cloak | P2 | 14 | 0 | 5 | 2 | 1 | 0 | 1 | True | 2 | -27.33 |

Highlights:
- t333 star bot 0 (seat 1)
- t406 died bot 4 (seat 0) lives left 2
- t406 kill bot 0 (seat 1) → bot 4 (seat 0)
- t512 star bot 0 (seat 1)
- t534 star bot 0 (seat 1)
- t585 star bot 3 (seat 3)
- t612 star bot 3 (seat 3)
- t726 died bot 3 (seat 3) lives left 2
- t726 kill bot 0 (seat 1) → bot 3 (seat 3)
- t750 star bot 0 (seat 1)
- t819 star bot 0 (seat 1)
- t860 star bot 3 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 448933452  ended tick 1200

5/shield P2 6 (k0 s0 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0) | 1/boost P1 12 (k2 s0 L3 d0) | 7/shield P4 2 (k0 s0 L1 d2)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 1 | -21.50 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -32.00 |
| 2 | 1 net 1 locked | boost | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 17 | 47.50 |
| 3 | 7 net 7 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 1 | -94.25 |

Highlights:
- t960 died bot 7 (seat 3) lives left 2
- t960 kill bot 1 (seat 2) → bot 7 (seat 3)
- t1071 died bot 7 (seat 3) lives left 1
- t1071 kill bot 1 (seat 2) → bot 7 (seat 3)
