# Round 8560 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.453e-04. entropy 0.0023.

Partition: 1 0 6 2 / 4 7 5 3

PPO: 0:0.014 1:-0.096 2:0.051 3:0.035 4:-0.212 5:-0.241 6:-0.285 7:0.101

Reward terms, mean per network seat: dense +2.12, taken_out -9.09, place -12.50, idle -6.62, star_denied -0.75, total -26.84, idle windows 13.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1014999763  ended tick 1200

1/boost P1 6 (k0 s0 L3 d0) | 0/shield P2 6 (k0 s0 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -24.50 |
| 1 | 0 net 0 locked | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 2 | -14.50 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 17 | -21.50 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 24 | -25.00 |

Highlights: none recorded.

## Match 2  seed 1053039819  ended tick 1200

4/shield P3 9 (k1 s0 L3 d0) | 7/shield P4 8 (k0 s1 L3 d0) | 5/shield P2 12 (k2 s0 L3 d0) | 3/cloak P1 14 (k0 s7 L0 d3)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 17 | -47.50 |
| 1 | 7 net 7 free | shield | P4 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 12 | -66.25 |
| 2 | 5 net 5 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 9 | -1.50 |
| 3 | 3 net 3 locked | cloak | P1 | 14 | 0 | 7 | 0 | 3 | 0 | 0 | False | 1 | -13.97 |

Highlights:
- t164 star bot 7 (seat 1)
- t230 star bot 3 (seat 3)
- t340 star bot 3 (seat 3)
- t358 star bot 3 (seat 3)
- t405 star bot 3 (seat 3)
- t465 star bot 3 (seat 3)
- t476 died bot 3 (seat 3) lives left 2
- t476 kill bot 5 (seat 2) → bot 3 (seat 3)
- t806 died bot 3 (seat 3) lives left 1
- t806 kill bot 4 (seat 0) → bot 3 (seat 3)
- t918 star bot 3 (seat 3)
- t1138 star bot 3 (seat 3)
- t1153 died bot 3 (seat 3) lives left 0
- t1153 kill bot 5 (seat 2) → bot 3 (seat 3)
