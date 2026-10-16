# Round 3720 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.262e-04. entropy 0.0067.

Partition: 4 0 3 6 / 7 5 1 2

PPO: 0:-0.065 1:-0.060 2:-0.042 3:-0.082 4:0.026 5:0.032 6:-0.335 7:0.009

Reward terms, mean per network seat: dense +2.38, taken_out -38.99, place -12.50, idle -3.62, star_denied -0.75, total -53.49, idle windows 7.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 18748157  ended tick 1200

4/pierce P4 0 (k0 s0 L0 d3) | 0/shield P3 4 (k0 s0 L2 d1) | 3/cloak P2 15 (k1 s3 L3 d0) | 6/shield P1 16 (k0 s5 L3 d0)

m1 tally  kills=1 deaths=4 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 3 | 0 | False | 7 | -170.70 |
| 1 | 0 net 0 locked | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 1 | -89.35 |
| 2 | 3 net 3 locked | cloak | P2 | 15 | 1 | 3 | 3 | 0 | 0 | 2 | True | 1 | 6.75 |
| 3 | 6 net 6 free | shield | P1 | 16 | 0 | 5 | 3 | 0 | 0 | 3 | True | 1 | 58.25 |

Highlights:
- t149 star bot 6 (seat 3)
- t280 died bot 0 (seat 1) lives left 2
- t280 kill bot 3 (seat 2) → bot 0 (seat 1)
- t295 died bot 4 (seat 0) lives left 2 (own_bomb)
- t333 star bot 6 (seat 3)
- t375 star bot 6 (seat 3)
- t416 star bot 6 (seat 3)
- t428 star bot 3 (seat 2)
- t457 star bot 3 (seat 2)
- t604 died bot 4 (seat 0) lives left 1 (own_bomb)
- t681 star bot 3 (seat 2)
- t930 star bot 6 (seat 3)
- t957 died bot 4 (seat 0) lives left 0 (own_bomb)

## Match 2  seed 92130743  ended tick 1200

7/shield P3 7 (k1 s0 L2 d1) | 5/shield P1 10 (k2 s0 L2 d1) | 1/boost P4 2 (k0 s0 L1 d2) | 2/pierce P2 10 (k2 s0 L2 d1)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 6 | -69.69 |
| 1 | 5 net 5 free | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 18 | 2.62 |
| 2 | 1 net 1 locked | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 12 | -145.31 |
| 3 | 2 net 2 locked | pierce | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 12 | -20.53 |

Highlights:
- t340 died bot 2 (seat 3) lives left 2
- t340 kill bot 5 (seat 1) → bot 2 (seat 3)
- t443 died bot 1 (seat 2) lives left 2
- t443 kill bot 2 (seat 3) → bot 1 (seat 2)
- t646 died bot 1 (seat 2) lives left 1
- t646 kill bot 2 (seat 3) → bot 1 (seat 2)
- t809 died bot 7 (seat 0) lives left 2
- t809 kill bot 5 (seat 1) → bot 7 (seat 0)
- t978 died bot 5 (seat 1) lives left 2
- t978 kill bot 7 (seat 0) → bot 5 (seat 1)
