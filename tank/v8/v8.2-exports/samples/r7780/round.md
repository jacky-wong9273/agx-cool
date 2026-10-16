# Round 7780 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.051e-04. entropy 0.0030.

Partition: 1 2 4 6 / 0 5 3 7

PPO: 0:-0.041 1:0.020 2:0.012 3:-0.022 4:-0.184 5:1.212 6:-0.189 7:0.337

Reward terms, mean per network seat: dense +4.12, taken_out -25.21, place -12.50, idle -3.19, star_denied -1.41, total -38.18, idle windows 6.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 402934254  ended tick 1200

1/boost P2 9 (k1 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0) | 4/shield P1 14 (k0 s5 L2 d1) | 6/shield P3 8 (k0 s1 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 16 | -7.00 |
| 1 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 13 | -69.00 |
| 2 | 4 net 4 free | shield | P1 | 14 | 0 | 5 | 2 | 1 | 0 | 3 | True | 4 | 28.31 |
| 3 | 6 net 6 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 2 | -41.25 |

Highlights:
- t274 star bot 6 (seat 3)
- t674 star bot 4 (seat 2)
- t750 star bot 4 (seat 2)
- t801 star bot 4 (seat 2)
- t814 died bot 4 (seat 2) lives left 2
- t814 kill bot 1 (seat 0) → bot 4 (seat 2)
- t940 star bot 4 (seat 2)
- t952 star bot 4 (seat 2)

## Match 2  seed 595397814  ended tick 1200

0/shield P1 18 (k2 s4 L2 d1) | 5/boost P4 6 (k0 s2 L1 d2) | 3/cloak P3 10 (k0 s3 L2 d1) | 7/shield P2 13 (k3 s0 L2 d1)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 18 | 2 | 4 | 2 | 1 | 0 | 3 | True | 2 | 31.04 |
| 1 | 5 net 5 free | boost | P4 | 6 | 0 | 2 | 1 | 2 | 0 | 1 | True | 2 | -127.35 |
| 2 | 3 net 3 locked | cloak | P3 | 10 | 0 | 3 | 2 | 1 | 0 | 1 | True | 9 | -85.08 |
| 3 | 7 net 7 free | shield | P2 | 13 | 3 | 0 | 2 | 1 | 0 | 2 | True | 3 | -35.10 |

Highlights:
- t248 star bot 0 (seat 0)
- t250 star bot 0 (seat 0)
- t400 died bot 3 (seat 2) lives left 2
- t400 kill bot 7 (seat 3) → bot 3 (seat 2)
- t522 star bot 0 (seat 0)
- t547 died bot 7 (seat 3) lives left 2
- t547 kill bot 0 (seat 0) → bot 7 (seat 3)
- t551 star bot 0 (seat 0)
- t591 died bot 5 (seat 1) lives left 2
- t591 kill bot 7 (seat 3) → bot 5 (seat 1)
- t736 star bot 3 (seat 2)
- t750 star bot 3 (seat 2)
- t760 star bot 5 (seat 1)
- t778 died bot 0 (seat 0) lives left 2
- t778 kill bot 7 (seat 3) → bot 0 (seat 0)
- t818 died bot 5 (seat 1) lives left 1
- t818 kill bot 0 (seat 0) → bot 5 (seat 1)
- t894 star bot 3 (seat 2)
- later star pickups omitted (kept the first 8)
