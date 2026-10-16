# Round 6320 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.687e-04. entropy 0.0043.

Partition: 6 3 0 2 / 7 4 5 1

PPO: 0:0.086 1:0.032 2:-0.021 3:0.070 4:-0.075 5:0.033 6:-0.094 7:-0.271

Reward terms, mean per network seat: dense +6.69, taken_out -3.42, place -12.50, idle -3.19, star_denied -2.72, total -15.14, idle windows 6.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 247864487  ended tick 1200

6/shield P2 18 (k0 s6 L3 d0) | 3/cloak P1 22 (k0 s8 L3 d0) | 0/shield P3 8 (k0 s1 L3 d0) | 2/pierce P4 8 (k0 s1 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 18 | 0 | 6 | 3 | 0 | 0 | 2 | True | 3 | 7.50 |
| 1 | 3 net 3 locked | cloak | P1 | 22 | 0 | 8 | 3 | 0 | 0 | 1 | True | 0 | 63.00 |
| 2 | 0 net 0 locked | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 1 | -53.25 |
| 3 | 2 net 2 locked | pierce | P4 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 4 | -54.25 |

Highlights:
- t280 star bot 3 (seat 1)
- t320 star bot 3 (seat 1)
- t352 star bot 3 (seat 1)
- t405 star bot 3 (seat 1)
- t521 star bot 3 (seat 1)
- t547 star bot 6 (seat 0)
- t576 star bot 6 (seat 0)
- t669 star bot 6 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 633278399  ended tick 1200

7/shield P2 13 (k1 s2 L3 d0) | 4/shield P3 8 (k0 s1 L3 d0) | 5/shield P1 24 (k0 s10 L2 d1) | 1/boost P4 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 13 | 1 | 2 | 3 | 0 | 0 | 2 | True | 2 | 2.75 |
| 1 | 4 net 4 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 16 | -50.00 |
| 2 | 5 net 5 free | shield | P1 | 24 | 0 | 10 | 2 | 1 | 0 | 1 | True | 6 | 36.42 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 19 | -73.25 |

Highlights:
- t358 star bot 5 (seat 2)
- t400 star bot 5 (seat 2)
- t431 star bot 7 (seat 0)
- t452 star bot 5 (seat 2)
- t550 star bot 5 (seat 2)
- t601 star bot 5 (seat 2)
- t619 star bot 4 (seat 1)
- t653 star bot 7 (seat 0)
- t816 died bot 5 (seat 2) lives left 2
- t816 kill bot 7 (seat 0) → bot 5 (seat 2)
- later star pickups omitted (kept the first 8)
