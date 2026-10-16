# Round 5520 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.769e-04. entropy 0.0050.

Partition: 2 5 7 1 / 3 4 6 0

PPO: 0:0.010 1:0.057 2:-0.010 3:-0.073 4:0.079 5:-0.306 6:-0.105 7:0.466

Reward terms, mean per network seat: dense +0.31, taken_out -5.32, place -12.50, idle -6.25, star_denied -0.28, total -24.04, idle windows 12.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 52286163  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 5/shield P1 9 (k1 s0 L3 d0) | 7/shield P2 6 (k0 s1 L2 d1) | 1/boost P4 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 23 | -62.75 |
| 1 | 5 net 5 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 15 | 45.25 |
| 2 | 7 net 7 free | shield | P2 | 6 | 0 | 1 | 2 | 1 | 0 | 1 | True | 13 | -50.08 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 18 | -59.75 |

Highlights:
- t400 died bot 7 (seat 2) lives left 2
- t400 kill bot 5 (seat 1) → bot 7 (seat 2)
- t555 star bot 7 (seat 2)

## Match 2  seed 1043412530  ended tick 1200

3/cloak P2 6 (k0 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0) | 0/shield P1 10 (k0 s2 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 3 | -35.83 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 14 | -40.83 |
| 2 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 8 | -38.33 |
| 3 | 0 net 0 locked | shield | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 6 | 50.00 |

Highlights:
- t414 star bot 0 (seat 3)
- t869 star bot 0 (seat 3)
