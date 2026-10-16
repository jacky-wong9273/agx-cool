# Round 80 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.999e-04. entropy 0.0099.

Partition: 6 4 1 7 / 3 5 2 0

PPO: 0:-0.111 1:-0.174 2:-0.045 3:-0.004 4:0.562 5:-0.611 6:-0.656 7:0.176

Reward terms, mean per network seat: dense +0.12, taken_out -53.27, place -12.50, idle -4.69, star_denied -0.56, total -70.89, idle windows 9.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 664303041  ended tick 1200

6/shield P1 4 (k0 s1 L1 d2) | 4/shield P4 2 (k0 s0 L1 d2) | 1/boost P3 2 (k0 s1 L0 d3) | 7/shield P2 3 (k1 s0 L0 d3)

m1 tally  kills=1 deaths=10 suicides=9

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 4 | 0 | 1 | 1 | 2 | 2 | 0 | False | 9 | 3.21 |
| 1 | 4 net 4 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 2 | 3 | True | 13 | -122.38 |
| 2 | 1 net 1 locked | boost | P3 | 2 | 0 | 1 | 0 | 3 | 2 | 0 | False | 6 | -121.58 |
| 3 | 7 net 7 free | shield | P2 | 3 | 1 | 0 | 0 | 3 | 3 | 0 | False | 9 | -85.42 |

Highlights:
- t216 died bot 1 (seat 2) lives left 2 (own_bomb)
- t282 star bot 6 (seat 0)
- t285 died bot 4 (seat 1) lives left 2 (own_bomb)
- t462 died bot 7 (seat 3) lives left 2 (own_bomb)
- t468 died bot 6 (seat 0) lives left 2 (own_bomb)
- t503 star bot 1 (seat 2)
- t690 died bot 7 (seat 3) lives left 1 (own_bomb)
- t965 died bot 1 (seat 2) lives left 1
- t965 kill bot 7 (seat 3) → bot 1 (seat 2)
- t1080 died bot 1 (seat 2) lives left 0 (own_bomb)
- t1121 died bot 4 (seat 1) lives left 1 (own_bomb)
- t1147 died bot 7 (seat 3) lives left 0 (own_bomb)
- t1197 died bot 6 (seat 0) lives left 1 (own_bomb)

## Match 2  seed 785778267  ended tick 1200

3/cloak P3 6 (k0 s0 L3 d0) | 5/shield P1 13 (k3 s1 L1 d2) | 2/pierce P2 10 (k0 s3 L2 d1) | 0/shield P4 3 (k1 s0 L0 d3)

m2 tally  kills=4 deaths=6 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 19 | -51.50 |
| 1 | 5 net 5 free | shield | P1 | 13 | 3 | 1 | 1 | 2 | 1 | 3 | True | 6 | -6.91 |
| 2 | 2 net 2 locked | pierce | P2 | 10 | 0 | 3 | 2 | 1 | 1 | 3 | True | 10 | -42.15 |
| 3 | 0 net 0 locked | shield | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 0 | False | 3 | -140.43 |

Highlights:
- t361 died bot 5 (seat 1) lives left 2
- t361 kill bot 0 (seat 3) → bot 5 (seat 1)
- t463 died bot 2 (seat 2) lives left 2 (own_bomb)
- t464 star bot 5 (seat 1)
- t481 died bot 0 (seat 3) lives left 2
- t481 kill bot 5 (seat 1) → bot 0 (seat 3)
- t636 star bot 2 (seat 2)
- t699 star bot 2 (seat 2)
- t700 star bot 2 (seat 2)
- t821 died bot 0 (seat 3) lives left 1
- t821 kill bot 5 (seat 1) → bot 0 (seat 3)
- t982 died bot 5 (seat 1) lives left 1 (own_bomb)
- t1105 died bot 0 (seat 3) lives left 0
- t1105 kill bot 5 (seat 1) → bot 0 (seat 3)
