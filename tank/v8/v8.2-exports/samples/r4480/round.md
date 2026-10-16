# Round 4480 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.233e-04. entropy 0.0060.

Partition: 6 7 4 1 / 3 2 0 5

PPO: 0:-0.021 1:-0.042 2:0.012 3:0.055 4:-0.412 5:-0.036 6:-0.645 7:-0.428

Reward terms, mean per network seat: dense +0.81, taken_out -12.59, place -12.50, idle -6.69, star_denied -0.19, total -31.15, idle windows 13.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 389112207  ended tick 1200

6/boost P1 9 (k1 s0 L3 d0) | 7/shield P2 9 (k1 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 2 (k0 s0 L1 d2)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | boost | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 8 | 23.00 |
| 1 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 14 | 21.00 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -51.50 |
| 3 | 1 net 1 locked | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 9 | -140.49 |

Highlights:
- t405 died bot 1 (seat 3) lives left 2
- t405 kill bot 6 (seat 0) → bot 1 (seat 3)
- t771 died bot 1 (seat 3) lives left 1
- t771 kill bot 7 (seat 1) → bot 1 (seat 3)

## Match 2  seed 782359457  ended tick 1200

3/cloak P1 10 (k0 s2 L3 d0) | 2/pierce P2 9 (k1 s0 L3 d0) | 0/shield P4 4 (k0 s0 L2 d1) | 5/shield P3 7 (k1 s0 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 1 | True | 4 | 51.00 |
| 1 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 21 | -8.00 |
| 2 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 11 | -83.96 |
| 3 | 5 net 5 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 17 | -60.26 |

Highlights:
- t132 star bot 3 (seat 0)
- t145 star bot 3 (seat 0)
- t999 died bot 0 (seat 2) lives left 2
- t999 kill bot 5 (seat 3) → bot 0 (seat 2)
- t1057 died bot 5 (seat 3) lives left 2
- t1057 kill bot 2 (seat 1) → bot 5 (seat 3)
