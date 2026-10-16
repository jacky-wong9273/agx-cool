# Round 5120 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.331e-04. entropy 0.0054.

Partition: 2 6 5 4 / 0 3 1 7

PPO: 0:-0.008 1:-0.062 2:-0.153 3:-0.028 4:-0.053 5:0.028 6:-0.091 7:-0.010

Reward terms, mean per network seat: dense +2.62, taken_out -13.61, place -12.50, idle -4.50, star_denied -0.94, total -28.92, idle windows 9.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 417753146  ended tick 1200

2/pierce P1 6 (k0 s0 L3 d0) | 6/shield P2 6 (k0 s0 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 3 | -14.50 |
| 1 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 4 | -15.00 |
| 2 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -23.00 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 9 | -18.00 |

Highlights: none recorded.

## Match 2  seed 170938065  ended tick 1200

0/shield P2 13 (k1 s3 L2 d1) | 3/cloak P1 19 (k1 s7 L1 d2) | 1/boost P3 9 (k1 s0 L3 d0) | 7/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 3 | True | 4 | -31.11 |
| 1 | 3 net 3 locked | cloak | P1 | 19 | 1 | 7 | 1 | 2 | 0 | 3 | True | 3 | -12.26 |
| 2 | 1 net 1 locked | boost | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 13 | -47.00 |
| 3 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -70.50 |

Highlights:
- t184 died bot 3 (seat 1) lives left 2
- t184 kill bot 1 (seat 2) → bot 3 (seat 1)
- t330 star bot 3 (seat 1)
- t359 star bot 3 (seat 1)
- t423 star bot 3 (seat 1)
- t603 star bot 3 (seat 1)
- t646 died bot 0 (seat 0) lives left 2
- t646 kill bot 3 (seat 1) → bot 0 (seat 0)
- t697 star bot 3 (seat 1)
- t700 star bot 3 (seat 1)
- t756 star bot 3 (seat 1)
- t794 star bot 0 (seat 0)
- t826 died bot 3 (seat 1) lives left 1
- t826 kill bot 0 (seat 0) → bot 3 (seat 1)
- later star pickups omitted (kept the first 8)
