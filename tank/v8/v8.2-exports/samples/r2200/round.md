# Round 2200 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.968e-04. entropy 0.0080.

Partition: 5 1 3 4 / 0 2 7 6

PPO: 0:-0.142 1:0.092 2:0.010 3:0.016 4:-0.724 5:-0.140 6:-0.458 7:1.059

Reward terms, mean per network seat: dense +2.06, taken_out -23.42, place -12.50, idle -6.94, star_denied -0.69, total -41.48, idle windows 13.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 665135852  ended tick 1200

5/shield P2 8 (k0 s1 L3 d0) | 1/boost P1 9 (k1 s0 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1) | 4/shield P3 7 (k1 s0 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 5 | -1.50 |
| 1 | 1 net 1 locked | boost | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 20 | 42.75 |
| 2 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 22 | -110.72 |
| 3 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 11 | -85.69 |

Highlights:
- t220 star bot 5 (seat 0)
- t479 died bot 4 (seat 3) lives left 2
- t479 kill bot 1 (seat 1) → bot 4 (seat 3)
- t588 died bot 3 (seat 2) lives left 2
- t588 kill bot 4 (seat 3) → bot 3 (seat 2)

## Match 2  seed 824199171  ended tick 1200

0/shield P2 9 (k1 s0 L3 d0) | 2/pierce P3 9 (k1 s0 L3 d0) | 7/shield P4 0 (k0 s0 L0 d3) | 6/pierce P1 20 (k0 s7 L3 d0)

m2 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 15 | -26.25 |
| 1 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 22 | -30.25 |
| 2 | 7 net 7 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | False | 13 | -182.20 |
| 3 | 6 net 6 free | pierce | P1 | 20 | 0 | 7 | 3 | 0 | 0 | 2 | True | 3 | 62.00 |

Highlights:
- t192 died bot 7 (seat 2) lives left 2
- t192 kill bot 2 (seat 1) → bot 7 (seat 2)
- t286 died bot 7 (seat 2) lives left 1 (own_bomb)
- t465 star bot 6 (seat 3)
- t502 star bot 6 (seat 3)
- t668 star bot 6 (seat 3)
- t716 star bot 6 (seat 3)
- t750 star bot 6 (seat 3)
- t981 died bot 7 (seat 2) lives left 0
- t981 kill bot 0 (seat 0) → bot 7 (seat 2)
- t1049 star bot 6 (seat 3)
- t1050 star bot 6 (seat 3)
