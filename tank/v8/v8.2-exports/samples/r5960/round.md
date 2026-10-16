# Round 5960 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.164e-04. entropy 0.0046.

Partition: 4 0 6 3 / 5 2 7 1

PPO: 0:0.037 1:-0.088 2:-0.083 3:0.051 4:-0.239 5:-0.042 6:-0.082 7:-0.061

Reward terms, mean per network seat: dense +8.44, taken_out -25.18, place -12.50, idle -2.31, star_denied -2.72, total -34.28, idle windows 4.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 15529070  ended tick 1200

4/shield P3 15 (k1 s4 L2 d1) | 0/shield P2 19 (k1 s5 L3 d0) | 6/shield P1 27 (k1 s10 L2 d1) | 3/cloak P4 4 (k0 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 15 | 1 | 4 | 2 | 1 | 0 | 3 | True | 2 | -45.57 |
| 1 | 0 net 0 locked | shield | P2 | 19 | 1 | 5 | 3 | 0 | 0 | 1 | True | 1 | 8.00 |
| 2 | 6 net 6 free | shield | P1 | 27 | 1 | 10 | 2 | 1 | 0 | 3 | True | 4 | 33.93 |
| 3 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 7 | -72.75 |

Highlights:
- t120 star bot 0 (seat 1)
- t260 star bot 6 (seat 2)
- t325 star bot 6 (seat 2)
- t350 star bot 4 (seat 0)
- t418 star bot 4 (seat 0)
- t453 star bot 4 (seat 0)
- t562 star bot 6 (seat 2)
- t569 star bot 0 (seat 1)
- t685 died bot 6 (seat 2) lives left 2
- t685 kill bot 0 (seat 1) → bot 6 (seat 2)
- t1082 died bot 4 (seat 0) lives left 2
- t1082 kill bot 6 (seat 2) → bot 4 (seat 0)
- t1168 died bot 3 (seat 3) lives left 2
- t1168 kill bot 4 (seat 0) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 441157538  ended tick 1200

5/shield P1 24 (k2 s6 L3 d0) | 2/pierce P4 0 (k0 s0 L0 d3) | 7/shield P2 15 (k1 s4 L2 d1) | 1/boost P3 10 (k2 s0 L2 d1)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 24 | 2 | 6 | 3 | 0 | 0 | 2 | True | 4 | 64.50 |
| 1 | 2 net 2 locked | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 4 | -157.91 |
| 2 | 7 net 7 free | shield | P2 | 15 | 1 | 4 | 2 | 1 | 0 | 3 | True | 10 | -33.00 |
| 3 | 1 net 1 locked | boost | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 5 | -71.42 |

Highlights:
- t180 star bot 5 (seat 0)
- t282 died bot 2 (seat 1) lives left 2
- t282 kill bot 7 (seat 2) → bot 2 (seat 1)
- t614 star bot 5 (seat 0)
- t629 died bot 7 (seat 2) lives left 2
- t629 kill bot 5 (seat 0) → bot 7 (seat 2)
- t696 star bot 5 (seat 0)
- t717 star bot 7 (seat 2)
- t730 star bot 5 (seat 0)
- t743 star bot 5 (seat 0)
- t752 died bot 1 (seat 3) lives left 2
- t752 kill bot 5 (seat 0) → bot 1 (seat 3)
- t766 star bot 5 (seat 0)
- t789 star bot 7 (seat 2)
- t829 died bot 2 (seat 1) lives left 1
- t829 kill bot 1 (seat 3) → bot 2 (seat 1)
- t992 died bot 2 (seat 1) lives left 0
- t992 kill bot 1 (seat 3) → bot 2 (seat 1)
- later star pickups omitted (kept the first 8)
