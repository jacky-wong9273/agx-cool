# Round 9060 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.195e-04. entropy 0.0018.

Partition: 5 3 0 6 / 7 2 4 1

PPO: 0:0.051 1:0.139 2:0.032 3:-0.000 4:-0.246 5:3.264 6:-0.127 7:-0.199

Reward terms, mean per network seat: dense +5.06, taken_out -20.05, place -12.50, idle -5.00, star_denied -1.78, total -34.26, idle windows 10.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 706848682  ended tick 1200

5/shield P4 2 (k0 s0 L1 d2) | 3/cloak P2 20 (k0 s9 L1 d2) | 0/shield P1 27 (k1 s9 L3 d0) | 6/shield P3 15 (k3 s0 L3 d0)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 14 | -169.72 |
| 1 | 3 net 3 locked | cloak | P2 | 20 | 0 | 9 | 1 | 2 | 0 | 1 | True | 3 | -54.90 |
| 2 | 0 net 0 locked | shield | P1 | 27 | 1 | 9 | 3 | 0 | 0 | 2 | True | 1 | 66.75 |
| 3 | 6 net 6 free | shield | P3 | 15 | 3 | 0 | 3 | 0 | 0 | 2 | True | 6 | -39.00 |

Highlights:
- t109 died bot 5 (seat 0) lives left 2
- t109 kill bot 6 (seat 3) → bot 5 (seat 0)
- t207 died bot 5 (seat 0) lives left 1
- t207 kill bot 6 (seat 3) → bot 5 (seat 0)
- t256 star bot 0 (seat 2)
- t308 star bot 0 (seat 2)
- t321 star bot 3 (seat 1)
- t333 died bot 3 (seat 1) lives left 2
- t333 kill bot 6 (seat 3) → bot 3 (seat 1)
- t368 star bot 0 (seat 2)
- t418 star bot 0 (seat 2)
- t582 star bot 0 (seat 2)
- t603 star bot 0 (seat 2)
- t668 star bot 3 (seat 1)
- t930 died bot 3 (seat 1) lives left 1
- t930 kill bot 0 (seat 2) → bot 3 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 9697130  ended tick 1200

7/shield P2 6 (k0 s0 L3 d0) | 2/pierce P1 8 (k0 s1 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 4 | -35.58 |
| 1 | 2 net 2 locked | pierce | P1 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 20 | 42.00 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -45.08 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 9 | -38.58 |

Highlights:
- t57 star bot 2 (seat 1)
