# Round 4060 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.810e-04. entropy 0.0063.

Partition: 3 2 5 1 / 0 6 7 4

PPO: 0:-0.065 1:0.045 2:-0.028 3:-0.071 4:-0.021 5:-0.015 6:0.098 7:-0.522

Reward terms, mean per network seat: dense +2.12, taken_out -28.29, place -12.50, idle -5.00, star_denied -0.75, total -44.41, idle windows 10.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 283625453  ended tick 1200

3/cloak P4 4 (k0 s1 L1 d2) | 2/pierce P2 12 (k2 s0 L3 d0) | 5/shield P1 13 (k1 s2 L3 d0) | 1/boost P3 5 (k1 s0 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 4 | 0 | 1 | 1 | 2 | 0 | 2 | True | 8 | -104.28 |
| 1 | 2 net 2 locked | pierce | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 15 | -3.25 |
| 2 | 5 net 5 free | shield | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 3 | True | 13 | 49.75 |
| 3 | 1 net 1 locked | boost | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 1 | True | 16 | -114.66 |

Highlights:
- t197 star bot 5 (seat 2)
- t200 star bot 5 (seat 2)
- t437 star bot 3 (seat 0)
- t501 died bot 1 (seat 3) lives left 2
- t501 kill bot 2 (seat 1) → bot 1 (seat 3)
- t826 died bot 3 (seat 0) lives left 2
- t826 kill bot 5 (seat 2) → bot 3 (seat 0)
- t858 died bot 1 (seat 3) lives left 1
- t858 kill bot 2 (seat 1) → bot 1 (seat 3)
- t1074 died bot 3 (seat 0) lives left 1
- t1074 kill bot 1 (seat 3) → bot 3 (seat 0)

## Match 2  seed 691676607  ended tick 1200

0/shield P3 6 (k0 s2 L1 d2) | 6/shield P2 9 (k1 s0 L3 d0) | 7/shield P1 15 (k1 s3 L3 d0) | 4/shield P4 2 (k0 s0 L1 d2)

m2 tally  kills=2 deaths=4 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 6 | 0 | 2 | 1 | 2 | 2 | 3 | True | 3 | -114.58 |
| 1 | 6 net 6 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 15 | -5.75 |
| 2 | 7 net 7 free | shield | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 2 | True | 5 | 55.50 |
| 3 | 4 net 4 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 5 | -118.05 |

Highlights:
- t206 star bot 7 (seat 2)
- t220 star bot 7 (seat 2)
- t257 star bot 7 (seat 2)
- t290 star bot 0 (seat 0)
- t348 died bot 0 (seat 0) lives left 2 (own_bomb)
- t502 star bot 0 (seat 0)
- t730 died bot 4 (seat 3) lives left 2
- t730 kill bot 6 (seat 1) → bot 4 (seat 3)
- t793 died bot 0 (seat 0) lives left 1 (own_bomb)
- t947 died bot 4 (seat 3) lives left 1
- t947 kill bot 7 (seat 2) → bot 4 (seat 3)
