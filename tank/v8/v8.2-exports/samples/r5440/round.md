# Round 5440 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.881e-04. entropy 0.0051.

Partition: 2 1 0 6 / 5 3 4 7

PPO: 0:-0.002 1:-0.052 2:-0.083 3:-0.124 4:0.048 5:0.011 6:-0.010 7:0.035

Reward terms, mean per network seat: dense +2.12, taken_out -5.55, place -12.50, idle -6.25, star_denied -0.84, total -23.02, idle windows 12.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 824203448  ended tick 1200

2/pierce P1 6 (k0 s0 L3 d0) | 1/boost P2 6 (k0 s0 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -25.00 |
| 1 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 7 | -17.00 |
| 2 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 6 | -16.00 |
| 3 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 5 | -16.00 |

Highlights: none recorded.

## Match 2  seed 291914278  ended tick 1200

5/shield P2 9 (k1 s0 L3 d0) | 3/cloak P1 20 (k0 s9 L1 d2) | 4/shield P4 6 (k0 s0 L3 d0) | 7/shield P3 9 (k1 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 18 | -28.75 |
| 1 | 3 net 3 locked | cloak | P1 | 20 | 0 | 9 | 1 | 2 | 0 | 3 | True | 3 | 19.08 |
| 2 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 15 | -69.75 |
| 3 | 7 net 7 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 22 | -30.75 |

Highlights:
- t307 star bot 3 (seat 1)
- t361 star bot 3 (seat 1)
- t462 star bot 3 (seat 1)
- t700 died bot 3 (seat 1) lives left 2
- t700 kill bot 5 (seat 0) → bot 3 (seat 1)
- t817 star bot 3 (seat 1)
- t850 star bot 3 (seat 1)
- t970 star bot 3 (seat 1)
- t1004 star bot 3 (seat 1)
- t1064 died bot 3 (seat 1) lives left 1
- t1064 kill bot 7 (seat 3) → bot 3 (seat 1)
- t1179 star bot 3 (seat 1)
- later star pickups omitted (kept the first 8)
