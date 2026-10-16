# Round 5620 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.630e-04. entropy 0.0049.

Partition: 0 2 3 5 / 4 1 6 7

PPO: 0:-0.001 1:-0.091 2:-0.007 3:-0.005 4:-0.248 5:0.030 6:0.100 7:-0.074

Reward terms, mean per network seat: dense +5.38, taken_out -22.51, place -12.50, idle -4.12, star_denied -1.88, total -35.63, idle windows 8.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 35080217  ended tick 1200

0/shield P2 14 (k0 s5 L2 d1) | 2/pierce P4 4 (k0 s0 L2 d1) | 3/cloak P1 16 (k0 s6 L2 d1) | 5/shield P3 12 (k2 s0 L3 d0)

m1 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 14 | 0 | 5 | 2 | 1 | 0 | 2 | True | 1 | -23.18 |
| 1 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 15 | -97.05 |
| 2 | 3 net 3 locked | cloak | P1 | 16 | 0 | 6 | 2 | 1 | 0 | 1 | True | 1 | 25.39 |
| 3 | 5 net 5 free | shield | P3 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 6 | -40.25 |

Highlights:
- t209 star bot 3 (seat 2)
- t349 star bot 3 (seat 2)
- t350 star bot 3 (seat 2)
- t650 star bot 3 (seat 2)
- t708 died bot 3 (seat 2) lives left 2
- t708 kill bot 5 (seat 3) → bot 3 (seat 2)
- t789 died bot 0 (seat 0) lives left 2
- t789 kill bot 5 (seat 3) → bot 0 (seat 0)
- t846 star bot 3 (seat 2)
- t864 died bot 2 (seat 1) lives left 2 (own_bomb)
- t875 star bot 3 (seat 2)
- t969 star bot 0 (seat 0)
- t1000 star bot 0 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 119717102  ended tick 1200

4/shield P2 8 (k0 s2 L2 d1) | 1/boost P3 7 (k1 s0 L2 d1) | 6/shield P1 27 (k3 s7 L2 d1) | 7/cloak P4 4 (k0 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 4 | -30.55 |
| 1 | 1 net 1 locked | boost | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 21 | -67.95 |
| 2 | 6 net 6 free | shield | P1 | 27 | 3 | 7 | 2 | 1 | 0 | 3 | True | 3 | 30.76 |
| 3 | 7 net 7 free | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 15 | -82.23 |

Highlights:
- t283 star bot 6 (seat 2)
- t310 star bot 4 (seat 0)
- t386 star bot 6 (seat 2)
- t400 star bot 6 (seat 2)
- t450 star bot 6 (seat 2)
- t535 died bot 6 (seat 2) lives left 2
- t535 kill bot 1 (seat 1) → bot 6 (seat 2)
- t661 star bot 6 (seat 2)
- t701 star bot 6 (seat 2)
- t737 star bot 4 (seat 0)
- t776 died bot 4 (seat 0) lives left 2
- t776 kill bot 6 (seat 2) → bot 4 (seat 0)
- t1010 died bot 1 (seat 1) lives left 2
- t1010 kill bot 6 (seat 2) → bot 1 (seat 1)
- t1080 died bot 7 (seat 3) lives left 2
- t1080 kill bot 6 (seat 2) → bot 7 (seat 3)
- later star pickups omitted (kept the first 8)
