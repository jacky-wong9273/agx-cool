# Round 2820 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.347e-04. entropy 0.0075.

Partition: 3 6 5 2 / 7 0 1 4

PPO: 0:0.095 1:-0.090 2:-0.005 3:-0.016 4:0.107 5:-0.275 6:-0.084 7:0.637

Reward terms, mean per network seat: dense +4.06, taken_out -35.40, place -12.50, idle -4.38, star_denied -1.12, total -49.34, idle windows 8.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 857261927  ended tick 1200

3/cloak P1 18 (k2 s3 L3 d0) | 6/shield P3 6 (k0 s2 L1 d2) | 5/boost P2 14 (k2 s1 L3 d0) | 2/pierce P4 2 (k0 s0 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 18 | 2 | 3 | 3 | 0 | 0 | 1 | True | 3 | 58.25 |
| 1 | 6 net 6 free | shield | P3 | 6 | 0 | 2 | 1 | 2 | 0 | 3 | True | 5 | -102.04 |
| 2 | 5 net 5 free | boost | P2 | 14 | 2 | 1 | 3 | 0 | 0 | 2 | True | 17 | -2.25 |
| 3 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 10 | -131.88 |

Highlights:
- t76 star bot 5 (seat 2)
- t514 died bot 6 (seat 1) lives left 2
- t514 kill bot 5 (seat 2) → bot 6 (seat 1)
- t586 star bot 3 (seat 0)
- t600 star bot 3 (seat 0)
- t624 died bot 2 (seat 3) lives left 2
- t624 kill bot 3 (seat 0) → bot 2 (seat 3)
- t684 star bot 3 (seat 0)
- t684 star bot 6 (seat 1)
- t700 star bot 6 (seat 1)
- t838 died bot 2 (seat 3) lives left 1
- t838 kill bot 3 (seat 0) → bot 2 (seat 3)
- t943 died bot 6 (seat 1) lives left 1
- t943 kill bot 5 (seat 2) → bot 6 (seat 1)

## Match 2  seed 1059436060  ended tick 1200

7/shield P2 10 (k0 s4 L1 d2) | 0/shield P3 9 (k1 s0 L3 d0) | 1/boost P4 7 (k1 s0 L2 d1) | 4/shield P1 15 (k3 s2 L1 d2)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 10 | 0 | 4 | 1 | 2 | 0 | 2 | True | 4 | -75.59 |
| 1 | 0 net 0 locked | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 13 | -46.00 |
| 2 | 1 net 1 locked | boost | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 16 | -78.56 |
| 3 | 4 net 4 free | shield | P1 | 15 | 3 | 2 | 1 | 2 | 0 | 2 | True | 2 | -16.62 |

Highlights:
- t214 star bot 4 (seat 3)
- t326 died bot 7 (seat 0) lives left 2
- t326 kill bot 4 (seat 3) → bot 7 (seat 0)
- t346 died bot 4 (seat 3) lives left 2
- t346 kill bot 0 (seat 1) → bot 4 (seat 3)
- t687 died bot 7 (seat 0) lives left 1
- t687 kill bot 4 (seat 3) → bot 7 (seat 0)
- t767 died bot 4 (seat 3) lives left 1
- t767 kill bot 1 (seat 2) → bot 4 (seat 3)
- t903 star bot 4 (seat 3)
- t1079 died bot 1 (seat 2) lives left 2
- t1079 kill bot 4 (seat 3) → bot 1 (seat 2)
- t1106 star bot 7 (seat 0)
- t1140 star bot 7 (seat 0)
- t1152 star bot 7 (seat 0)
- t1183 star bot 7 (seat 0)
