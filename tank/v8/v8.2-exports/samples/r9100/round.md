# Round 9100 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.179e-04. entropy 0.0018.

Partition: 5 0 4 2 / 1 6 7 3

PPO: 0:0.040 1:-0.100 2:-0.026 3:0.129 4:0.056 5:0.237 6:-0.447 7:0.057

Reward terms, mean per network seat: dense +4.81, taken_out -17.81, place -12.50, idle -4.94, star_denied -1.50, total -31.93, idle windows 9.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 799517260  ended tick 1200

5/shield P4 4 (k0 s0 L2 d1) | 0/shield P1 18 (k0 s7 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 2/pierce P2 14 (k2 s1 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 21 | -97.43 |
| 1 | 0 net 0 locked | shield | P1 | 18 | 0 | 7 | 2 | 1 | 0 | 3 | True | 1 | 57.04 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -54.00 |
| 3 | 2 net 2 locked | pierce | P2 | 14 | 2 | 1 | 3 | 0 | 0 | 3 | True | 12 | 0.25 |

Highlights:
- t192 star bot 2 (seat 3)
- t301 star bot 0 (seat 1)
- t645 star bot 0 (seat 1)
- t653 star bot 0 (seat 1)
- t749 star bot 0 (seat 1)
- t750 star bot 0 (seat 1)
- t828 star bot 0 (seat 1)
- t893 star bot 0 (seat 1)
- t897 died bot 5 (seat 0) lives left 2
- t897 kill bot 2 (seat 3) → bot 5 (seat 0)
- t1149 died bot 0 (seat 1) lives left 2
- t1149 kill bot 2 (seat 3) → bot 0 (seat 1)

## Match 2  seed 236873502  ended tick 1200

1/boost P4 9 (k1 s0 L3 d0) | 6/shield P1 12 (k2 s0 L3 d0) | 7/shield P3 11 (k1 s2 L2 d1) | 3/cloak P2 12 (k0 s6 L0 d3)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 11 | -65.50 |
| 1 | 6 net 6 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 7 | 50.00 |
| 2 | 7 net 7 free | shield | P3 | 11 | 1 | 2 | 2 | 1 | 0 | 3 | True | 2 | -58.38 |
| 3 | 3 net 3 locked | cloak | P2 | 12 | 0 | 6 | 0 | 3 | 0 | 0 | False | 2 | -87.44 |

Highlights:
- t112 star bot 7 (seat 2)
- t244 star bot 7 (seat 2)
- t250 star bot 3 (seat 3)
- t317 died bot 3 (seat 3) lives left 2
- t317 kill bot 6 (seat 1) → bot 3 (seat 3)
- t443 star bot 3 (seat 3)
- t452 star bot 3 (seat 3)
- t553 star bot 3 (seat 3)
- t660 star bot 3 (seat 3)
- t667 died bot 3 (seat 3) lives left 1
- t667 kill bot 7 (seat 2) → bot 3 (seat 3)
- t903 star bot 3 (seat 3)
- t923 died bot 7 (seat 2) lives left 2
- t923 kill bot 1 (seat 0) → bot 7 (seat 2)
- t1022 died bot 3 (seat 3) lives left 0
- t1022 kill bot 6 (seat 1) → bot 3 (seat 3)
