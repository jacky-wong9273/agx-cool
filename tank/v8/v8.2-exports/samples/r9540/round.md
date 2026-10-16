# Round 9540 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.047e-04. entropy 0.0014.

Partition: 7 1 0 4 / 5 6 3 2

PPO: 0:-0.041 1:-0.114 2:-0.058 3:-0.039 4:0.057 5:-0.443 6:-0.092 7:-0.008

Reward terms, mean per network seat: dense +8.75, taken_out -21.46, place -12.50, idle -4.00, star_denied -3.19, total -32.40, idle windows 8.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 98791010  ended tick 1200

7/shield P4 6 (k0 s0 L3 d0) | 1/boost P3 8 (k0 s2 L2 d1) | 0/shield P1 41 (k1 s16 L3 d0) | 4/shield P2 9 (k1 s1 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 10 | -70.25 |
| 1 | 1 net 1 locked | boost | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 12 | -95.85 |
| 2 | 0 net 0 locked | shield | P1 | 41 | 1 | 16 | 3 | 0 | 0 | 1 | True | 0 | 83.25 |
| 3 | 4 net 4 free | shield | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 13 | -50.43 |

Highlights:
- t75 star bot 4 (seat 3)
- t189 died bot 1 (seat 1) lives left 2
- t189 kill bot 4 (seat 3) → bot 1 (seat 1)
- t263 star bot 0 (seat 2)
- t355 star bot 0 (seat 2)
- t406 died bot 4 (seat 3) lives left 2
- t406 kill bot 0 (seat 2) → bot 4 (seat 3)
- t430 star bot 0 (seat 2)
- t452 star bot 0 (seat 2)
- t500 star bot 0 (seat 2)
- t511 star bot 0 (seat 2)
- t557 star bot 1 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 845973900  ended tick 1200

5/shield P1 27 (k1 s9 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0) | 3/cloak P2 17 (k1 s6 L1 d2) | 2/pierce P3 7 (k1 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 27 | 1 | 9 | 3 | 0 | 0 | 3 | True | 4 | 67.50 |
| 1 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 5 | -67.25 |
| 2 | 3 net 3 locked | cloak | P2 | 17 | 1 | 6 | 1 | 2 | 0 | 1 | True | 2 | -39.69 |
| 3 | 2 net 2 locked | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 18 | -86.49 |

Highlights:
- t514 star bot 5 (seat 0)
- t528 star bot 5 (seat 0)
- t555 star bot 5 (seat 0)
- t602 died bot 3 (seat 2) lives left 2
- t602 kill bot 2 (seat 3) → bot 3 (seat 2)
- t610 star bot 5 (seat 0)
- t649 died bot 2 (seat 3) lives left 2
- t649 kill bot 3 (seat 2) → bot 2 (seat 3)
- t683 star bot 5 (seat 0)
- t710 star bot 5 (seat 0)
- t765 star bot 5 (seat 0)
- t838 star bot 3 (seat 2)
- t1074 died bot 3 (seat 2) lives left 1
- t1074 kill bot 5 (seat 0) → bot 3 (seat 2)
- later star pickups omitted (kept the first 8)
