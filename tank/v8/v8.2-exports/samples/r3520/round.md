# Round 3520 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.519e-04. entropy 0.0068.

Partition: 5 7 0 3 / 2 1 4 6

PPO: 0:-0.073 1:-0.000 2:-0.095 3:-0.014 4:-0.078 5:0.000 6:-0.076 7:-0.095

Reward terms, mean per network seat: dense +3.38, taken_out -12.74, place -12.50, idle -5.38, star_denied -1.31, total -28.56, idle windows 10.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 682498343  ended tick 1200

5/shield P3 6 (k0 s0 L3 d0) | 7/shield P4 6 (k0 s0 L3 d0) | 0/shield P1 25 (k1 s8 L3 d0) | 3/cloak P2 8 (k0 s2 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -64.50 |
| 1 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -62.50 |
| 2 | 0 net 0 locked | shield | P1 | 25 | 1 | 8 | 3 | 0 | 0 | 2 | True | 0 | 68.00 |
| 3 | 3 net 3 locked | cloak | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 1 | True | 1 | -40.91 |

Highlights:
- t497 died bot 3 (seat 3) lives left 2
- t497 kill bot 0 (seat 2) → bot 3 (seat 3)
- t670 star bot 0 (seat 2)
- t700 star bot 3 (seat 3)
- t752 star bot 3 (seat 3)
- t773 star bot 0 (seat 2)
- t800 star bot 0 (seat 2)
- t1029 star bot 0 (seat 2)
- t1058 star bot 0 (seat 2)
- t1120 star bot 0 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 780907646  ended tick 1200

2/pierce P3 7 (k1 s0 L2 d1) | 1/boost P4 4 (k0 s0 L2 d1) | 4/shield P2 9 (k1 s0 L3 d0) | 6/shield P1 14 (k0 s4 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 8 | -78.46 |
| 1 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 11 | -96.59 |
| 2 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 18 | -7.50 |
| 3 | 6 net 6 free | shield | P1 | 14 | 0 | 4 | 3 | 0 | 0 | 1 | True | 5 | 54.00 |

Highlights:
- t305 star bot 6 (seat 3)
- t377 star bot 6 (seat 3)
- t400 star bot 6 (seat 3)
- t669 died bot 2 (seat 0) lives left 2
- t669 kill bot 4 (seat 2) → bot 2 (seat 0)
- t801 died bot 1 (seat 1) lives left 2
- t801 kill bot 2 (seat 0) → bot 1 (seat 1)
- t971 star bot 6 (seat 3)
