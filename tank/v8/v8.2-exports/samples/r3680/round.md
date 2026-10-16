# Round 3680 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.314e-04. entropy 0.0067.

Partition: 1 4 2 6 / 0 3 5 7

PPO: 0:-0.050 1:-0.139 2:-0.040 3:-0.054 4:0.027 5:-0.568 6:-0.060 7:0.615

Reward terms, mean per network seat: dense +1.44, taken_out -29.67, place -12.50, idle -5.06, star_denied -0.09, total -45.89, idle windows 10.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 923149540  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 4/shield P4 2 (k0 s0 L1 d2) | 2/pierce P1 13 (k3 s0 L2 d1) | 6/shield P2 7 (k1 s0 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -52.00 |
| 1 | 4 net 4 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 1 | True | 14 | -123.59 |
| 2 | 2 net 2 locked | pierce | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 1 | True | 13 | 8.12 |
| 3 | 6 net 6 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 7 | -9.72 |

Highlights:
- t427 died bot 2 (seat 2) lives left 2
- t427 kill bot 6 (seat 3) → bot 2 (seat 2)
- t772 died bot 4 (seat 1) lives left 2
- t772 kill bot 2 (seat 2) → bot 4 (seat 1)
- t894 died bot 4 (seat 1) lives left 1
- t894 kill bot 2 (seat 2) → bot 4 (seat 1)
- t1114 died bot 6 (seat 3) lives left 2
- t1114 kill bot 2 (seat 2) → bot 6 (seat 3)

## Match 2  seed 145408454  ended tick 1200

0/shield P4 5 (k1 s0 L1 d2) | 3/cloak P3 7 (k1 s0 L2 d1) | 5/shield P1 12 (k2 s0 L3 d0) | 7/shield P2 7 (k1 s1 L1 d2)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 0 | False | 3 | -100.32 |
| 1 | 3 net 3 locked | cloak | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 3 | -59.10 |
| 2 | 5 net 5 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 13 | 48.75 |
| 3 | 7 net 7 free | shield | P2 | 7 | 1 | 1 | 1 | 2 | 0 | 3 | True | 4 | -79.27 |

Highlights:
- t219 star bot 7 (seat 3)
- t233 died bot 7 (seat 3) lives left 2
- t233 kill bot 0 (seat 0) → bot 7 (seat 3)
- t592 died bot 0 (seat 0) lives left 2
- t592 kill bot 7 (seat 3) → bot 0 (seat 0)
- t705 died bot 7 (seat 3) lives left 1
- t705 kill bot 3 (seat 1) → bot 7 (seat 3)
- t971 died bot 3 (seat 1) lives left 2
- t971 kill bot 5 (seat 2) → bot 3 (seat 1)
- t1187 died bot 0 (seat 0) lives left 1
- t1187 kill bot 5 (seat 2) → bot 0 (seat 0)
