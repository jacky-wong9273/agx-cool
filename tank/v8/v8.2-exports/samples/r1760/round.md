# Round 1760 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.330e-04. entropy 0.0084.

Partition: 0 6 3 5 / 7 1 2 4

PPO: 0:0.026 1:-0.051 2:-0.093 3:-0.031 4:-0.106 5:0.026 6:1.580 7:-0.495

Reward terms, mean per network seat: dense +5.06, taken_out -13.69, place -12.50, idle -4.75, star_denied -1.69, total -27.57, idle windows 9.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 182785014  ended tick 1200

0/shield P1 20 (k0 s7 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1) | 3/cloak P2 9 (k1 s0 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 20 | 0 | 7 | 3 | 0 | 0 | 2 | True | 1 | 63.00 |
| 1 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 6 | -113.53 |
| 2 | 3 net 3 locked | cloak | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 17 | -8.25 |
| 3 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 21 | -53.25 |

Highlights:
- t179 star bot 0 (seat 0)
- t207 died bot 6 (seat 1) lives left 2
- t207 kill bot 3 (seat 2) → bot 6 (seat 1)
- t274 star bot 0 (seat 0)
- t331 star bot 0 (seat 0)
- t406 star bot 0 (seat 0)
- t665 star bot 0 (seat 0)
- t725 star bot 0 (seat 0)
- t1037 star bot 0 (seat 0)

## Match 2  seed 356588499  ended tick 1200

7/shield P2 11 (k1 s2 L2 d1) | 1/boost P1 24 (k2 s8 L1 d2) | 2/pierce P3 9 (k1 s1 L2 d1) | 4/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 0 | False | 6 | -2.29 |
| 1 | 1 net 1 locked | boost | P1 | 24 | 2 | 8 | 1 | 2 | 0 | 3 | True | 2 | 21.09 |
| 2 | 2 net 2 locked | pierce | P3 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 2 | -54.05 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -73.25 |

Highlights:
- t267 star bot 1 (seat 1)
- t571 star bot 1 (seat 1)
- t643 died bot 1 (seat 1) lives left 2
- t643 kill bot 7 (seat 0) → bot 1 (seat 1)
- t779 star bot 1 (seat 1)
- t803 star bot 1 (seat 1)
- t826 star bot 1 (seat 1)
- t890 star bot 1 (seat 1)
- t894 star bot 7 (seat 0)
- t953 star bot 7 (seat 0)
- t1033 died bot 2 (seat 2) lives left 2
- t1033 kill bot 1 (seat 1) → bot 2 (seat 2)
- t1071 died bot 1 (seat 1) lives left 1
- t1071 kill bot 2 (seat 2) → bot 1 (seat 1)
- t1173 died bot 7 (seat 0) lives left 2
- t1173 kill bot 1 (seat 1) → bot 7 (seat 0)
- later star pickups omitted (kept the first 8)
