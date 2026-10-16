# Round 9880 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.003e-04. entropy 0.0011.

Partition: 3 0 4 5 / 1 7 2 6

PPO: 0:0.021 1:0.051 2:0.101 3:-0.046 4:-0.029 5:-0.060 6:-0.040 7:0.834

Reward terms, mean per network seat: dense +5.50, taken_out -18.50, place -12.50, idle -4.12, star_denied -1.78, total -31.40, idle windows 8.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 326828929  ended tick 1200

3/cloak P2 14 (k0 s7 L0 d3) | 0/shield P1 25 (k3 s5 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0) | 5/shield P3 10 (k0 s2 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 14 | 0 | 7 | 0 | 3 | 0 | 0 | False | 2 | -65.83 |
| 1 | 0 net 0 locked | shield | P1 | 25 | 3 | 5 | 3 | 0 | 0 | 2 | True | 1 | 65.75 |
| 2 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -74.00 |
| 3 | 5 net 5 free | shield | P3 | 10 | 0 | 2 | 3 | 0 | 0 | 3 | True | 3 | -40.50 |

Highlights:
- t219 star bot 5 (seat 3)
- t428 star bot 3 (seat 0)
- t450 star bot 3 (seat 0)
- t452 star bot 0 (seat 1)
- t500 star bot 3 (seat 0)
- t581 died bot 3 (seat 0) lives left 2
- t581 kill bot 0 (seat 1) → bot 3 (seat 0)
- t623 star bot 0 (seat 1)
- t741 star bot 3 (seat 0)
- t747 died bot 3 (seat 0) lives left 1
- t747 kill bot 0 (seat 1) → bot 3 (seat 0)
- t814 star bot 0 (seat 1)
- t1149 died bot 3 (seat 0) lives left 0
- t1149 kill bot 0 (seat 1) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 825094634  ended tick 1200

1/boost P4 6 (k0 s0 L3 d0) | 7/shield P3 6 (k0 s2 L1 d2) | 2/pierce P1 15 (k3 s0 L3 d0) | 6/shield P2 10 (k0 s3 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 19 | -71.75 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 2 | 1 | 2 | 0 | 2 | True | 2 | -108.93 |
| 2 | 2 net 2 locked | pierce | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 2 | True | 16 | 49.25 |
| 3 | 6 net 6 free | shield | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 3 | -5.22 |

Highlights:
- t348 star bot 6 (seat 3)
- t350 star bot 6 (seat 3)
- t562 died bot 7 (seat 1) lives left 2
- t562 kill bot 2 (seat 2) → bot 7 (seat 1)
- t675 star bot 7 (seat 1)
- t765 died bot 7 (seat 1) lives left 1
- t765 kill bot 2 (seat 2) → bot 7 (seat 1)
- t870 star bot 7 (seat 1)
- t955 star bot 6 (seat 3)
- t1114 died bot 6 (seat 3) lives left 2
- t1114 kill bot 2 (seat 2) → bot 6 (seat 3)
