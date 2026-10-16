# Round 7240 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.589e-04. entropy 0.0035.

Partition: 1 3 0 7 / 4 6 5 2

PPO: 0:0.016 1:-0.034 2:-0.024 3:0.005 4:0.002 5:-0.484 6:-0.424 7:-0.365

Reward terms, mean per network seat: dense +2.06, taken_out -23.33, place -12.50, idle -2.38, star_denied -0.47, total -36.61, idle windows 4.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 811823450  ended tick 1200

1/boost P3 5 (k1 s0 L1 d2) | 3/cloak P2 12 (k2 s0 L3 d0) | 0/shield P4 5 (k1 s0 L1 d2) | 7/shield P1 15 (k1 s4 L2 d1)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 0 | False | 4 | -99.26 |
| 1 | 3 net 3 locked | cloak | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 10 | -1.00 |
| 2 | 0 net 0 locked | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 1 | -106.08 |
| 3 | 7 net 7 free | shield | P1 | 15 | 1 | 4 | 2 | 1 | 0 | 3 | True | 2 | 37.98 |

Highlights:
- t337 died bot 0 (seat 2) lives left 2
- t337 kill bot 3 (seat 1) → bot 0 (seat 2)
- t382 died bot 1 (seat 0) lives left 2
- t382 kill bot 7 (seat 3) → bot 1 (seat 0)
- t408 star bot 7 (seat 3)
- t937 died bot 7 (seat 3) lives left 2
- t937 kill bot 1 (seat 0) → bot 7 (seat 3)
- t1043 star bot 7 (seat 3)
- t1080 died bot 0 (seat 2) lives left 1
- t1080 kill bot 3 (seat 1) → bot 0 (seat 2)
- t1120 star bot 7 (seat 3)
- t1171 died bot 1 (seat 0) lives left 1
- t1171 kill bot 0 (seat 2) → bot 1 (seat 0)
- t1181 star bot 7 (seat 3)

## Match 2  seed 589170213  ended tick 1200

4/shield P3 7 (k1 s0 L2 d1) | 6/shield P2 8 (k0 s1 L3 d0) | 5/shield P1 9 (k1 s0 L3 d0) | 2/pierce P4 4 (k0 s0 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 8 | -69.73 |
| 1 | 6 net 6 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 4 | -1.00 |
| 2 | 5 net 5 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 4 | 50.25 |
| 3 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 5 | -104.02 |

Highlights:
- t157 star bot 6 (seat 1)
- t534 died bot 2 (seat 3) lives left 2
- t534 kill bot 4 (seat 0) → bot 2 (seat 3)
- t823 died bot 4 (seat 0) lives left 2
- t823 kill bot 5 (seat 2) → bot 4 (seat 0)
