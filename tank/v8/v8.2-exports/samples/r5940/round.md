# Round 5940 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.191e-04. entropy 0.0047.

Partition: 6 3 2 5 / 4 0 1 7

PPO: 0:0.058 1:-0.002 2:-0.018 3:0.030 4:0.038 5:0.088 6:-0.073 7:0.127

Reward terms, mean per network seat: dense +4.56, taken_out -12.67, place -12.50, idle -4.31, star_denied -1.59, total -26.52, idle windows 8.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 197863589  ended tick 1200

6/shield P1 18 (k0 s7 L2 d1) | 3/cloak P2 13 (k1 s3 L2 d1) | 2/pierce P4 11 (k1 s2 L2 d1) | 5/shield P3 13 (k1 s2 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 18 | 0 | 7 | 2 | 1 | 0 | 3 | True | 5 | 23.97 |
| 1 | 3 net 3 locked | cloak | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 2 | True | 2 | -30.75 |
| 2 | 2 net 2 locked | pierce | P4 | 11 | 1 | 2 | 2 | 1 | 0 | 1 | True | 2 | -90.01 |
| 3 | 5 net 5 free | shield | P3 | 13 | 1 | 2 | 3 | 0 | 0 | 2 | True | 4 | -39.00 |

Highlights:
- t455 star bot 3 (seat 1)
- t507 star bot 6 (seat 0)
- t597 star bot 6 (seat 0)
- t600 star bot 6 (seat 0)
- t623 star bot 5 (seat 3)
- t661 died bot 6 (seat 0) lives left 2
- t661 kill bot 5 (seat 3) → bot 6 (seat 0)
- t668 died bot 3 (seat 1) lives left 2
- t668 kill bot 2 (seat 2) → bot 3 (seat 1)
- t689 star bot 5 (seat 3)
- t761 died bot 2 (seat 2) lives left 2
- t761 kill bot 3 (seat 1) → bot 2 (seat 2)
- t763 star bot 3 (seat 1)
- t890 star bot 2 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 132437602  ended tick 1200

4/shield P1 13 (k1 s2 L3 d0) | 0/shield P2 8 (k0 s1 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 7/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 3 | True | 13 | 50.25 |
| 1 | 0 net 0 locked | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 2 | 0.00 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -50.75 |
| 3 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 21 | -75.84 |

Highlights:
- t294 star bot 0 (seat 1)
- t335 star bot 4 (seat 0)
- t350 star bot 4 (seat 0)
- t1167 died bot 7 (seat 3) lives left 2
- t1167 kill bot 4 (seat 0) → bot 7 (seat 3)
