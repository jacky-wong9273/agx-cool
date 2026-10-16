# Round 9240 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.128e-04. entropy 0.0017.

Partition: 1 3 0 7 / 4 6 2 5

PPO: 0:-0.186 1:0.013 2:0.012 3:-0.019 4:-0.294 5:-0.044 6:0.088 7:-0.231

Reward terms, mean per network seat: dense +6.00, taken_out -5.25, place -12.50, idle -7.38, star_denied -2.16, total -21.28, idle windows 14.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 68094736  ended tick 1200

1/boost P4 6 (k0 s0 L3 d0) | 3/cloak P3 7 (k1 s0 L2 d1) | 0/shield P1 26 (k0 s11 L2 d1) | 7/shield P2 9 (k1 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -74.75 |
| 1 | 3 net 3 locked | cloak | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 9 | -80.26 |
| 2 | 0 net 0 locked | shield | P1 | 26 | 0 | 11 | 2 | 1 | 0 | 3 | True | 0 | 65.73 |
| 3 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 14 | -7.75 |

Highlights:
- t152 star bot 0 (seat 2)
- t173 star bot 0 (seat 2)
- t183 star bot 0 (seat 2)
- t330 star bot 0 (seat 2)
- t350 star bot 0 (seat 2)
- t655 died bot 3 (seat 1) lives left 2
- t655 kill bot 7 (seat 3) → bot 3 (seat 1)
- t681 star bot 0 (seat 2)
- t715 star bot 0 (seat 2)
- t923 star bot 0 (seat 2)
- t1154 died bot 0 (seat 2) lives left 2
- t1154 kill bot 3 (seat 1) → bot 0 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 314370002  ended tick 1200

4/shield P2 9 (k1 s0 L3 d0) | 6/shield P1 28 (k0 s12 L2 d1) | 2/pierce P3 6 (k0 s0 L3 d0) | 5/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 22 | -12.00 |
| 1 | 6 net 6 free | shield | P1 | 28 | 0 | 12 | 2 | 1 | 0 | 3 | True | 3 | 67.81 |
| 2 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -64.50 |
| 3 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -64.50 |

Highlights:
- t208 star bot 6 (seat 1)
- t427 star bot 6 (seat 1)
- t459 star bot 6 (seat 1)
- t503 star bot 6 (seat 1)
- t535 star bot 6 (seat 1)
- t623 star bot 6 (seat 1)
- t650 star bot 6 (seat 1)
- t670 star bot 6 (seat 1)
- t1166 died bot 6 (seat 1) lives left 2
- t1166 kill bot 4 (seat 0) → bot 6 (seat 1)
- later star pickups omitted (kept the first 8)
