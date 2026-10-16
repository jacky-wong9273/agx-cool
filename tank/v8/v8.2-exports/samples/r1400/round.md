# Round 1400 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.572e-04. entropy 0.0087.

Partition: 5 1 0 6 / 3 4 2 7

PPO: 0:-0.161 1:-0.072 2:-0.144 3:0.037 4:-0.499 5:-0.377 6:-0.191 7:-0.103

Reward terms, mean per network seat: dense +0.12, taken_out -16.14, place -12.50, idle -6.00, star_denied +0.00, total -34.52, idle windows 12.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 212090325  ended tick 1200

5/shield P1 6 (k0 s0 L3 d0) | 1/boost P2 6 (k0 s0 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 19 | -23.00 |
| 1 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 10 | -17.50 |
| 2 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 16 | -21.50 |
| 3 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 19 | -22.00 |

Highlights: none recorded.

## Match 2  seed 641892084  ended tick 1200

3/cloak P4 5 (k1 s0 L1 d2) | 4/shield P1 9 (k1 s0 L3 d0) | 2/pierce P2 7 (k1 s0 L2 d1) | 7/shield P3 7 (k1 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 1 | True | 2 | -130.20 |
| 1 | 4 net 4 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 23 | 41.00 |
| 2 | 2 net 2 locked | pierce | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 5 | -50.68 |
| 3 | 7 net 7 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 2 | -52.27 |

Highlights:
- t167 died bot 3 (seat 0) lives left 2
- t167 kill bot 2 (seat 2) → bot 3 (seat 0)
- t710 died bot 7 (seat 3) lives left 2
- t710 kill bot 4 (seat 1) → bot 7 (seat 3)
- t789 died bot 2 (seat 2) lives left 2
- t789 kill bot 3 (seat 0) → bot 2 (seat 2)
- t934 died bot 3 (seat 0) lives left 1
- t934 kill bot 7 (seat 3) → bot 3 (seat 0)
