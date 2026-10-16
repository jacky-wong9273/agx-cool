# Round 2760 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.413e-04. entropy 0.0075.

Partition: 7 1 5 4 / 3 6 2 0

PPO: 0:-0.047 1:-0.069 2:-0.012 3:-0.040 4:1.050 5:-0.517 6:-0.002 7:0.641

Reward terms, mean per network seat: dense +3.88, taken_out -28.27, place -12.50, idle -3.31, star_denied -1.22, total -41.43, idle windows 6.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 906295887  ended tick 1200

7/shield P3 7 (k1 s0 L2 d1) | 1/boost P4 4 (k0 s0 L2 d1) | 5/boost P1 12 (k2 s0 L3 d0) | 4/shield P2 9 (k1 s2 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 2 | -79.55 |
| 1 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 7 | -69.14 |
| 2 | 5 net 5 free | boost | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 7 | 51.00 |
| 3 | 4 net 4 free | shield | P2 | 9 | 1 | 2 | 1 | 2 | 0 | 2 | True | 4 | -65.55 |

Highlights:
- t391 died bot 4 (seat 3) lives left 2
- t391 kill bot 5 (seat 2) → bot 4 (seat 3)
- t483 star bot 4 (seat 3)
- t522 star bot 4 (seat 3)
- t541 died bot 7 (seat 0) lives left 2
- t541 kill bot 4 (seat 3) → bot 7 (seat 0)
- t874 died bot 4 (seat 3) lives left 1
- t874 kill bot 5 (seat 2) → bot 4 (seat 3)
- t1161 died bot 1 (seat 1) lives left 2
- t1161 kill bot 7 (seat 0) → bot 1 (seat 1)

## Match 2  seed 338885789  ended tick 1200

3/cloak P2 13 (k1 s3 L2 d1) | 6/shield P1 20 (k0 s8 L2 d1) | 2/pierce P4 4 (k0 s0 L2 d1) | 0/shield P3 12 (k2 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 2 | True | 3 | -28.52 |
| 1 | 6 net 6 free | shield | P1 | 20 | 0 | 8 | 2 | 1 | 0 | 2 | True | 3 | 19.82 |
| 2 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 16 | -116.23 |
| 3 | 0 net 0 locked | shield | P3 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 11 | -43.25 |

Highlights:
- t384 died bot 2 (seat 2) lives left 2
- t384 kill bot 0 (seat 3) → bot 2 (seat 2)
- t388 star bot 6 (seat 1)
- t425 died bot 6 (seat 1) lives left 2
- t425 kill bot 3 (seat 0) → bot 6 (seat 1)
- t585 star bot 3 (seat 0)
- t600 star bot 3 (seat 0)
- t716 died bot 3 (seat 0) lives left 2
- t716 kill bot 0 (seat 3) → bot 3 (seat 0)
- t743 star bot 6 (seat 1)
- t814 star bot 3 (seat 0)
- t889 star bot 6 (seat 1)
- t912 star bot 6 (seat 1)
- t964 star bot 6 (seat 1)
- later star pickups omitted (kept the first 8)
