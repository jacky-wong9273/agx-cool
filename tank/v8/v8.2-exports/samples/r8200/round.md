# Round 8200 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.701e-04. entropy 0.0026.

Partition: 4 7 0 1 / 5 2 3 6

PPO: 0:0.163 1:-0.013 2:0.016 3:0.128 4:-0.049 5:0.131 6:-0.487 7:-0.196

Reward terms, mean per network seat: dense +4.38, taken_out -26.69, place -12.50, idle -4.19, star_denied -1.25, total -40.26, idle windows 8.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 213130181  ended tick 1200

4/shield P4 6 (k0 s0 L3 d0) | 7/shield P1 19 (k3 s2 L3 d0) | 0/shield P3 6 (k0 s3 L0 d3) | 1/boost P2 10 (k0 s2 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 17 | -71.25 |
| 1 | 7 net 7 free | shield | P1 | 19 | 3 | 2 | 3 | 0 | 0 | 3 | True | 7 | 57.75 |
| 2 | 0 net 0 locked | shield | P3 | 6 | 0 | 3 | 0 | 3 | 0 | 0 | False | 8 | -137.87 |
| 3 | 1 net 1 locked | boost | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 11 | -3.25 |

Highlights:
- t197 star bot 7 (seat 1)
- t258 star bot 7 (seat 1)
- t430 star bot 0 (seat 2)
- t452 star bot 0 (seat 2)
- t509 star bot 0 (seat 2)
- t594 died bot 0 (seat 2) lives left 2
- t594 kill bot 7 (seat 1) → bot 0 (seat 2)
- t701 died bot 0 (seat 2) lives left 1
- t701 kill bot 7 (seat 1) → bot 0 (seat 2)
- t852 died bot 0 (seat 2) lives left 0
- t852 kill bot 7 (seat 1) → bot 0 (seat 2)
- t852 star bot 1 (seat 3)
- t951 star bot 1 (seat 3)

## Match 2  seed 852566762  ended tick 1200

5/shield P3 6 (k0 s0 L3 d0) | 2/pierce P2 17 (k3 s1 L3 d0) | 3/cloak P4 0 (k0 s0 L0 d3) | 6/shield P1 18 (k0 s6 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 10 | -46.75 |
| 1 | 2 net 2 locked | pierce | P2 | 17 | 3 | 1 | 3 | 0 | 0 | 3 | True | 8 | 5.50 |
| 2 | 3 net 3 locked | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 2 | -185.93 |
| 3 | 6 net 6 free | shield | P1 | 18 | 0 | 6 | 3 | 0 | 0 | 3 | True | 4 | 59.75 |

Highlights:
- t78 star bot 2 (seat 1)
- t225 died bot 3 (seat 2) lives left 2
- t225 kill bot 2 (seat 1) → bot 3 (seat 2)
- t302 star bot 6 (seat 3)
- t388 star bot 6 (seat 3)
- t408 died bot 3 (seat 2) lives left 1
- t408 kill bot 2 (seat 1) → bot 3 (seat 2)
- t422 star bot 6 (seat 3)
- t454 star bot 6 (seat 3)
- t529 star bot 6 (seat 3)
- t651 star bot 6 (seat 3)
- t764 died bot 3 (seat 2) lives left 0
- t764 kill bot 2 (seat 1) → bot 3 (seat 2)
