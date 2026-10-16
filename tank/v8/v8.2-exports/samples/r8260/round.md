# Round 8260 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.656e-04. entropy 0.0026.

Partition: 6 7 0 1 / 3 5 4 2

PPO: 0:-0.091 1:0.059 2:0.074 3:-0.011 4:-0.368 5:-0.189 6:1.507 7:-0.150

Reward terms, mean per network seat: dense +2.75, taken_out -30.09, place -12.50, idle -3.69, star_denied -0.53, total -44.06, idle windows 7.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 961987157  ended tick 1200

6/shield P4 0 (k0 s0 L0 d3) | 7/shield P2 12 (k2 s1 L2 d1) | 0/shield P3 8 (k0 s2 L2 d1) | 1/boost P1 15 (k3 s0 L3 d0)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 12 | -154.96 |
| 1 | 7 net 7 free | shield | P2 | 12 | 2 | 1 | 2 | 1 | 0 | 1 | True | 1 | -13.45 |
| 2 | 0 net 0 locked | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 2 | -47.38 |
| 3 | 1 net 1 locked | boost | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 3 | True | 5 | 55.75 |

Highlights:
- t207 star bot 0 (seat 2)
- t284 star bot 0 (seat 2)
- t334 died bot 6 (seat 0) lives left 2
- t334 kill bot 1 (seat 3) → bot 6 (seat 0)
- t803 died bot 6 (seat 0) lives left 1
- t803 kill bot 1 (seat 3) → bot 6 (seat 0)
- t977 died bot 7 (seat 1) lives left 2
- t977 kill bot 1 (seat 3) → bot 7 (seat 1)
- t1063 died bot 6 (seat 0) lives left 0
- t1063 kill bot 7 (seat 1) → bot 6 (seat 0)
- t1085 star bot 7 (seat 1)
- t1103 died bot 0 (seat 2) lives left 2
- t1103 kill bot 7 (seat 1) → bot 0 (seat 2)

## Match 2  seed 491845558  ended tick 1200

3/cloak P3 8 (k0 s3 L1 d2) | 5/shield P2 10 (k2 s0 L2 d1) | 4/shield P1 12 (k2 s0 L3 d0) | 2/pierce P4 4 (k0 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 8 | 0 | 3 | 1 | 2 | 0 | 1 | True | 1 | -108.63 |
| 1 | 5 net 5 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 1 | -10.04 |
| 2 | 4 net 4 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 16 | 46.25 |
| 3 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 21 | -120.01 |

Highlights:
- t180 died bot 2 (seat 3) lives left 2
- t180 kill bot 4 (seat 2) → bot 2 (seat 3)
- t214 star bot 3 (seat 0)
- t218 died bot 3 (seat 0) lives left 2
- t218 kill bot 5 (seat 1) → bot 3 (seat 0)
- t886 died bot 3 (seat 0) lives left 1
- t886 kill bot 5 (seat 1) → bot 3 (seat 0)
- t985 star bot 3 (seat 0)
- t1050 died bot 5 (seat 1) lives left 2
- t1050 kill bot 4 (seat 2) → bot 5 (seat 1)
- t1126 star bot 3 (seat 0)
