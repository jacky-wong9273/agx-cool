# Round 7060 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.787e-04. entropy 0.0036.

Partition: 4 5 7 2 / 3 0 6 1

PPO: 0:-0.064 1:-0.171 2:-0.033 3:-0.085 4:-0.187 5:0.053 6:0.319 7:-0.112

Reward terms, mean per network seat: dense +7.06, taken_out -18.66, place -12.50, idle -2.62, star_denied -2.25, total -28.97, idle windows 5.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 412234156  ended tick 1200

4/shield P3 12 (k0 s3 L3 d0) | 5/shield P1 25 (k1 s9 L2 d1) | 7/shield P2 13 (k1 s3 L2 d1) | 2/pierce P4 10 (k2 s1 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 12 | 0 | 3 | 3 | 0 | 0 | 3 | True | 3 | -38.75 |
| 1 | 5 net 5 free | shield | P1 | 25 | 1 | 9 | 2 | 1 | 0 | 3 | True | 3 | 43.61 |
| 2 | 7 net 7 free | shield | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 3 | True | 6 | -13.95 |
| 3 | 2 net 2 locked | pierce | P4 | 10 | 2 | 1 | 1 | 2 | 0 | 3 | True | 8 | -96.59 |

Highlights:
- t139 star bot 2 (seat 3)
- t150 star bot 4 (seat 0)
- t362 star bot 5 (seat 1)
- t390 star bot 4 (seat 0)
- t480 star bot 5 (seat 1)
- t522 star bot 5 (seat 1)
- t540 star bot 4 (seat 0)
- t586 star bot 5 (seat 1)
- t803 died bot 2 (seat 3) lives left 2
- t803 kill bot 7 (seat 2) → bot 2 (seat 3)
- t902 died bot 5 (seat 1) lives left 2
- t902 kill bot 2 (seat 3) → bot 5 (seat 1)
- t1024 died bot 7 (seat 2) lives left 2
- t1024 kill bot 2 (seat 3) → bot 7 (seat 2)
- t1136 died bot 2 (seat 3) lives left 1
- t1136 kill bot 5 (seat 1) → bot 2 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 166076170  ended tick 1200

3/cloak P3 9 (k1 s0 L3 d0) | 0/shield P1 17 (k1 s5 L2 d1) | 6/shield P2 10 (k0 s3 L2 d1) | 1/boost P4 7 (k1 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 10 | -45.00 |
| 1 | 0 net 0 locked | shield | P1 | 17 | 1 | 5 | 2 | 1 | 0 | 3 | True | 3 | 30.04 |
| 2 | 6 net 6 free | shield | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 2 | -15.66 |
| 3 | 1 net 1 locked | boost | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 7 | -95.49 |

Highlights:
- t291 star bot 0 (seat 1)
- t303 star bot 0 (seat 1)
- t690 star bot 6 (seat 2)
- t714 star bot 6 (seat 2)
- t728 died bot 1 (seat 3) lives left 2
- t728 kill bot 3 (seat 0) → bot 1 (seat 3)
- t751 star bot 6 (seat 2)
- t778 died bot 0 (seat 1) lives left 2
- t778 kill bot 1 (seat 3) → bot 0 (seat 1)
- t985 died bot 6 (seat 2) lives left 2
- t985 kill bot 0 (seat 1) → bot 6 (seat 2)
- t1089 star bot 0 (seat 1)
- t1100 star bot 0 (seat 1)
- t1170 star bot 0 (seat 1)
