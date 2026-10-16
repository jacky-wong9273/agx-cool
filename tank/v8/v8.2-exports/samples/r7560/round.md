# Round 7560 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.259e-04. entropy 0.0032.

Partition: 0 1 4 5 / 2 6 3 7

PPO: 0:-0.057 1:0.043 2:0.035 3:0.062 4:-0.121 5:0.097 6:-0.125 7:0.023

Reward terms, mean per network seat: dense +7.75, taken_out -11.34, place -12.50, idle -3.44, star_denied -2.72, total -22.25, idle windows 6.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 508038091  ended tick 1200

0/shield P2 13 (k1 s3 L2 d1) | 1/boost P4 6 (k0 s0 L3 d0) | 4/shield P3 8 (k0 s1 L3 d0) | 5/shield P1 31 (k1 s12 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 2 | True | 3 | -12.23 |
| 1 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -75.50 |
| 2 | 4 net 4 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 5 | -44.25 |
| 3 | 5 net 5 free | shield | P1 | 31 | 1 | 12 | 2 | 1 | 0 | 3 | True | 2 | 44.77 |

Highlights:
- t242 star bot 5 (seat 3)
- t320 star bot 5 (seat 3)
- t538 star bot 5 (seat 3)
- t577 star bot 5 (seat 3)
- t659 star bot 5 (seat 3)
- t701 star bot 5 (seat 3)
- t779 star bot 0 (seat 0)
- t818 died bot 5 (seat 3) lives left 2
- t818 kill bot 0 (seat 0) → bot 5 (seat 3)
- t819 star bot 0 (seat 0)
- t1027 died bot 0 (seat 0) lives left 2
- t1027 kill bot 5 (seat 3) → bot 0 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 600813014  ended tick 1200

2/pierce P1 24 (k0 s10 L2 d1) | 6/shield P3 10 (k0 s3 L2 d1) | 3/cloak P4 9 (k1 s0 L3 d0) | 7/shield P2 10 (k2 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 24 | 0 | 10 | 2 | 1 | 0 | 3 | True | 1 | 59.11 |
| 1 | 6 net 6 free | shield | P3 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 2 | -44.03 |
| 2 | 3 net 3 locked | cloak | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 12 | -66.75 |
| 3 | 7 net 7 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 7 | -39.09 |

Highlights:
- t267 star bot 6 (seat 1)
- t348 star bot 2 (seat 0)
- t350 star bot 2 (seat 0)
- t525 star bot 2 (seat 0)
- t599 star bot 2 (seat 0)
- t600 star bot 2 (seat 0)
- t606 died bot 7 (seat 3) lives left 2
- t606 kill bot 3 (seat 2) → bot 7 (seat 3)
- t634 star bot 2 (seat 0)
- t815 star bot 6 (seat 1)
- t1109 died bot 2 (seat 0) lives left 2
- t1109 kill bot 7 (seat 3) → bot 2 (seat 0)
- t1151 died bot 6 (seat 1) lives left 2
- t1151 kill bot 7 (seat 3) → bot 6 (seat 1)
- later star pickups omitted (kept the first 8)
