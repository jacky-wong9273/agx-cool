# Round 3440 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.619e-04. entropy 0.0069.

Partition: 5 6 3 1 / 0 7 2 4

PPO: 0:-0.056 1:0.056 2:-0.093 3:-0.056 4:1.756 5:-0.088 6:-0.029 7:-0.075

Reward terms, mean per network seat: dense +3.31, taken_out -16.09, place -12.50, idle -5.75, star_denied -1.03, total -32.06, idle windows 11.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 812494361  ended tick 1200

5/shield P2 9 (k1 s0 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 3/cloak P1 26 (k0 s11 L2 d1) | 1/boost P4 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 19 | -9.75 |
| 1 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 11 | -59.25 |
| 2 | 3 net 3 locked | cloak | P1 | 26 | 0 | 11 | 2 | 1 | 0 | 3 | True | 1 | 43.49 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -64.25 |

Highlights:
- t250 star bot 3 (seat 2)
- t300 star bot 3 (seat 2)
- t350 star bot 3 (seat 2)
- t596 star bot 3 (seat 2)
- t656 star bot 3 (seat 2)
- t700 star bot 3 (seat 2)
- t832 died bot 3 (seat 2) lives left 2
- t832 kill bot 5 (seat 0) → bot 3 (seat 2)
- t983 star bot 3 (seat 2)
- t1005 star bot 3 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 704260143  ended tick 1200

0/shield P3 4 (k0 s0 L2 d1) | 7/pierce P1 15 (k3 s0 L3 d0) | 2/pierce P2 9 (k1 s0 L3 d0) | 4/shield P4 0 (k0 s0 L0 d3)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 10 | -58.00 |
| 1 | 7 net 7 free | pierce | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 1 | True | 5 | 55.50 |
| 2 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 18 | -6.50 |
| 3 | 4 net 4 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 5 | -157.72 |

Highlights:
- t445 died bot 4 (seat 3) lives left 2
- t445 kill bot 7 (seat 1) → bot 4 (seat 3)
- t686 died bot 4 (seat 3) lives left 1
- t686 kill bot 7 (seat 1) → bot 4 (seat 3)
- t1005 died bot 4 (seat 3) lives left 0
- t1005 kill bot 7 (seat 1) → bot 4 (seat 3)
- t1067 died bot 0 (seat 0) lives left 2
- t1067 kill bot 2 (seat 2) → bot 0 (seat 0)
