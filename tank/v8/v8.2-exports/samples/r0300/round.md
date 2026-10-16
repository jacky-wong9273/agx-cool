# Round 300 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.980e-04. entropy 0.0097.

Partition: 0 5 2 3 / 1 4 7 6

PPO: 0:-0.021 1:-0.055 2:-0.009 3:-0.174 4:0.004 5:-0.101 6:-0.199 7:-0.138

Reward terms, mean per network seat: dense +1.94, taken_out -18.49, place -12.50, idle -6.62, star_denied -0.94, total -36.61, idle windows 13.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 607113749  ended tick 1200

0/shield P1 22 (k0 s9 L2 d1) | 5/cloak P2 7 (k1 s0 L2 d1) | 2/pierce P4 4 (k0 s0 L2 d1) | 3/cloak P3 7 (k1 s0 L2 d1)

m1 tally  kills=2 deaths=4 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 22 | 0 | 9 | 2 | 1 | 0 | 2 | True | 6 | 45.76 |
| 1 | 5 net 5 free | cloak | P2 | 7 | 1 | 0 | 2 | 1 | 1 | 1 | True | 9 | -46.33 |
| 2 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 15 | -103.18 |
| 3 | 3 net 3 locked | cloak | P3 | 7 | 1 | 0 | 2 | 1 | 1 | 3 | True | 19 | -59.84 |

Highlights:
- t299 star bot 0 (seat 0)
- t300 star bot 0 (seat 0)
- t346 star bot 0 (seat 0)
- t350 star bot 0 (seat 0)
- t358 star bot 0 (seat 0)
- t607 star bot 0 (seat 0)
- t650 star bot 0 (seat 0)
- t700 star bot 0 (seat 0)
- t718 died bot 2 (seat 2) lives left 2
- t718 kill bot 3 (seat 3) → bot 2 (seat 2)
- t770 died bot 3 (seat 3) lives left 2 (own_bomb)
- t952 died bot 5 (seat 1) lives left 2 (own_bomb)
- t995 died bot 0 (seat 0) lives left 2
- t995 kill bot 5 (seat 1) → bot 0 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 78598374  ended tick 1200

1/boost P1 9 (k1 s0 L3 d0) | 4/shield P4 4 (k0 s1 L1 d2) | 7/shield P2 6 (k0 s0 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 14 | 45.75 |
| 1 | 4 net 4 free | shield | P4 | 4 | 0 | 1 | 1 | 2 | 1 | 2 | True | 8 | -115.56 |
| 2 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -30.75 |
| 3 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 15 | -28.75 |

Highlights:
- t277 star bot 4 (seat 1)
- t607 died bot 4 (seat 1) lives left 2
- t607 kill bot 1 (seat 0) → bot 4 (seat 1)
- t1037 died bot 4 (seat 1) lives left 1 (own_bomb)
