# Round 4680 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.952e-04. entropy 0.0058.

Partition: 7 5 3 1 / 4 0 6 2

PPO: 0:-0.024 1:-0.088 2:0.094 3:0.024 4:-0.133 5:0.096 6:-0.048 7:0.332

Reward terms, mean per network seat: dense +4.81, taken_out -21.22, place -12.50, idle -5.75, star_denied -1.69, total -36.35, idle windows 11.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 682698307  ended tick 1200

7/shield P2 14 (k2 s2 L2 d1) | 5/shield P4 6 (k0 s0 L3 d0) | 3/cloak P1 18 (k0 s8 L1 d2) | 1/boost P3 11 (k1 s1 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 14 | 2 | 2 | 2 | 1 | 0 | 1 | True | 6 | -40.00 |
| 1 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 10 | -68.75 |
| 2 | 3 net 3 locked | cloak | P1 | 18 | 0 | 8 | 1 | 2 | 0 | 3 | True | 3 | 21.74 |
| 3 | 1 net 1 locked | boost | P3 | 11 | 1 | 1 | 3 | 0 | 0 | 3 | True | 16 | -45.50 |

Highlights:
- t60 star bot 1 (seat 3)
- t216 star bot 3 (seat 2)
- t322 star bot 3 (seat 2)
- t404 star bot 3 (seat 2)
- t413 died bot 7 (seat 0) lives left 2
- t413 kill bot 1 (seat 3) → bot 7 (seat 0)
- t556 star bot 3 (seat 2)
- t629 star bot 3 (seat 2)
- t676 star bot 3 (seat 2)
- t727 died bot 3 (seat 2) lives left 2
- t727 kill bot 7 (seat 0) → bot 3 (seat 2)
- t766 star bot 7 (seat 0)
- t1117 died bot 3 (seat 2) lives left 1
- t1117 kill bot 7 (seat 0) → bot 3 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 972931937  ended tick 1200

4/shield P3 9 (k1 s0 L3 d0) | 0/shield P1 13 (k1 s3 L2 d1) | 6/boost P4 6 (k0 s0 L3 d0) | 2/pierce P2 12 (k0 s4 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 21 | -49.25 |
| 1 | 0 net 0 locked | shield | P1 | 13 | 1 | 3 | 2 | 1 | 0 | 2 | True | 3 | 8.16 |
| 2 | 6 net 6 free | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 21 | -73.25 |
| 3 | 2 net 2 locked | pierce | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 1 | True | 12 | -43.93 |

Highlights:
- t256 died bot 0 (seat 1) lives left 2
- t256 kill bot 4 (seat 0) → bot 0 (seat 1)
- t331 star bot 2 (seat 3)
- t342 star bot 2 (seat 3)
- t378 star bot 2 (seat 3)
- t396 died bot 2 (seat 3) lives left 2
- t396 kill bot 0 (seat 1) → bot 2 (seat 3)
- t567 star bot 0 (seat 1)
- t592 star bot 0 (seat 1)
- t596 star bot 2 (seat 3)
- t650 star bot 0 (seat 1)
