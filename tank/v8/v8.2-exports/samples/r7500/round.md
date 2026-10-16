# Round 7500 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.318e-04. entropy 0.0033.

Partition: 5 6 3 2 / 0 1 7 4

PPO: 0:0.038 1:0.102 2:-0.009 3:-0.027 4:-0.084 5:0.996 6:0.019 7:-0.066

Reward terms, mean per network seat: dense +4.56, taken_out -15.37, place -12.50, idle -3.31, star_denied -1.78, total -28.40, idle windows 6.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 429230630  ended tick 1200

5/shield P3 12 (k0 s4 L2 d1) | 6/shield P2 16 (k2 s2 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1) | 2/pierce P1 23 (k1 s8 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 12 | 0 | 4 | 2 | 1 | 0 | 2 | True | 6 | -78.65 |
| 1 | 6 net 6 free | shield | P2 | 16 | 2 | 2 | 3 | 0 | 0 | 1 | True | 4 | 4.00 |
| 2 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 2 | -86.83 |
| 3 | 2 net 2 locked | pierce | P1 | 23 | 1 | 8 | 2 | 1 | 0 | 1 | True | 4 | 31.95 |

Highlights:
- t294 star bot 2 (seat 3)
- t345 star bot 2 (seat 3)
- t350 star bot 2 (seat 3)
- t431 star bot 2 (seat 3)
- t450 star bot 2 (seat 3)
- t499 star bot 5 (seat 0)
- t500 star bot 5 (seat 0)
- t522 died bot 5 (seat 0) lives left 2
- t522 kill bot 6 (seat 1) → bot 5 (seat 0)
- t576 star bot 6 (seat 1)
- t738 died bot 2 (seat 3) lives left 2
- t738 kill bot 6 (seat 1) → bot 2 (seat 3)
- t948 died bot 3 (seat 2) lives left 2
- t948 kill bot 2 (seat 3) → bot 3 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 151055236  ended tick 1200

0/shield P2 8 (k0 s2 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0) | 7/shield P1 15 (k1 s3 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 5 | -34.19 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 21 | -62.75 |
| 2 | 7 net 7 free | shield | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 1 | True | 4 | 55.50 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 7 | -56.25 |

Highlights:
- t139 star bot 7 (seat 2)
- t156 star bot 7 (seat 2)
- t286 star bot 7 (seat 2)
- t694 died bot 0 (seat 0) lives left 2
- t694 kill bot 7 (seat 2) → bot 0 (seat 0)
- t822 star bot 0 (seat 0)
- t850 star bot 0 (seat 0)
