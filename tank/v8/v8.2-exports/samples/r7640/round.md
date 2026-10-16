# Round 7640 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.181e-04. entropy 0.0031.

Partition: 1 5 2 7 / 4 0 6 3

PPO: 0:0.054 1:0.023 2:-0.115 3:-0.128 4:-0.083 5:0.125 6:-0.645 7:0.528

Reward terms, mean per network seat: dense +2.81, taken_out -24.60, place -12.50, idle -4.06, star_denied -0.75, total -39.10, idle windows 8.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 464200888  ended tick 1200

1/boost P4 6 (k0 s0 L3 d0) | 5/shield P1 16 (k2 s4 L1 d2) | 2/pierce P2 8 (k2 s0 L1 d2) | 7/shield P3 7 (k1 s0 L2 d1)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 16 | -69.00 |
| 1 | 5 net 5 free | shield | P1 | 16 | 2 | 4 | 1 | 2 | 0 | 3 | True | 1 | 14.65 |
| 2 | 2 net 2 locked | pierce | P2 | 8 | 2 | 0 | 1 | 2 | 0 | 3 | True | 6 | -44.39 |
| 3 | 7 net 7 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 7 | -67.91 |

Highlights:
- t394 star bot 5 (seat 1)
- t490 died bot 2 (seat 2) lives left 2
- t490 kill bot 5 (seat 1) → bot 2 (seat 2)
- t533 died bot 5 (seat 1) lives left 2
- t533 kill bot 7 (seat 3) → bot 5 (seat 1)
- t862 died bot 7 (seat 3) lives left 2
- t862 kill bot 2 (seat 2) → bot 7 (seat 3)
- t1037 star bot 5 (seat 1)
- t1083 star bot 5 (seat 1)
- t1100 star bot 5 (seat 1)
- t1122 died bot 5 (seat 1) lives left 1
- t1122 kill bot 2 (seat 2) → bot 5 (seat 1)
- t1165 died bot 2 (seat 2) lives left 1
- t1165 kill bot 5 (seat 1) → bot 2 (seat 2)

## Match 2  seed 501115715  ended tick 1200

4/shield P3 6 (k0 s0 L3 d0) | 0/shield P2 8 (k0 s1 L3 d0) | 6/shield P1 16 (k2 s3 L2 d1) | 3/cloak P4 2 (k0 s0 L1 d2)

m2 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 20 | -52.00 |
| 1 | 0 net 0 locked | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 1 | 0.25 |
| 2 | 6 net 6 free | shield | P1 | 16 | 2 | 3 | 2 | 1 | 1 | 0 | False | 5 | 56.39 |
| 3 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 9 | -150.81 |

Highlights:
- t292 star bot 6 (seat 2)
- t300 star bot 6 (seat 2)
- t397 died bot 3 (seat 3) lives left 2
- t397 kill bot 6 (seat 2) → bot 3 (seat 3)
- t418 star bot 0 (seat 1)
- t522 died bot 3 (seat 3) lives left 1
- t522 kill bot 6 (seat 2) → bot 3 (seat 3)
- t701 star bot 6 (seat 2)
- t1191 died bot 6 (seat 2) lives left 2 (own_bomb)
