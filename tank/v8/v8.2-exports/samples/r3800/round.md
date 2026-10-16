# Round 3800 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.157e-04. entropy 0.0066.

Partition: 6 3 0 7 / 4 5 2 1

PPO: 0:-0.037 1:-0.075 2:-0.028 3:-0.062 4:-0.038 5:1.069 6:-0.155 7:-0.103

Reward terms, mean per network seat: dense +1.88, taken_out -15.61, place -12.50, idle -5.88, star_denied -0.66, total -32.76, idle windows 11.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 674494804  ended tick 1200

6/shield P1 14 (k0 s4 L3 d0) | 3/cloak P2 10 (k0 s2 L3 d0) | 0/shield P4 6 (k0 s0 L3 d0) | 7/cloak P3 8 (k0 s1 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 14 | 0 | 4 | 3 | 0 | 0 | 1 | True | 9 | 51.75 |
| 1 | 3 net 3 locked | cloak | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 3 | True | 4 | 0.25 |
| 2 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -72.75 |
| 3 | 7 net 7 free | cloak | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 5 | -43.00 |

Highlights:
- t236 star bot 7 (seat 3)
- t466 star bot 3 (seat 1)
- t533 star bot 6 (seat 0)
- t569 star bot 6 (seat 0)
- t601 star bot 6 (seat 0)
- t653 star bot 6 (seat 0)
- t701 star bot 3 (seat 1)

## Match 2  seed 614057811  ended tick 1200

4/shield P3 4 (k0 s0 L2 d1) | 5/shield P4 0 (k0 s0 L0 d3) | 2/pierce P1 15 (k3 s0 L3 d0) | 1/boost P2 9 (k1 s0 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 9 | -86.18 |
| 1 | 5 net 5 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 6 | -153.19 |
| 2 | 2 net 2 locked | pierce | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 1 | True | 16 | 49.50 |
| 3 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 23 | -8.50 |

Highlights:
- t521 died bot 4 (seat 0) lives left 2
- t521 kill bot 1 (seat 3) → bot 4 (seat 0)
- t528 died bot 5 (seat 1) lives left 2
- t528 kill bot 2 (seat 2) → bot 5 (seat 1)
- t817 died bot 5 (seat 1) lives left 1
- t817 kill bot 2 (seat 2) → bot 5 (seat 1)
- t954 died bot 5 (seat 1) lives left 0
- t954 kill bot 2 (seat 2) → bot 5 (seat 1)
