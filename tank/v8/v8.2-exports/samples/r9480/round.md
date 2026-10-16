# Round 9480 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.060e-04. entropy 0.0015.

Partition: 3 1 4 2 / 6 7 0 5

PPO: 0:0.034 1:0.019 2:0.099 3:0.007 4:0.189 5:-0.051 6:-0.042 7:-0.187

Reward terms, mean per network seat: dense +5.88, taken_out -6.07, place -12.50, idle -5.38, star_denied -2.16, total -20.22, idle windows 10.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1017017647  ended tick 1200

3/cloak P3 8 (k0 s4 L0 d3) | 1/boost P2 13 (k1 s2 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0) | 2/pierce P1 18 (k2 s3 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 8 | 0 | 4 | 0 | 3 | 0 | 0 | False | 6 | -89.29 |
| 1 | 1 net 1 locked | boost | P2 | 13 | 1 | 2 | 3 | 0 | 0 | 3 | True | 16 | -2.75 |
| 2 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -72.75 |
| 3 | 2 net 2 locked | pierce | P1 | 18 | 2 | 3 | 3 | 0 | 0 | 1 | True | 10 | 54.50 |

Highlights:
- t162 star bot 2 (seat 3)
- t204 star bot 2 (seat 3)
- t262 star bot 2 (seat 3)
- t344 star bot 1 (seat 1)
- t382 star bot 1 (seat 1)
- t508 star bot 3 (seat 0)
- t623 star bot 3 (seat 0)
- t650 star bot 3 (seat 0)
- t794 died bot 3 (seat 0) lives left 2
- t794 kill bot 1 (seat 1) → bot 3 (seat 0)
- t980 died bot 3 (seat 0) lives left 1
- t980 kill bot 2 (seat 3) → bot 3 (seat 0)
- t1175 died bot 3 (seat 0) lives left 0
- t1175 kill bot 2 (seat 3) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 833400737  ended tick 1200

6/shield P2 6 (k0 s0 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0) | 0/shield P1 34 (k0 s14 L3 d0) | 5/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 13 | -44.83 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 12 | -43.33 |
| 2 | 0 net 0 locked | shield | P1 | 34 | 0 | 14 | 3 | 0 | 0 | 3 | True | 1 | 77.50 |
| 3 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 7 | -40.83 |

Highlights:
- t278 star bot 0 (seat 2)
- t410 star bot 0 (seat 2)
- t454 star bot 0 (seat 2)
- t493 star bot 0 (seat 2)
- t504 star bot 0 (seat 2)
- t558 star bot 0 (seat 2)
- t627 star bot 0 (seat 2)
- t703 star bot 0 (seat 2)
- later star pickups omitted (kept the first 8)
