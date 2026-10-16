# Round 9800 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.009e-04. entropy 0.0012.

Partition: 6 5 3 4 / 2 7 1 0

PPO: 0:-0.039 1:-0.080 2:-0.034 3:-0.028 4:-0.332 5:0.080 6:-0.039 7:-0.142

Reward terms, mean per network seat: dense +6.44, taken_out -22.34, place -12.50, idle -3.56, star_denied -2.19, total -34.15, idle windows 7.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 35423143  ended tick 1200

6/shield P3 9 (k1 s0 L3 d0) | 5/shield P4 4 (k0 s1 L1 d2) | 3/cloak P1 27 (k1 s9 L3 d0) | 4/shield P2 10 (k0 s2 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 7 | -44.50 |
| 1 | 5 net 5 free | shield | P4 | 4 | 0 | 1 | 1 | 2 | 0 | 3 | True | 1 | -136.08 |
| 2 | 3 net 3 locked | cloak | P1 | 27 | 1 | 9 | 3 | 0 | 0 | 1 | True | 1 | 68.75 |
| 3 | 4 net 4 free | shield | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 1 | True | 19 | -9.00 |

Highlights:
- t98 star bot 4 (seat 3)
- t100 star bot 4 (seat 3)
- t279 died bot 5 (seat 1) lives left 2
- t279 kill bot 3 (seat 2) → bot 5 (seat 1)
- t407 star bot 3 (seat 2)
- t450 star bot 3 (seat 2)
- t470 star bot 3 (seat 2)
- t519 star bot 3 (seat 2)
- t550 star bot 3 (seat 2)
- t764 star bot 3 (seat 2)
- t833 died bot 5 (seat 1) lives left 1
- t833 kill bot 6 (seat 0) → bot 5 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 589165756  ended tick 1200

2/pierce P2 13 (k3 s0 L2 d1) | 7/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 3 (k1 s0 L0 d3) | 0/shield P1 30 (k0 s12 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 13 | 3 | 0 | 2 | 1 | 0 | 2 | True | 9 | -29.08 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 6 | -47.00 |
| 2 | 1 net 1 locked | boost | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 0 | False | 13 | -148.79 |
| 3 | 0 net 0 locked | shield | P1 | 30 | 0 | 12 | 3 | 0 | 0 | 1 | True | 1 | 72.50 |

Highlights:
- t189 star bot 0 (seat 3)
- t200 star bot 0 (seat 3)
- t355 star bot 0 (seat 3)
- t431 star bot 0 (seat 3)
- t467 star bot 0 (seat 3)
- t500 star bot 0 (seat 3)
- t577 died bot 1 (seat 2) lives left 2
- t577 kill bot 2 (seat 0) → bot 1 (seat 2)
- t696 star bot 0 (seat 3)
- t704 star bot 0 (seat 3)
- t758 died bot 1 (seat 2) lives left 1
- t758 kill bot 2 (seat 0) → bot 1 (seat 2)
- t791 died bot 2 (seat 0) lives left 2
- t791 kill bot 1 (seat 2) → bot 2 (seat 0)
- t1076 died bot 1 (seat 2) lives left 0
- t1076 kill bot 2 (seat 0) → bot 1 (seat 2)
- later star pickups omitted (kept the first 8)
