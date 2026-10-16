# Round 2100 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.056e-04. entropy 0.0081.

Partition: 2 6 0 5 / 1 7 3 4

PPO: 0:-0.115 1:-0.083 2:-0.140 3:-0.074 4:-0.089 5:0.676 6:-0.242 7:0.007

Reward terms, mean per network seat: dense +2.56, taken_out -21.64, place -12.50, idle -5.56, star_denied -0.94, total -38.07, idle windows 11.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 278825284  ended tick 1200

2/pierce P2 12 (k2 s0 L3 d0) | 6/shield P1 18 (k0 s6 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0) | 5/shield P4 2 (k0 s0 L1 d2)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 6 | 1.00 |
| 1 | 6 net 6 free | shield | P1 | 18 | 0 | 6 | 3 | 0 | 0 | 3 | True | 4 | 60.00 |
| 2 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -53.00 |
| 3 | 5 net 5 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 1 | True | 6 | -108.75 |

Highlights:
- t690 star bot 6 (seat 1)
- t807 star bot 6 (seat 1)
- t818 died bot 5 (seat 3) lives left 2
- t818 kill bot 2 (seat 0) → bot 5 (seat 3)
- t827 star bot 6 (seat 1)
- t1030 star bot 6 (seat 1)
- t1047 died bot 5 (seat 3) lives left 1
- t1047 kill bot 2 (seat 0) → bot 5 (seat 3)
- t1081 star bot 6 (seat 1)
- t1150 star bot 6 (seat 1)

## Match 2  seed 1005078169  ended tick 1200

1/boost P1 14 (k2 s2 L2 d1) | 7/shield P3 4 (k0 s0 L2 d1) | 3/cloak P2 9 (k1 s2 L1 d2) | 4/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=3 deaths=5 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 14 | 2 | 2 | 2 | 1 | 0 | 3 | True | 1 | 43.96 |
| 1 | 7 net 7 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 13 | -94.97 |
| 2 | 3 net 3 locked | cloak | P2 | 9 | 1 | 2 | 1 | 2 | 2 | 3 | True | 14 | -67.64 |
| 3 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 22 | -85.20 |

Highlights:
- t150 star bot 1 (seat 0)
- t336 died bot 3 (seat 2) lives left 2 (own_bomb)
- t656 died bot 7 (seat 1) lives left 2
- t656 kill bot 1 (seat 0) → bot 7 (seat 1)
- t808 star bot 3 (seat 2)
- t918 star bot 3 (seat 2)
- t926 died bot 4 (seat 3) lives left 2
- t926 kill bot 1 (seat 0) → bot 4 (seat 3)
- t953 died bot 3 (seat 2) lives left 1 (own_bomb)
- t1040 died bot 1 (seat 0) lives left 2
- t1040 kill bot 3 (seat 2) → bot 1 (seat 0)
- t1191 star bot 1 (seat 0)
