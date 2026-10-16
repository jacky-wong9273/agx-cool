# Round 5860 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.300e-04. entropy 0.0047.

Partition: 2 7 0 4 / 3 6 1 5

PPO: 0:-0.079 1:-0.045 2:-0.002 3:0.042 4:-0.145 5:-0.149 6:-0.076 7:0.026

Reward terms, mean per network seat: dense +5.50, taken_out -21.51, place -12.50, idle -4.19, star_denied -1.78, total -34.48, idle windows 8.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 623189704  ended tick 1200

2/pierce P4 7 (k1 s0 L2 d1) | 7/shield P2 10 (k2 s0 L2 d1) | 0/shield P1 24 (k0 s10 L2 d1) | 4/shield P3 8 (k0 s1 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 12 | -100.77 |
| 1 | 7 net 7 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 1 | True | 6 | -33.39 |
| 2 | 0 net 0 locked | shield | P1 | 24 | 0 | 10 | 2 | 1 | 0 | 3 | True | 1 | 45.47 |
| 3 | 4 net 4 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 19 | -51.00 |

Highlights:
- t137 star bot 0 (seat 2)
- t211 star bot 4 (seat 3)
- t468 star bot 0 (seat 2)
- t538 star bot 0 (seat 2)
- t576 star bot 0 (seat 2)
- t606 star bot 0 (seat 2)
- t655 star bot 0 (seat 2)
- t680 died bot 2 (seat 0) lives left 2
- t680 kill bot 7 (seat 1) → bot 2 (seat 0)
- t700 star bot 0 (seat 2)
- t736 died bot 7 (seat 1) lives left 2
- t736 kill bot 2 (seat 0) → bot 7 (seat 1)
- t908 died bot 0 (seat 2) lives left 2
- t908 kill bot 7 (seat 1) → bot 0 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 226277766  ended tick 1200

3/cloak P3 10 (k0 s3 L2 d1) | 6/shield P1 16 (k2 s3 L2 d1) | 1/boost P4 4 (k0 s0 L2 d1) | 5/shield P2 13 (k1 s2 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 10 | 0 | 3 | 2 | 1 | 0 | 2 | True | 5 | -75.87 |
| 1 | 6 net 6 free | shield | P1 | 16 | 2 | 3 | 2 | 1 | 0 | 3 | True | 4 | 47.97 |
| 2 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 14 | -110.23 |
| 3 | 5 net 5 free | shield | P2 | 13 | 1 | 2 | 3 | 0 | 0 | 2 | True | 6 | 2.00 |

Highlights:
- t112 star bot 5 (seat 3)
- t257 star bot 6 (seat 1)
- t347 star bot 6 (seat 1)
- t377 star bot 6 (seat 1)
- t468 star bot 3 (seat 0)
- t503 died bot 1 (seat 2) lives left 2
- t503 kill bot 6 (seat 1) → bot 1 (seat 2)
- t587 star bot 5 (seat 3)
- t612 died bot 3 (seat 0) lives left 2
- t612 kill bot 6 (seat 1) → bot 3 (seat 0)
- t895 star bot 3 (seat 0)
- t964 star bot 3 (seat 0)
- t1095 died bot 6 (seat 1) lives left 2
- t1095 kill bot 5 (seat 3) → bot 6 (seat 1)
