# Round 4740 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.868e-04. entropy 0.0057.

Partition: 3 2 5 4 / 7 1 0 6

PPO: 0:-0.013 1:0.007 2:-0.030 3:-0.139 4:0.436 5:-0.208 6:-0.064 7:-0.083

Reward terms, mean per network seat: dense +5.94, taken_out -5.89, place -12.50, idle -6.94, star_denied -2.44, total -21.83, idle windows 13.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 12306539  ended tick 1200

3/cloak P1 38 (k0 s16 L3 d0) | 2/pierce P2 6 (k0 s0 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=0 deaths=1 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 38 | 0 | 16 | 3 | 0 | 0 | 3 | True | 1 | 81.50 |
| 1 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 24 | -37.00 |
| 2 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 24 | -37.00 |
| 3 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 22 | -108.49 |

Highlights:
- t157 star bot 3 (seat 0)
- t185 star bot 3 (seat 0)
- t351 star bot 3 (seat 0)
- t440 star bot 3 (seat 0)
- t481 star bot 3 (seat 0)
- t564 star bot 3 (seat 0)
- t604 star bot 3 (seat 0)
- t680 star bot 3 (seat 0)
- t728 died bot 4 (seat 3) lives left 2 (own_bomb)
- later star pickups omitted (kept the first 8)

## Match 2  seed 272279706  ended tick 1200

7/shield P2 9 (k1 s0 L3 d0) | 1/boost P3 8 (k0 s2 L2 d1) | 0/shield P1 22 (k0 s8 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 10 | -4.50 |
| 1 | 1 net 1 locked | boost | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 6 | -59.13 |
| 2 | 0 net 0 locked | shield | P1 | 22 | 0 | 8 | 3 | 0 | 0 | 3 | True | 2 | 64.50 |
| 3 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 22 | -74.50 |

Highlights:
- t237 star bot 0 (seat 2)
- t251 star bot 0 (seat 2)
- t350 star bot 0 (seat 2)
- t400 star bot 0 (seat 2)
- t450 star bot 0 (seat 2)
- t660 star bot 1 (seat 1)
- t705 star bot 1 (seat 1)
- t838 star bot 0 (seat 2)
- t1011 died bot 1 (seat 1) lives left 2
- t1011 kill bot 7 (seat 0) → bot 1 (seat 1)
- later star pickups omitted (kept the first 8)
