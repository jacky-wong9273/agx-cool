# Round 7740 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.088e-04. entropy 0.0030.

Partition: 2 0 4 3 / 1 6 5 7

PPO: 0:0.014 1:-0.010 2:-0.069 3:-0.003 4:-0.024 5:-0.015 6:0.217 7:0.076

Reward terms, mean per network seat: dense +5.75, taken_out -17.10, place -12.50, idle -3.00, star_denied -1.88, total -28.72, idle windows 6.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 864027640  ended tick 1200

2/pierce P2 16 (k2 s2 L3 d0) | 0/shield P1 22 (k2 s5 L3 d0) | 4/shield P3 12 (k0 s4 L2 d1) | 3/cloak P4 2 (k0 s1 L0 d3)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 16 | 2 | 2 | 3 | 0 | 0 | 1 | True | 12 | 0.50 |
| 1 | 0 net 0 locked | shield | P1 | 22 | 2 | 5 | 3 | 0 | 0 | 2 | True | 3 | 62.25 |
| 2 | 4 net 4 free | shield | P3 | 12 | 0 | 4 | 2 | 1 | 0 | 1 | True | 6 | -64.68 |
| 3 | 3 net 3 locked | cloak | P4 | 2 | 0 | 1 | 0 | 3 | 0 | 0 | False | 10 | -123.39 |

Highlights:
- t176 star bot 2 (seat 0)
- t195 star bot 0 (seat 1)
- t273 star bot 2 (seat 0)
- t319 star bot 0 (seat 1)
- t586 died bot 3 (seat 3) lives left 2
- t586 kill bot 0 (seat 1) → bot 3 (seat 3)
- t676 star bot 3 (seat 3)
- t816 star bot 0 (seat 1)
- t857 died bot 4 (seat 2) lives left 2
- t857 kill bot 2 (seat 0) → bot 4 (seat 2)
- t876 star bot 0 (seat 1)
- t940 star bot 4 (seat 2)
- t1041 died bot 3 (seat 3) lives left 1
- t1041 kill bot 2 (seat 0) → bot 3 (seat 3)
- t1172 died bot 3 (seat 3) lives left 0
- t1172 kill bot 0 (seat 1) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 284378015  ended tick 1200

1/boost P4 4 (k0 s0 L2 d1) | 6/shield P3 8 (k0 s2 L2 d1) | 5/shield P2 15 (k1 s4 L2 d1) | 7/shield P1 16 (k2 s2 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 10 | -90.84 |
| 1 | 6 net 6 free | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 3 | -72.32 |
| 2 | 5 net 5 free | shield | P2 | 15 | 1 | 4 | 2 | 1 | 0 | 3 | True | 3 | 1.70 |
| 3 | 7 net 7 free | shield | P1 | 16 | 2 | 2 | 3 | 0 | 0 | 1 | True | 1 | 57.00 |

Highlights:
- t236 star bot 7 (seat 3)
- t380 star bot 5 (seat 2)
- t442 star bot 5 (seat 2)
- t453 star bot 7 (seat 3)
- t490 star bot 5 (seat 2)
- t520 star bot 5 (seat 2)
- t573 star bot 6 (seat 1)
- t606 star bot 6 (seat 1)
- t732 died bot 6 (seat 1) lives left 2
- t732 kill bot 5 (seat 2) → bot 6 (seat 1)
- t907 died bot 1 (seat 0) lives left 2
- t907 kill bot 7 (seat 3) → bot 1 (seat 0)
- t1148 died bot 5 (seat 2) lives left 2
- t1148 kill bot 7 (seat 3) → bot 5 (seat 2)
