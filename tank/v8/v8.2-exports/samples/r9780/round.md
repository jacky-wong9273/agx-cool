# Round 9780 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.011e-04. entropy 0.0012.

Partition: 2 0 4 5 / 6 7 3 1

PPO: 0:0.063 1:0.042 2:0.035 3:0.025 4:0.024 5:0.008 6:0.063 7:-0.119

Reward terms, mean per network seat: dense +3.38, taken_out -14.18, place -12.50, idle -4.00, star_denied -1.22, total -28.52, idle windows 8.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 617902926  ended tick 1200

2/pierce P3 10 (k2 s0 L2 d1) | 0/shield P1 14 (k0 s5 L2 d1) | 4/shield P4 9 (k1 s0 L3 d0) | 5/shield P2 13 (k1 s4 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 14 | -76.57 |
| 1 | 0 net 0 locked | shield | P1 | 14 | 0 | 5 | 2 | 1 | 0 | 2 | True | 1 | 19.32 |
| 2 | 4 net 4 free | shield | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 21 | -70.75 |
| 3 | 5 net 5 free | shield | P2 | 13 | 1 | 4 | 1 | 2 | 0 | 3 | True | 1 | -38.68 |

Highlights:
- t160 star bot 5 (seat 3)
- t265 star bot 5 (seat 3)
- t452 died bot 5 (seat 3) lives left 2
- t452 kill bot 2 (seat 0) → bot 5 (seat 3)
- t485 star bot 0 (seat 1)
- t556 star bot 5 (seat 3)
- t582 died bot 0 (seat 1) lives left 2
- t582 kill bot 4 (seat 2) → bot 0 (seat 1)
- t732 died bot 2 (seat 0) lives left 2
- t732 kill bot 5 (seat 3) → bot 2 (seat 0)
- t796 star bot 0 (seat 1)
- t820 star bot 5 (seat 3)
- t1012 star bot 0 (seat 1)
- t1062 star bot 0 (seat 1)
- t1160 died bot 5 (seat 3) lives left 1
- t1160 kill bot 2 (seat 0) → bot 5 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 13924793  ended tick 1200

6/shield P2 6 (k0 s0 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0) | 3/cloak P1 14 (k0 s4 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 1 | -34.83 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 9 | -39.33 |
| 2 | 3 net 3 locked | cloak | P1 | 14 | 0 | 4 | 3 | 0 | 0 | 2 | True | 1 | 56.50 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 16 | -43.83 |

Highlights:
- t276 star bot 3 (seat 2)
- t289 star bot 3 (seat 2)
- t701 star bot 3 (seat 2)
- t772 star bot 3 (seat 2)
