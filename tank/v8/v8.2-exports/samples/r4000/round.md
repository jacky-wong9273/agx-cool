# Round 4000 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.891e-04. entropy 0.0064.

Partition: 1 2 6 7 / 0 5 4 3

PPO: 0:-0.031 1:-0.181 2:0.059 3:-0.028 4:-0.054 5:0.017 6:0.572 7:-0.016

Reward terms, mean per network seat: dense +4.06, taken_out -23.69, place -12.50, idle -5.69, star_denied -1.22, total -39.03, idle windows 11.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 994036170  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 2/pierce P2 7 (k1 s0 L2 d1) | 6/shield P4 6 (k0 s0 L3 d0) | 7/shield P1 25 (k1 s9 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 15 | -59.75 |
| 1 | 2 net 2 locked | pierce | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 19 | -49.46 |
| 2 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 22 | -64.25 |
| 3 | 7 net 7 free | shield | P1 | 25 | 1 | 9 | 2 | 1 | 0 | 2 | True | 2 | 27.27 |

Highlights:
- t250 star bot 7 (seat 3)
- t300 star bot 7 (seat 3)
- t469 died bot 7 (seat 3) lives left 2
- t469 kill bot 2 (seat 1) → bot 7 (seat 3)
- t520 died bot 2 (seat 1) lives left 2
- t520 kill bot 7 (seat 3) → bot 2 (seat 1)
- t578 star bot 7 (seat 3)
- t593 star bot 7 (seat 3)
- t623 star bot 7 (seat 3)
- t672 star bot 7 (seat 3)
- t835 star bot 7 (seat 3)
- t855 star bot 7 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 180027046  ended tick 1200

0/shield P2 10 (k0 s2 L3 d0) | 5/shield P1 17 (k3 s2 L2 d1) | 4/shield P4 3 (k1 s0 L0 d3) | 3/cloak P3 6 (k0 s0 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 12 | -3.00 |
| 1 | 5 net 5 free | shield | P1 | 17 | 3 | 2 | 2 | 1 | 0 | 2 | True | 1 | 22.21 |
| 2 | 4 net 4 free | shield | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 0 | False | 1 | -134.77 |
| 3 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 19 | -50.50 |

Highlights:
- t398 star bot 0 (seat 0)
- t400 star bot 0 (seat 0)
- t496 star bot 5 (seat 1)
- t505 star bot 5 (seat 1)
- t564 died bot 5 (seat 1) lives left 2
- t564 kill bot 4 (seat 2) → bot 5 (seat 1)
- t682 died bot 4 (seat 2) lives left 2
- t682 kill bot 5 (seat 1) → bot 4 (seat 2)
- t886 died bot 4 (seat 2) lives left 1
- t886 kill bot 5 (seat 1) → bot 4 (seat 2)
- t1023 died bot 4 (seat 2) lives left 0
- t1023 kill bot 5 (seat 1) → bot 4 (seat 2)
