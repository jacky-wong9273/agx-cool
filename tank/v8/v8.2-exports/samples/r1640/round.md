# Round 1640 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.416e-04. entropy 0.0085.

Partition: 3 7 6 4 / 0 5 1 2

PPO: 0:0.060 1:0.086 2:-0.006 3:-0.129 4:0.010 5:1.032 6:-0.072 7:0.001

Reward terms, mean per network seat: dense +1.62, taken_out -18.52, place -12.50, idle -4.62, star_denied -0.56, total -34.58, idle windows 9.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1049274911  ended tick 1200

3/cloak P2 6 (k0 s0 L3 d0) | 7/shield P1 12 (k2 s0 L3 d0) | 6/shield P4 2 (k0 s0 L1 d2) | 4/cloak P3 4 (k0 s0 L2 d1)

m1 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -12.00 |
| 1 | 7 net 7 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 2 | 54.50 |
| 2 | 6 net 6 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 3 | -110.74 |
| 3 | 4 net 4 free | cloak | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 19 | -59.14 |

Highlights:
- t785 died bot 6 (seat 2) lives left 2
- t785 kill bot 7 (seat 1) → bot 6 (seat 2)
- t993 died bot 6 (seat 2) lives left 1
- t993 kill bot 7 (seat 1) → bot 6 (seat 2)
- t1109 died bot 4 (seat 3) lives left 2 (own_bomb)

## Match 2  seed 168166589  ended tick 1200

0/shield P2 12 (k0 s3 L3 d0) | 5/shield P4 2 (k0 s0 L1 d2) | 1/boost P1 15 (k1 s3 L3 d0) | 2/pierce P3 10 (k2 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 1 | True | 4 | 1.25 |
| 1 | 5 net 5 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 6 | -128.16 |
| 2 | 1 net 1 locked | boost | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 2 | True | 6 | 54.25 |
| 3 | 2 net 2 locked | pierce | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 10 | -76.62 |

Highlights:
- t572 died bot 5 (seat 1) lives left 2
- t572 kill bot 2 (seat 3) → bot 5 (seat 1)
- t665 died bot 2 (seat 3) lives left 2
- t665 kill bot 1 (seat 2) → bot 2 (seat 3)
- t666 star bot 0 (seat 0)
- t730 star bot 1 (seat 2)
- t750 star bot 1 (seat 2)
- t805 star bot 1 (seat 2)
- t902 died bot 5 (seat 1) lives left 1
- t902 kill bot 2 (seat 3) → bot 5 (seat 1)
- t1070 star bot 0 (seat 0)
- t1185 star bot 0 (seat 0)
