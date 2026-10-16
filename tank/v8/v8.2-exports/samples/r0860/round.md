# Round 860 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.837e-04. entropy 0.0092.

Partition: 4 0 1 7 / 5 2 3 6

PPO: 0:0.036 1:-0.132 2:0.025 3:-0.048 4:-0.153 5:0.662 6:-0.005 7:-0.024

Reward terms, mean per network seat: dense +2.25, taken_out -26.47, place -12.50, idle -5.00, star_denied -0.56, total -42.28, idle windows 10.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 683449708  ended tick 1200

4/shield P3 4 (k0 s0 L2 d1) | 0/shield P1 16 (k2 s3 L2 d1) | 1/boost P4 4 (k0 s0 L2 d1) | 7/shield P2 9 (k1 s1 L2 d1)

m1 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 4 | -100.53 |
| 1 | 0 net 0 locked | shield | P1 | 16 | 2 | 3 | 2 | 1 | 0 | 0 | False | 4 | 56.63 |
| 2 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 19 | -64.77 |
| 3 | 7 net 7 free | shield | P2 | 9 | 1 | 1 | 2 | 1 | 1 | 2 | True | 2 | -11.91 |

Highlights:
- t220 star bot 0 (seat 1)
- t244 star bot 0 (seat 1)
- t255 star bot 0 (seat 1)
- t295 died bot 4 (seat 0) lives left 2
- t295 kill bot 0 (seat 1) → bot 4 (seat 0)
- t360 star bot 7 (seat 3)
- t1045 died bot 7 (seat 3) lives left 2 (own_bomb)
- t1176 died bot 1 (seat 2) lives left 2
- t1176 kill bot 0 (seat 1) → bot 1 (seat 2)
- t1183 died bot 0 (seat 1) lives left 2
- t1183 kill bot 7 (seat 3) → bot 0 (seat 1)

## Match 2  seed 882639449  ended tick 1200

5/shield P2 7 (k1 s0 L2 d1) | 2/pierce P3 6 (k0 s2 L1 d2) | 3/cloak P4 6 (k0 s0 L3 d0) | 6/shield P1 13 (k3 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 12 | -36.19 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 0 | 2 | 1 | 2 | 0 | 1 | True | 3 | -115.43 |
| 2 | 3 net 3 locked | cloak | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -71.50 |
| 3 | 6 net 6 free | shield | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 3 | True | 14 | 5.43 |

Highlights:
- t168 star bot 2 (seat 1)
- t316 died bot 6 (seat 3) lives left 2
- t316 kill bot 5 (seat 0) → bot 6 (seat 3)
- t366 died bot 2 (seat 1) lives left 2
- t366 kill bot 6 (seat 3) → bot 2 (seat 1)
- t501 star bot 2 (seat 1)
- t735 died bot 5 (seat 0) lives left 2
- t735 kill bot 6 (seat 3) → bot 5 (seat 0)
- t750 died bot 2 (seat 1) lives left 1
- t750 kill bot 6 (seat 3) → bot 2 (seat 1)
