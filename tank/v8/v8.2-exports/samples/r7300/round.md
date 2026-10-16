# Round 7300 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.524e-04. entropy 0.0034.

Partition: 5 2 6 0 / 7 4 1 3

PPO: 0:0.053 1:-0.087 2:-0.001 3:-0.021 4:0.978 5:0.007 6:0.340 7:0.059

Reward terms, mean per network seat: dense +2.31, taken_out -26.83, place -12.50, idle -2.56, star_denied -0.53, total -40.11, idle windows 5.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 334063152  ended tick 1200

5/shield P4 0 (k0 s0 L0 d3) | 2/pierce P1 17 (k3 s1 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 0/shield P2 9 (k1 s1 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 6 | -165.79 |
| 1 | 2 net 2 locked | pierce | P1 | 17 | 3 | 1 | 3 | 0 | 0 | 1 | True | 4 | 57.75 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 2 | -42.00 |
| 3 | 0 net 0 locked | shield | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 0 | False | 6 | -1.55 |

Highlights:
- t446 died bot 5 (seat 0) lives left 2
- t446 kill bot 0 (seat 3) → bot 5 (seat 0)
- t562 star bot 0 (seat 3)
- t670 died bot 5 (seat 0) lives left 1
- t670 kill bot 2 (seat 1) → bot 5 (seat 0)
- t900 died bot 5 (seat 0) lives left 0
- t900 kill bot 2 (seat 1) → bot 5 (seat 0)
- t1154 star bot 2 (seat 1)
- t1181 died bot 0 (seat 3) lives left 2
- t1181 kill bot 2 (seat 1) → bot 0 (seat 3)

## Match 2  seed 231416837  ended tick 1200

7/shield P1 17 (k1 s4 L3 d0) | 4/shield P4 2 (k0 s0 L1 d2) | 1/boost P2 12 (k2 s0 L3 d0) | 3/cloak P3 4 (k0 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 2 | True | 3 | 59.00 |
| 1 | 4 net 4 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 2 | -131.71 |
| 2 | 1 net 1 locked | boost | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 0 | 3.50 |
| 3 | 3 net 3 locked | cloak | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 18 | -100.06 |

Highlights:
- t133 died bot 3 (seat 3) lives left 2
- t133 kill bot 7 (seat 0) → bot 3 (seat 3)
- t446 died bot 4 (seat 1) lives left 2
- t446 kill bot 1 (seat 2) → bot 4 (seat 1)
- t782 star bot 7 (seat 0)
- t854 died bot 4 (seat 1) lives left 1
- t854 kill bot 1 (seat 2) → bot 4 (seat 1)
- t903 star bot 7 (seat 0)
- t968 star bot 7 (seat 0)
- t1000 star bot 7 (seat 0)
