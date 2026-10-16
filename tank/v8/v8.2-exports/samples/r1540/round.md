# Round 1540 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.484e-04. entropy 0.0086.

Partition: 5 0 7 6 / 4 3 1 2

PPO: 0:-0.044 1:-0.068 2:0.061 3:-0.058 4:-0.149 5:-0.120 6:-0.039 7:-0.054

Reward terms, mean per network seat: dense +2.12, taken_out -5.25, place -12.50, idle -5.38, star_denied -1.03, total -22.04, idle windows 10.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 370890765  ended tick 1200

5/shield P2 6 (k0 s1 L2 d1) | 0/shield P1 17 (k1 s4 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 6 | 0 | 1 | 2 | 1 | 0 | 2 | True | 7 | -32.09 |
| 1 | 0 net 0 locked | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 1 | True | 4 | 57.25 |
| 2 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 18 | -61.25 |
| 3 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 21 | -62.25 |

Highlights:
- t811 died bot 5 (seat 0) lives left 2
- t811 kill bot 0 (seat 1) → bot 5 (seat 0)
- t943 star bot 0 (seat 1)
- t954 star bot 0 (seat 1)
- t1002 star bot 0 (seat 1)
- t1104 star bot 0 (seat 1)
- t1130 star bot 5 (seat 0)

## Match 2  seed 367487734  ended tick 1200

4/shield P3 6 (k0 s0 L3 d0) | 3/cloak P2 6 (k0 s1 L2 d1) | 1/boost P1 19 (k1 s5 L3 d0) | 2/pierce P4 4 (k0 s0 L2 d1)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -49.50 |
| 1 | 3 net 3 locked | cloak | P2 | 6 | 0 | 1 | 2 | 1 | 1 | 0 | False | 7 | -5.52 |
| 2 | 1 net 1 locked | boost | P1 | 19 | 1 | 5 | 3 | 0 | 0 | 1 | True | 5 | 58.75 |
| 3 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 9 | -81.68 |

Highlights:
- t338 star bot 1 (seat 2)
- t351 star bot 1 (seat 2)
- t423 star bot 1 (seat 2)
- t643 star bot 1 (seat 2)
- t657 star bot 1 (seat 2)
- t786 star bot 3 (seat 1)
- t1038 died bot 2 (seat 3) lives left 2
- t1038 kill bot 1 (seat 2) → bot 2 (seat 3)
- t1192 died bot 3 (seat 1) lives left 2 (own_bomb)
