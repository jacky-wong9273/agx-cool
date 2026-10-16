# Round 2440 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.742e-04. entropy 0.0078.

Partition: 5 2 1 7 / 4 6 0 3

PPO: 0:-0.069 1:-0.074 2:0.114 3:-0.107 4:0.088 5:-0.252 6:-0.093 7:-0.008

Reward terms, mean per network seat: dense +2.06, taken_out -26.13, place -12.50, idle -5.75, star_denied -0.47, total -42.79, idle windows 11.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 357338530  ended tick 1200

5/shield P4 4 (k0 s0 L2 d1) | 2/pierce P1 15 (k3 s0 L3 d0) | 1/boost P2 5 (k1 s0 L1 d2) | 7/shield P3 4 (k0 s1 L1 d2)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 13 | -104.86 |
| 1 | 2 net 2 locked | pierce | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 3 | True | 11 | 53.25 |
| 2 | 1 net 1 locked | boost | P2 | 5 | 1 | 0 | 1 | 2 | 0 | 2 | True | 12 | -74.51 |
| 3 | 7 net 7 free | shield | P3 | 4 | 0 | 1 | 1 | 2 | 1 | 3 | True | 8 | -91.82 |

Highlights:
- t238 star bot 7 (seat 3)
- t350 died bot 1 (seat 2) lives left 2
- t350 kill bot 2 (seat 1) → bot 1 (seat 2)
- t626 died bot 5 (seat 0) lives left 2
- t626 kill bot 1 (seat 2) → bot 5 (seat 0)
- t805 died bot 7 (seat 3) lives left 2
- t805 kill bot 2 (seat 1) → bot 7 (seat 3)
- t879 died bot 1 (seat 2) lives left 1
- t879 kill bot 2 (seat 1) → bot 1 (seat 2)
- t962 died bot 7 (seat 3) lives left 1 (own_bomb)

## Match 2  seed 546156977  ended tick 1200

4/shield P3 6 (k0 s0 L3 d0) | 6/shield P1 15 (k1 s4 L2 d1) | 0/shield P4 4 (k0 s0 L2 d1) | 3/cloak P2 10 (k2 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 13 | -48.50 |
| 1 | 6 net 6 free | shield | P1 | 15 | 1 | 4 | 2 | 1 | 0 | 3 | True | 5 | 21.69 |
| 2 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 20 | -86.84 |
| 3 | 3 net 3 locked | cloak | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 10 | -10.70 |

Highlights:
- t296 star bot 6 (seat 1)
- t300 star bot 6 (seat 1)
- t323 star bot 6 (seat 1)
- t634 died bot 6 (seat 1) lives left 2
- t634 kill bot 3 (seat 3) → bot 6 (seat 1)
- t1015 star bot 6 (seat 1)
- t1029 died bot 0 (seat 2) lives left 2
- t1029 kill bot 3 (seat 3) → bot 0 (seat 2)
- t1096 died bot 3 (seat 3) lives left 2
- t1096 kill bot 6 (seat 1) → bot 3 (seat 3)
