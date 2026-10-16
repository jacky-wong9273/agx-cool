# Round 7320 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.503e-04. entropy 0.0034.

Partition: 7 0 1 5 / 6 4 3 2

PPO: 0:-0.049 1:-0.022 2:-0.073 3:0.061 4:0.279 5:0.232 6:-0.173 7:0.268

Reward terms, mean per network seat: dense +3.50, taken_out -29.68, place -12.50, idle -3.69, star_denied -1.03, total -43.40, idle windows 7.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 167219289  ended tick 1200

7/shield P3 7 (k1 s0 L2 d1) | 0/shield P1 18 (k2 s4 L2 d1) | 1/boost P4 2 (k0 s0 L1 d2) | 5/shield P2 16 (k2 s3 L2 d1)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 5 | -64.37 |
| 1 | 0 net 0 locked | shield | P1 | 18 | 2 | 4 | 2 | 1 | 0 | 3 | True | 1 | 19.42 |
| 2 | 1 net 1 locked | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 1 | True | 18 | -136.85 |
| 3 | 5 net 5 free | shield | P2 | 16 | 2 | 3 | 2 | 1 | 0 | 1 | True | 4 | -40.16 |

Highlights:
- t213 died bot 5 (seat 3) lives left 2
- t213 kill bot 0 (seat 1) → bot 5 (seat 3)
- t299 star bot 5 (seat 3)
- t300 star bot 5 (seat 3)
- t311 star bot 5 (seat 3)
- t346 star bot 0 (seat 1)
- t350 star bot 0 (seat 1)
- t429 died bot 0 (seat 1) lives left 2
- t429 kill bot 7 (seat 0) → bot 0 (seat 1)
- t502 died bot 1 (seat 2) lives left 2
- t502 kill bot 5 (seat 3) → bot 1 (seat 2)
- t518 star bot 0 (seat 1)
- t587 star bot 0 (seat 1)
- t907 died bot 1 (seat 2) lives left 1
- t907 kill bot 5 (seat 3) → bot 1 (seat 2)
- t919 died bot 7 (seat 0) lives left 2
- t919 kill bot 0 (seat 1) → bot 7 (seat 0)

## Match 2  seed 717541602  ended tick 1200

6/shield P2 9 (k1 s0 L3 d0) | 4/shield P1 10 (k0 s3 L2 d1) | 3/cloak P4 6 (k0 s1 L2 d1) | 2/pierce P3 9 (k1 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 15 | -26.50 |
| 1 | 4 net 4 free | shield | P1 | 10 | 0 | 3 | 2 | 1 | 0 | 2 | True | 4 | 8.07 |
| 2 | 3 net 3 locked | cloak | P4 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 4 | -83.81 |
| 3 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 8 | -23.00 |

Highlights:
- t355 died bot 4 (seat 1) lives left 2
- t355 kill bot 2 (seat 3) → bot 4 (seat 1)
- t537 star bot 4 (seat 1)
- t550 star bot 4 (seat 1)
- t769 star bot 4 (seat 1)
- t920 died bot 3 (seat 2) lives left 2
- t920 kill bot 6 (seat 0) → bot 3 (seat 2)
- t1024 star bot 3 (seat 2)
