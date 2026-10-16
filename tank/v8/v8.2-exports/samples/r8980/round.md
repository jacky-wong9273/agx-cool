# Round 8980 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.229e-04. entropy 0.0019.

Partition: 3 2 7 0 / 4 5 1 6

PPO: 0:-0.003 1:0.065 2:-0.146 3:0.046 4:0.066 5:-0.302 6:-0.001 7:2.290

Reward terms, mean per network seat: dense +4.25, taken_out -28.40, place -12.50, idle -3.56, star_denied -1.22, total -41.43, idle windows 7.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 330257776  ended tick 1200

3/cloak P3 12 (k0 s5 L1 d2) | 2/pierce P2 13 (k3 s0 L2 d1) | 7/shield P4 9 (k1 s3 L0 d3) | 0/shield P1 23 (k3 s5 L2 d1)

m1 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 12 | 0 | 5 | 1 | 2 | 0 | 2 | True | 1 | -105.16 |
| 1 | 2 net 2 locked | pierce | P2 | 13 | 3 | 0 | 2 | 1 | 0 | 2 | True | 8 | -41.17 |
| 2 | 7 net 7 free | shield | P4 | 9 | 1 | 3 | 0 | 3 | 0 | 0 | False | 1 | -149.03 |
| 3 | 0 net 0 locked | shield | P1 | 23 | 3 | 5 | 2 | 1 | 0 | 3 | True | 0 | 38.94 |

Highlights:
- t146 star bot 3 (seat 0)
- t214 died bot 3 (seat 0) lives left 2
- t214 kill bot 0 (seat 3) → bot 3 (seat 0)
- t240 died bot 7 (seat 2) lives left 2
- t240 kill bot 2 (seat 1) → bot 7 (seat 2)
- t417 star bot 0 (seat 3)
- t445 star bot 3 (seat 0)
- t462 died bot 2 (seat 1) lives left 2
- t462 kill bot 7 (seat 2) → bot 2 (seat 1)
- t462 star bot 0 (seat 3)
- t481 star bot 7 (seat 2)
- t580 star bot 0 (seat 3)
- t604 died bot 7 (seat 2) lives left 1
- t604 kill bot 0 (seat 3) → bot 7 (seat 2)
- t617 star bot 3 (seat 0)
- t654 star bot 0 (seat 3)
- t831 died bot 0 (seat 3) lives left 2
- t831 kill bot 2 (seat 1) → bot 0 (seat 3)
- t904 died bot 3 (seat 0) lives left 1
- t904 kill bot 2 (seat 1) → bot 3 (seat 0)
- t1111 died bot 7 (seat 2) lives left 0
- t1111 kill bot 0 (seat 3) → bot 7 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 133131774  ended tick 1200

4/shield P1 6 (k0 s0 L3 d0) | 5/shield P2 6 (k0 s0 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 8 | -17.00 |
| 1 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 17 | -21.50 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 21 | -23.50 |
| 3 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 1 | -13.00 |

Highlights: none recorded.
