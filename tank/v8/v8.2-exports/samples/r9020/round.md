# Round 9020 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.212e-04. entropy 0.0019.

Partition: 7 1 2 4 / 6 3 5 0

PPO: 0:-0.021 1:-0.046 2:0.019 3:-0.015 4:-0.053 5:-0.280 6:0.060 7:0.027

Reward terms, mean per network seat: dense +2.62, taken_out -8.16, place -12.50, idle -5.25, star_denied -0.75, total -24.04, idle windows 10.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 792585821  ended tick 1200

7/shield P4 2 (k0 s0 L1 d2) | 1/boost P1 15 (k3 s0 L3 d0) | 2/pierce P2 6 (k0 s0 L3 d0) | 4/shield P3 4 (k0 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 2 | -103.64 |
| 1 | 1 net 1 locked | boost | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 2 | True | 9 | 54.00 |
| 2 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -11.50 |
| 3 | 4 net 4 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 16 | -66.94 |

Highlights:
- t686 died bot 7 (seat 0) lives left 2
- t686 kill bot 1 (seat 1) → bot 7 (seat 0)
- t992 died bot 4 (seat 3) lives left 2
- t992 kill bot 1 (seat 1) → bot 4 (seat 3)
- t1130 died bot 7 (seat 0) lives left 1
- t1130 kill bot 1 (seat 1) → bot 7 (seat 0)

## Match 2  seed 924946112  ended tick 1200

6/shield P4 6 (k0 s0 L3 d0) | 3/cloak P3 8 (k0 s2 L2 d1) | 5/shield P2 9 (k1 s0 L3 d0) | 0/shield P1 18 (k0 s6 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 17 | -70.50 |
| 1 | 3 net 3 locked | cloak | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 6 | -50.71 |
| 2 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 9 | -3.50 |
| 3 | 0 net 0 locked | shield | P1 | 18 | 0 | 6 | 3 | 0 | 0 | 3 | True | 2 | 60.50 |

Highlights:
- t222 star bot 0 (seat 3)
- t321 star bot 0 (seat 3)
- t420 star bot 3 (seat 1)
- t461 star bot 3 (seat 1)
- t484 star bot 0 (seat 3)
- t977 star bot 0 (seat 3)
- t1073 star bot 0 (seat 3)
- t1101 star bot 0 (seat 3)
- t1102 died bot 3 (seat 1) lives left 2
- t1102 kill bot 5 (seat 2) → bot 3 (seat 1)
