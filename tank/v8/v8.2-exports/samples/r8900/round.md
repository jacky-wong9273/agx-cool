# Round 8900 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.266e-04. entropy 0.0020.

Partition: 2 1 3 0 / 5 4 7 6

PPO: 0:0.002 1:-0.021 2:-0.023 3:0.004 4:0.097 5:-0.255 6:-0.091 7:-0.000

Reward terms, mean per network seat: dense +4.12, taken_out -15.43, place -12.50, idle -5.12, star_denied -1.31, total -30.24, idle windows 10.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 889150893  ended tick 1200

2/pierce P3 9 (k1 s0 L3 d0) | 1/boost P2 15 (k3 s0 L3 d0) | 3/cloak P4 8 (k0 s4 L0 d3) | 0/shield P1 25 (k1 s10 L1 d2)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 16 | -48.50 |
| 1 | 1 net 1 locked | boost | P2 | 15 | 3 | 0 | 3 | 0 | 0 | 2 | True | 14 | -2.00 |
| 2 | 3 net 3 locked | cloak | P4 | 8 | 0 | 4 | 0 | 3 | 0 | 0 | False | 1 | -133.23 |
| 3 | 0 net 0 locked | shield | P1 | 25 | 1 | 10 | 1 | 2 | 0 | 3 | True | 0 | 19.29 |

Highlights:
- t207 star bot 0 (seat 3)
- t246 star bot 0 (seat 3)
- t312 star bot 3 (seat 2)
- t343 star bot 3 (seat 2)
- t353 star bot 3 (seat 2)
- t457 star bot 3 (seat 2)
- t560 died bot 3 (seat 2) lives left 2
- t560 kill bot 0 (seat 3) → bot 3 (seat 2)
- t690 died bot 0 (seat 3) lives left 2
- t690 kill bot 1 (seat 1) → bot 0 (seat 3)
- t777 star bot 0 (seat 3)
- t829 star bot 0 (seat 3)
- t841 died bot 3 (seat 2) lives left 1
- t841 kill bot 1 (seat 1) → bot 3 (seat 2)
- t997 died bot 0 (seat 3) lives left 1
- t997 kill bot 2 (seat 0) → bot 0 (seat 3)
- t1089 died bot 3 (seat 2) lives left 0
- t1089 kill bot 1 (seat 1) → bot 3 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 901946794  ended tick 1200

5/shield P1 6 (k0 s0 L3 d0) | 4/shield P2 6 (k0 s0 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 4 | -15.50 |
| 1 | 4 net 4 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -24.00 |
| 2 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 10 | -18.00 |
| 3 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 14 | -20.00 |

Highlights: none recorded.
