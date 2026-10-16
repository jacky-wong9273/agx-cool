# Round 5560 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.713e-04. entropy 0.0050.

Partition: 4 0 1 2 / 5 7 3 6

PPO: 0:-0.198 1:-0.162 2:0.024 3:0.045 4:-0.468 5:-0.002 6:0.094 7:2.567

Reward terms, mean per network seat: dense +6.06, taken_out -49.03, place -12.50, idle -2.69, star_denied -1.59, total -59.75, idle windows 5.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 817357435  ended tick 1200

4/shield P1 13 (k3 s0 L2 d1) | 0/shield P2 12 (k0 s5 L1 d2) | 1/boost P3 9 (k1 s2 L1 d2) | 2/pierce P4 7 (k1 s1 L1 d2)

m1 tally  kills=5 deaths=7 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 3 | True | 8 | 39.62 |
| 1 | 0 net 0 locked | shield | P2 | 12 | 0 | 5 | 1 | 2 | 0 | 3 | True | 1 | -37.85 |
| 2 | 1 net 1 locked | boost | P3 | 9 | 1 | 2 | 1 | 2 | 0 | 0 | False | 5 | -83.64 |
| 3 | 2 net 2 locked | pierce | P4 | 7 | 1 | 1 | 1 | 2 | 2 | 3 | True | 3 | -114.96 |

Highlights:
- t149 star bot 2 (seat 3)
- t395 star bot 0 (seat 1)
- t400 star bot 0 (seat 1)
- t432 died bot 1 (seat 2) lives left 2
- t432 kill bot 4 (seat 0) → bot 1 (seat 2)
- t500 star bot 0 (seat 1)
- t524 died bot 2 (seat 3) lives left 2 (own_bomb)
- t587 star bot 1 (seat 2)
- t628 star bot 1 (seat 2)
- t766 died bot 0 (seat 1) lives left 2
- t766 kill bot 4 (seat 0) → bot 0 (seat 1)
- t872 star bot 0 (seat 1)
- t982 star bot 0 (seat 1)
- t1025 died bot 2 (seat 3) lives left 1 (own_bomb)
- t1036 died bot 0 (seat 1) lives left 1
- t1036 kill bot 4 (seat 0) → bot 0 (seat 1)
- t1062 died bot 4 (seat 0) lives left 2
- t1062 kill bot 1 (seat 2) → bot 4 (seat 0)
- t1180 died bot 1 (seat 2) lives left 1
- t1180 kill bot 2 (seat 3) → bot 1 (seat 2)

## Match 2  seed 9149252  ended tick 1200

5/shield P2 18 (k4 s0 L3 d0) | 7/shield P4 0 (k0 s0 L0 d3) | 3/cloak P1 26 (k2 s9 L1 d2) | 6/shield P3 5 (k1 s0 L1 d2)

m2 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 18 | 4 | 0 | 3 | 0 | 0 | 3 | True | 10 | 4.75 |
| 1 | 7 net 7 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 5 | -164.21 |
| 2 | 3 net 3 locked | cloak | P1 | 26 | 2 | 9 | 1 | 2 | 0 | 2 | True | 2 | -1.50 |
| 3 | 6 net 6 free | shield | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 9 | -120.19 |

Highlights:
- t237 died bot 7 (seat 1) lives left 2
- t237 kill bot 3 (seat 2) → bot 7 (seat 1)
- t288 died bot 3 (seat 2) lives left 2
- t288 kill bot 6 (seat 3) → bot 3 (seat 2)
- t305 died bot 6 (seat 3) lives left 2
- t305 kill bot 5 (seat 0) → bot 6 (seat 3)
- t390 star bot 3 (seat 2)
- t431 star bot 3 (seat 2)
- t522 died bot 7 (seat 1) lives left 1
- t522 kill bot 5 (seat 0) → bot 7 (seat 1)
- t621 star bot 3 (seat 2)
- t650 star bot 3 (seat 2)
- t705 star bot 3 (seat 2)
- t790 died bot 6 (seat 3) lives left 1
- t790 kill bot 3 (seat 2) → bot 6 (seat 3)
- t791 star bot 3 (seat 2)
- t845 died bot 3 (seat 2) lives left 1
- t845 kill bot 5 (seat 0) → bot 3 (seat 2)
- t933 star bot 3 (seat 2)
- t946 star bot 3 (seat 2)
- t1091 died bot 7 (seat 1) lives left 0
- t1091 kill bot 5 (seat 0) → bot 7 (seat 1)
- later star pickups omitted (kept the first 8)
