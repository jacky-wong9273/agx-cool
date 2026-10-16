# Round 960 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.797e-04. entropy 0.0091.

Partition: 0 4 3 1 / 2 5 6 7

PPO: 0:-0.037 1:-0.121 2:-0.102 3:-0.057 4:-0.405 5:-0.332 6:-0.691 7:-0.062

Reward terms, mean per network seat: dense +2.50, taken_out -10.21, place -12.50, idle -4.12, star_denied -1.12, total -25.46, idle windows 8.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 280173712  ended tick 1200

0/shield P1 26 (k0 s10 L3 d0) | 4/shield P2 10 (k0 s2 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 26 | 0 | 10 | 3 | 0 | 0 | 3 | True | 3 | 67.00 |
| 1 | 4 net 4 free | shield | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 1 | True | 6 | -2.50 |
| 2 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 19 | -62.50 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 4 | -55.50 |

Highlights:
- t210 star bot 4 (seat 1)
- t512 star bot 0 (seat 0)
- t537 star bot 4 (seat 1)
- t591 star bot 0 (seat 0)
- t639 star bot 0 (seat 0)
- t926 star bot 0 (seat 0)
- t956 star bot 0 (seat 0)
- t1018 star bot 0 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 706071991  ended tick 1200

2/pierce P3 4 (k0 s0 L2 d1) | 5/shield P2 6 (k0 s0 L3 d0) | 6/shield P1 9 (k1 s0 L3 d0) | 7/boost P4 4 (k0 s0 L2 d1)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 11 | -96.35 |
| 1 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 6 | -3.00 |
| 2 | 6 net 6 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 8 | 49.00 |
| 3 | 7 net 7 free | boost | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 9 | -99.80 |

Highlights:
- t371 died bot 7 (seat 3) lives left 2 (own_bomb)
- t547 died bot 2 (seat 0) lives left 2
- t547 kill bot 6 (seat 2) → bot 2 (seat 0)
