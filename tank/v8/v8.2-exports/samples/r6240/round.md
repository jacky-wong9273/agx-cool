# Round 6240 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.791e-04. entropy 0.0044.

Partition: 5 1 0 4 / 2 3 6 7

PPO: 0:-0.081 1:-0.099 2:-0.041 3:-0.018 4:-0.308 5:-0.057 6:0.019 7:-0.057

Reward terms, mean per network seat: dense +4.38, taken_out -16.65, place -12.50, idle -3.69, star_denied -1.31, total -29.77, idle windows 7.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 898138472  ended tick 1200

5/shield P4 4 (k0 s0 L2 d1) | 1/boost P1 9 (k1 s0 L3 d0) | 0/shield P2 6 (k0 s0 L3 d0) | 4/cloak P3 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 3 | -76.90 |
| 1 | 1 net 1 locked | boost | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 17 | 44.50 |
| 2 | 0 net 0 locked | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 1 | -20.50 |
| 3 | 4 net 4 free | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 21 | -31.50 |

Highlights:
- t1035 died bot 5 (seat 0) lives left 2
- t1035 kill bot 1 (seat 1) → bot 5 (seat 0)

## Match 2  seed 726694773  ended tick 1200

2/pierce P3 11 (k1 s2 L2 d1) | 3/cloak P2 16 (k0 s7 L1 d2) | 6/shield P1 25 (k3 s5 L3 d0) | 7/shield P4 5 (k1 s0 L1 d2)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 11 | 1 | 2 | 2 | 1 | 0 | 3 | True | 2 | -69.28 |
| 1 | 3 net 3 locked | cloak | P2 | 16 | 0 | 7 | 1 | 2 | 0 | 3 | True | 3 | -53.86 |
| 2 | 6 net 6 free | shield | P1 | 25 | 3 | 5 | 3 | 0 | 0 | 3 | True | 4 | 64.25 |
| 3 | 7 net 7 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 0 | False | 8 | -94.87 |

Highlights:
- t209 star bot 6 (seat 2)
- t264 star bot 6 (seat 2)
- t317 star bot 6 (seat 2)
- t359 star bot 6 (seat 2)
- t480 died bot 3 (seat 1) lives left 2
- t480 kill bot 6 (seat 2) → bot 3 (seat 1)
- t561 star bot 2 (seat 0)
- t642 star bot 3 (seat 1)
- t661 star bot 3 (seat 1)
- t755 died bot 2 (seat 0) lives left 2
- t755 kill bot 7 (seat 3) → bot 2 (seat 0)
- t786 star bot 3 (seat 1)
- t860 died bot 7 (seat 3) lives left 2
- t860 kill bot 6 (seat 2) → bot 7 (seat 3)
- t926 died bot 3 (seat 1) lives left 1
- t926 kill bot 6 (seat 2) → bot 3 (seat 1)
- t1175 died bot 7 (seat 3) lives left 1
- t1175 kill bot 2 (seat 0) → bot 7 (seat 3)
- later star pickups omitted (kept the first 8)
