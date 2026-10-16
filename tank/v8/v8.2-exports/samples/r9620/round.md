# Round 9620 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.032e-04. entropy 0.0013.

Partition: 1 5 0 2 / 6 4 7 3

PPO: 0:-0.050 1:0.027 2:0.029 3:0.093 4:0.012 5:1.262 6:-0.061 7:-0.054

Reward terms, mean per network seat: dense +5.38, taken_out -21.04, place -12.50, idle -4.19, star_denied -1.78, total -34.14, idle windows 8.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 534008307  ended tick 1200

1/boost P4 4 (k0 s0 L2 d1) | 5/shield P3 5 (k1 s0 L1 d2) | 0/shield P1 16 (k2 s3 L2 d1) | 2/pierce P2 9 (k1 s0 L3 d0)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 6 | -94.65 |
| 1 | 5 net 5 free | shield | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 13 | -103.49 |
| 2 | 0 net 0 locked | shield | P1 | 16 | 2 | 3 | 2 | 1 | 0 | 3 | True | 1 | 14.82 |
| 3 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 17 | -6.75 |

Highlights:
- t219 died bot 5 (seat 1) lives left 2
- t219 kill bot 0 (seat 2) → bot 5 (seat 1)
- t288 died bot 0 (seat 2) lives left 2
- t288 kill bot 5 (seat 1) → bot 0 (seat 2)
- t774 died bot 1 (seat 0) lives left 2
- t774 kill bot 2 (seat 3) → bot 1 (seat 0)
- t1048 star bot 0 (seat 2)
- t1050 star bot 0 (seat 2)
- t1090 died bot 5 (seat 1) lives left 1
- t1090 kill bot 0 (seat 2) → bot 5 (seat 1)
- t1195 star bot 0 (seat 2)

## Match 2  seed 120144758  ended tick 1200

6/shield P2 15 (k1 s3 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 7/shield P4 4 (k0 s0 L2 d1) | 3/cloak P1 32 (k0 s13 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 15 | 1 | 3 | 3 | 0 | 0 | 1 | True | 3 | 3.25 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -56.00 |
| 2 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 2 | -104.02 |
| 3 | 3 net 3 locked | cloak | P1 | 32 | 0 | 13 | 3 | 0 | 0 | 2 | True | 1 | 73.75 |

Highlights:
- t419 star bot 3 (seat 3)
- t475 star bot 6 (seat 0)
- t483 star bot 3 (seat 3)
- t555 star bot 6 (seat 0)
- t568 star bot 3 (seat 3)
- t572 died bot 7 (seat 2) lives left 2
- t572 kill bot 6 (seat 0) → bot 7 (seat 2)
- t600 star bot 3 (seat 3)
- t652 star bot 6 (seat 0)
- t750 star bot 3 (seat 3)
- later star pickups omitted (kept the first 8)
