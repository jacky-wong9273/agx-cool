# Round 3180 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.936e-04. entropy 0.0071.

Partition: 4 6 1 5 / 3 2 0 7

PPO: 0:0.026 1:-0.038 2:-0.002 3:-0.127 4:0.069 5:-0.040 6:0.551 7:0.043

Reward terms, mean per network seat: dense +3.81, taken_out -23.00, place -12.50, idle -5.12, star_denied -1.03, total -37.84, idle windows 10.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 137400658  ended tick 1200

4/shield P4 3 (k1 s0 L0 d3) | 6/shield P2 14 (k0 s5 L2 d1) | 1/boost P3 9 (k1 s0 L3 d0) | 5/shield P1 18 (k2 s3 L3 d0)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 0 | False | 12 | -140.01 |
| 1 | 6 net 6 free | shield | P2 | 14 | 0 | 5 | 2 | 1 | 0 | 1 | True | 3 | -36.86 |
| 2 | 1 net 1 locked | boost | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 21 | -49.50 |
| 3 | 5 net 5 free | shield | P1 | 18 | 2 | 3 | 3 | 0 | 0 | 1 | True | 6 | 56.75 |

Highlights:
- t181 star bot 5 (seat 3)
- t251 star bot 6 (seat 1)
- t262 star bot 5 (seat 3)
- t300 star bot 5 (seat 3)
- t437 died bot 6 (seat 1) lives left 2
- t437 kill bot 4 (seat 0) → bot 6 (seat 1)
- t697 died bot 4 (seat 0) lives left 2
- t697 kill bot 5 (seat 3) → bot 4 (seat 0)
- t716 star bot 6 (seat 1)
- t773 star bot 6 (seat 1)
- t851 died bot 4 (seat 0) lives left 1
- t851 kill bot 5 (seat 3) → bot 4 (seat 0)
- t857 star bot 6 (seat 1)
- t1033 star bot 6 (seat 1)
- t1058 died bot 4 (seat 0) lives left 0
- t1058 kill bot 1 (seat 2) → bot 4 (seat 0)

## Match 2  seed 998553052  ended tick 1200

3/cloak P3 4 (k0 s0 L2 d1) | 2/pierce P2 10 (k2 s0 L2 d1) | 0/shield P1 16 (k2 s3 L2 d1) | 7/cloak P4 4 (k0 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 6 | -90.26 |
| 1 | 2 net 2 locked | pierce | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 14 | -15.94 |
| 2 | 0 net 0 locked | shield | P1 | 16 | 2 | 3 | 2 | 1 | 0 | 3 | True | 2 | 56.04 |
| 3 | 7 net 7 free | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 18 | -82.95 |

Highlights:
- t324 star bot 0 (seat 2)
- t352 star bot 0 (seat 2)
- t526 star bot 0 (seat 2)
- t642 died bot 3 (seat 0) lives left 2
- t642 kill bot 0 (seat 2) → bot 3 (seat 0)
- t926 died bot 7 (seat 3) lives left 2
- t926 kill bot 2 (seat 1) → bot 7 (seat 3)
- t1058 died bot 2 (seat 1) lives left 2
- t1058 kill bot 0 (seat 2) → bot 2 (seat 1)
- t1163 died bot 0 (seat 2) lives left 2
- t1163 kill bot 2 (seat 1) → bot 0 (seat 2)
