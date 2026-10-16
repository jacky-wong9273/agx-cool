# Round 9460 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.065e-04. entropy 0.0015.

Partition: 0 1 4 2 / 5 6 7 3

PPO: 0:-0.032 1:0.013 2:0.059 3:0.181 4:-0.117 5:-0.011 6:-0.131 7:0.082

Reward terms, mean per network seat: dense +6.31, taken_out -30.39, place -12.50, idle -3.50, star_denied -2.19, total -42.27, idle windows 7.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 473301339  ended tick 1200

0/shield P1 28 (k0 s12 L2 d1) | 1/boost P2 15 (k1 s4 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 28 | 0 | 12 | 2 | 1 | 0 | 2 | True | 2 | 37.14 |
| 1 | 1 net 1 locked | boost | P2 | 15 | 1 | 4 | 2 | 1 | 1 | 3 | True | 13 | -42.51 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 21 | -65.50 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 10 | -59.50 |

Highlights:
- t214 star bot 0 (seat 0)
- t257 star bot 0 (seat 0)
- t304 star bot 0 (seat 0)
- t369 star bot 0 (seat 0)
- t400 star bot 0 (seat 0)
- t403 died bot 1 (seat 1) lives left 2 (own_bomb)
- t451 star bot 0 (seat 0)
- t696 died bot 0 (seat 0) lives left 2
- t696 kill bot 1 (seat 1) → bot 0 (seat 0)
- t734 star bot 1 (seat 1)
- t747 star bot 1 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 161604404  ended tick 1200

5/shield P3 11 (k1 s2 L2 d1) | 6/shield P2 12 (k2 s0 L3 d0) | 7/shield P1 12 (k2 s1 L2 d1) | 3/cloak P4 10 (k0 s5 L0 d3)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 11 | 1 | 2 | 2 | 1 | 0 | 2 | True | 2 | -57.96 |
| 1 | 6 net 6 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 4 | 0.50 |
| 2 | 7 net 7 free | shield | P1 | 12 | 2 | 1 | 2 | 1 | 0 | 1 | True | 3 | 13.61 |
| 3 | 3 net 3 locked | cloak | P4 | 10 | 0 | 5 | 0 | 3 | 0 | 0 | False | 1 | -163.90 |

Highlights:
- t132 star bot 7 (seat 2)
- t272 star bot 3 (seat 3)
- t412 died bot 3 (seat 3) lives left 2
- t412 kill bot 6 (seat 1) → bot 3 (seat 3)
- t486 died bot 3 (seat 3) lives left 1
- t486 kill bot 7 (seat 2) → bot 3 (seat 3)
- t538 died bot 7 (seat 2) lives left 2
- t538 kill bot 5 (seat 0) → bot 7 (seat 2)
- t618 star bot 3 (seat 3)
- t630 star bot 3 (seat 3)
- t663 star bot 3 (seat 3)
- t704 star bot 3 (seat 3)
- t839 died bot 3 (seat 3) lives left 0
- t839 kill bot 7 (seat 2) → bot 3 (seat 3)
- t890 star bot 5 (seat 0)
- t902 star bot 5 (seat 0)
- t938 died bot 5 (seat 0) lives left 2
- t938 kill bot 6 (seat 1) → bot 5 (seat 0)
