# Round 2640 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.540e-04. entropy 0.0076.

Partition: 2 3 0 6 / 1 7 5 4

PPO: 0:0.021 1:0.002 2:-0.016 3:-0.073 4:-0.412 5:0.132 6:-0.028 7:-0.095

Reward terms, mean per network seat: dense +2.62, taken_out -26.85, place -12.50, idle -3.19, star_denied -0.75, total -40.66, idle windows 6.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 643219083  ended tick 1200

2/pierce P3 9 (k1 s0 L3 d0) | 3/cloak P1 12 (k0 s5 L1 d2) | 0/shield P4 4 (k0 s0 L2 d1) | 6/shield P2 10 (k2 s0 L2 d1)

m1 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 15 | -46.75 |
| 1 | 3 net 3 locked | cloak | P1 | 12 | 0 | 5 | 1 | 2 | 0 | 3 | True | 0 | 24.30 |
| 2 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 13 | -113.53 |
| 3 | 6 net 6 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 1 | 2 | True | 9 | -34.57 |

Highlights:
- t131 star bot 3 (seat 1)
- t329 died bot 0 (seat 2) lives left 2
- t329 kill bot 6 (seat 3) → bot 0 (seat 2)
- t690 star bot 3 (seat 1)
- t697 died bot 6 (seat 3) lives left 2 (own_bomb)
- t742 star bot 3 (seat 1)
- t794 died bot 3 (seat 1) lives left 2
- t794 kill bot 2 (seat 0) → bot 3 (seat 1)
- t982 star bot 3 (seat 1)
- t1000 star bot 3 (seat 1)
- t1154 died bot 3 (seat 1) lives left 1
- t1154 kill bot 6 (seat 3) → bot 3 (seat 1)

## Match 2  seed 730003581  ended tick 1200

1/boost P3 7 (k1 s0 L2 d1) | 7/shield P2 9 (k1 s0 L3 d0) | 5/boost P4 2 (k0 s0 L1 d2) | 4/shield P1 16 (k2 s3 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 3 | -60.76 |
| 1 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 4 | -1.25 |
| 2 | 5 net 5 free | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 6 | -114.69 |
| 3 | 4 net 4 free | shield | P1 | 16 | 2 | 3 | 2 | 1 | 0 | 2 | True | 1 | 21.98 |

Highlights:
- t432 died bot 5 (seat 2) lives left 2
- t432 kill bot 1 (seat 0) → bot 5 (seat 2)
- t474 star bot 4 (seat 3)
- t572 died bot 4 (seat 3) lives left 2
- t572 kill bot 7 (seat 1) → bot 4 (seat 3)
- t692 star bot 4 (seat 3)
- t725 star bot 4 (seat 3)
- t953 died bot 1 (seat 0) lives left 2
- t953 kill bot 4 (seat 3) → bot 1 (seat 0)
- t1132 died bot 5 (seat 2) lives left 1
- t1132 kill bot 4 (seat 3) → bot 5 (seat 2)
