# Round 2340 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.839e-04. entropy 0.0079.

Partition: 6 3 5 7 / 4 2 0 1

PPO: 0:-0.063 1:-0.074 2:-0.077 3:-0.084 4:0.562 5:0.013 6:-0.594 7:-0.045

Reward terms, mean per network seat: dense +3.38, taken_out -17.07, place -12.50, idle -3.50, star_denied -1.03, total -30.72, idle windows 7.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1068217016  ended tick 1200

6/shield P2 15 (k3 s0 L3 d0) | 3/cloak P1 27 (k1 s9 L3 d0) | 5/pierce P3 4 (k0 s0 L2 d1) | 7/shield P4 0 (k0 s0 L0 d3)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 15 | 3 | 0 | 3 | 0 | 0 | 2 | True | 8 | 2.25 |
| 1 | 3 net 3 locked | cloak | P1 | 27 | 1 | 9 | 3 | 0 | 0 | 2 | True | 3 | 69.00 |
| 2 | 5 net 5 free | pierce | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 11 | -56.80 |
| 3 | 7 net 7 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 7 | -154.75 |

Highlights:
- t309 died bot 7 (seat 3) lives left 2
- t309 kill bot 6 (seat 0) → bot 7 (seat 3)
- t421 star bot 3 (seat 1)
- t450 star bot 3 (seat 1)
- t549 star bot 3 (seat 1)
- t550 star bot 3 (seat 1)
- t617 star bot 3 (seat 1)
- t643 died bot 7 (seat 3) lives left 1
- t643 kill bot 6 (seat 0) → bot 7 (seat 3)
- t792 star bot 3 (seat 1)
- t807 star bot 3 (seat 1)
- t836 star bot 3 (seat 1)
- t1116 died bot 5 (seat 2) lives left 2
- t1116 kill bot 3 (seat 1) → bot 5 (seat 2)
- t1148 died bot 7 (seat 3) lives left 0
- t1148 kill bot 6 (seat 0) → bot 7 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 854919033  ended tick 1200

4/shield P4 4 (k0 s0 L2 d1) | 2/pierce P3 6 (k0 s0 L3 d0) | 0/shield P2 9 (k1 s0 L3 d0) | 1/boost P1 11 (k1 s2 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 1 | -80.44 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 16 | -49.50 |
| 2 | 0 net 0 locked | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 6 | -1.50 |
| 3 | 1 net 1 locked | boost | P1 | 11 | 1 | 2 | 2 | 1 | 0 | 3 | True | 4 | 25.96 |

Highlights:
- t364 star bot 1 (seat 3)
- t812 died bot 1 (seat 3) lives left 2
- t812 kill bot 0 (seat 2) → bot 1 (seat 3)
- t944 star bot 1 (seat 3)
- t992 died bot 4 (seat 0) lives left 2
- t992 kill bot 1 (seat 3) → bot 4 (seat 0)
