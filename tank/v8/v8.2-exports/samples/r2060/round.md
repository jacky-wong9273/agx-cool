# Round 2060 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.091e-04. entropy 0.0081.

Partition: 7 1 6 0 / 5 4 2 3

PPO: 0:0.055 1:-0.189 2:-0.080 3:-0.163 4:-0.073 5:-0.261 6:-0.042 7:-0.490

Reward terms, mean per network seat: dense +4.06, taken_out -16.43, place -12.50, idle -2.62, star_denied -1.41, total -28.90, idle windows 5.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 20605073  ended tick 1200

7/shield P1 11 (k1 s2 L2 d1) | 1/boost P2 9 (k1 s0 L3 d0) | 6/shield P3 8 (k0 s1 L3 d0) | 0/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 11 | 1 | 2 | 2 | 1 | 0 | 2 | True | 3 | 32.79 |
| 1 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 13 | -4.75 |
| 2 | 6 net 6 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 1 | -39.50 |
| 3 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 6 | -100.72 |

Highlights:
- t123 star bot 7 (seat 0)
- t164 star bot 7 (seat 0)
- t633 star bot 6 (seat 2)
- t656 died bot 0 (seat 3) lives left 2
- t656 kill bot 7 (seat 0) → bot 0 (seat 3)
- t946 died bot 7 (seat 0) lives left 2
- t946 kill bot 1 (seat 1) → bot 7 (seat 0)

## Match 2  seed 426660253  ended tick 1200

5/shield P1 16 (k0 s6 L2 d1) | 4/shield P3 15 (k3 s0 L3 d0) | 2/pierce P2 16 (k0 s6 L2 d1) | 3/cloak P4 2 (k0 s0 L1 d2)

m2 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 16 | 0 | 6 | 2 | 1 | 0 | 3 | True | 4 | 24.70 |
| 1 | 4 net 4 free | shield | P3 | 15 | 3 | 0 | 3 | 0 | 0 | 2 | True | 12 | -40.50 |
| 2 | 2 net 2 locked | pierce | P2 | 16 | 0 | 6 | 2 | 1 | 0 | 3 | True | 2 | -4.42 |
| 3 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 3 | True | 1 | -98.81 |

Highlights:
- t224 star bot 2 (seat 2)
- t250 star bot 2 (seat 2)
- t336 star bot 5 (seat 0)
- t356 star bot 5 (seat 0)
- t390 star bot 2 (seat 2)
- t402 star bot 2 (seat 2)
- t429 star bot 2 (seat 2)
- t450 star bot 5 (seat 0)
- t575 died bot 2 (seat 2) lives left 2
- t575 kill bot 4 (seat 1) → bot 2 (seat 2)
- t823 died bot 3 (seat 3) lives left 2 (own_bomb)
- t1119 died bot 5 (seat 0) lives left 2
- t1119 kill bot 4 (seat 1) → bot 5 (seat 0)
- t1142 died bot 3 (seat 3) lives left 1
- t1142 kill bot 4 (seat 1) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)
