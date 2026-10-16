# Round 6160 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.897e-04. entropy 0.0045.

Partition: 5 3 1 6 / 2 0 4 7

PPO: 0:-0.169 1:0.006 2:0.024 3:-0.069 4:-0.034 5:-0.316 6:-0.067 7:0.668

Reward terms, mean per network seat: dense +4.62, taken_out -17.88, place -12.50, idle -3.44, star_denied -1.59, total -30.78, idle windows 6.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 627531950  ended tick 1200

5/shield P2 14 (k0 s4 L3 d0) | 3/cloak P1 32 (k2 s10 L3 d0) | 1/boost P4 4 (k0 s1 L1 d2) | 6/shield P3 7 (k1 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 14 | 0 | 4 | 3 | 0 | 0 | 1 | True | 4 | 2.25 |
| 1 | 3 net 3 locked | cloak | P1 | 32 | 2 | 10 | 3 | 0 | 0 | 2 | True | 1 | 73.75 |
| 2 | 1 net 1 locked | boost | P4 | 4 | 0 | 1 | 1 | 2 | 0 | 3 | True | 9 | -116.45 |
| 3 | 6 net 6 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 4 | -77.15 |

Highlights:
- t196 star bot 1 (seat 2)
- t434 star bot 5 (seat 0)
- t465 died bot 1 (seat 2) lives left 2
- t465 kill bot 3 (seat 1) → bot 1 (seat 2)
- t477 star bot 3 (seat 1)
- t505 star bot 3 (seat 1)
- t576 star bot 3 (seat 1)
- t695 died bot 6 (seat 3) lives left 2
- t695 kill bot 3 (seat 1) → bot 6 (seat 3)
- t767 star bot 3 (seat 1)
- t803 star bot 3 (seat 1)
- t855 star bot 3 (seat 1)
- t1133 died bot 1 (seat 2) lives left 1
- t1133 kill bot 6 (seat 3) → bot 1 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 136685050  ended tick 1200

2/pierce P1 11 (k1 s1 L3 d0) | 0/shield P3 4 (k0 s0 L2 d1) | 4/shield P2 11 (k1 s1 L3 d0) | 7/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 11 | 1 | 1 | 3 | 0 | 0 | 2 | True | 2 | 28.25 |
| 1 | 0 net 0 locked | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 7 | -75.39 |
| 2 | 4 net 4 free | shield | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 2 | True | 14 | 21.75 |
| 3 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 14 | -103.28 |

Highlights:
- t372 died bot 7 (seat 3) lives left 2
- t372 kill bot 4 (seat 2) → bot 7 (seat 3)
- t503 star bot 2 (seat 0)
- t676 star bot 4 (seat 2)
- t947 died bot 0 (seat 1) lives left 2
- t947 kill bot 2 (seat 0) → bot 0 (seat 1)
