# Round 9560 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.043e-04. entropy 0.0014.

Partition: 7 6 4 1 / 2 5 3 0

PPO: 0:0.021 1:-0.073 2:0.059 3:0.016 4:-0.077 5:-0.002 6:-0.013 7:-0.431

Reward terms, mean per network seat: dense +5.12, taken_out -30.74, place -12.50, idle -4.06, star_denied -1.44, total -43.62, idle windows 8.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 497152600  ended tick 1200

7/shield P1 17 (k1 s4 L3 d0) | 6/shield P2 6 (k0 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 3 | True | 2 | 59.50 |
| 1 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 15 | -28.50 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 9 | -26.00 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 23 | -121.68 |

Highlights:
- t156 died bot 1 (seat 3) lives left 2
- t156 kill bot 7 (seat 0) → bot 1 (seat 3)
- t290 star bot 7 (seat 0)
- t303 star bot 7 (seat 0)
- t998 star bot 7 (seat 0)
- t1000 star bot 7 (seat 0)

## Match 2  seed 245278414  ended tick 1200

2/pierce P4 2 (k0 s0 L1 d2) | 5/shield P1 26 (k4 s6 L1 d2) | 3/cloak P2 14 (k2 s1 L3 d0) | 0/shield P3 13 (k1 s5 L0 d3)

m2 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 1 | True | 7 | -115.51 |
| 1 | 5 net 5 free | shield | P1 | 26 | 4 | 6 | 1 | 2 | 0 | 3 | True | 4 | 0.75 |
| 2 | 3 net 3 locked | cloak | P2 | 14 | 2 | 1 | 3 | 0 | 0 | 1 | True | 4 | 2.25 |
| 3 | 0 net 0 locked | shield | P3 | 13 | 1 | 5 | 0 | 3 | 0 | 0 | False | 1 | -119.75 |

Highlights:
- t277 star bot 0 (seat 3)
- t334 died bot 5 (seat 1) lives left 2
- t334 kill bot 3 (seat 2) → bot 5 (seat 1)
- t448 died bot 0 (seat 3) lives left 2
- t448 kill bot 5 (seat 1) → bot 0 (seat 3)
- t598 star bot 5 (seat 1)
- t600 star bot 5 (seat 1)
- t630 star bot 0 (seat 3)
- t682 died bot 2 (seat 0) lives left 2
- t682 kill bot 5 (seat 1) → bot 2 (seat 0)
- t728 star bot 0 (seat 3)
- t729 star bot 3 (seat 2)
- t755 star bot 5 (seat 1)
- t788 died bot 0 (seat 3) lives left 1
- t788 kill bot 5 (seat 1) → bot 0 (seat 3)
- t850 star bot 5 (seat 1)
- t903 died bot 5 (seat 1) lives left 1
- t903 kill bot 0 (seat 3) → bot 5 (seat 1)
- t999 died bot 0 (seat 3) lives left 0
- t999 kill bot 5 (seat 1) → bot 0 (seat 3)
- t1066 died bot 2 (seat 0) lives left 1
- t1066 kill bot 3 (seat 2) → bot 2 (seat 0)
- later star pickups omitted (kept the first 8)
