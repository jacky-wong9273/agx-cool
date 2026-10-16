# Round 8480 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.503e-04. entropy 0.0024.

Partition: 6 0 7 5 / 4 1 3 2

PPO: 0:0.026 1:-0.024 2:-0.034 3:0.039 4:0.054 5:0.902 6:-0.001 7:-0.226

Reward terms, mean per network seat: dense +5.19, taken_out -16.99, place -12.50, idle -5.06, star_denied -1.69, total -31.05, idle windows 10.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 885036187  ended tick 1200

6/shield P2 17 (k1 s5 L2 d1) | 0/shield P1 18 (k2 s4 L2 d1) | 7/shield P3 6 (k0 s0 L3 d0) | 5/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 17 | 1 | 5 | 2 | 1 | 0 | 3 | True | 2 | -15.90 |
| 1 | 0 net 0 locked | shield | P1 | 18 | 2 | 4 | 2 | 1 | 0 | 3 | True | 1 | 41.56 |
| 2 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 10 | -47.75 |
| 3 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 7 | -108.95 |

Highlights:
- t104 star bot 0 (seat 1)
- t452 died bot 5 (seat 3) lives left 2
- t452 kill bot 0 (seat 1) → bot 5 (seat 3)
- t628 star bot 0 (seat 1)
- t649 star bot 6 (seat 0)
- t766 star bot 6 (seat 0)
- t779 star bot 0 (seat 1)
- t853 died bot 6 (seat 0) lives left 2
- t853 kill bot 0 (seat 1) → bot 6 (seat 0)
- t939 star bot 6 (seat 0)
- t958 died bot 0 (seat 1) lives left 2
- t958 kill bot 6 (seat 0) → bot 0 (seat 1)
- t993 star bot 6 (seat 0)
- t1018 star bot 6 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 498239121  ended tick 1200

4/shield P3 6 (k0 s0 L3 d0) | 1/boost P2 9 (k1 s1 L2 d1) | 3/cloak P1 23 (k1 s8 L2 d1) | 2/pierce P4 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 17 | -61.75 |
| 1 | 1 net 1 locked | boost | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 15 | -32.61 |
| 2 | 3 net 3 locked | cloak | P1 | 23 | 1 | 8 | 2 | 1 | 0 | 3 | True | 6 | 40.75 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -63.75 |

Highlights:
- t545 star bot 3 (seat 2)
- t556 star bot 3 (seat 2)
- t590 star bot 3 (seat 2)
- t601 star bot 3 (seat 2)
- t724 star bot 3 (seat 2)
- t819 star bot 3 (seat 2)
- t830 died bot 1 (seat 1) lives left 2
- t830 kill bot 3 (seat 2) → bot 1 (seat 1)
- t841 star bot 3 (seat 2)
- t860 star bot 3 (seat 2)
- t887 died bot 3 (seat 2) lives left 2
- t887 kill bot 1 (seat 1) → bot 3 (seat 2)
- later star pickups omitted (kept the first 8)
