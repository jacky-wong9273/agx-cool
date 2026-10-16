# Round 4360 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.399e-04. entropy 0.0061.

Partition: 0 2 1 6 / 5 4 7 3

PPO: 0:-0.051 1:-0.088 2:-0.064 3:-0.005 4:-0.093 5:-0.118 6:0.429 7:-0.207

Reward terms, mean per network seat: dense +1.50, taken_out -23.58, place -12.50, idle -5.56, star_denied -0.47, total -40.62, idle windows 11.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 232927200  ended tick 1200

0/shield P1 10 (k0 s3 L2 d1) | 2/pierce P2 9 (k1 s0 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 8 | 5.05 |
| 1 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 22 | -8.75 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -60.75 |
| 3 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -62.25 |

Highlights:
- t273 star bot 0 (seat 0)
- t275 died bot 0 (seat 0) lives left 2
- t275 kill bot 2 (seat 1) → bot 0 (seat 0)
- t378 star bot 0 (seat 0)
- t424 star bot 0 (seat 0)

## Match 2  seed 1071057111  ended tick 1200

5/shield P2 7 (k1 s0 L2 d1) | 4/shield P4 4 (k0 s0 L2 d1) | 7/shield P3 7 (k1 s0 L2 d1) | 3/cloak P1 11 (k1 s2 L2 d1)

m2 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 1 | 3 | True | 7 | -64.96 |
| 1 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 3 | -102.83 |
| 2 | 7 net 7 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 6 | -42.96 |
| 3 | 3 net 3 locked | cloak | P1 | 11 | 1 | 2 | 2 | 1 | 0 | 2 | True | 1 | 12.52 |

Highlights:
- t88 star bot 3 (seat 3)
- t405 died bot 5 (seat 0) lives left 2 (own_bomb)
- t442 died bot 3 (seat 3) lives left 2
- t442 kill bot 7 (seat 2) → bot 3 (seat 3)
- t532 died bot 4 (seat 1) lives left 2
- t532 kill bot 5 (seat 0) → bot 4 (seat 1)
- t903 star bot 3 (seat 3)
- t938 died bot 7 (seat 2) lives left 2
- t938 kill bot 3 (seat 3) → bot 7 (seat 2)
