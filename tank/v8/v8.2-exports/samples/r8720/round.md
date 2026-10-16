# Round 8720 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.359e-04. entropy 0.0022.

Partition: 5 2 1 7 / 3 0 6 4

PPO: 0:0.056 1:0.074 2:0.069 3:0.118 4:-0.005 5:-0.092 6:0.828 7:-0.402

Reward terms, mean per network seat: dense +4.56, taken_out -33.97, place -12.50, idle -4.62, star_denied -1.31, total -47.84, idle windows 9.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 844085967  ended tick 1200

5/shield P2 6 (k0 s0 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1) | 7/shield P1 9 (k1 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 24 | -32.50 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 19 | -30.50 |
| 2 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 17 | -81.19 |
| 3 | 7 net 7 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 6 | 48.50 |

Highlights:
- t1071 died bot 1 (seat 2) lives left 2
- t1071 kill bot 7 (seat 3) → bot 1 (seat 2)

## Match 2  seed 535434097  ended tick 1200

3/cloak P2 13 (k1 s4 L1 d2) | 0/shield P1 27 (k3 s8 L1 d2) | 6/shield P4 7 (k1 s0 L2 d1) | 4/shield P3 12 (k2 s2 L1 d2)

m2 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 13 | 1 | 4 | 1 | 2 | 0 | 3 | True | 3 | -55.81 |
| 1 | 0 net 0 locked | shield | P1 | 27 | 3 | 8 | 1 | 2 | 0 | 3 | True | 1 | -11.55 |
| 2 | 6 net 6 free | shield | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 2 | -100.51 |
| 3 | 4 net 4 free | shield | P3 | 12 | 2 | 2 | 1 | 2 | 0 | 3 | True | 2 | -119.20 |

Highlights:
- t92 star bot 4 (seat 3)
- t188 died bot 0 (seat 1) lives left 2
- t188 kill bot 4 (seat 3) → bot 0 (seat 1)
- t229 died bot 4 (seat 3) lives left 2
- t229 kill bot 0 (seat 1) → bot 4 (seat 3)
- t315 star bot 4 (seat 3)
- t321 star bot 0 (seat 1)
- t350 star bot 0 (seat 1)
- t408 star bot 0 (seat 1)
- t486 died bot 3 (seat 0) lives left 2
- t486 kill bot 6 (seat 2) → bot 3 (seat 0)
- t587 died bot 6 (seat 2) lives left 2
- t587 kill bot 4 (seat 3) → bot 6 (seat 2)
- t593 star bot 0 (seat 1)
- t602 star bot 0 (seat 1)
- t620 died bot 4 (seat 3) lives left 1
- t620 kill bot 0 (seat 1) → bot 4 (seat 3)
- t625 star bot 3 (seat 0)
- t657 died bot 0 (seat 1) lives left 1
- t657 kill bot 3 (seat 0) → bot 0 (seat 1)
- t952 died bot 3 (seat 0) lives left 1
- t952 kill bot 0 (seat 1) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)
