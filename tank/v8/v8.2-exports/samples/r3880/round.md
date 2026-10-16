# Round 3880 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.052e-04. entropy 0.0065.

Partition: 4 6 1 7 / 3 2 5 0

PPO: 0:-0.076 1:-0.093 2:-0.142 3:-0.040 4:-0.105 5:0.021 6:-0.080 7:-0.525

Reward terms, mean per network seat: dense +3.38, taken_out -9.46, place -12.50, idle -5.81, star_denied -1.31, total -25.71, idle windows 11.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 728595632  ended tick 1200

4/shield P2 9 (k1 s0 L3 d0) | 6/shield P3 4 (k0 s0 L2 d1) | 1/boost P4 2 (k0 s0 L1 d2) | 7/pierce P1 14 (k2 s1 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 22 | -8.75 |
| 1 | 6 net 6 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 7 | -68.29 |
| 2 | 1 net 1 locked | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 9 | -121.88 |
| 3 | 7 net 7 free | pierce | P1 | 14 | 2 | 1 | 3 | 0 | 0 | 1 | True | 7 | 53.50 |

Highlights:
- t590 star bot 7 (seat 3)
- t673 died bot 1 (seat 2) lives left 2
- t673 kill bot 4 (seat 0) → bot 1 (seat 2)
- t912 died bot 6 (seat 1) lives left 2
- t912 kill bot 7 (seat 3) → bot 6 (seat 1)
- t948 died bot 1 (seat 2) lives left 1
- t948 kill bot 7 (seat 3) → bot 1 (seat 2)

## Match 2  seed 137856113  ended tick 1200

3/cloak P1 22 (k0 s8 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0) | 5/shield P2 16 (k0 s5 L3 d0) | 0/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 22 | 0 | 8 | 3 | 0 | 0 | 1 | True | 2 | 62.75 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 22 | -65.25 |
| 2 | 5 net 5 free | shield | P2 | 16 | 0 | 5 | 3 | 0 | 0 | 2 | True | 4 | 5.50 |
| 3 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -63.25 |

Highlights:
- t252 star bot 5 (seat 2)
- t294 star bot 3 (seat 0)
- t304 star bot 3 (seat 0)
- t390 star bot 5 (seat 2)
- t410 star bot 5 (seat 2)
- t466 star bot 3 (seat 0)
- t623 star bot 3 (seat 0)
- t657 star bot 3 (seat 0)
- later star pickups omitted (kept the first 8)
