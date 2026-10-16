# Round 4320 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.455e-04. entropy 0.0061.

Partition: 7 3 1 5 / 2 0 6 4

PPO: 0:-0.059 1:0.006 2:0.055 3:-0.035 4:0.015 5:0.206 6:-0.037 7:-0.051

Reward terms, mean per network seat: dense +4.06, taken_out -16.05, place -12.50, idle -4.38, star_denied -1.41, total -30.27, idle windows 8.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 643885220  ended tick 1200

7/shield P3 9 (k1 s0 L3 d0) | 3/cloak P1 34 (k0 s14 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1) | 5/shield P2 9 (k1 s1 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 17 | -49.25 |
| 1 | 3 net 3 locked | cloak | P1 | 34 | 0 | 14 | 3 | 0 | 0 | 1 | True | 3 | 75.25 |
| 2 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 16 | -119.19 |
| 3 | 5 net 5 free | shield | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 2 | True | 5 | -46.92 |

Highlights:
- t208 star bot 3 (seat 1)
- t251 died bot 1 (seat 2) lives left 2
- t251 kill bot 5 (seat 3) → bot 1 (seat 2)
- t252 star bot 3 (seat 1)
- t327 star bot 3 (seat 1)
- t366 died bot 5 (seat 3) lives left 2
- t366 kill bot 7 (seat 0) → bot 5 (seat 3)
- t599 star bot 3 (seat 1)
- t600 star bot 3 (seat 1)
- t652 star bot 3 (seat 1)
- t665 star bot 3 (seat 1)
- t700 star bot 3 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 1015551177  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 0/shield P2 7 (k1 s0 L2 d1) | 6/shield P1 9 (k1 s0 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 5 | -43.50 |
| 1 | 0 net 0 locked | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 3 | -26.04 |
| 2 | 6 net 6 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 17 | 44.00 |
| 3 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 4 | -76.52 |

Highlights:
- t841 died bot 0 (seat 1) lives left 2
- t841 kill bot 6 (seat 2) → bot 0 (seat 1)
- t1047 died bot 4 (seat 3) lives left 2
- t1047 kill bot 0 (seat 1) → bot 4 (seat 3)
