# Round 2240 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.932e-04. entropy 0.0080.

Partition: 1 5 3 7 / 0 2 4 6

PPO: 0:-0.028 1:-0.082 2:0.061 3:-0.011 4:0.685 5:0.008 6:-0.314 7:-0.113

Reward terms, mean per network seat: dense +1.19, taken_out -12.31, place -12.50, idle -5.88, star_denied -0.28, total -29.78, idle windows 11.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 243668842  ended tick 1200

1/boost P1 9 (k1 s0 L3 d0) | 5/shield P3 4 (k0 s0 L2 d1) | 3/cloak P2 9 (k1 s0 L3 d0) | 7/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 22 | 16.50 |
| 1 | 5 net 5 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 13 | -80.62 |
| 2 | 3 net 3 locked | cloak | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 4 | 25.00 |
| 3 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 12 | -84.51 |

Highlights:
- t832 died bot 7 (seat 3) lives left 2
- t832 kill bot 3 (seat 2) → bot 7 (seat 3)
- t919 died bot 5 (seat 1) lives left 2
- t919 kill bot 1 (seat 0) → bot 5 (seat 1)

## Match 2  seed 419049885  ended tick 1200

0/shield P3 6 (k0 s1 L2 d1) | 2/pierce P1 15 (k3 s0 L3 d0) | 4/shield P4 4 (k0 s1 L1 d2) | 6/shield P2 8 (k0 s1 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 11 | -51.35 |
| 1 | 2 net 2 locked | pierce | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 3 | True | 16 | 50.25 |
| 2 | 4 net 4 free | shield | P4 | 4 | 0 | 1 | 1 | 2 | 0 | 3 | True | 7 | -109.50 |
| 3 | 6 net 6 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 9 | -4.00 |

Highlights:
- t177 star bot 0 (seat 0)
- t261 star bot 6 (seat 3)
- t368 star bot 4 (seat 2)
- t610 died bot 4 (seat 2) lives left 2
- t610 kill bot 2 (seat 1) → bot 4 (seat 2)
- t1107 died bot 4 (seat 2) lives left 1
- t1107 kill bot 2 (seat 1) → bot 4 (seat 2)
- t1136 died bot 0 (seat 0) lives left 2
- t1136 kill bot 2 (seat 1) → bot 0 (seat 0)
