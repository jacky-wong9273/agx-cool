# Round 5320 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.049e-04. entropy 0.0052.

Partition: 0 7 4 5 / 6 2 3 1

PPO: 0:-0.020 1:-0.088 2:-0.097 3:-0.006 4:-0.138 5:-0.083 6:1.657 7:0.433

Reward terms, mean per network seat: dense +3.94, taken_out -19.86, place -12.50, idle -6.19, star_denied -1.31, total -35.93, idle windows 12.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 492131496  ended tick 1200

0/shield P1 26 (k2 s7 L3 d0) | 7/shield P3 4 (k0 s0 L2 d1) | 4/shield P2 6 (k0 s0 L3 d0) | 5/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 26 | 2 | 7 | 3 | 0 | 0 | 3 | True | 4 | 67.50 |
| 1 | 7 net 7 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 11 | -96.24 |
| 2 | 4 net 4 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -12.75 |
| 3 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 22 | -67.75 |

Highlights:
- t573 died bot 7 (seat 1) lives left 2
- t573 kill bot 0 (seat 0) → bot 7 (seat 1)
- t773 star bot 0 (seat 0)
- t800 star bot 0 (seat 0)
- t853 star bot 0 (seat 0)
- t916 star bot 0 (seat 0)
- t985 star bot 0 (seat 0)
- t1062 star bot 0 (seat 0)
- t1104 star bot 0 (seat 0)
- t1168 died bot 5 (seat 3) lives left 2
- t1168 kill bot 0 (seat 0) → bot 5 (seat 3)

## Match 2  seed 14025771  ended tick 1200

6/shield P4 5 (k1 s0 L1 d2) | 2/pierce P2 9 (k1 s0 L3 d0) | 3/cloak P1 21 (k1 s6 L3 d0) | 1/boost P3 6 (k0 s1 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 1 | True | 8 | -152.90 |
| 1 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 18 | -8.25 |
| 2 | 3 net 3 locked | cloak | P1 | 21 | 1 | 6 | 3 | 0 | 0 | 2 | True | 5 | 61.75 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 1 | True | 9 | -78.77 |

Highlights:
- t237 died bot 6 (seat 0) lives left 2
- t237 kill bot 3 (seat 2) → bot 6 (seat 0)
- t496 died bot 6 (seat 0) lives left 1
- t496 kill bot 2 (seat 1) → bot 6 (seat 0)
- t569 star bot 3 (seat 2)
- t605 star bot 3 (seat 2)
- t677 star bot 3 (seat 2)
- t710 died bot 1 (seat 3) lives left 2
- t710 kill bot 6 (seat 0) → bot 1 (seat 3)
- t737 star bot 3 (seat 2)
- t820 star bot 3 (seat 2)
- t850 star bot 3 (seat 2)
- t1136 star bot 1 (seat 3)
