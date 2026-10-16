# Round 9980 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.000e-04. entropy 0.0010.

Partition: 0 6 7 3 / 2 5 1 4

PPO: 0:-0.026 1:-0.007 2:0.031 3:0.025 4:-0.307 5:-0.018 6:-0.075 7:0.017

Reward terms, mean per network seat: dense +1.62, taken_out -17.83, place -12.50, idle -3.75, star_denied -0.56, total -33.02, idle windows 7.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 479114651  ended tick 1200

0/shield P1 14 (k2 s1 L3 d0) | 6/shield P3 8 (k0 s1 L3 d0) | 7/shield P4 6 (k0 s0 L3 d0) | 3/cloak P2 8 (k0 s3 L1 d2)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 14 | 2 | 1 | 3 | 0 | 0 | 1 | True | 1 | 55.50 |
| 1 | 6 net 6 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 18 | -48.00 |
| 2 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 13 | -68.75 |
| 3 | 3 net 3 locked | cloak | P2 | 8 | 0 | 3 | 1 | 2 | 0 | 2 | True | 1 | -72.30 |

Highlights:
- t157 star bot 6 (seat 1)
- t388 died bot 3 (seat 3) lives left 2
- t388 kill bot 0 (seat 0) → bot 3 (seat 3)
- t621 star bot 3 (seat 3)
- t741 died bot 3 (seat 3) lives left 1
- t741 kill bot 0 (seat 0) → bot 3 (seat 3)
- t1064 star bot 3 (seat 3)
- t1153 star bot 3 (seat 3)
- t1178 star bot 0 (seat 0)

## Match 2  seed 629256385  ended tick 1200

2/pierce P1 12 (k2 s0 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 2 (k0 s0 L1 d2) | 4/shield P2 8 (k0 s1 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 2 | 53.75 |
| 1 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 8 | -44.75 |
| 2 | 1 net 1 locked | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 1 | -133.08 |
| 3 | 4 net 4 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 16 | -6.50 |

Highlights:
- t200 star bot 4 (seat 3)
- t541 died bot 1 (seat 2) lives left 2
- t541 kill bot 2 (seat 0) → bot 1 (seat 2)
- t755 died bot 1 (seat 2) lives left 1
- t755 kill bot 2 (seat 0) → bot 1 (seat 2)
