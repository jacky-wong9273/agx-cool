# Round 920 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.814e-04. entropy 0.0092.

Partition: 4 3 2 7 / 6 5 0 1

PPO: 0:-0.085 1:-0.090 2:-0.010 3:-0.141 4:-0.584 5:-0.291 6:-0.104 7:0.012

Reward terms, mean per network seat: dense +3.44, taken_out -21.28, place -12.50, idle -5.44, star_denied -1.12, total -36.90, idle windows 10.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 670646840  ended tick 1200

4/shield P1 16 (k0 s6 L2 d1) | 3/cloak P4 9 (k1 s0 L3 d0) | 2/pierce P2 12 (k2 s1 L2 d1) | 7/shield P3 12 (k0 s5 L1 d2)

m1 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P1 | 16 | 0 | 6 | 2 | 1 | 0 | 1 | True | 9 | 30.31 |
| 1 | 3 net 3 locked | cloak | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 20 | -70.50 |
| 2 | 2 net 2 locked | pierce | P2 | 12 | 2 | 1 | 2 | 1 | 0 | 3 | True | 3 | -2.90 |
| 3 | 7 net 7 free | shield | P3 | 12 | 0 | 5 | 1 | 2 | 1 | 2 | True | 5 | -111.35 |

Highlights:
- t232 star bot 7 (seat 3)
- t304 star bot 4 (seat 0)
- t357 star bot 4 (seat 0)
- t377 star bot 4 (seat 0)
- t398 died bot 7 (seat 3) lives left 2
- t398 kill bot 2 (seat 2) → bot 7 (seat 3)
- t401 star bot 4 (seat 0)
- t454 star bot 4 (seat 0)
- t530 star bot 2 (seat 2)
- t637 star bot 7 (seat 3)
- t751 died bot 7 (seat 3) lives left 1 (own_bomb)
- t901 died bot 4 (seat 0) lives left 2
- t901 kill bot 2 (seat 2) → bot 4 (seat 0)
- t1144 died bot 2 (seat 2) lives left 2
- t1144 kill bot 3 (seat 1) → bot 2 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 942561304  ended tick 1200

6/shield P4 4 (k0 s0 L2 d1) | 5/shield P2 6 (k0 s0 L3 d0) | 0/shield P1 12 (k2 s0 L3 d0) | 1/boost P3 5 (k1 s0 L1 d2)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 9 | -93.77 |
| 1 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -12.00 |
| 2 | 0 net 0 locked | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 14 | 49.00 |
| 3 | 1 net 1 locked | boost | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 3 | -84.01 |

Highlights:
- t697 died bot 1 (seat 3) lives left 2
- t697 kill bot 0 (seat 2) → bot 1 (seat 3)
- t827 died bot 6 (seat 0) lives left 2
- t827 kill bot 1 (seat 3) → bot 6 (seat 0)
- t1090 died bot 1 (seat 3) lives left 1
- t1090 kill bot 0 (seat 2) → bot 1 (seat 3)
