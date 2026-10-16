# Round 8600 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.428e-04. entropy 0.0023.

Partition: 3 0 2 7 / 1 4 5 6

PPO: 0:0.017 1:-0.042 2:-0.007 3:0.019 4:1.086 5:-0.060 6:-0.065 7:-0.100

Reward terms, mean per network seat: dense +5.06, taken_out -17.48, place -12.50, idle -5.81, star_denied -1.69, total -32.42, idle windows 11.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 935397733  ended tick 1200

3/cloak P2 10 (k0 s4 L1 d2) | 0/shield P1 21 (k1 s6 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0) | 7/shield P3 9 (k1 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 10 | 0 | 4 | 1 | 2 | 0 | 3 | True | 4 | -40.28 |
| 1 | 0 net 0 locked | shield | P1 | 21 | 1 | 6 | 3 | 0 | 0 | 2 | True | 6 | 60.00 |
| 2 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 24 | -75.50 |
| 3 | 7 net 7 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 14 | -47.00 |

Highlights:
- t241 star bot 3 (seat 0)
- t252 star bot 3 (seat 0)
- t531 died bot 3 (seat 0) lives left 2
- t531 kill bot 7 (seat 3) → bot 3 (seat 0)
- t563 star bot 0 (seat 1)
- t594 star bot 0 (seat 1)
- t656 star bot 0 (seat 1)
- t703 star bot 0 (seat 1)
- t785 star bot 0 (seat 1)
- t813 star bot 3 (seat 0)
- t1169 died bot 3 (seat 0) lives left 1
- t1169 kill bot 0 (seat 1) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 717891743  ended tick 1200

1/boost P1 18 (k4 s0 L3 d0) | 4/shield P4 0 (k0 s0 L0 d3) | 5/shield P2 14 (k0 s5 L2 d1) | 6/shield P3 12 (k0 s3 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 18 | 4 | 0 | 3 | 0 | 0 | 1 | True | 16 | 51.00 |
| 1 | 4 net 4 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 15 | -153.95 |
| 2 | 5 net 5 free | shield | P2 | 14 | 0 | 5 | 2 | 1 | 0 | 2 | True | 9 | -15.90 |
| 3 | 6 net 6 free | shield | P3 | 12 | 0 | 3 | 3 | 0 | 0 | 3 | True | 5 | -37.75 |

Highlights:
- t162 star bot 6 (seat 3)
- t530 died bot 4 (seat 1) lives left 2
- t530 kill bot 1 (seat 0) → bot 4 (seat 1)
- t707 star bot 6 (seat 3)
- t772 star bot 6 (seat 3)
- t796 died bot 4 (seat 1) lives left 1
- t796 kill bot 1 (seat 0) → bot 4 (seat 1)
- t814 star bot 5 (seat 2)
- t828 star bot 5 (seat 2)
- t841 star bot 5 (seat 2)
- t900 star bot 5 (seat 2)
- t962 star bot 5 (seat 2)
- t974 died bot 5 (seat 2) lives left 2
- t974 kill bot 1 (seat 0) → bot 5 (seat 2)
- t1051 died bot 4 (seat 1) lives left 0
- t1051 kill bot 1 (seat 0) → bot 4 (seat 1)
