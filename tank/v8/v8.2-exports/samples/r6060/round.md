# Round 6060 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.030e-04. entropy 0.0045.

Partition: 6 7 2 4 / 0 1 5 3

PPO: 0:0.035 1:-0.031 2:-0.083 3:0.035 4:0.073 5:-0.091 6:-0.512 7:0.048

Reward terms, mean per network seat: dense +3.12, taken_out -25.87, place -12.50, idle -5.31, star_denied -0.84, total -41.40, idle windows 10.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 581885323  ended tick 1200

6/shield P1 10 (k2 s0 L2 d1) | 7/shield P2 9 (k1 s0 L3 d0) | 2/pierce P3 7 (k1 s0 L2 d1) | 4/shield P4 0 (k0 s0 L0 d3)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 6 | 44.11 |
| 1 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 12 | -3.50 |
| 2 | 2 net 2 locked | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 16 | -58.53 |
| 3 | 4 net 4 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | False | 10 | -183.11 |

Highlights:
- t226 died bot 4 (seat 3) lives left 2
- t226 kill bot 7 (seat 1) → bot 4 (seat 3)
- t467 died bot 4 (seat 3) lives left 1
- t467 kill bot 6 (seat 0) → bot 4 (seat 3)
- t834 died bot 4 (seat 3) lives left 0 (own_bomb)
- t1060 died bot 2 (seat 2) lives left 2
- t1060 kill bot 6 (seat 0) → bot 2 (seat 2)
- t1118 died bot 6 (seat 0) lives left 2
- t1118 kill bot 2 (seat 2) → bot 6 (seat 0)

## Match 2  seed 800922166  ended tick 1200

0/shield P2 15 (k1 s4 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0) | 5/shield P4 5 (k1 s0 L1 d2) | 3/cloak P1 19 (k1 s5 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 15 | 1 | 4 | 2 | 1 | 0 | 0 | False | 2 | 7.25 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -53.75 |
| 2 | 5 net 5 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 2 | True | 7 | -140.18 |
| 3 | 3 net 3 locked | cloak | P1 | 19 | 1 | 5 | 3 | 0 | 0 | 1 | True | 9 | 56.50 |

Highlights:
- t241 star bot 0 (seat 0)
- t332 star bot 0 (seat 0)
- t358 star bot 0 (seat 0)
- t528 died bot 5 (seat 2) lives left 2
- t528 kill bot 0 (seat 0) → bot 5 (seat 2)
- t607 star bot 3 (seat 3)
- t643 died bot 5 (seat 2) lives left 1
- t643 kill bot 3 (seat 3) → bot 5 (seat 2)
- t670 star bot 3 (seat 3)
- t709 star bot 3 (seat 3)
- t841 star bot 3 (seat 3)
- t851 star bot 3 (seat 3)
- t1200 died bot 0 (seat 0) lives left 2
- t1200 kill bot 5 (seat 2) → bot 0 (seat 0)
- later star pickups omitted (kept the first 8)
