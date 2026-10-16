# Round 7420 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.399e-04. entropy 0.0033.

Partition: 2 3 0 7 / 6 5 1 4

PPO: 0:-0.013 1:0.018 2:-0.000 3:0.064 4:0.288 5:-0.268 6:-0.079 7:-0.431

Reward terms, mean per network seat: dense +3.69, taken_out -21.14, place -12.50, idle -3.75, star_denied -1.12, total -34.83, idle windows 7.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 574110069  ended tick 1200

2/pierce P3 9 (k1 s1 L2 d1) | 3/cloak P2 12 (k2 s0 L3 d0) | 0/shield P4 8 (k0 s3 L1 d2) | 7/shield P1 18 (k0 s6 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 1 | -77.44 |
| 1 | 3 net 3 locked | cloak | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 13 | -4.00 |
| 2 | 0 net 0 locked | shield | P4 | 8 | 0 | 3 | 1 | 2 | 0 | 3 | True | 1 | -100.49 |
| 3 | 7 net 7 free | shield | P1 | 18 | 0 | 6 | 3 | 0 | 0 | 3 | True | 4 | 59.00 |

Highlights:
- t411 star bot 2 (seat 0)
- t453 star bot 7 (seat 3)
- t503 star bot 7 (seat 3)
- t552 died bot 2 (seat 0) lives left 2
- t552 kill bot 3 (seat 1) → bot 2 (seat 0)
- t639 star bot 0 (seat 2)
- t667 star bot 7 (seat 3)
- t682 died bot 0 (seat 2) lives left 2
- t682 kill bot 3 (seat 1) → bot 0 (seat 2)
- t721 star bot 7 (seat 3)
- t830 star bot 7 (seat 3)
- t855 star bot 7 (seat 3)
- t1113 died bot 0 (seat 2) lives left 1
- t1113 kill bot 2 (seat 0) → bot 0 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 839336246  ended tick 1200

6/shield P2 8 (k0 s1 L3 d0) | 5/shield P3 8 (k0 s1 L3 d0) | 1/boost P1 10 (k2 s0 L2 d1) | 4/shield P4 5 (k1 s0 L1 d2)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 14 | -25.75 |
| 1 | 5 net 5 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 6 | -21.75 |
| 2 | 1 net 1 locked | boost | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 11 | 5.70 |
| 3 | 4 net 4 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 1 | True | 10 | -113.87 |

Highlights:
- t192 star bot 5 (seat 1)
- t221 star bot 6 (seat 0)
- t411 died bot 1 (seat 2) lives left 2
- t411 kill bot 4 (seat 3) → bot 1 (seat 2)
- t735 died bot 4 (seat 3) lives left 2
- t735 kill bot 1 (seat 2) → bot 4 (seat 3)
- t1003 died bot 4 (seat 3) lives left 1
- t1003 kill bot 1 (seat 2) → bot 4 (seat 3)
