# Round 8940 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.247e-04. entropy 0.0020.

Partition: 1 4 5 2 / 7 3 6 0

PPO: 0:-0.021 1:0.008 2:0.020 3:-0.017 4:0.011 5:-0.035 6:0.293 7:-0.056

Reward terms, mean per network seat: dense +3.81, taken_out -20.35, place -12.50, idle -6.12, star_denied -1.22, total -36.38, idle windows 12.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1053980359  ended tick 1200

1/boost P1 6 (k0 s0 L3 d0) | 4/shield P2 6 (k0 s0 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -24.50 |
| 1 | 4 net 4 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -24.50 |
| 2 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 14 | -19.50 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -24.50 |

Highlights: none recorded.

## Match 2  seed 601081630  ended tick 1200

7/shield P4 10 (k2 s0 L2 d1) | 3/cloak P1 17 (k1 s5 L2 d1) | 6/shield P2 16 (k2 s3 L2 d1) | 0/shield P3 12 (k0 s5 L1 d2)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 4 | -79.33 |
| 1 | 3 net 3 locked | cloak | P1 | 17 | 1 | 5 | 2 | 1 | 0 | 2 | True | 4 | 33.07 |
| 2 | 6 net 6 free | shield | P2 | 16 | 2 | 3 | 2 | 1 | 0 | 3 | True | 3 | -35.27 |
| 3 | 0 net 0 locked | shield | P3 | 12 | 0 | 5 | 1 | 2 | 0 | 2 | True | 1 | -116.50 |

Highlights:
- t135 star bot 0 (seat 3)
- t300 star bot 0 (seat 3)
- t309 star bot 6 (seat 2)
- t353 died bot 0 (seat 3) lives left 2
- t353 kill bot 7 (seat 0) → bot 0 (seat 3)
- t423 star bot 3 (seat 1)
- t431 died bot 6 (seat 2) lives left 2
- t431 kill bot 3 (seat 1) → bot 6 (seat 2)
- t445 star bot 0 (seat 3)
- t455 star bot 0 (seat 3)
- t608 died bot 0 (seat 3) lives left 1
- t608 kill bot 7 (seat 0) → bot 0 (seat 3)
- t639 star bot 3 (seat 1)
- t650 star bot 3 (seat 1)
- t897 died bot 3 (seat 1) lives left 2
- t897 kill bot 6 (seat 2) → bot 3 (seat 1)
- t975 died bot 7 (seat 0) lives left 2
- t975 kill bot 6 (seat 2) → bot 7 (seat 0)
- later star pickups omitted (kept the first 8)
