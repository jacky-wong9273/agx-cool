# Round 1040 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.762e-04. entropy 0.0091.

Partition: 6 5 1 3 / 7 2 0 4

PPO: 0:-0.198 1:-0.014 2:-0.142 3:0.068 4:0.886 5:0.073 6:-0.778 7:-0.510

Reward terms, mean per network seat: dense +2.31, taken_out -32.28, place -12.50, idle -5.69, star_denied -0.28, total -48.43, idle windows 11.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 662855897  ended tick 1200

6/shield P2 6 (k0 s0 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0) | 1/boost P1 13 (k3 s0 L2 d1) | 3/cloak P4 3 (k1 s0 L0 d3)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -30.50 |
| 1 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 5 | -23.50 |
| 2 | 1 net 1 locked | boost | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 3 | True | 13 | 22.23 |
| 3 | 3 net 3 locked | cloak | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 0 | False | 11 | -173.22 |

Highlights:
- t266 died bot 3 (seat 3) lives left 2
- t266 kill bot 1 (seat 2) → bot 3 (seat 3)
- t500 died bot 3 (seat 3) lives left 1
- t500 kill bot 1 (seat 2) → bot 3 (seat 3)
- t787 died bot 1 (seat 2) lives left 2
- t787 kill bot 3 (seat 3) → bot 1 (seat 2)
- t933 died bot 3 (seat 3) lives left 0
- t933 kill bot 1 (seat 2) → bot 3 (seat 3)

## Match 2  seed 647615706  ended tick 1200

7/shield P1 13 (k3 s0 L2 d1) | 2/pierce P2 9 (k3 s0 L0 d3) | 0/shield P4 6 (k0 s0 L3 d0) | 4/shield P3 8 (k0 s3 L1 d2)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 3 | True | 6 | 41.72 |
| 1 | 2 net 2 locked | pierce | P2 | 9 | 3 | 0 | 0 | 3 | 0 | 0 | False | 10 | -64.84 |
| 2 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -69.25 |
| 3 | 4 net 4 free | shield | P3 | 8 | 0 | 3 | 1 | 2 | 0 | 3 | True | 11 | -90.08 |

Highlights:
- t324 died bot 4 (seat 3) lives left 2
- t324 kill bot 2 (seat 1) → bot 4 (seat 3)
- t607 died bot 2 (seat 1) lives left 2
- t607 kill bot 7 (seat 0) → bot 2 (seat 1)
- t830 died bot 2 (seat 1) lives left 1
- t830 kill bot 7 (seat 0) → bot 2 (seat 1)
- t1060 died bot 7 (seat 0) lives left 2
- t1060 kill bot 2 (seat 1) → bot 7 (seat 0)
- t1069 star bot 4 (seat 3)
- t1100 star bot 4 (seat 3)
- t1137 star bot 4 (seat 3)
- t1166 died bot 4 (seat 3) lives left 1
- t1166 kill bot 2 (seat 1) → bot 4 (seat 3)
- t1193 died bot 2 (seat 1) lives left 0
- t1193 kill bot 7 (seat 0) → bot 2 (seat 1)
