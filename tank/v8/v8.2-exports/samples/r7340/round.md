# Round 7340 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.482e-04. entropy 0.0034.

Partition: 5 0 7 1 / 4 3 6 2

PPO: 0:-0.078 1:-0.122 2:-0.055 3:-0.119 4:0.013 5:-0.042 6:-0.004 7:0.122

Reward terms, mean per network seat: dense +4.88, taken_out -7.78, place -12.50, idle -3.31, star_denied -1.97, total -20.69, idle windows 6.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 320451802  ended tick 1200

5/shield P4 6 (k0 s0 L3 d0) | 0/shield P2 6 (k0 s1 L2 d1) | 7/shield P1 18 (k2 s3 L3 d0) | 1/boost P3 6 (k0 s1 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 4 | -63.75 |
| 1 | 0 net 0 locked | shield | P2 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 3 | -48.51 |
| 2 | 7 net 7 free | shield | P1 | 18 | 2 | 3 | 3 | 0 | 0 | 1 | True | 7 | 57.00 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 1 | True | 7 | -60.72 |

Highlights:
- t59 star bot 1 (seat 3)
- t411 star bot 0 (seat 1)
- t527 star bot 7 (seat 2)
- t623 died bot 1 (seat 3) lives left 2
- t623 kill bot 7 (seat 2) → bot 1 (seat 3)
- t757 star bot 7 (seat 2)
- t832 died bot 0 (seat 1) lives left 2
- t832 kill bot 7 (seat 2) → bot 0 (seat 1)
- t934 star bot 7 (seat 2)

## Match 2  seed 893214081  ended tick 1200

4/shield P1 36 (k0 s15 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0) | 6/shield P2 8 (k0 s1 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P1 | 36 | 0 | 15 | 3 | 0 | 0 | 2 | True | 1 | 78.75 |
| 1 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 23 | -66.50 |
| 2 | 6 net 6 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 3 | -3.75 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 5 | -58.00 |

Highlights:
- t217 star bot 4 (seat 0)
- t257 star bot 4 (seat 0)
- t300 star bot 4 (seat 0)
- t408 star bot 4 (seat 0)
- t450 star bot 4 (seat 0)
- t500 star bot 4 (seat 0)
- t550 star bot 4 (seat 0)
- t602 star bot 4 (seat 0)
- later star pickups omitted (kept the first 8)
