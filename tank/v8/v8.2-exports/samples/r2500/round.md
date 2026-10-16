# Round 2500 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.683e-04. entropy 0.0078.

Partition: 3 0 5 2 / 4 1 7 6

PPO: 0:-0.116 1:-0.149 2:-0.089 3:-0.036 4:0.018 5:-0.616 6:-0.232 7:-0.064

Reward terms, mean per network seat: dense +3.00, taken_out -27.44, place -12.50, idle -5.00, star_denied -0.94, total -42.88, idle windows 10.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 667861258  ended tick 1200

3/cloak P1 21 (k1 s7 L2 d1) | 0/shield P3 6 (k0 s0 L3 d0) | 5/shield P2 13 (k1 s3 L2 d1) | 2/pierce P4 6 (k0 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 21 | 1 | 7 | 2 | 1 | 0 | 1 | True | 4 | 29.10 |
| 1 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -64.50 |
| 2 | 5 net 5 free | shield | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 3 | True | 5 | -16.33 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 18 | -63.00 |

Highlights:
- t304 star bot 3 (seat 0)
- t489 star bot 3 (seat 0)
- t514 star bot 3 (seat 0)
- t597 star bot 3 (seat 0)
- t600 star bot 3 (seat 0)
- t685 star bot 5 (seat 2)
- t701 died bot 3 (seat 0) lives left 2
- t701 kill bot 5 (seat 2) → bot 3 (seat 0)
- t741 star bot 5 (seat 2)
- t823 star bot 5 (seat 2)
- t952 died bot 5 (seat 2) lives left 2
- t952 kill bot 3 (seat 0) → bot 5 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 464245192  ended tick 1200

4/shield P1 11 (k3 s0 L1 d2) | 1/boost P3 5 (k1 s0 L1 d2) | 7/shield P4 5 (k1 s0 L1 d2) | 6/shield P2 6 (k0 s0 L3 d0)

m2 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P1 | 11 | 3 | 0 | 1 | 2 | 0 | 3 | True | 4 | -2.26 |
| 1 | 1 net 1 locked | boost | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 1 | True | 7 | -120.17 |
| 2 | 7 net 7 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 1 | 3 | True | 4 | -97.85 |
| 3 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -8.00 |

Highlights:
- t382 died bot 1 (seat 1) lives left 2
- t382 kill bot 4 (seat 0) → bot 1 (seat 1)
- t489 died bot 4 (seat 0) lives left 2
- t489 kill bot 1 (seat 1) → bot 4 (seat 0)
- t712 died bot 7 (seat 2) lives left 2
- t712 kill bot 4 (seat 0) → bot 7 (seat 2)
- t902 died bot 1 (seat 1) lives left 1
- t902 kill bot 4 (seat 0) → bot 1 (seat 1)
- t1004 died bot 4 (seat 0) lives left 1
- t1004 kill bot 7 (seat 2) → bot 4 (seat 0)
- t1045 died bot 7 (seat 2) lives left 1 (own_bomb)
