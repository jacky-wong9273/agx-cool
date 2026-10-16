# Round 1860 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.254e-04. entropy 0.0083.

Partition: 5 6 7 4 / 1 0 3 2

PPO: 0:-0.035 1:-0.137 2:-0.018 3:-0.073 4:0.586 5:-0.080 6:-0.748 7:-0.119

Reward terms, mean per network seat: dense +3.00, taken_out -9.70, place -12.50, idle -5.19, star_denied -1.31, total -25.70, idle windows 10.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 546021746  ended tick 1200

5/shield P2 9 (k1 s0 L3 d0) | 6/shield P1 12 (k0 s4 L2 d1) | 7/shield P3 6 (k0 s0 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 12 | -5.00 |
| 1 | 6 net 6 free | shield | P1 | 12 | 0 | 4 | 2 | 1 | 1 | 3 | True | 7 | 30.19 |
| 2 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 14 | -48.50 |
| 3 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 15 | -106.98 |

Highlights:
- t236 star bot 6 (seat 1)
- t273 star bot 6 (seat 1)
- t602 died bot 4 (seat 3) lives left 2
- t602 kill bot 5 (seat 0) → bot 4 (seat 3)
- t619 star bot 6 (seat 1)
- t651 star bot 6 (seat 1)
- t899 died bot 6 (seat 1) lives left 2 (own_bomb)

## Match 2  seed 127166378  ended tick 1200

1/boost P1 29 (k1 s10 L3 d0) | 0/shield P2 6 (k0 s0 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1) | 2/pierce P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 29 | 1 | 10 | 3 | 0 | 0 | 1 | True | 1 | 71.50 |
| 1 | 0 net 0 locked | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 10 | -28.50 |
| 2 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 8 | -86.78 |
| 3 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 16 | -31.50 |

Highlights:
- t150 star bot 1 (seat 0)
- t320 star bot 1 (seat 0)
- t508 star bot 1 (seat 0)
- t576 star bot 1 (seat 0)
- t725 star bot 1 (seat 0)
- t792 star bot 1 (seat 0)
- t972 died bot 3 (seat 2) lives left 2
- t972 kill bot 1 (seat 0) → bot 3 (seat 2)
- t1037 star bot 1 (seat 0)
- t1071 star bot 1 (seat 0)
- later star pickups omitted (kept the first 8)
