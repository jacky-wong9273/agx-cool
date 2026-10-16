# Round 1160 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.705e-04. entropy 0.0090.

Partition: 4 0 1 2 / 5 3 6 7

PPO: 0:0.047 1:-0.124 2:-0.089 3:-0.060 4:-0.375 5:0.089 6:0.209 7:-0.591

Reward terms, mean per network seat: dense +3.56, taken_out -18.92, place -12.50, idle -4.75, star_denied -1.12, total -33.74, idle windows 9.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 822846894  ended tick 1200

4/shield P1 17 (k1 s4 L3 d0) | 0/shield P2 15 (k3 s0 L3 d0) | 1/boost P3 6 (k0 s1 L2 d1) | 2/pierce P4 0 (k0 s0 L0 d3)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 3 | True | 3 | 59.25 |
| 1 | 0 net 0 locked | shield | P2 | 15 | 3 | 0 | 3 | 0 | 0 | 2 | True | 11 | 1.75 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 4 | -85.01 |
| 3 | 2 net 2 locked | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 14 | -145.25 |

Highlights:
- t395 died bot 2 (seat 3) lives left 2
- t395 kill bot 0 (seat 1) → bot 2 (seat 3)
- t403 died bot 1 (seat 2) lives left 2
- t403 kill bot 4 (seat 0) → bot 1 (seat 2)
- t484 star bot 1 (seat 2)
- t733 star bot 4 (seat 0)
- t774 star bot 4 (seat 0)
- t809 star bot 4 (seat 0)
- t857 star bot 4 (seat 0)
- t955 died bot 2 (seat 3) lives left 1
- t955 kill bot 0 (seat 1) → bot 2 (seat 3)
- t1081 died bot 2 (seat 3) lives left 0
- t1081 kill bot 0 (seat 1) → bot 2 (seat 3)

## Match 2  seed 1022206150  ended tick 1200

5/shield P3 6 (k0 s0 L3 d0) | 3/cloak P4 6 (k0 s0 L3 d0) | 6/shield P2 6 (k0 s1 L2 d1) | 7/cloak P1 21 (k1 s6 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 7 | -55.75 |
| 1 | 3 net 3 locked | cloak | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -63.25 |
| 2 | 6 net 6 free | shield | P2 | 6 | 0 | 1 | 2 | 1 | 0 | 1 | True | 11 | -43.87 |
| 3 | 7 net 7 free | cloak | P1 | 21 | 1 | 6 | 3 | 0 | 0 | 2 | True | 3 | 62.25 |

Highlights:
- t97 star bot 7 (seat 3)
- t306 star bot 6 (seat 2)
- t441 star bot 7 (seat 3)
- t490 star bot 7 (seat 3)
- t534 star bot 7 (seat 3)
- t550 star bot 7 (seat 3)
- t605 died bot 6 (seat 2) lives left 2
- t605 kill bot 7 (seat 3) → bot 6 (seat 2)
- t641 star bot 7 (seat 3)
