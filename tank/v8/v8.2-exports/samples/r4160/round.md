# Round 4160 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.675e-04. entropy 0.0063.

Partition: 7 2 5 6 / 1 0 4 3

PPO: 0:0.069 1:-0.043 2:-0.184 3:-0.056 4:0.065 5:-0.083 6:0.018 7:-0.524

Reward terms, mean per network seat: dense +4.06, taken_out -21.29, place -12.50, idle -6.19, star_denied -1.31, total -37.22, idle windows 12.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 185895903  ended tick 1200

7/shield P2 9 (k1 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0) | 5/shield P1 14 (k0 s6 L1 d2) | 6/shield P3 7 (k1 s0 L2 d1)

m1 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 16 | -6.50 |
| 1 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -73.50 |
| 2 | 5 net 5 free | shield | P1 | 14 | 0 | 6 | 1 | 2 | 0 | 3 | True | 2 | 12.22 |
| 3 | 6 net 6 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 1 | 1 | True | 20 | -83.64 |

Highlights:
- t273 star bot 5 (seat 2)
- t388 star bot 5 (seat 2)
- t457 died bot 5 (seat 2) lives left 2
- t457 kill bot 7 (seat 0) → bot 5 (seat 2)
- t627 star bot 5 (seat 2)
- t713 died bot 6 (seat 3) lives left 2 (own_bomb)
- t754 star bot 5 (seat 2)
- t920 star bot 5 (seat 2)
- t950 star bot 5 (seat 2)
- t1149 died bot 5 (seat 2) lives left 1
- t1149 kill bot 6 (seat 3) → bot 5 (seat 2)

## Match 2  seed 505845539  ended tick 1200

1/boost P2 9 (k1 s1 L2 d1) | 0/shield P3 7 (k1 s0 L2 d1) | 4/shield P4 6 (k0 s0 L3 d0) | 3/cloak P1 22 (k2 s7 L1 d2)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 2 | True | 11 | -22.33 |
| 1 | 0 net 0 locked | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 3 | -46.80 |
| 2 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -72.00 |
| 3 | 3 net 3 locked | cloak | P1 | 22 | 2 | 7 | 1 | 2 | 0 | 1 | True | 3 | -5.23 |

Highlights:
- t274 star bot 3 (seat 3)
- t321 star bot 3 (seat 3)
- t379 star bot 3 (seat 3)
- t473 died bot 3 (seat 3) lives left 2
- t473 kill bot 0 (seat 1) → bot 3 (seat 3)
- t785 died bot 3 (seat 3) lives left 1
- t785 kill bot 1 (seat 0) → bot 3 (seat 3)
- t959 star bot 3 (seat 3)
- t975 died bot 1 (seat 0) lives left 2
- t975 kill bot 3 (seat 3) → bot 1 (seat 0)
- t1042 star bot 3 (seat 3)
- t1053 star bot 3 (seat 3)
- t1086 star bot 1 (seat 0)
- t1148 died bot 0 (seat 1) lives left 2
- t1148 kill bot 3 (seat 3) → bot 0 (seat 1)
- t1150 star bot 3 (seat 3)
