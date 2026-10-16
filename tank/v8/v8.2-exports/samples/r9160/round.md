# Round 9160 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.156e-04. entropy 0.0018.

Partition: 2 4 3 6 / 1 5 7 0

PPO: 0:0.158 1:0.007 2:-0.103 3:0.025 4:-0.190 5:-0.011 6:0.169 7:-0.143

Reward terms, mean per network seat: dense +6.31, taken_out -9.41, place -12.50, idle -6.44, star_denied -2.25, total -24.28, idle windows 12.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 231299152  ended tick 1200

2/pierce P2 6 (k0 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 3/cloak P1 28 (k0 s11 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 11 | -42.08 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -47.58 |
| 2 | 3 net 3 locked | cloak | P1 | 28 | 0 | 11 | 3 | 0 | 0 | 3 | True | 6 | 69.00 |
| 3 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -48.08 |

Highlights:
- t379 star bot 3 (seat 2)
- t468 star bot 3 (seat 2)
- t500 star bot 3 (seat 2)
- t553 star bot 3 (seat 2)
- t600 star bot 3 (seat 2)
- t713 star bot 3 (seat 2)
- t799 star bot 3 (seat 2)
- t800 star bot 3 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 478831259  ended tick 1200

1/boost P4 6 (k0 s0 L3 d0) | 5/shield P3 7 (k1 s0 L2 d1) | 7/shield P2 16 (k2 s2 L3 d0) | 0/shield P1 24 (k0 s11 L1 d2)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 18 | -72.75 |
| 1 | 5 net 5 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 17 | -54.43 |
| 2 | 7 net 7 free | shield | P2 | 16 | 2 | 2 | 3 | 0 | 0 | 3 | True | 3 | 5.25 |
| 3 | 0 net 0 locked | shield | P1 | 24 | 0 | 11 | 1 | 2 | 0 | 2 | True | 1 | -3.58 |

Highlights:
- t140 star bot 0 (seat 3)
- t228 star bot 0 (seat 3)
- t305 star bot 0 (seat 3)
- t346 died bot 0 (seat 3) lives left 2
- t346 kill bot 7 (seat 2) → bot 0 (seat 3)
- t566 star bot 0 (seat 3)
- t577 star bot 0 (seat 3)
- t640 star bot 7 (seat 2)
- t702 star bot 0 (seat 3)
- t761 star bot 0 (seat 3)
- t819 died bot 0 (seat 3) lives left 1
- t819 kill bot 5 (seat 1) → bot 0 (seat 3)
- t1155 died bot 5 (seat 1) lives left 2
- t1155 kill bot 7 (seat 2) → bot 5 (seat 1)
- later star pickups omitted (kept the first 8)
