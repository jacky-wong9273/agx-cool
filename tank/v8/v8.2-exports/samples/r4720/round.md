# Round 4720 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.896e-04. entropy 0.0058.

Partition: 1 7 5 2 / 4 0 3 6

PPO: 0:-0.043 1:-0.035 2:-0.006 3:-0.012 4:0.006 5:-0.204 6:0.200 7:0.317

Reward terms, mean per network seat: dense +4.00, taken_out -19.64, place -12.50, idle -4.62, star_denied -1.31, total -34.07, idle windows 9.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 403001579  ended tick 1200

1/boost P1 10 (k2 s0 L2 d1) | 7/shield P4 4 (k0 s0 L2 d1) | 5/shield P3 7 (k1 s0 L2 d1) | 2/pierce P2 8 (k0 s2 L2 d1)

m1 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 1 | True | 7 | 21.51 |
| 1 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 13 | -82.61 |
| 2 | 5 net 5 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 16 | -74.74 |
| 3 | 2 net 2 locked | pierce | P2 | 8 | 0 | 2 | 2 | 1 | 1 | 3 | True | 12 | -24.94 |

Highlights:
- t803 died bot 1 (seat 0) lives left 2
- t803 kill bot 5 (seat 2) → bot 1 (seat 0)
- t808 died bot 5 (seat 2) lives left 2
- t808 kill bot 1 (seat 0) → bot 5 (seat 2)
- t922 died bot 2 (seat 3) lives left 2 (own_bomb)
- t1037 star bot 2 (seat 3)
- t1039 died bot 7 (seat 1) lives left 2
- t1039 kill bot 1 (seat 0) → bot 7 (seat 1)
- t1074 star bot 2 (seat 3)

## Match 2  seed 468916356  ended tick 1200

4/shield P4 5 (k1 s0 L1 d2) | 0/shield P2 11 (k1 s2 L2 d1) | 3/cloak P1 29 (k1 s10 L3 d0) | 6/boost P3 6 (k0 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 0 | False | 7 | -104.28 |
| 1 | 0 net 0 locked | shield | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 1 | True | 2 | -27.53 |
| 2 | 3 net 3 locked | cloak | P1 | 29 | 1 | 10 | 3 | 0 | 0 | 2 | True | 1 | 71.50 |
| 3 | 6 net 6 free | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 16 | -51.50 |

Highlights:
- t195 star bot 3 (seat 2)
- t207 star bot 3 (seat 2)
- t244 star bot 3 (seat 2)
- t326 star bot 3 (seat 2)
- t347 star bot 3 (seat 2)
- t350 star bot 3 (seat 2)
- t455 star bot 3 (seat 2)
- t580 star bot 3 (seat 2)
- t584 died bot 4 (seat 0) lives left 2
- t584 kill bot 0 (seat 1) → bot 4 (seat 0)
- t792 died bot 0 (seat 1) lives left 2
- t792 kill bot 4 (seat 0) → bot 0 (seat 1)
- t1193 died bot 4 (seat 0) lives left 1
- t1193 kill bot 3 (seat 2) → bot 4 (seat 0)
- later star pickups omitted (kept the first 8)
