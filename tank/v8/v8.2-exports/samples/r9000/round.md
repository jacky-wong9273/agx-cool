# Round 9000 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.220e-04. entropy 0.0019.

Partition: 4 2 7 0 / 5 3 6 1

PPO: 0:-0.037 1:-0.081 2:0.031 3:-0.053 4:-0.353 5:-0.323 6:-0.004 7:0.028

Reward terms, mean per network seat: dense +4.56, taken_out -22.17, place -12.50, idle -5.88, star_denied -1.41, total -37.39, idle windows 11.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 371801705  ended tick 1200

4/shield P2 12 (k2 s0 L3 d0) | 2/pierce P4 7 (k1 s0 L2 d1) | 7/shield P3 10 (k2 s1 L1 d2) | 0/shield P1 25 (k1 s11 L0 d3)

m1 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 22 | -9.00 |
| 1 | 2 net 2 locked | pierce | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 14 | -77.62 |
| 2 | 7 net 7 free | shield | P3 | 10 | 2 | 1 | 1 | 2 | 0 | 3 | True | 4 | -79.31 |
| 3 | 0 net 0 locked | shield | P1 | 25 | 1 | 11 | 0 | 3 | 0 | 0 | False | 3 | -18.63 |

Highlights:
- t210 star bot 0 (seat 3)
- t241 star bot 0 (seat 3)
- t254 star bot 7 (seat 2)
- t355 star bot 0 (seat 3)
- t386 star bot 0 (seat 3)
- t437 died bot 0 (seat 3) lives left 2
- t437 kill bot 7 (seat 2) → bot 0 (seat 3)
- t597 star bot 0 (seat 3)
- t600 star bot 0 (seat 3)
- t703 star bot 0 (seat 3)
- t770 died bot 0 (seat 3) lives left 1
- t770 kill bot 4 (seat 0) → bot 0 (seat 3)
- t816 died bot 7 (seat 2) lives left 2
- t816 kill bot 0 (seat 3) → bot 7 (seat 2)
- t1003 died bot 0 (seat 3) lives left 0
- t1003 kill bot 4 (seat 0) → bot 0 (seat 3)
- t1064 died bot 7 (seat 2) lives left 1
- t1064 kill bot 2 (seat 1) → bot 7 (seat 2)
- t1097 died bot 2 (seat 1) lives left 2
- t1097 kill bot 7 (seat 2) → bot 2 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 413018384  ended tick 1200

5/shield P2 9 (k1 s0 L3 d0) | 3/cloak P1 12 (k0 s3 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 12 | -4.25 |
| 1 | 3 net 3 locked | cloak | P1 | 12 | 0 | 3 | 3 | 0 | 0 | 2 | True | 3 | 54.00 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 22 | -52.25 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 14 | -112.02 |

Highlights:
- t431 died bot 1 (seat 3) lives left 2
- t431 kill bot 5 (seat 0) → bot 1 (seat 3)
- t1069 star bot 3 (seat 1)
- t1102 star bot 3 (seat 1)
- t1150 star bot 3 (seat 1)
