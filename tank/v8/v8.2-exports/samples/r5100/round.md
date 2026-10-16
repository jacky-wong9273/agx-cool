# Round 5100 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.359e-04. entropy 0.0054.

Partition: 7 5 1 4 / 0 2 3 6

PPO: 0:-0.055 1:0.007 2:0.003 3:-0.009 4:-0.082 5:-0.020 6:-0.128 7:-0.424

Reward terms, mean per network seat: dense +1.44, taken_out -20.21, place -12.50, idle -6.81, star_denied -0.38, total -38.46, idle windows 13.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 295985286  ended tick 1200

7/shield P2 9 (k1 s0 L3 d0) | 5/shield P1 11 (k1 s2 L2 d1) | 1/boost P4 5 (k1 s0 L1 d2) | 4/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 22 | -8.50 |
| 1 | 5 net 5 free | shield | P1 | 11 | 1 | 2 | 2 | 1 | 0 | 3 | True | 8 | 5.49 |
| 2 | 1 net 1 locked | boost | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 10 | -145.64 |
| 3 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 18 | -49.50 |

Highlights:
- t149 star bot 5 (seat 1)
- t247 died bot 5 (seat 1) lives left 2
- t247 kill bot 1 (seat 2) → bot 5 (seat 1)
- t323 died bot 1 (seat 2) lives left 2
- t323 kill bot 5 (seat 1) → bot 1 (seat 2)
- t353 star bot 5 (seat 1)
- t623 died bot 1 (seat 2) lives left 1
- t623 kill bot 7 (seat 0) → bot 1 (seat 2)

## Match 2  seed 698089867  ended tick 1200

0/shield P2 8 (k0 s2 L2 d1) | 2/pierce P1 9 (k1 s0 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 9 | -38.00 |
| 1 | 2 net 2 locked | pierce | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 4 | 49.50 |
| 2 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 17 | -59.50 |
| 3 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 21 | -61.50 |

Highlights:
- t456 star bot 0 (seat 0)
- t629 died bot 0 (seat 0) lives left 2
- t629 kill bot 2 (seat 1) → bot 0 (seat 0)
- t877 star bot 0 (seat 0)
