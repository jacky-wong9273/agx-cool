# Round 6880 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.994e-04. entropy 0.0038.

Partition: 5 4 0 1 / 2 3 6 7

PPO: 0:0.106 1:-0.061 2:-0.138 3:-0.057 4:0.049 5:1.429 6:-0.287 7:-0.008

Reward terms, mean per network seat: dense +3.44, taken_out -17.66, place -12.50, idle -3.75, star_denied -1.22, total -31.69, idle windows 7.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 914300936  ended tick 1200

5/shield P4 5 (k1 s0 L1 d2) | 4/shield P1 20 (k0 s7 L3 d0) | 0/shield P2 16 (k0 s5 L3 d0) | 1/boost P3 10 (k2 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 9 | -112.18 |
| 1 | 4 net 4 free | shield | P1 | 20 | 0 | 7 | 3 | 0 | 0 | 1 | True | 7 | 58.25 |
| 2 | 0 net 0 locked | shield | P2 | 16 | 0 | 5 | 3 | 0 | 0 | 1 | True | 2 | 6.25 |
| 3 | 1 net 1 locked | boost | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 1 | True | 10 | -76.08 |

Highlights:
- t452 star bot 0 (seat 2)
- t466 died bot 5 (seat 0) lives left 2
- t466 kill bot 1 (seat 3) → bot 5 (seat 0)
- t548 star bot 4 (seat 1)
- t719 star bot 4 (seat 1)
- t726 died bot 1 (seat 3) lives left 2
- t726 kill bot 5 (seat 0) → bot 1 (seat 3)
- t757 star bot 4 (seat 1)
- t824 star bot 4 (seat 1)
- t923 star bot 0 (seat 2)
- t975 star bot 0 (seat 2)
- t998 star bot 0 (seat 2)
- t1164 died bot 5 (seat 0) lives left 1
- t1164 kill bot 1 (seat 3) → bot 5 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 815681931  ended tick 1200

2/pierce P2 7 (k1 s0 L2 d1) | 3/cloak P3 6 (k0 s0 L3 d0) | 6/shield P1 9 (k1 s1 L2 d1) | 7/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 7 | -34.46 |
| 1 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 17 | -59.25 |
| 2 | 6 net 6 free | shield | P1 | 9 | 1 | 1 | 2 | 1 | 0 | 2 | True | 4 | 17.20 |
| 3 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 4 | -53.25 |

Highlights:
- t527 star bot 6 (seat 2)
- t673 died bot 6 (seat 2) lives left 2
- t673 kill bot 2 (seat 0) → bot 6 (seat 2)
- t723 died bot 2 (seat 0) lives left 2
- t723 kill bot 6 (seat 2) → bot 2 (seat 0)
