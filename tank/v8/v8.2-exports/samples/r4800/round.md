# Round 4800 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.783e-04. entropy 0.0057.

Partition: 1 0 7 5 / 4 6 3 2

PPO: 0:-0.004 1:0.016 2:-0.049 3:-0.116 4:-0.377 5:-0.050 6:0.062 7:-0.017

Reward terms, mean per network seat: dense +6.31, taken_out -33.60, place -12.50, idle -4.69, star_denied -2.03, total -46.50, idle windows 9.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 336779946  ended tick 1200

1/boost P2 11 (k1 s2 L2 d1) | 0/shield P3 10 (k0 s2 L3 d0) | 7/shield P1 12 (k0 s4 L2 d1) | 5/shield P4 7 (k1 s0 L2 d1)

m1 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 2 | True | 9 | -35.24 |
| 1 | 0 net 0 locked | shield | P3 | 10 | 0 | 2 | 3 | 0 | 0 | 3 | True | 12 | -44.00 |
| 2 | 7 net 7 free | shield | P1 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 9 | 21.89 |
| 3 | 5 net 5 free | shield | P4 | 7 | 1 | 0 | 2 | 1 | 1 | 2 | True | 12 | -99.64 |

Highlights:
- t346 star bot 7 (seat 2)
- t350 star bot 7 (seat 2)
- t362 star bot 0 (seat 1)
- t377 star bot 7 (seat 2)
- t443 star bot 0 (seat 1)
- t503 star bot 1 (seat 0)
- t662 died bot 1 (seat 0) lives left 2
- t662 kill bot 5 (seat 3) → bot 1 (seat 0)
- t713 died bot 5 (seat 3) lives left 2 (own_bomb)
- t778 star bot 1 (seat 0)
- t780 died bot 7 (seat 2) lives left 2
- t780 kill bot 1 (seat 0) → bot 7 (seat 2)
- t883 star bot 7 (seat 2)

## Match 2  seed 353438274  ended tick 1200

4/shield P4 4 (k0 s0 L2 d1) | 6/boost P2 9 (k1 s1 L2 d1) | 3/cloak P1 39 (k3 s13 L2 d1) | 2/pierce P3 5 (k1 s1 L0 d3)

m2 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 20 | -76.58 |
| 1 | 6 net 6 free | boost | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 6 | -34.55 |
| 2 | 3 net 3 locked | cloak | P1 | 39 | 3 | 13 | 2 | 1 | 0 | 2 | True | 2 | 48.02 |
| 3 | 2 net 2 locked | pierce | P3 | 5 | 1 | 1 | 0 | 3 | 1 | 0 | False | 5 | -151.92 |

Highlights:
- t94 died bot 2 (seat 3) lives left 2
- t94 kill bot 6 (seat 1) → bot 2 (seat 3)
- t106 star bot 3 (seat 2)
- t211 star bot 3 (seat 2)
- t238 star bot 6 (seat 1)
- t297 died bot 2 (seat 3) lives left 1
- t297 kill bot 3 (seat 2) → bot 2 (seat 3)
- t430 star bot 2 (seat 3)
- t532 star bot 3 (seat 2)
- t555 star bot 3 (seat 2)
- t617 star bot 3 (seat 2)
- t650 star bot 3 (seat 2)
- t681 died bot 3 (seat 2) lives left 2
- t681 kill bot 2 (seat 3) → bot 3 (seat 2)
- t738 died bot 6 (seat 1) lives left 2
- t738 kill bot 3 (seat 2) → bot 6 (seat 1)
- t1037 died bot 2 (seat 3) lives left 0 (own_bomb)
- t1186 died bot 4 (seat 0) lives left 2
- t1186 kill bot 3 (seat 2) → bot 4 (seat 0)
- later star pickups omitted (kept the first 8)
