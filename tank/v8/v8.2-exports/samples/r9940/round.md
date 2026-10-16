# Round 9940 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.001e-04. entropy 0.0011.

Partition: 2 4 7 6 / 3 5 1 0

PPO: 0:0.041 1:0.006 2:-0.046 3:0.130 4:-0.107 5:0.010 6:-0.373 7:-0.187

Reward terms, mean per network seat: dense +4.44, taken_out -24.89, place -12.50, idle -4.12, star_denied -1.38, total -38.45, idle windows 8.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 282638811  ended tick 1200

2/pierce P4 4 (k0 s0 L2 d1) | 4/shield P2 6 (k0 s0 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0) | 6/shield P1 9 (k1 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 8 | -87.48 |
| 1 | 4 net 4 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -30.50 |
| 2 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 13 | -27.00 |
| 3 | 6 net 6 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 10 | 48.00 |

Highlights:
- t913 died bot 2 (seat 0) lives left 2
- t913 kill bot 6 (seat 3) → bot 2 (seat 0)

## Match 2  seed 538612289  ended tick 1200

3/cloak P4 5 (k1 s1 L0 d3) | 5/shield P2 14 (k2 s1 L3 d0) | 1/boost P3 10 (k2 s0 L2 d1) | 0/shield P1 31 (k1 s13 L1 d2)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 5 | 1 | 1 | 0 | 3 | 0 | 0 | False | 3 | -149.43 |
| 1 | 5 net 5 free | shield | P2 | 14 | 2 | 1 | 3 | 0 | 0 | 1 | True | 2 | 2.50 |
| 2 | 1 net 1 locked | boost | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 9 | -67.18 |
| 3 | 0 net 0 locked | shield | P1 | 31 | 1 | 13 | 1 | 2 | 0 | 1 | True | 0 | 3.46 |

Highlights:
- t286 star bot 0 (seat 3)
- t300 star bot 0 (seat 3)
- t400 star bot 0 (seat 3)
- t430 star bot 0 (seat 3)
- t450 star bot 0 (seat 3)
- t456 star bot 3 (seat 0)
- t461 died bot 0 (seat 3) lives left 2
- t461 kill bot 3 (seat 0) → bot 0 (seat 3)
- t538 star bot 0 (seat 3)
- t592 died bot 3 (seat 0) lives left 2
- t592 kill bot 1 (seat 2) → bot 3 (seat 0)
- t654 star bot 0 (seat 3)
- t769 died bot 3 (seat 0) lives left 1
- t769 kill bot 5 (seat 1) → bot 3 (seat 0)
- t770 died bot 0 (seat 3) lives left 1
- t770 kill bot 1 (seat 2) → bot 0 (seat 3)
- t897 died bot 1 (seat 2) lives left 2
- t897 kill bot 0 (seat 3) → bot 1 (seat 2)
- t988 died bot 3 (seat 0) lives left 0
- t988 kill bot 5 (seat 1) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)
