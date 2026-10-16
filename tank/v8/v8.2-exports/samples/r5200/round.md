# Round 5200 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.218e-04. entropy 0.0053.

Partition: 5 6 7 0 / 2 1 3 4

PPO: 0:0.058 1:-0.025 2:-0.134 3:-0.064 4:0.059 5:0.013 6:-0.137 7:0.018

Reward terms, mean per network seat: dense +2.00, taken_out -13.01, place -12.50, idle -5.06, star_denied -0.94, total -29.51, idle windows 10.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1061306843  ended tick 1200

5/shield P2 8 (k0 s1 L3 d0) | 6/shield P3 6 (k0 s1 L2 d1) | 7/shield P1 10 (k0 s2 L3 d0) | 0/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=1 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 17 | -7.75 |
| 1 | 6 net 6 free | shield | P3 | 6 | 0 | 1 | 2 | 1 | 1 | 2 | True | 4 | -80.64 |
| 2 | 7 net 7 free | shield | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 1 | True | 20 | 42.50 |
| 3 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 11 | -67.00 |

Highlights:
- t133 star bot 5 (seat 0)
- t299 star bot 7 (seat 2)
- t300 star bot 7 (seat 2)
- t561 died bot 6 (seat 1) lives left 2 (own_bomb)
- t680 star bot 6 (seat 1)

## Match 2  seed 650290472  ended tick 1200

2/pierce P3 9 (k1 s0 L3 d0) | 1/boost P2 10 (k0 s2 L3 d0) | 3/cloak P1 13 (k1 s3 L2 d1) | 4/shield P4 6 (k0 s1 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 18 | -48.50 |
| 1 | 1 net 1 locked | boost | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 1 | True | 5 | -0.50 |
| 2 | 3 net 3 locked | cloak | P1 | 13 | 1 | 3 | 2 | 1 | 0 | 3 | True | 3 | 11.73 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 1 | 2 | 1 | 0 | 1 | True | 3 | -85.94 |

Highlights:
- t362 died bot 3 (seat 2) lives left 2
- t362 kill bot 2 (seat 0) → bot 3 (seat 2)
- t826 star bot 3 (seat 2)
- t862 star bot 3 (seat 2)
- t901 died bot 4 (seat 3) lives left 2
- t901 kill bot 3 (seat 2) → bot 4 (seat 3)
- t942 star bot 1 (seat 1)
- t950 star bot 1 (seat 1)
- t1033 star bot 4 (seat 3)
- t1081 star bot 3 (seat 2)
