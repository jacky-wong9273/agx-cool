# Round 5280 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.105e-04. entropy 0.0052.

Partition: 1 2 0 5 / 6 3 7 4

PPO: 0:-0.013 1:-0.018 2:-0.170 3:-0.096 4:0.817 5:-0.043 6:0.036 7:-0.003

Reward terms, mean per network seat: dense +5.06, taken_out -28.18, place -12.50, idle -4.31, star_denied -1.88, total -41.80, idle windows 8.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 876361359  ended tick 1200

1/boost P4 2 (k0 s0 L1 d2) | 2/pierce P3 6 (k0 s0 L3 d0) | 0/shield P1 27 (k1 s9 L3 d0) | 5/shield P2 10 (k2 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 5 | -109.35 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 19 | -52.25 |
| 2 | 0 net 0 locked | shield | P1 | 27 | 1 | 9 | 3 | 0 | 0 | 3 | True | 1 | 69.50 |
| 3 | 5 net 5 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 9 | -33.39 |

Highlights:
- t243 star bot 0 (seat 2)
- t254 star bot 0 (seat 2)
- t301 star bot 0 (seat 2)
- t405 star bot 0 (seat 2)
- t450 star bot 0 (seat 2)
- t500 star bot 0 (seat 2)
- t603 died bot 1 (seat 0) lives left 2
- t603 kill bot 5 (seat 3) → bot 1 (seat 0)
- t736 died bot 5 (seat 3) lives left 2
- t736 kill bot 0 (seat 2) → bot 5 (seat 3)
- t887 star bot 0 (seat 2)
- t905 star bot 0 (seat 2)
- t1144 died bot 1 (seat 0) lives left 1
- t1144 kill bot 5 (seat 3) → bot 1 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 41586502  ended tick 1200

6/shield P3 4 (k0 s0 L2 d1) | 3/cloak P1 23 (k1 s7 L3 d0) | 7/shield P2 13 (k1 s4 L1 d2) | 4/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=2 deaths=4 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 11 | -102.21 |
| 1 | 3 net 3 locked | cloak | P1 | 23 | 1 | 7 | 3 | 0 | 0 | 2 | True | 1 | 64.50 |
| 2 | 7 net 7 free | shield | P2 | 13 | 1 | 4 | 1 | 2 | 1 | 3 | True | 8 | -71.85 |
| 3 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 15 | -99.36 |

Highlights:
- t122 star bot 7 (seat 2)
- t234 died bot 7 (seat 2) lives left 2
- t234 kill bot 3 (seat 1) → bot 7 (seat 2)
- t322 star bot 3 (seat 1)
- t363 star bot 7 (seat 2)
- t373 star bot 3 (seat 1)
- t374 star bot 7 (seat 2)
- t424 died bot 6 (seat 0) lives left 2 (own_bomb)
- t457 star bot 3 (seat 1)
- t564 star bot 3 (seat 1)
- t584 died bot 4 (seat 3) lives left 2
- t584 kill bot 7 (seat 2) → bot 4 (seat 3)
- t669 star bot 3 (seat 1)
- t816 died bot 7 (seat 2) lives left 1 (own_bomb)
- later star pickups omitted (kept the first 8)
