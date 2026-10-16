# Round 4700 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.924e-04. entropy 0.0058.

Partition: 4 3 6 7 / 1 5 0 2

PPO: 0:-0.065 1:-0.026 2:-0.126 3:-0.025 4:0.045 5:-0.471 6:-0.063 7:0.065

Reward terms, mean per network seat: dense +0.44, taken_out -14.36, place -12.50, idle -4.81, star_denied -0.09, total -31.33, idle windows 9.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 948114631  ended tick 1200

4/shield P3 4 (k0 s0 L2 d1) | 3/cloak P1 9 (k1 s0 L3 d0) | 6/shield P2 6 (k0 s0 L3 d0) | 7/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 19 | -73.11 |
| 1 | 3 net 3 locked | cloak | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 5 | 50.50 |
| 2 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 16 | -8.00 |
| 3 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 16 | -69.90 |

Highlights:
- t1059 died bot 4 (seat 0) lives left 2 (own_bomb)
- t1081 died bot 7 (seat 3) lives left 2
- t1081 kill bot 3 (seat 1) → bot 7 (seat 3)

## Match 2  seed 637253449  ended tick 1200

1/boost P3 7 (k1 s1 L1 d2) | 5/shield P1 9 (k1 s0 L3 d0) | 0/shield P2 9 (k1 s0 L3 d0) | 2/pierce P4 4 (k0 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 7 | 1 | 1 | 1 | 2 | 0 | 2 | True | 11 | -117.16 |
| 1 | 5 net 5 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 2 | 25.75 |
| 2 | 0 net 0 locked | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 2 | 25.75 |
| 3 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 6 | -84.45 |

Highlights:
- t154 star bot 1 (seat 0)
- t384 died bot 1 (seat 0) lives left 2
- t384 kill bot 5 (seat 1) → bot 1 (seat 0)
- t768 died bot 1 (seat 0) lives left 1
- t768 kill bot 0 (seat 2) → bot 1 (seat 0)
- t950 died bot 2 (seat 3) lives left 2
- t950 kill bot 1 (seat 0) → bot 2 (seat 3)
