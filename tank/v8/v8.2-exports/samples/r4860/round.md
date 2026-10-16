# Round 4860 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.699e-04. entropy 0.0056.

Partition: 4 7 0 6 / 1 3 5 2

PPO: 0:-0.104 1:-0.116 2:-0.075 3:-0.003 4:0.245 5:-0.611 6:0.322 7:-0.539

Reward terms, mean per network seat: dense +2.62, taken_out -17.21, place -12.50, idle -4.38, star_denied -1.03, total -32.49, idle windows 8.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 803926641  ended tick 1200

4/shield P4 2 (k0 s0 L1 d2) | 7/shield P1 12 (k2 s0 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0) | 6/shield P2 8 (k0 s1 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 1 | True | 10 | -130.87 |
| 1 | 7 net 7 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 1 | 54.25 |
| 2 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 7 | -44.25 |
| 3 | 6 net 6 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 4 | 0.00 |

Highlights:
- t603 died bot 4 (seat 0) lives left 2
- t603 kill bot 7 (seat 1) → bot 4 (seat 0)
- t700 star bot 6 (seat 3)
- t857 died bot 4 (seat 0) lives left 1
- t857 kill bot 7 (seat 1) → bot 4 (seat 0)

## Match 2  seed 27818523  ended tick 1200

1/boost P4 4 (k0 s0 L2 d1) | 3/cloak P2 16 (k0 s6 L2 d1) | 5/shield P1 17 (k1 s4 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 19 | -113.52 |
| 1 | 3 net 3 locked | cloak | P2 | 16 | 0 | 6 | 2 | 1 | 0 | 2 | True | 7 | -31.05 |
| 2 | 5 net 5 free | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 3 | True | 4 | 57.00 |
| 3 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 18 | -51.50 |

Highlights:
- t298 star bot 3 (seat 1)
- t300 star bot 3 (seat 1)
- t322 star bot 3 (seat 1)
- t409 star bot 3 (seat 1)
- t450 star bot 3 (seat 1)
- t510 died bot 1 (seat 0) lives left 2 (own_bomb)
- t512 star bot 3 (seat 1)
- t600 died bot 3 (seat 1) lives left 2
- t600 kill bot 5 (seat 2) → bot 3 (seat 1)
- t1077 star bot 5 (seat 2)
- t1091 star bot 5 (seat 2)
- later star pickups omitted (kept the first 8)
