# Round 5880 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.272e-04. entropy 0.0047.

Partition: 6 1 5 4 / 7 2 0 3

PPO: 0:0.105 1:-0.058 2:-0.066 3:-0.031 4:-0.003 5:-0.006 6:0.011 7:1.351

Reward terms, mean per network seat: dense +2.81, taken_out -17.11, place -12.50, idle -5.38, star_denied -0.94, total -33.11, idle windows 10.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 97546480  ended tick 1200

6/shield P1 10 (k0 s2 L3 d0) | 1/boost P2 6 (k0 s0 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 3 | True | 19 | 44.50 |
| 1 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -45.83 |
| 2 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 4 | -36.33 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -44.33 |

Highlights:
- t192 star bot 6 (seat 0)
- t257 star bot 6 (seat 0)

## Match 2  seed 898920346  ended tick 1200

7/shield P4 5 (k1 s0 L1 d2) | 2/pierce P3 8 (k2 s0 L1 d2) | 0/shield P1 20 (k0 s7 L3 d0) | 3/cloak P2 11 (k1 s1 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 2 | True | 11 | -139.59 |
| 1 | 2 net 2 locked | pierce | P3 | 8 | 2 | 0 | 1 | 2 | 0 | 3 | True | 5 | -106.82 |
| 2 | 0 net 0 locked | shield | P1 | 20 | 0 | 7 | 3 | 0 | 0 | 2 | True | 1 | 62.75 |
| 3 | 3 net 3 locked | cloak | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 3 | 0.75 |

Highlights:
- t305 star bot 0 (seat 2)
- t350 star bot 0 (seat 2)
- t389 died bot 7 (seat 0) lives left 2
- t389 kill bot 2 (seat 1) → bot 7 (seat 0)
- t464 star bot 0 (seat 2)
- t474 died bot 2 (seat 1) lives left 2
- t474 kill bot 3 (seat 3) → bot 2 (seat 1)
- t726 star bot 0 (seat 2)
- t761 star bot 0 (seat 2)
- t788 died bot 7 (seat 0) lives left 1
- t788 kill bot 2 (seat 1) → bot 7 (seat 0)
- t800 star bot 0 (seat 2)
- t856 star bot 0 (seat 2)
- t865 died bot 2 (seat 1) lives left 1
- t865 kill bot 7 (seat 0) → bot 2 (seat 1)
- t1200 star bot 3 (seat 3)
