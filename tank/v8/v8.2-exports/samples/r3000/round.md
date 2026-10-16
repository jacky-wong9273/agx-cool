# Round 3000 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.146e-04. entropy 0.0073.

Partition: 7 4 2 6 / 1 3 0 5

PPO: 0:-0.042 1:-0.104 2:-0.108 3:-0.080 4:-0.026 5:-0.032 6:0.043 7:0.763

Reward terms, mean per network seat: dense +3.00, taken_out -22.64, place -12.50, idle -3.38, star_denied -1.22, total -36.74, idle windows 6.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 15820617  ended tick 1200

7/cloak P4 6 (k0 s2 L1 d2) | 4/shield P2 9 (k1 s0 L3 d0) | 2/pierce P3 7 (k1 s0 L2 d1) | 6/shield P1 9 (k1 s1 L2 d1)

m1 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | cloak | P4 | 6 | 0 | 2 | 1 | 2 | 1 | 2 | True | 7 | -139.66 |
| 1 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 15 | -6.25 |
| 2 | 2 net 2 locked | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 5 | -86.40 |
| 3 | 6 net 6 free | shield | P1 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 5 | 35.37 |

Highlights:
- t133 star bot 7 (seat 0)
- t216 star bot 7 (seat 0)
- t227 died bot 7 (seat 0) lives left 2 (own_bomb)
- t276 star bot 6 (seat 3)
- t335 died bot 2 (seat 2) lives left 2
- t335 kill bot 4 (seat 1) → bot 2 (seat 2)
- t761 died bot 7 (seat 0) lives left 1
- t761 kill bot 6 (seat 3) → bot 7 (seat 0)
- t1018 died bot 6 (seat 3) lives left 2
- t1018 kill bot 2 (seat 2) → bot 6 (seat 3)

## Match 2  seed 243152516  ended tick 1200

1/boost P4 6 (k0 s0 L3 d0) | 3/cloak P1 16 (k0 s5 L3 d0) | 0/shield P2 12 (k0 s4 L2 d1) | 5/shield P3 9 (k1 s1 L2 d1)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 9 | -68.00 |
| 1 | 3 net 3 locked | cloak | P1 | 16 | 0 | 5 | 3 | 0 | 0 | 3 | True | 4 | 56.75 |
| 2 | 0 net 0 locked | shield | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 1 | True | 5 | -32.54 |
| 3 | 5 net 5 free | shield | P3 | 9 | 1 | 1 | 2 | 1 | 1 | 1 | True | 4 | -53.17 |

Highlights:
- t515 star bot 3 (seat 1)
- t528 star bot 3 (seat 1)
- t624 star bot 3 (seat 1)
- t667 died bot 0 (seat 2) lives left 2
- t667 kill bot 5 (seat 3) → bot 0 (seat 2)
- t671 star bot 3 (seat 1)
- t726 star bot 3 (seat 1)
- t765 star bot 0 (seat 2)
- t837 star bot 0 (seat 2)
- t901 star bot 0 (seat 2)
- t1068 died bot 5 (seat 3) lives left 2 (own_bomb)
- later star pickups omitted (kept the first 8)
