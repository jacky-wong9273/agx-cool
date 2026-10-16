# Round 440 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.957e-04. entropy 0.0096.

Partition: 0 2 3 7 / 6 5 4 1

PPO: 0:-0.047 1:-0.089 2:-0.064 3:-0.033 4:0.040 5:0.005 6:1.011 7:-0.133

Reward terms, mean per network seat: dense +1.75, taken_out -35.15, place -12.50, idle -4.69, star_denied -0.41, total -50.99, idle windows 9.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 449298988  ended tick 1200

0/shield P2 6 (k0 s0 L3 d0) | 2/pierce P1 9 (k1 s0 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1) | 7/cloak P3 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 9 | -24.50 |
| 1 | 2 net 2 locked | pierce | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 14 | 45.00 |
| 2 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 7 | -65.38 |
| 3 | 7 net 7 free | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 20 | -31.00 |

Highlights:
- t1196 died bot 3 (seat 2) lives left 2
- t1196 kill bot 2 (seat 1) → bot 3 (seat 2)

## Match 2  seed 90285  ended tick 1200

6/shield P2 10 (k0 s5 L0 d3) | 5/shield P3 5 (k1 s0 L1 d2) | 4/shield P1 16 (k4 s0 L2 d1) | 1/boost P4 3 (k1 s0 L0 d3)

m2 tally  kills=6 deaths=9 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 10 | 0 | 5 | 0 | 3 | 2 | 0 | False | 8 | -84.67 |
| 1 | 5 net 5 free | shield | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 5 | -88.33 |
| 2 | 4 net 4 free | shield | P1 | 16 | 4 | 0 | 2 | 1 | 1 | 3 | True | 5 | 29.11 |
| 3 | 1 net 1 locked | boost | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 0 | False | 7 | -188.15 |

Highlights:
- t184 died bot 1 (seat 3) lives left 2
- t184 kill bot 4 (seat 2) → bot 1 (seat 3)
- t265 star bot 6 (seat 0)
- t272 died bot 6 (seat 0) lives left 2 (own_bomb)
- t477 died bot 5 (seat 1) lives left 2
- t477 kill bot 1 (seat 3) → bot 5 (seat 1)
- t491 star bot 6 (seat 0)
- t518 died bot 1 (seat 3) lives left 1
- t518 kill bot 4 (seat 2) → bot 1 (seat 3)
- t526 star bot 6 (seat 0)
- t617 died bot 1 (seat 3) lives left 0
- t617 kill bot 4 (seat 2) → bot 1 (seat 3)
- t617 star bot 6 (seat 0)
- t708 died bot 6 (seat 0) lives left 1
- t708 kill bot 5 (seat 1) → bot 6 (seat 0)
- t810 died bot 4 (seat 2) lives left 2 (own_bomb)
- t920 star bot 6 (seat 0)
- t1107 died bot 6 (seat 0) lives left 0 (own_bomb)
- t1156 died bot 5 (seat 1) lives left 1
- t1156 kill bot 4 (seat 2) → bot 5 (seat 1)
