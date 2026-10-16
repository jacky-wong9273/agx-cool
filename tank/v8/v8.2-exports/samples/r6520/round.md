# Round 6520 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.432e-04. entropy 0.0041.

Partition: 2 5 4 1 / 3 7 0 6

PPO: 0:-0.065 1:0.028 2:0.071 3:-0.084 4:0.252 5:0.924 6:-0.084 7:-0.062

Reward terms, mean per network seat: dense +6.06, taken_out -22.90, place -12.50, idle -4.00, star_denied -1.97, total -35.30, idle windows 8.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 479485217  ended tick 1200

2/pierce P1 15 (k1 s3 L3 d0) | 5/shield P4 3 (k1 s0 L0 d3) | 4/shield P2 10 (k2 s0 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 2 | True | 10 | 53.50 |
| 1 | 5 net 5 free | shield | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 0 | False | 12 | -142.97 |
| 2 | 4 net 4 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 9 | -23.50 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 16 | -48.75 |

Highlights:
- t519 died bot 5 (seat 1) lives left 2
- t519 kill bot 4 (seat 2) → bot 5 (seat 1)
- t643 star bot 2 (seat 0)
- t671 star bot 2 (seat 0)
- t847 died bot 5 (seat 1) lives left 1
- t847 kill bot 4 (seat 2) → bot 5 (seat 1)
- t900 died bot 4 (seat 2) lives left 2
- t900 kill bot 5 (seat 1) → bot 4 (seat 2)
- t958 star bot 2 (seat 0)
- t1089 died bot 5 (seat 1) lives left 0
- t1089 kill bot 2 (seat 0) → bot 5 (seat 1)

## Match 2  seed 162573799  ended tick 1200

3/cloak P1 39 (k1 s15 L3 d0) | 7/shield P4 7 (k1 s0 L2 d1) | 0/shield P3 8 (k0 s2 L2 d1) | 6/boost P2 9 (k1 s1 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 39 | 1 | 15 | 3 | 0 | 0 | 1 | True | 0 | 80.25 |
| 1 | 7 net 7 free | shield | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 8 | -99.98 |
| 2 | 0 net 0 locked | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 9 | -59.74 |
| 3 | 6 net 6 free | boost | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 0 | -41.22 |

Highlights:
- t200 star bot 3 (seat 0)
- t242 star bot 3 (seat 0)
- t300 star bot 3 (seat 0)
- t321 star bot 3 (seat 0)
- t400 star bot 3 (seat 0)
- t495 died bot 6 (seat 3) lives left 2
- t495 kill bot 7 (seat 1) → bot 6 (seat 3)
- t501 star bot 3 (seat 0)
- t601 star bot 0 (seat 2)
- t619 star bot 3 (seat 0)
- t705 died bot 7 (seat 1) lives left 2
- t705 kill bot 6 (seat 3) → bot 7 (seat 1)
- t1044 died bot 0 (seat 2) lives left 2
- t1044 kill bot 3 (seat 0) → bot 0 (seat 2)
- later star pickups omitted (kept the first 8)
