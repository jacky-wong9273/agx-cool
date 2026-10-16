# Round 6720 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.185e-04. entropy 0.0040.

Partition: 3 7 5 0 / 2 1 6 4

PPO: 0:-0.002 1:0.017 2:0.030 3:-0.057 4:0.002 5:0.000 6:-0.475 7:0.053

Reward terms, mean per network seat: dense +6.69, taken_out -7.15, place -12.50, idle -4.56, star_denied -2.62, total -20.15, idle windows 9.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 256682511  ended tick 1200

3/cloak P2 12 (k0 s5 L1 d2) | 7/shield P3 9 (k1 s0 L3 d0) | 5/shield P4 9 (k1 s0 L3 d0) | 0/shield P1 22 (k0 s8 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 12 | 0 | 5 | 1 | 2 | 0 | 2 | True | 2 | -53.72 |
| 1 | 7 net 7 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 16 | -59.25 |
| 2 | 5 net 5 free | shield | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 3 | -52.75 |
| 3 | 0 net 0 locked | shield | P1 | 22 | 0 | 8 | 3 | 0 | 0 | 1 | True | 4 | 61.75 |

Highlights:
- t342 star bot 3 (seat 0)
- t399 star bot 3 (seat 0)
- t400 star bot 3 (seat 0)
- t480 star bot 0 (seat 3)
- t511 star bot 0 (seat 3)
- t533 star bot 3 (seat 0)
- t553 star bot 3 (seat 0)
- t564 star bot 0 (seat 3)
- t653 died bot 3 (seat 0) lives left 2
- t653 kill bot 5 (seat 2) → bot 3 (seat 0)
- t902 died bot 3 (seat 0) lives left 1
- t902 kill bot 7 (seat 1) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 1045470388  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0) | 6/shield P1 32 (k0 s13 L3 d0) | 4/shield P2 10 (k0 s2 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 13 | -61.25 |
| 1 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -65.75 |
| 2 | 6 net 6 free | shield | P1 | 32 | 0 | 13 | 3 | 0 | 0 | 3 | True | 1 | 75.00 |
| 3 | 4 net 4 free | shield | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 1 | True | 10 | -5.25 |

Highlights:
- t80 star bot 6 (seat 2)
- t202 star bot 6 (seat 2)
- t482 star bot 6 (seat 2)
- t526 star bot 6 (seat 2)
- t550 star bot 6 (seat 2)
- t624 star bot 6 (seat 2)
- t740 star bot 6 (seat 2)
- t767 star bot 4 (seat 3)
- later star pickups omitted (kept the first 8)
