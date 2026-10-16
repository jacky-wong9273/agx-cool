# Round 8740 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.348e-04. entropy 0.0021.

Partition: 3 5 0 1 / 4 7 2 6

PPO: 0:0.066 1:0.066 2:-0.027 3:0.179 4:0.108 5:0.018 6:-0.208 7:0.006

Reward terms, mean per network seat: dense +5.06, taken_out -26.68, place -12.50, idle -4.12, star_denied -1.41, total -39.65, idle windows 8.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 108987711  ended tick 1200

3/cloak P3 8 (k0 s4 L0 d3) | 5/shield P4 6 (k0 s0 L3 d0) | 0/shield P2 16 (k0 s8 L0 d3) | 1/boost P1 24 (k6 s0 L3 d0)

m1 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 8 | 0 | 4 | 0 | 3 | 0 | 0 | False | 2 | -156.32 |
| 1 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 16 | -71.00 |
| 2 | 0 net 0 locked | shield | P2 | 16 | 0 | 8 | 0 | 3 | 0 | 0 | False | 0 | -43.80 |
| 3 | 1 net 1 locked | boost | P1 | 24 | 6 | 0 | 3 | 0 | 0 | 3 | True | 14 | 58.00 |

Highlights:
- t169 star bot 3 (seat 0)
- t192 star bot 0 (seat 2)
- t215 star bot 3 (seat 0)
- t232 star bot 0 (seat 2)
- t261 star bot 0 (seat 2)
- t289 died bot 3 (seat 0) lives left 2
- t289 kill bot 1 (seat 3) → bot 3 (seat 0)
- t302 star bot 0 (seat 2)
- t460 star bot 3 (seat 0)
- t533 star bot 0 (seat 2)
- t546 died bot 3 (seat 0) lives left 1
- t546 kill bot 1 (seat 3) → bot 3 (seat 0)
- t673 died bot 0 (seat 2) lives left 2
- t673 kill bot 1 (seat 3) → bot 0 (seat 2)
- t692 died bot 3 (seat 0) lives left 0
- t692 kill bot 1 (seat 3) → bot 3 (seat 0)
- t1015 died bot 0 (seat 2) lives left 1
- t1015 kill bot 1 (seat 3) → bot 0 (seat 2)
- t1144 died bot 0 (seat 2) lives left 0
- t1144 kill bot 1 (seat 3) → bot 0 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 36038660  ended tick 1200

4/shield P3 6 (k0 s0 L3 d0) | 7/shield P1 12 (k0 s4 L2 d1) | 2/pierce P4 6 (k0 s0 L3 d0) | 6/shield P2 9 (k1 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 4 | -53.50 |
| 1 | 7 net 7 free | shield | P1 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 7 | 10.42 |
| 2 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 21 | -62.00 |
| 3 | 6 net 6 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 2 | 1.00 |

Highlights:
- t254 star bot 7 (seat 1)
- t400 died bot 7 (seat 1) lives left 2
- t400 kill bot 6 (seat 3) → bot 7 (seat 1)
- t690 star bot 7 (seat 1)
- t702 star bot 7 (seat 1)
- t750 star bot 7 (seat 1)
