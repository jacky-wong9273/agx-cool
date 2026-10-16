# Round 8240 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.671e-04. entropy 0.0026.

Partition: 3 4 7 0 / 1 6 5 2

PPO: 0:0.049 1:0.066 2:-0.039 3:0.123 4:-0.101 5:-0.073 6:-0.025 7:-0.053

Reward terms, mean per network seat: dense +0.44, taken_out -9.43, place -12.50, idle -6.81, star_denied -0.09, total -28.40, idle windows 13.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 222549414  ended tick 1200

3/cloak P1 9 (k1 s1 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 7/shield P2 7 (k1 s0 L2 d1) | 0/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 9 | 1 | 1 | 2 | 1 | 0 | 1 | True | 4 | 16.46 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -61.75 |
| 2 | 7 net 7 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 2 | -41.15 |
| 3 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 11 | -55.75 |

Highlights:
- t445 died bot 7 (seat 2) lives left 2
- t445 kill bot 3 (seat 0) → bot 7 (seat 2)
- t667 died bot 3 (seat 0) lives left 2
- t667 kill bot 7 (seat 2) → bot 3 (seat 0)
- t774 star bot 3 (seat 0)

## Match 2  seed 150792891  ended tick 1200

1/boost P1 6 (k0 s0 L3 d0) | 6/shield P2 6 (k0 s0 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 17 | -21.50 |
| 1 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 9 | -17.00 |
| 2 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -22.50 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -24.00 |

Highlights: none recorded.
