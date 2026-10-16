# Round 5380 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.965e-04. entropy 0.0052.

Partition: 3 4 2 7 / 5 1 6 0

PPO: 0:-0.118 1:-0.053 2:-0.009 3:-0.099 4:0.193 5:0.003 6:0.072 7:0.139

Reward terms, mean per network seat: dense +1.25, taken_out -24.50, place -12.50, idle -3.75, star_denied -0.28, total -39.78, idle windows 7.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1047335796  ended tick 1200

3/cloak P2 6 (k0 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 2/pierce P1 8 (k0 s1 L3 d0) | 7/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 5 | -37.08 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 10 | -38.58 |
| 2 | 2 net 2 locked | pierce | P1 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 2 | 50.00 |
| 3 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -45.58 |

Highlights:
- t177 star bot 2 (seat 2)

## Match 2  seed 405167324  ended tick 1200

5/shield P2 12 (k2 s1 L2 d1) | 1/boost P3 5 (k1 s0 L1 d2) | 6/shield P4 0 (k0 s0 L0 d3) | 0/shield P1 17 (k3 s1 L3 d0)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 12 | 2 | 1 | 2 | 1 | 0 | 2 | True | 1 | -33.44 |
| 1 | 1 net 1 locked | boost | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 1 | True | 4 | -110.66 |
| 2 | 6 net 6 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 12 | -161.67 |
| 3 | 0 net 0 locked | shield | P1 | 17 | 3 | 1 | 3 | 0 | 0 | 1 | True | 2 | 58.75 |

Highlights:
- t168 star bot 5 (seat 0)
- t222 died bot 6 (seat 2) lives left 2
- t222 kill bot 0 (seat 3) → bot 6 (seat 2)
- t252 star bot 0 (seat 3)
- t498 died bot 1 (seat 1) lives left 2
- t498 kill bot 0 (seat 3) → bot 1 (seat 1)
- t509 died bot 6 (seat 2) lives left 1
- t509 kill bot 5 (seat 0) → bot 6 (seat 2)
- t552 died bot 5 (seat 0) lives left 2
- t552 kill bot 1 (seat 1) → bot 5 (seat 0)
- t817 died bot 1 (seat 1) lives left 1
- t817 kill bot 5 (seat 0) → bot 1 (seat 1)
- t1150 died bot 6 (seat 2) lives left 0
- t1150 kill bot 0 (seat 3) → bot 6 (seat 2)
