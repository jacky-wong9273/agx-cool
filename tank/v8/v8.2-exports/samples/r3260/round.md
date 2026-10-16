# Round 3260 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.840e-04. entropy 0.0071.

Partition: 7 0 6 1 / 3 4 5 2

PPO: 0:-0.095 1:-0.021 2:0.027 3:-0.056 4:1.066 5:0.003 6:-0.519 7:0.102

Reward terms, mean per network seat: dense +1.12, taken_out -22.71, place -12.50, idle -6.25, star_denied -0.09, total -40.43, idle windows 12.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 88840431  ended tick 1200

7/cloak P3 6 (k0 s1 L2 d1) | 0/shield P2 7 (k1 s0 L2 d1) | 6/shield P1 9 (k1 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | cloak | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 13 | -67.92 |
| 1 | 0 net 0 locked | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 9 | -15.59 |
| 2 | 6 net 6 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 6 | 49.25 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 14 | -67.75 |

Highlights:
- t144 star bot 7 (seat 0)
- t914 died bot 7 (seat 0) lives left 2
- t914 kill bot 0 (seat 1) → bot 7 (seat 0)
- t1056 died bot 0 (seat 1) lives left 2
- t1056 kill bot 6 (seat 2) → bot 0 (seat 1)

## Match 2  seed 443510454  ended tick 1200

3/cloak P3 6 (k0 s0 L3 d0) | 4/shield P4 0 (k0 s0 L0 d3) | 5/shield P2 9 (k1 s0 L3 d0) | 2/pierce P1 13 (k3 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 19 | -50.50 |
| 1 | 4 net 4 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 6 | -177.33 |
| 2 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 19 | -6.50 |
| 3 | 2 net 2 locked | pierce | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 3 | True | 14 | 12.91 |

Highlights:
- t434 died bot 4 (seat 1) lives left 2
- t434 kill bot 2 (seat 3) → bot 4 (seat 1)
- t551 died bot 4 (seat 1) lives left 1
- t551 kill bot 2 (seat 3) → bot 4 (seat 1)
- t570 died bot 2 (seat 3) lives left 2
- t570 kill bot 5 (seat 2) → bot 2 (seat 3)
- t763 died bot 4 (seat 1) lives left 0
- t763 kill bot 2 (seat 3) → bot 4 (seat 1)
