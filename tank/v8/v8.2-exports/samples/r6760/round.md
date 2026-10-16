# Round 6760 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.137e-04. entropy 0.0039.

Partition: 1 0 4 7 / 2 6 3 5

PPO: 0:0.074 1:0.022 2:-0.011 3:-0.006 4:0.120 5:-0.071 6:-0.063 7:-0.036

Reward terms, mean per network seat: dense +6.75, taken_out -8.89, place -12.50, idle -5.44, star_denied -2.44, total -22.51, idle windows 10.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 450876134  ended tick 1200

1/boost P3 9 (k1 s0 L3 d0) | 0/shield P2 13 (k1 s4 L1 d2) | 4/shield P4 9 (k1 s0 L3 d0) | 7/shield P1 14 (k0 s5 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 19 | -59.25 |
| 1 | 0 net 0 locked | shield | P2 | 13 | 1 | 4 | 1 | 2 | 0 | 3 | True | 4 | -28.56 |
| 2 | 4 net 4 free | shield | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 13 | -56.75 |
| 3 | 7 net 7 free | shield | P1 | 14 | 0 | 5 | 2 | 1 | 0 | 3 | True | 4 | 17.71 |

Highlights:
- t278 star bot 0 (seat 1)
- t329 star bot 0 (seat 1)
- t516 star bot 7 (seat 3)
- t564 died bot 7 (seat 3) lives left 2
- t564 kill bot 0 (seat 1) → bot 7 (seat 3)
- t759 star bot 0 (seat 1)
- t787 died bot 0 (seat 1) lives left 2
- t787 kill bot 4 (seat 2) → bot 0 (seat 1)
- t902 star bot 7 (seat 3)
- t903 star bot 0 (seat 1)
- t966 star bot 7 (seat 3)
- t1045 star bot 7 (seat 3)
- t1151 died bot 0 (seat 1) lives left 1
- t1151 kill bot 1 (seat 0) → bot 0 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 354497060  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 6/boost P2 22 (k0 s8 L3 d0) | 3/cloak P1 24 (k0 s9 L3 d0) | 5/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -64.25 |
| 1 | 6 net 6 free | boost | P2 | 22 | 0 | 8 | 3 | 0 | 0 | 3 | True | 2 | 12.75 |
| 2 | 3 net 3 locked | cloak | P1 | 24 | 0 | 9 | 3 | 0 | 0 | 1 | True | 2 | 64.00 |
| 3 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -65.75 |

Highlights:
- t397 star bot 3 (seat 2)
- t400 star bot 3 (seat 2)
- t502 star bot 3 (seat 2)
- t508 star bot 6 (seat 1)
- t571 star bot 3 (seat 2)
- t646 star bot 3 (seat 2)
- t650 star bot 6 (seat 1)
- t723 star bot 3 (seat 2)
- later star pickups omitted (kept the first 8)
