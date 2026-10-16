# Round 2800 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.369e-04. entropy 0.0075.

Partition: 4 5 7 2 / 0 6 3 1

PPO: 0:-0.057 1:-0.166 2:0.005 3:-0.045 4:-0.129 5:-0.149 6:-0.026 7:-0.568

Reward terms, mean per network seat: dense +2.81, taken_out -11.05, place -12.50, idle -5.81, star_denied -1.03, total -27.58, idle windows 11.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1053739340  ended tick 1200

4/shield P4 4 (k0 s0 L2 d1) | 5/shield P2 6 (k0 s0 L3 d0) | 7/shield P1 11 (k1 s1 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 12 | -87.45 |
| 1 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 5 | -23.75 |
| 2 | 7 net 7 free | shield | P1 | 11 | 1 | 1 | 3 | 0 | 0 | 2 | True | 7 | 50.50 |
| 3 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 19 | -29.75 |

Highlights:
- t144 star bot 7 (seat 2)
- t950 died bot 4 (seat 0) lives left 2
- t950 kill bot 7 (seat 2) → bot 4 (seat 0)

## Match 2  seed 884942416  ended tick 1200

0/shield P2 12 (k2 s0 L3 d0) | 6/shield P4 8 (k0 s1 L3 d0) | 3/cloak P1 18 (k0 s7 L2 d1) | 1/boost P3 8 (k0 s2 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 19 | -7.00 |
| 1 | 6 net 6 free | shield | P4 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 13 | -67.75 |
| 2 | 3 net 3 locked | cloak | P1 | 18 | 0 | 7 | 2 | 1 | 0 | 3 | True | 3 | 11.59 |
| 3 | 1 net 1 locked | boost | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 15 | -67.02 |

Highlights:
- t95 died bot 3 (seat 2) lives left 2
- t95 kill bot 0 (seat 0) → bot 3 (seat 2)
- t475 star bot 1 (seat 3)
- t487 star bot 1 (seat 3)
- t575 star bot 3 (seat 2)
- t612 star bot 3 (seat 2)
- t667 star bot 3 (seat 2)
- t764 star bot 3 (seat 2)
- t765 star bot 6 (seat 1)
- t945 died bot 1 (seat 3) lives left 2
- t945 kill bot 0 (seat 0) → bot 1 (seat 3)
- t1138 star bot 3 (seat 2)
- later star pickups omitted (kept the first 8)
