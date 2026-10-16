# Round 9680 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.023e-04. entropy 0.0013.

Partition: 7 6 0 1 / 2 5 3 4

PPO: 0:-0.065 1:0.091 2:-0.000 3:0.085 4:0.062 5:-0.170 6:0.157 7:-0.274

Reward terms, mean per network seat: dense +9.12, taken_out -17.91, place -12.50, idle -4.25, star_denied -3.19, total -28.72, idle windows 8.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 159995316  ended tick 1200

7/shield P2 10 (k2 s0 L2 d1) | 6/shield P3 10 (k0 s2 L3 d0) | 0/shield P1 43 (k1 s18 L2 d1) | 1/boost P4 4 (k0 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 6 | -7.86 |
| 1 | 6 net 6 free | shield | P3 | 10 | 0 | 2 | 3 | 0 | 0 | 3 | True | 10 | -45.50 |
| 2 | 0 net 0 locked | shield | P1 | 43 | 1 | 18 | 2 | 1 | 0 | 3 | True | 1 | 71.81 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 20 | -100.85 |

Highlights:
- t130 star bot 0 (seat 2)
- t259 star bot 0 (seat 2)
- t269 star bot 0 (seat 2)
- t301 star bot 0 (seat 2)
- t356 star bot 0 (seat 2)
- t453 star bot 0 (seat 2)
- t532 star bot 6 (seat 1)
- t588 star bot 0 (seat 2)
- t872 died bot 1 (seat 3) lives left 2
- t872 kill bot 7 (seat 0) → bot 1 (seat 3)
- t1031 died bot 0 (seat 2) lives left 2
- t1031 kill bot 7 (seat 0) → bot 0 (seat 2)
- t1153 died bot 7 (seat 0) lives left 2
- t1153 kill bot 0 (seat 2) → bot 7 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 526366786  ended tick 1200

2/pierce P2 12 (k2 s0 L3 d0) | 5/shield P1 22 (k0 s9 L2 d1) | 3/cloak P3 12 (k0 s5 L1 d2) | 4/shield P4 9 (k1 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 14 | -5.00 |
| 1 | 5 net 5 free | shield | P1 | 22 | 0 | 9 | 2 | 1 | 0 | 1 | True | 2 | 28.75 |
| 2 | 3 net 3 locked | cloak | P3 | 12 | 0 | 5 | 1 | 2 | 0 | 3 | True | 1 | -102.63 |
| 3 | 4 net 4 free | shield | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 14 | -68.50 |

Highlights:
- t266 star bot 3 (seat 2)
- t291 star bot 5 (seat 1)
- t301 star bot 5 (seat 1)
- t383 star bot 5 (seat 1)
- t441 star bot 3 (seat 2)
- t484 died bot 3 (seat 2) lives left 2
- t484 kill bot 4 (seat 3) → bot 3 (seat 2)
- t668 died bot 5 (seat 1) lives left 2
- t668 kill bot 2 (seat 0) → bot 5 (seat 1)
- t783 star bot 3 (seat 2)
- t798 star bot 5 (seat 1)
- t800 star bot 3 (seat 2)
- t840 died bot 3 (seat 2) lives left 1
- t840 kill bot 2 (seat 0) → bot 3 (seat 2)
- later star pickups omitted (kept the first 8)
