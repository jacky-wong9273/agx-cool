# Round 3700 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.288e-04. entropy 0.0067.

Partition: 5 2 1 0 / 4 7 3 6

PPO: 0:0.003 1:-0.092 2:-0.078 3:-0.122 4:-0.305 5:-0.004 6:0.389 7:0.172

Reward terms, mean per network seat: dense +5.44, taken_out -19.48, place -12.50, idle -4.94, star_denied -1.88, total -33.36, idle windows 9.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 354252319  ended tick 1200

5/shield P4 0 (k0 s0 L0 d3) | 2/pierce P2 15 (k3 s0 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 0/shield P1 22 (k0 s8 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 7 | -193.98 |
| 1 | 2 net 2 locked | pierce | P2 | 15 | 3 | 0 | 3 | 0 | 0 | 2 | True | 18 | -2.50 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -52.00 |
| 3 | 0 net 0 locked | shield | P1 | 22 | 0 | 8 | 3 | 0 | 0 | 1 | True | 1 | 64.50 |

Highlights:
- t223 died bot 5 (seat 0) lives left 2
- t223 kill bot 2 (seat 1) → bot 5 (seat 0)
- t233 star bot 0 (seat 3)
- t452 star bot 0 (seat 3)
- t468 died bot 5 (seat 0) lives left 1
- t468 kill bot 2 (seat 1) → bot 5 (seat 0)
- t550 died bot 5 (seat 0) lives left 0
- t550 kill bot 2 (seat 1) → bot 5 (seat 0)
- t687 star bot 0 (seat 3)
- t791 star bot 0 (seat 3)
- t843 star bot 0 (seat 3)
- t866 star bot 0 (seat 3)
- t946 star bot 0 (seat 3)
- t950 star bot 0 (seat 3)

## Match 2  seed 75162922  ended tick 1200

4/boost P3 7 (k1 s0 L2 d1) | 7/shield P4 6 (k0 s0 L3 d0) | 3/cloak P1 28 (k0 s11 L3 d0) | 6/shield P2 10 (k0 s3 L2 d1)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | boost | P3 | 7 | 1 | 0 | 2 | 1 | 1 | 3 | True | 15 | -53.19 |
| 1 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 12 | -70.50 |
| 2 | 3 net 3 locked | cloak | P1 | 28 | 0 | 11 | 3 | 0 | 0 | 1 | True | 1 | 69.75 |
| 3 | 6 net 6 free | shield | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 1 | True | 5 | -28.93 |

Highlights:
- t250 star bot 3 (seat 2)
- t309 star bot 3 (seat 2)
- t386 star bot 3 (seat 2)
- t404 star bot 3 (seat 2)
- t578 star bot 3 (seat 2)
- t609 star bot 3 (seat 2)
- t789 star bot 3 (seat 2)
- t800 star bot 3 (seat 2)
- t819 died bot 6 (seat 3) lives left 2
- t819 kill bot 4 (seat 0) → bot 6 (seat 3)
- t1166 died bot 4 (seat 0) lives left 2 (own_bomb)
- later star pickups omitted (kept the first 8)
