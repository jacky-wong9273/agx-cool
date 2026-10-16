# Round 9860 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.004e-04. entropy 0.0011.

Partition: 2 3 4 7 / 0 5 1 6

PPO: 0:0.049 1:-0.029 2:-0.121 3:-0.014 4:-0.120 5:0.013 6:0.058 7:-0.003

Reward terms, mean per network seat: dense +3.06, taken_out -5.95, place -12.50, idle -7.00, star_denied -1.03, total -23.42, idle windows 14.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 275846584  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 3/cloak P1 23 (k1 s9 L1 d2) | 4/shield P4 6 (k0 s0 L3 d0) | 7/shield P2 12 (k2 s1 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 19 | -62.50 |
| 1 | 3 net 3 locked | cloak | P1 | 23 | 1 | 9 | 1 | 2 | 0 | 0 | False | 1 | 24.48 |
| 2 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 14 | -60.00 |
| 3 | 7 net 7 free | shield | P2 | 12 | 2 | 1 | 2 | 1 | 0 | 3 | True | 2 | -2.60 |

Highlights:
- t270 star bot 3 (seat 1)
- t283 star bot 3 (seat 1)
- t359 star bot 3 (seat 1)
- t410 star bot 3 (seat 1)
- t466 died bot 3 (seat 1) lives left 2
- t466 kill bot 7 (seat 3) → bot 3 (seat 1)
- t552 star bot 3 (seat 1)
- t692 star bot 3 (seat 1)
- t712 star bot 3 (seat 1)
- t751 star bot 3 (seat 1)
- t1136 died bot 7 (seat 3) lives left 2
- t1136 kill bot 3 (seat 1) → bot 7 (seat 3)
- t1190 died bot 3 (seat 1) lives left 1
- t1190 kill bot 7 (seat 3) → bot 3 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 212455105  ended tick 1200

0/shield P2 6 (k0 s0 L3 d0) | 5/shield P1 8 (k0 s1 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -45.58 |
| 1 | 5 net 5 free | shield | P1 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 4 | 50.00 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -45.58 |
| 3 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -45.58 |

Highlights:
- t1120 star bot 5 (seat 1)
