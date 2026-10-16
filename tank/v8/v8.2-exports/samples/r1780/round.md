# Round 1780 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.315e-04. entropy 0.0084.

Partition: 0 1 7 5 / 2 3 6 4

PPO: 0:-0.207 1:-0.083 2:0.036 3:-0.009 4:0.566 5:-0.092 6:0.016 7:-0.096

Reward terms, mean per network seat: dense +4.00, taken_out -21.66, place -12.50, idle -5.00, star_denied -1.22, total -36.38, idle windows 10.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 434214006  ended tick 1200

0/shield P2 19 (k1 s6 L2 d1) | 1/boost P1 22 (k2 s6 L2 d1) | 7/shield P4 4 (k0 s0 L2 d1) | 5/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 19 | 1 | 6 | 2 | 1 | 0 | 2 | True | 4 | -31.95 |
| 1 | 1 net 1 locked | boost | P1 | 22 | 2 | 6 | 2 | 1 | 0 | 3 | True | 3 | 50.63 |
| 2 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 16 | -97.63 |
| 3 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 18 | -52.50 |

Highlights:
- t276 star bot 0 (seat 0)
- t314 star bot 1 (seat 1)
- t355 star bot 1 (seat 1)
- t423 star bot 0 (seat 0)
- t443 died bot 0 (seat 0) lives left 2
- t443 kill bot 1 (seat 1) → bot 0 (seat 0)
- t706 star bot 0 (seat 0)
- t809 star bot 1 (seat 1)
- t867 died bot 7 (seat 2) lives left 2
- t867 kill bot 1 (seat 1) → bot 7 (seat 2)
- t872 star bot 1 (seat 1)
- t959 star bot 1 (seat 1)
- t1049 died bot 1 (seat 1) lives left 2
- t1049 kill bot 0 (seat 0) → bot 1 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 99118768  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 3/cloak P1 10 (k2 s0 L2 d1) | 6/shield P2 8 (k0 s1 L3 d0) | 4/shield P4 5 (k1 s0 L1 d2)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 8 | -44.75 |
| 1 | 3 net 3 locked | cloak | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 13 | 4.04 |
| 2 | 6 net 6 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 10 | -3.00 |
| 3 | 4 net 4 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 8 | -115.88 |

Highlights:
- t375 died bot 3 (seat 1) lives left 2
- t375 kill bot 4 (seat 3) → bot 3 (seat 1)
- t561 died bot 4 (seat 3) lives left 2
- t561 kill bot 3 (seat 1) → bot 4 (seat 3)
- t928 star bot 6 (seat 2)
- t1044 died bot 4 (seat 3) lives left 1
- t1044 kill bot 3 (seat 1) → bot 4 (seat 3)
