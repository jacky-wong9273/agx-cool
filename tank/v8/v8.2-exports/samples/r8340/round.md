# Round 8340 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.598e-04. entropy 0.0025.

Partition: 1 3 5 4 / 6 2 7 0

PPO: 0:0.008 1:-0.079 2:-0.067 3:0.005 4:0.015 5:-0.344 6:0.626 7:-0.305

Reward terms, mean per network seat: dense +3.94, taken_out -11.97, place -12.50, idle -5.38, star_denied -1.41, total -27.31, idle windows 10.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 109168491  ended tick 1200

1/boost P2 12 (k2 s0 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0) | 5/shield P1 14 (k0 s5 L2 d1) | 4/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 21 | -6.25 |
| 1 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 18 | -51.25 |
| 2 | 5 net 5 free | shield | P1 | 14 | 0 | 5 | 2 | 1 | 0 | 3 | True | 4 | 43.63 |
| 3 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 14 | -96.52 |

Highlights:
- t384 star bot 5 (seat 2)
- t411 star bot 5 (seat 2)
- t449 star bot 5 (seat 2)
- t799 star bot 5 (seat 2)
- t800 star bot 5 (seat 2)
- t846 died bot 4 (seat 3) lives left 2
- t846 kill bot 1 (seat 0) → bot 4 (seat 3)
- t1049 died bot 5 (seat 2) lives left 2
- t1049 kill bot 1 (seat 0) → bot 5 (seat 2)

## Match 2  seed 184116812  ended tick 1200

6/shield P3 10 (k0 s3 L2 d1) | 2/pierce P4 6 (k0 s0 L3 d0) | 7/shield P2 12 (k2 s0 L3 d0) | 0/shield P1 18 (k0 s7 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P3 | 10 | 0 | 3 | 2 | 1 | 0 | 1 | True | 3 | -80.90 |
| 1 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -72.50 |
| 2 | 7 net 7 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 3 | 1.00 |
| 3 | 0 net 0 locked | shield | P1 | 18 | 0 | 7 | 2 | 1 | 0 | 3 | True | 3 | 44.27 |

Highlights:
- t160 star bot 6 (seat 0)
- t454 died bot 6 (seat 0) lives left 2
- t454 kill bot 7 (seat 2) → bot 6 (seat 0)
- t569 star bot 6 (seat 0)
- t657 star bot 6 (seat 0)
- t696 star bot 0 (seat 3)
- t750 star bot 0 (seat 3)
- t797 star bot 0 (seat 3)
- t867 star bot 0 (seat 3)
- t879 star bot 0 (seat 3)
- t1006 died bot 0 (seat 3) lives left 2
- t1006 kill bot 7 (seat 2) → bot 0 (seat 3)
- later star pickups omitted (kept the first 8)
