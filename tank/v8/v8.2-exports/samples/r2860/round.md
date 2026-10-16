# Round 2860 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.303e-04. entropy 0.0074.

Partition: 3 6 5 2 / 0 7 1 4

PPO: 0:-0.081 1:-0.110 2:-0.022 3:0.053 4:0.082 5:0.196 6:-0.069 7:0.174

Reward terms, mean per network seat: dense +2.00, taken_out -15.81, place -12.50, idle -5.06, star_denied -0.84, total -32.21, idle windows 10.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 230507807  ended tick 1200

3/cloak P1 18 (k0 s8 L1 d2) | 6/shield P2 11 (k1 s1 L3 d0) | 5/boost P4 6 (k0 s0 L3 d0) | 2/pierce P3 9 (k1 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 18 | 0 | 8 | 1 | 2 | 0 | 1 | True | 1 | -3.96 |
| 1 | 6 net 6 free | shield | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 5 | -0.50 |
| 2 | 5 net 5 free | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 15 | -69.75 |
| 3 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 19 | -49.25 |

Highlights:
- t100 star bot 3 (seat 0)
- t162 star bot 3 (seat 0)
- t180 died bot 3 (seat 0) lives left 2
- t180 kill bot 2 (seat 3) → bot 3 (seat 0)
- t464 star bot 6 (seat 1)
- t535 star bot 3 (seat 0)
- t572 star bot 3 (seat 0)
- t613 star bot 3 (seat 0)
- t856 star bot 3 (seat 0)
- t910 star bot 3 (seat 0)
- t977 died bot 3 (seat 0) lives left 1
- t977 kill bot 6 (seat 1) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 792629708  ended tick 1200

0/shield P1 9 (k1 s0 L3 d0) | 7/shield P3 4 (k0 s0 L2 d1) | 1/boost P2 6 (k0 s0 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 4 | 51.00 |
| 1 | 7 net 7 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 19 | -86.35 |
| 2 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 15 | -8.50 |
| 3 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 3 | -90.40 |

Highlights:
- t590 died bot 4 (seat 3) lives left 2 (own_bomb)
- t872 died bot 7 (seat 1) lives left 2
- t872 kill bot 0 (seat 0) → bot 7 (seat 1)
