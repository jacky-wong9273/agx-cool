# Round 8040 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.827e-04. entropy 0.0028.

Partition: 6 0 4 3 / 2 1 7 5

PPO: 0:-0.066 1:-0.111 2:-0.068 3:0.084 4:0.015 5:-0.052 6:-0.481 7:-0.018

Reward terms, mean per network seat: dense +2.50, taken_out -10.82, place -12.50, idle -4.75, star_denied -0.94, total -26.51, idle windows 9.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 822959123  ended tick 1200

6/shield P1 24 (k2 s7 L2 d1) | 0/shield P2 15 (k1 s3 L3 d0) | 4/shield P3 4 (k0 s0 L2 d1) | 3/cloak P4 4 (k0 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 24 | 2 | 7 | 2 | 1 | 0 | 1 | True | 2 | 30.86 |
| 1 | 0 net 0 locked | shield | P2 | 15 | 1 | 3 | 3 | 0 | 0 | 2 | True | 3 | 5.25 |
| 2 | 4 net 4 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 18 | -88.24 |
| 3 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 4 | -84.44 |

Highlights:
- t250 star bot 6 (seat 0)
- t305 star bot 6 (seat 0)
- t353 star bot 6 (seat 0)
- t402 star bot 6 (seat 0)
- t450 star bot 6 (seat 0)
- t516 star bot 6 (seat 0)
- t552 star bot 6 (seat 0)
- t658 died bot 6 (seat 0) lives left 2
- t658 kill bot 0 (seat 1) → bot 6 (seat 0)
- t814 died bot 3 (seat 3) lives left 2
- t814 kill bot 6 (seat 0) → bot 3 (seat 3)
- t865 died bot 4 (seat 2) lives left 2
- t865 kill bot 6 (seat 0) → bot 4 (seat 2)
- t939 star bot 0 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 367357814  ended tick 1200

2/pierce P1 6 (k0 s0 L3 d0) | 1/boost P2 6 (k0 s0 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0) | 5/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -23.00 |
| 1 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -24.50 |
| 2 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 2 | -14.00 |
| 3 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 3 | -14.00 |

Highlights: none recorded.
