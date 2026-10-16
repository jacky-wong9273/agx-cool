# Round 8320 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.612e-04. entropy 0.0025.

Partition: 3 5 7 0 / 6 2 1 4

PPO: 0:0.050 1:0.035 2:-0.079 3:0.074 4:-0.052 5:-0.132 6:-0.041 7:0.123

Reward terms, mean per network seat: dense +5.75, taken_out -38.53, place -12.50, idle -4.19, star_denied -1.41, total -50.88, idle windows 8.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 98910774  ended tick 1200

3/cloak P3 10 (k0 s5 L0 d3) | 5/shield P1 28 (k2 s10 L1 d2) | 7/shield P4 9 (k1 s0 L3 d0) | 0/shield P2 13 (k3 s0 L2 d1)

m1 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 10 | 0 | 5 | 0 | 3 | 0 | 0 | False | 3 | -119.63 |
| 1 | 5 net 5 free | shield | P1 | 28 | 2 | 10 | 1 | 2 | 0 | 2 | True | 2 | 15.09 |
| 2 | 7 net 7 free | shield | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 7 | -64.75 |
| 3 | 0 net 0 locked | shield | P2 | 13 | 3 | 0 | 2 | 1 | 0 | 3 | True | 4 | -29.67 |

Highlights:
- t117 star bot 3 (seat 0)
- t307 star bot 5 (seat 1)
- t356 died bot 5 (seat 1) lives left 2
- t356 kill bot 0 (seat 3) → bot 5 (seat 1)
- t413 star bot 3 (seat 0)
- t467 died bot 3 (seat 0) lives left 2
- t467 kill bot 5 (seat 1) → bot 3 (seat 0)
- t493 star bot 5 (seat 1)
- t571 star bot 3 (seat 0)
- t621 star bot 5 (seat 1)
- t653 died bot 3 (seat 0) lives left 1
- t653 kill bot 0 (seat 3) → bot 3 (seat 0)
- t661 star bot 5 (seat 1)
- t705 star bot 5 (seat 1)
- t741 died bot 0 (seat 3) lives left 2
- t741 kill bot 7 (seat 2) → bot 0 (seat 3)
- t1067 died bot 5 (seat 1) lives left 1
- t1067 kill bot 0 (seat 3) → bot 5 (seat 1)
- t1137 died bot 3 (seat 0) lives left 0
- t1137 kill bot 5 (seat 1) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 729301780  ended tick 1200

6/shield P3 6 (k2 s0 L0 d3) | 2/pierce P4 6 (k0 s0 L3 d0) | 1/boost P2 9 (k1 s0 L3 d0) | 4/shield P1 9 (k3 s0 L0 d3)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 0 | False | 3 | -113.16 |
| 1 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 19 | -70.00 |
| 2 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 18 | -6.00 |
| 3 | 4 net 4 free | shield | P1 | 9 | 3 | 0 | 0 | 3 | 0 | 0 | False | 11 | -18.88 |

Highlights:
- t417 died bot 4 (seat 3) lives left 2
- t417 kill bot 6 (seat 0) → bot 4 (seat 3)
- t422 died bot 6 (seat 0) lives left 2
- t422 kill bot 4 (seat 3) → bot 6 (seat 0)
- t798 died bot 6 (seat 0) lives left 1
- t798 kill bot 4 (seat 3) → bot 6 (seat 0)
- t894 died bot 4 (seat 3) lives left 1
- t894 kill bot 1 (seat 2) → bot 4 (seat 3)
- t1169 died bot 6 (seat 0) lives left 0
- t1169 kill bot 4 (seat 3) → bot 6 (seat 0)
- t1172 died bot 4 (seat 3) lives left 0
- t1172 kill bot 6 (seat 0) → bot 4 (seat 3)
