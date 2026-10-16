# Round 640 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.910e-04. entropy 0.0094.

Partition: 1 0 5 6 / 7 4 2 3

PPO: 0:-0.049 1:-0.098 2:0.008 3:-0.035 4:-0.102 5:-0.090 6:-0.117 7:0.047

Reward terms, mean per network seat: dense +2.56, taken_out -24.52, place -12.50, idle -5.81, star_denied -1.03, total -41.30, idle windows 11.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 751987783  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 0/shield P4 6 (k0 s0 L3 d0) | 5/cloak P1 13 (k1 s2 L3 d0) | 6/shield P2 8 (k0 s2 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -63.00 |
| 1 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 21 | -62.00 |
| 2 | 5 net 5 free | cloak | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 1 | True | 9 | 51.00 |
| 3 | 6 net 6 free | shield | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 11 | -25.20 |

Highlights:
- t818 star bot 5 (seat 2)
- t926 died bot 6 (seat 3) lives left 2
- t926 kill bot 5 (seat 2) → bot 6 (seat 3)
- t1026 star bot 6 (seat 3)
- t1071 star bot 6 (seat 3)
- t1117 star bot 5 (seat 2)

## Match 2  seed 633710299  ended tick 1200

7/cloak P1 28 (k4 s6 L2 d1) | 4/shield P2 4 (k0 s1 L1 d2) | 2/pierce P3 4 (k0 s0 L2 d1) | 3/cloak P4 2 (k0 s0 L1 d2)

m2 tally  kills=4 deaths=6 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | cloak | P1 | 28 | 4 | 6 | 2 | 1 | 1 | 1 | True | 3 | 42.80 |
| 1 | 4 net 4 free | shield | P2 | 4 | 0 | 1 | 1 | 2 | 1 | 3 | True | 8 | -46.83 |
| 2 | 2 net 2 locked | pierce | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 8 | -77.66 |
| 3 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 1 | True | 9 | -149.48 |

Highlights:
- t332 died bot 3 (seat 3) lives left 2
- t332 kill bot 7 (seat 0) → bot 3 (seat 3)
- t340 star bot 7 (seat 0)
- t596 star bot 4 (seat 1)
- t596 died bot 4 (seat 1) lives left 2 (own_bomb)
- t642 died bot 3 (seat 3) lives left 1
- t642 kill bot 7 (seat 0) → bot 3 (seat 3)
- t763 died bot 2 (seat 2) lives left 2
- t763 kill bot 7 (seat 0) → bot 2 (seat 2)
- t826 star bot 7 (seat 0)
- t852 died bot 7 (seat 0) lives left 2 (own_bomb)
- t1052 star bot 7 (seat 0)
- t1128 star bot 7 (seat 0)
- t1161 died bot 4 (seat 1) lives left 1
- t1161 kill bot 7 (seat 0) → bot 4 (seat 1)
- t1196 star bot 7 (seat 0)
- t1200 star bot 7 (seat 0)
