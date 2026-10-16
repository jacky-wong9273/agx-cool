# Round 1980 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.158e-04. entropy 0.0082.

Partition: 1 6 2 0 / 5 7 4 3

PPO: 0:0.040 1:-0.042 2:-0.115 3:-0.137 4:0.567 5:0.040 6:-0.012 7:-0.198

Reward terms, mean per network seat: dense +1.38, taken_out -12.25, place -12.50, idle -4.81, star_denied -0.47, total -28.66, idle windows 9.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 551366451  ended tick 1200

1/boost P1 10 (k0 s2 L3 d0) | 6/shield P2 6 (k0 s0 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0) | 0/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 3 | 52.00 |
| 1 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 12 | -40.33 |
| 2 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 9 | -38.83 |
| 3 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 20 | -45.33 |

Highlights:
- t934 star bot 1 (seat 0)
- t1113 star bot 1 (seat 0)

## Match 2  seed 971614953  ended tick 1200

5/shield P3 8 (k0 s1 L3 d0) | 7/shield P1 11 (k1 s2 L2 d1) | 4/shield P4 7 (k1 s0 L2 d1) | 3/cloak P2 8 (k2 s0 L1 d2)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 7 | -43.00 |
| 1 | 7 net 7 free | shield | P1 | 11 | 1 | 2 | 2 | 1 | 0 | 3 | True | 9 | 22.56 |
| 2 | 4 net 4 free | shield | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 8 | -89.84 |
| 3 | 3 net 3 locked | cloak | P2 | 8 | 2 | 0 | 1 | 2 | 0 | 2 | True | 9 | -46.47 |

Highlights:
- t644 star bot 5 (seat 0)
- t665 died bot 3 (seat 3) lives left 2
- t665 kill bot 7 (seat 1) → bot 3 (seat 3)
- t799 died bot 7 (seat 1) lives left 2
- t799 kill bot 3 (seat 3) → bot 7 (seat 1)
- t840 died bot 4 (seat 2) lives left 2
- t840 kill bot 3 (seat 3) → bot 4 (seat 2)
- t1019 star bot 7 (seat 1)
- t1050 star bot 7 (seat 1)
- t1091 died bot 3 (seat 3) lives left 1
- t1091 kill bot 4 (seat 2) → bot 3 (seat 3)
