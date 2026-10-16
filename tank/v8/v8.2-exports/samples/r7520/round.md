# Round 7520 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.298e-04. entropy 0.0032.

Partition: 3 4 6 7 / 0 5 1 2

PPO: 0:-0.024 1:-0.016 2:0.066 3:-0.080 4:0.069 5:0.007 6:-0.406 7:-0.286

Reward terms, mean per network seat: dense +4.81, taken_out -16.85, place -12.50, idle -3.50, star_denied -1.78, total -29.82, idle windows 7.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 500111120  ended tick 1200

3/cloak P4 2 (k0 s0 L1 d2) | 4/shield P3 6 (k0 s0 L3 d0) | 6/shield P1 17 (k1 s4 L3 d0) | 7/shield P2 9 (k1 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 1 | True | 3 | -136.75 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 6 | -45.00 |
| 2 | 6 net 6 free | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 2 | True | 5 | 58.00 |
| 3 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 7 | -1.50 |

Highlights:
- t366 died bot 3 (seat 0) lives left 2
- t366 kill bot 6 (seat 2) → bot 3 (seat 0)
- t471 star bot 6 (seat 2)
- t598 star bot 6 (seat 2)
- t600 star bot 6 (seat 2)
- t826 died bot 3 (seat 0) lives left 1
- t826 kill bot 7 (seat 3) → bot 3 (seat 0)
- t1034 star bot 6 (seat 2)

## Match 2  seed 1022622084  ended tick 1200

0/shield P2 16 (k0 s6 L2 d1) | 5/shield P3 10 (k0 s2 L3 d0) | 1/boost P4 9 (k1 s0 L3 d0) | 2/pierce P1 21 (k1 s7 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 16 | 0 | 6 | 2 | 1 | 0 | 1 | True | 9 | -25.99 |
| 1 | 5 net 5 free | shield | P3 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 3 | -41.25 |
| 2 | 1 net 1 locked | boost | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 18 | -70.25 |
| 3 | 2 net 2 locked | pierce | P1 | 21 | 1 | 7 | 2 | 1 | 0 | 2 | True | 5 | 24.20 |

Highlights:
- t314 star bot 5 (seat 1)
- t318 star bot 2 (seat 3)
- t391 star bot 5 (seat 1)
- t503 star bot 2 (seat 3)
- t532 star bot 0 (seat 0)
- t607 died bot 2 (seat 3) lives left 2
- t607 kill bot 1 (seat 2) → bot 2 (seat 3)
- t697 star bot 2 (seat 3)
- t700 star bot 2 (seat 3)
- t777 star bot 2 (seat 3)
- t798 died bot 0 (seat 0) lives left 2
- t798 kill bot 2 (seat 3) → bot 0 (seat 0)
- later star pickups omitted (kept the first 8)
