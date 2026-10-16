# Round 5920 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.218e-04. entropy 0.0047.

Partition: 2 3 5 1 / 4 6 0 7

PPO: 0:-0.020 1:-0.022 2:0.107 3:-0.072 4:0.042 5:-0.032 6:0.484 7:0.098

Reward terms, mean per network seat: dense +5.81, taken_out -20.25, place -12.50, idle -3.69, star_denied -1.88, total -32.50, idle windows 7.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 904982644  ended tick 1200

2/pierce P4 4 (k0 s0 L2 d1) | 3/cloak P1 17 (k1 s5 L2 d1) | 5/shield P2 17 (k1 s4 L3 d0) | 1/boost P3 7 (k1 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 11 | -107.57 |
| 1 | 3 net 3 locked | cloak | P1 | 17 | 1 | 5 | 2 | 1 | 0 | 2 | True | 3 | 34.26 |
| 2 | 5 net 5 free | shield | P2 | 17 | 1 | 4 | 3 | 0 | 0 | 3 | True | 3 | 8.25 |
| 3 | 1 net 1 locked | boost | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 15 | -68.65 |

Highlights:
- t161 star bot 5 (seat 2)
- t578 died bot 2 (seat 0) lives left 2
- t578 kill bot 1 (seat 3) → bot 2 (seat 0)
- t586 star bot 3 (seat 1)
- t600 star bot 3 (seat 1)
- t650 star bot 3 (seat 1)
- t700 star bot 3 (seat 1)
- t871 star bot 5 (seat 2)
- t874 died bot 3 (seat 1) lives left 2
- t874 kill bot 5 (seat 2) → bot 3 (seat 1)
- t939 died bot 1 (seat 3) lives left 2
- t939 kill bot 3 (seat 1) → bot 1 (seat 3)
- t1048 star bot 5 (seat 2)
- t1050 star bot 5 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 821603483  ended tick 1200

4/shield P3 7 (k1 s0 L2 d1) | 6/shield P2 15 (k1 s4 L2 d1) | 0/shield P1 21 (k1 s7 L2 d1) | 7/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 7 | -70.79 |
| 1 | 6 net 6 free | shield | P2 | 15 | 1 | 4 | 2 | 1 | 0 | 2 | True | 1 | -24.62 |
| 2 | 0 net 0 locked | shield | P1 | 21 | 1 | 7 | 2 | 1 | 0 | 3 | True | 1 | 40.90 |
| 3 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 18 | -71.75 |

Highlights:
- t590 star bot 0 (seat 2)
- t620 star bot 0 (seat 2)
- t712 star bot 0 (seat 2)
- t742 died bot 6 (seat 1) lives left 2
- t742 kill bot 0 (seat 2) → bot 6 (seat 1)
- t753 star bot 0 (seat 2)
- t817 star bot 0 (seat 2)
- t841 died bot 4 (seat 0) lives left 2
- t841 kill bot 6 (seat 1) → bot 4 (seat 0)
- t894 died bot 0 (seat 2) lives left 2
- t894 kill bot 4 (seat 0) → bot 0 (seat 2)
- t913 star bot 6 (seat 1)
- t1077 star bot 6 (seat 1)
- t1100 star bot 6 (seat 1)
- later star pickups omitted (kept the first 8)
