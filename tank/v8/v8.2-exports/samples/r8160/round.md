# Round 8160 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.731e-04. entropy 0.0027.

Partition: 3 6 5 1 / 7 4 2 0

PPO: 0:-0.023 1:0.054 2:-0.048 3:0.059 4:0.024 5:-0.315 6:0.093 7:-0.022

Reward terms, mean per network seat: dense +4.75, taken_out -17.88, place -12.50, idle -5.56, star_denied -1.59, total -32.79, idle windows 11.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 94806458  ended tick 1200

3/cloak P3 6 (k0 s1 L2 d1) | 6/shield P4 6 (k0 s0 L3 d0) | 5/shield P1 22 (k0 s8 L3 d0) | 1/boost P2 9 (k1 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 2 | True | 3 | -91.36 |
| 1 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 17 | -70.75 |
| 2 | 5 net 5 free | shield | P1 | 22 | 0 | 8 | 3 | 0 | 0 | 3 | True | 7 | 62.25 |
| 3 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 12 | -5.75 |

Highlights:
- t145 died bot 3 (seat 0) lives left 2
- t145 kill bot 1 (seat 3) → bot 3 (seat 0)
- t255 star bot 3 (seat 0)
- t811 star bot 5 (seat 2)
- t822 star bot 5 (seat 2)
- t900 star bot 5 (seat 2)
- t942 star bot 5 (seat 2)
- t1000 star bot 5 (seat 2)
- t1050 star bot 5 (seat 2)
- t1059 star bot 5 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 887784736  ended tick 1200

7/shield P2 8 (k0 s3 L1 d2) | 4/shield P4 4 (k0 s0 L2 d1) | 2/pierce P3 6 (k0 s0 L3 d0) | 0/shield P1 25 (k3 s5 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 8 | 0 | 3 | 1 | 2 | 0 | 3 | True | 4 | -75.16 |
| 1 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 22 | -94.77 |
| 2 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -53.50 |
| 3 | 0 net 0 locked | shield | P1 | 25 | 3 | 5 | 3 | 0 | 0 | 2 | True | 1 | 66.75 |

Highlights:
- t188 died bot 7 (seat 0) lives left 2
- t188 kill bot 0 (seat 3) → bot 7 (seat 0)
- t401 star bot 7 (seat 0)
- t506 star bot 0 (seat 3)
- t672 star bot 7 (seat 0)
- t714 star bot 7 (seat 0)
- t807 died bot 7 (seat 0) lives left 1
- t807 kill bot 0 (seat 3) → bot 7 (seat 0)
- t941 died bot 4 (seat 1) lives left 2
- t941 kill bot 0 (seat 3) → bot 4 (seat 1)
- t1000 star bot 0 (seat 3)
- t1057 star bot 0 (seat 3)
- t1069 star bot 0 (seat 3)
- t1135 star bot 0 (seat 3)
