# Round 2600 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.581e-04. entropy 0.0077.

Partition: 3 0 7 2 / 5 6 1 4

PPO: 0:-0.119 1:0.039 2:-0.064 3:-0.041 4:-0.296 5:-0.119 6:-0.033 7:-0.067

Reward terms, mean per network seat: dense +0.62, taken_out -22.35, place -12.50, idle -3.69, star_denied -0.19, total -38.10, idle windows 7.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 47393094  ended tick 1200

3/cloak P2 7 (k1 s0 L2 d1) | 0/shield P3 6 (k0 s0 L3 d0) | 7/shield P1 9 (k1 s1 L2 d1) | 2/pierce P4 6 (k0 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 5 | -8.80 |
| 1 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 3 | -52.25 |
| 2 | 7 net 7 free | shield | P1 | 9 | 1 | 1 | 2 | 1 | 0 | 2 | True | 14 | 31.88 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 1 | -51.75 |

Highlights:
- t793 star bot 7 (seat 2)
- t1032 died bot 7 (seat 2) lives left 2
- t1032 kill bot 3 (seat 0) → bot 7 (seat 2)
- t1116 died bot 3 (seat 0) lives left 2
- t1116 kill bot 7 (seat 2) → bot 3 (seat 0)

## Match 2  seed 114243428  ended tick 1200

5/shield P3 4 (k0 s0 L2 d1) | 6/shield P2 6 (k0 s0 L3 d0) | 1/boost P4 0 (k0 s0 L0 d3) | 4/shield P1 15 (k3 s1 L2 d1)

m2 tally  kills=3 deaths=5 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 9 | -80.02 |
| 1 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 14 | -7.75 |
| 2 | 1 net 1 locked | boost | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 7 | -172.16 |
| 3 | 4 net 4 free | shield | P1 | 15 | 3 | 1 | 2 | 1 | 1 | 3 | True | 6 | 36.04 |

Highlights:
- t111 star bot 4 (seat 3)
- t226 died bot 1 (seat 2) lives left 2
- t226 kill bot 4 (seat 3) → bot 1 (seat 2)
- t632 died bot 1 (seat 2) lives left 1
- t632 kill bot 4 (seat 3) → bot 1 (seat 2)
- t686 died bot 5 (seat 0) lives left 2 (own_bomb)
- t911 died bot 1 (seat 2) lives left 0
- t911 kill bot 4 (seat 3) → bot 1 (seat 2)
- t946 died bot 4 (seat 3) lives left 2 (own_bomb)
