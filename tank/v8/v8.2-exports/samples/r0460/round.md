# Round 460 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.953e-04. entropy 0.0096.

Partition: 6 4 7 0 / 1 2 5 3

PPO: 0:-0.103 1:-0.115 2:-0.032 3:0.009 4:0.055 5:-0.209 6:0.039 7:-0.449

Reward terms, mean per network seat: dense +3.75, taken_out -30.66, place -12.50, idle -4.75, star_denied -1.12, total -45.28, idle windows 9.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 337362892  ended tick 1200

6/shield P4 4 (k0 s2 L0 d3) | 4/shield P1 14 (k2 s2 L2 d1) | 7/cloak P3 7 (k1 s0 L2 d1) | 0/shield P2 13 (k1 s3 L2 d1)

m1 tally  kills=4 deaths=6 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P4 | 4 | 0 | 2 | 0 | 3 | 0 | 0 | False | 1 | -144.36 |
| 1 | 4 net 4 free | shield | P1 | 14 | 2 | 2 | 2 | 1 | 1 | 1 | True | 10 | 16.70 |
| 2 | 7 net 7 free | cloak | P3 | 7 | 1 | 0 | 2 | 1 | 1 | 3 | True | 8 | -71.94 |
| 3 | 0 net 0 locked | shield | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 3 | True | 6 | -37.40 |

Highlights:
- t139 star bot 4 (seat 1)
- t210 star bot 4 (seat 1)
- t283 died bot 6 (seat 0) lives left 2
- t283 kill bot 4 (seat 1) → bot 6 (seat 0)
- t463 died bot 0 (seat 3) lives left 2
- t463 kill bot 7 (seat 2) → bot 0 (seat 3)
- t654 died bot 4 (seat 1) lives left 2 (own_bomb)
- t685 star bot 6 (seat 0)
- t686 died bot 6 (seat 0) lives left 1
- t686 kill bot 0 (seat 3) → bot 6 (seat 0)
- t809 died bot 7 (seat 2) lives left 2 (own_bomb)
- t823 star bot 6 (seat 0)
- t1076 star bot 0 (seat 3)
- t1107 star bot 0 (seat 3)
- t1118 star bot 0 (seat 3)
- t1162 died bot 6 (seat 0) lives left 0
- t1162 kill bot 4 (seat 1) → bot 6 (seat 0)

## Match 2  seed 54478733  ended tick 1200

1/boost P2 12 (k2 s0 L3 d0) | 2/pierce P3 4 (k0 s0 L2 d1) | 5/shield P1 19 (k1 s5 L3 d0) | 3/cloak P4 2 (k0 s0 L1 d2)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 18 | -4.75 |
| 1 | 2 net 2 locked | pierce | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 16 | -68.23 |
| 2 | 5 net 5 free | shield | P1 | 19 | 1 | 5 | 3 | 0 | 0 | 3 | True | 1 | 62.50 |
| 3 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 0 | False | 16 | -114.79 |

Highlights:
- t399 star bot 5 (seat 2)
- t400 star bot 5 (seat 2)
- t462 died bot 3 (seat 3) lives left 2
- t462 kill bot 1 (seat 0) → bot 3 (seat 3)
- t547 star bot 5 (seat 2)
- t550 star bot 5 (seat 2)
- t628 star bot 5 (seat 2)
- t984 died bot 2 (seat 1) lives left 2
- t984 kill bot 1 (seat 0) → bot 2 (seat 1)
- t1183 died bot 3 (seat 3) lives left 1
- t1183 kill bot 5 (seat 2) → bot 3 (seat 3)
