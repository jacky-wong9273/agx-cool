# Round 2320 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.857e-04. entropy 0.0079.

Partition: 1 7 5 6 / 2 3 4 0

PPO: 0:-0.137 1:-0.012 2:-0.060 3:-0.179 4:0.626 5:-0.013 6:0.041 7:-0.292

Reward terms, mean per network seat: dense +1.81, taken_out -12.27, place -12.50, idle -7.19, star_denied -0.56, total -30.71, idle windows 14.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 205959717  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 7/shield P4 4 (k0 s0 L2 d1) | 5/shield P2 8 (k0 s1 L3 d0) | 6/cloak P1 9 (k1 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 18 | -49.75 |
| 1 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 13 | -94.57 |
| 2 | 5 net 5 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 19 | -8.50 |
| 3 | 6 net 6 free | cloak | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 15 | 44.75 |

Highlights:
- t130 star bot 5 (seat 2)
- t845 died bot 7 (seat 1) lives left 2
- t845 kill bot 6 (seat 3) → bot 7 (seat 1)

## Match 2  seed 327616366  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 3/cloak P1 17 (k1 s5 L2 d1) | 4/cloak P4 2 (k0 s0 L1 d2) | 0/shield P2 12 (k2 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -53.25 |
| 1 | 3 net 3 locked | cloak | P1 | 17 | 1 | 5 | 2 | 1 | 0 | 3 | True | 7 | 45.13 |
| 2 | 4 net 4 free | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 9 | -128.22 |
| 3 | 0 net 0 locked | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 10 | -1.25 |

Highlights:
- t660 star bot 3 (seat 1)
- t700 died bot 4 (seat 2) lives left 2
- t700 kill bot 0 (seat 3) → bot 4 (seat 2)
- t827 died bot 4 (seat 2) lives left 1
- t827 kill bot 3 (seat 1) → bot 4 (seat 2)
- t841 star bot 3 (seat 1)
- t905 star bot 3 (seat 1)
- t959 star bot 3 (seat 1)
- t1009 star bot 3 (seat 1)
- t1049 died bot 3 (seat 1) lives left 2
- t1049 kill bot 0 (seat 3) → bot 3 (seat 1)
