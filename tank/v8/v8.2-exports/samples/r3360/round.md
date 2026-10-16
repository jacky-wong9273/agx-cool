# Round 3360 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.718e-04. entropy 0.0070.

Partition: 0 3 5 2 / 1 4 7 6

PPO: 0:-0.180 1:-0.006 2:-0.065 3:-0.063 4:0.016 5:-0.068 6:-0.001 7:-0.112

Reward terms, mean per network seat: dense +0.88, taken_out -10.80, place -12.50, idle -7.00, star_denied -0.38, total -29.80, idle windows 14.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 21706700  ended tick 1200

0/shield P2 6 (k0 s1 L2 d1) | 3/cloak P3 6 (k0 s1 L2 d1) | 5/shield P4 6 (k0 s0 L3 d0) | 2/pierce P1 16 (k2 s2 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 6 | 0 | 1 | 2 | 1 | 0 | 1 | True | 9 | -46.89 |
| 1 | 3 net 3 locked | cloak | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 2 | True | 2 | -55.51 |
| 2 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -71.00 |
| 3 | 2 net 2 locked | pierce | P1 | 16 | 2 | 2 | 3 | 0 | 0 | 2 | True | 2 | 58.00 |

Highlights:
- t450 star bot 0 (seat 0)
- t472 star bot 3 (seat 1)
- t674 died bot 3 (seat 1) lives left 2
- t674 kill bot 2 (seat 3) → bot 3 (seat 1)
- t927 died bot 0 (seat 0) lives left 2
- t927 kill bot 2 (seat 3) → bot 0 (seat 0)
- t943 star bot 2 (seat 3)
- t950 star bot 2 (seat 3)

## Match 2  seed 928075570  ended tick 1200

1/boost P1 6 (k0 s0 L3 d0) | 4/shield P2 6 (k0 s0 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=0 deaths=1 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -8.67 |
| 1 | 4 net 4 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -8.67 |
| 2 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 10 | -1.67 |
| 3 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 22 | -104.04 |

Highlights:
- t727 died bot 6 (seat 3) lives left 2 (own_bomb)
