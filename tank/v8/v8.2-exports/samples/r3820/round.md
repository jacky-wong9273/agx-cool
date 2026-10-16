# Round 3820 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.131e-04. entropy 0.0066.

Partition: 0 3 7 1 / 5 4 2 6

PPO: 0:-0.128 1:0.031 2:-0.013 3:0.062 4:-0.099 5:-0.068 6:-0.167 7:-0.014

Reward terms, mean per network seat: dense +1.88, taken_out -23.37, place -12.50, idle -5.88, star_denied -0.38, total -40.25, idle windows 11.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 848234018  ended tick 1200

0/shield P2 9 (k1 s0 L3 d0) | 3/cloak P4 2 (k0 s0 L1 d2) | 7/shield P1 15 (k1 s3 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 18 | -7.25 |
| 1 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 8 | -115.89 |
| 2 | 7 net 7 free | shield | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 1 | True | 9 | 53.50 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -52.75 |

Highlights:
- t339 star bot 7 (seat 2)
- t350 star bot 7 (seat 2)
- t407 star bot 7 (seat 2)
- t772 died bot 3 (seat 1) lives left 2
- t772 kill bot 0 (seat 0) → bot 3 (seat 1)
- t974 died bot 3 (seat 1) lives left 1
- t974 kill bot 7 (seat 2) → bot 3 (seat 1)

## Match 2  seed 344663448  ended tick 1200

5/shield P2 8 (k0 s1 L3 d0) | 4/shield P1 11 (k3 s0 L1 d2) | 2/pierce P4 5 (k1 s0 L1 d2) | 6/shield P3 7 (k1 s0 L2 d1)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 10 | -4.00 |
| 1 | 4 net 4 free | shield | P1 | 11 | 3 | 0 | 1 | 2 | 0 | 3 | True | 10 | -17.03 |
| 2 | 2 net 2 locked | pierce | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 2 | True | 4 | -128.91 |
| 3 | 6 net 6 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 11 | -49.67 |

Highlights:
- t440 died bot 4 (seat 1) lives left 2
- t440 kill bot 2 (seat 2) → bot 4 (seat 1)
- t583 died bot 2 (seat 2) lives left 2
- t583 kill bot 4 (seat 1) → bot 2 (seat 2)
- t782 died bot 2 (seat 2) lives left 1
- t782 kill bot 4 (seat 1) → bot 2 (seat 2)
- t837 died bot 4 (seat 1) lives left 1
- t837 kill bot 6 (seat 3) → bot 4 (seat 1)
- t963 star bot 5 (seat 0)
- t1141 died bot 6 (seat 3) lives left 2
- t1141 kill bot 4 (seat 1) → bot 6 (seat 3)
