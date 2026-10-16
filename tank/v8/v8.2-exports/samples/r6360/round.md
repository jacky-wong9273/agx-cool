# Round 6360 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.636e-04. entropy 0.0043.

Partition: 0 6 3 2 / 4 1 7 5

PPO: 0:-0.083 1:-0.031 2:0.054 3:-0.002 4:-0.143 5:-0.471 6:-0.017 7:-0.022

Reward terms, mean per network seat: dense +4.31, taken_out -3.83, place -12.50, idle -2.75, star_denied -1.59, total -16.36, idle windows 5.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 876559505  ended tick 1200

0/shield P2 16 (k0 s5 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0) | 3/cloak P1 20 (k0 s7 L3 d0) | 2/pierce P3 8 (k0 s1 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 16 | 0 | 5 | 3 | 0 | 0 | 1 | True | 5 | 4.50 |
| 1 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 12 | -69.75 |
| 2 | 3 net 3 locked | cloak | P1 | 20 | 0 | 7 | 3 | 0 | 0 | 3 | True | 2 | 61.00 |
| 3 | 2 net 2 locked | pierce | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 1 | -42.50 |

Highlights:
- t384 star bot 3 (seat 2)
- t400 star bot 3 (seat 2)
- t423 star bot 0 (seat 0)
- t479 star bot 3 (seat 2)
- t500 star bot 3 (seat 2)
- t567 star bot 2 (seat 3)
- t600 star bot 3 (seat 2)
- t893 star bot 0 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 85205217  ended tick 1200

4/shield P3 4 (k0 s0 L2 d1) | 1/boost P4 4 (k0 s0 L2 d1) | 7/shield P2 12 (k0 s4 L2 d1) | 5/shield P1 15 (k3 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 6 | -75.06 |
| 1 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 6 | -63.55 |
| 2 | 7 net 7 free | shield | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 7 | -1.05 |
| 3 | 5 net 5 free | shield | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 3 | True | 5 | 55.50 |

Highlights:
- t548 star bot 7 (seat 2)
- t550 star bot 7 (seat 2)
- t903 star bot 7 (seat 2)
- t960 died bot 4 (seat 0) lives left 2
- t960 kill bot 5 (seat 3) → bot 4 (seat 0)
- t1021 star bot 7 (seat 2)
- t1110 died bot 1 (seat 1) lives left 2
- t1110 kill bot 5 (seat 3) → bot 1 (seat 1)
- t1162 died bot 7 (seat 2) lives left 2
- t1162 kill bot 5 (seat 3) → bot 7 (seat 2)
