# Round 8880 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.276e-04. entropy 0.0020.

Partition: 6 1 5 2 / 3 4 0 7

PPO: 0:-0.020 1:0.074 2:0.093 3:0.027 4:-0.005 5:-0.076 6:-0.529 7:0.095

Reward terms, mean per network seat: dense +6.50, taken_out -23.13, place -12.50, idle -4.75, star_denied -2.16, total -36.04, idle windows 9.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 614298882  ended tick 1200

6/shield P1 28 (k0 s11 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 5/shield P2 14 (k2 s1 L3 d0) | 2/pierce P4 2 (k0 s0 L1 d2)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 28 | 0 | 11 | 3 | 0 | 0 | 2 | True | 6 | 68.25 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 8 | -47.00 |
| 2 | 5 net 5 free | shield | P2 | 14 | 2 | 1 | 3 | 0 | 0 | 3 | True | 11 | -0.25 |
| 3 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 21 | -156.47 |

Highlights:
- t404 died bot 2 (seat 3) lives left 2
- t404 kill bot 5 (seat 2) → bot 2 (seat 3)
- t563 star bot 6 (seat 0)
- t573 died bot 2 (seat 3) lives left 1
- t573 kill bot 5 (seat 2) → bot 2 (seat 3)
- t601 star bot 6 (seat 0)
- t669 star bot 6 (seat 0)
- t708 star bot 6 (seat 0)
- t768 star bot 6 (seat 0)
- t801 star bot 6 (seat 0)
- t857 star bot 6 (seat 0)
- t900 star bot 6 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 959485644  ended tick 1200

3/cloak P2 19 (k1 s5 L3 d0) | 4/shield P3 7 (k1 s0 L2 d1) | 0/shield P1 19 (k1 s6 L2 d1) | 7/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 19 | 1 | 5 | 3 | 0 | 0 | 2 | True | 4 | 9.00 |
| 1 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 21 | -86.42 |
| 2 | 0 net 0 locked | shield | P1 | 19 | 1 | 6 | 2 | 1 | 0 | 2 | True | 0 | 20.83 |
| 3 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 5 | -96.24 |

Highlights:
- t135 star bot 0 (seat 2)
- t238 star bot 0 (seat 2)
- t250 star bot 0 (seat 2)
- t405 star bot 0 (seat 2)
- t462 died bot 0 (seat 2) lives left 2
- t462 kill bot 3 (seat 0) → bot 0 (seat 2)
- t509 star bot 3 (seat 0)
- t550 star bot 0 (seat 2)
- t651 died bot 4 (seat 1) lives left 2
- t651 kill bot 0 (seat 2) → bot 4 (seat 1)
- t676 star bot 3 (seat 0)
- t739 star bot 0 (seat 2)
- t772 died bot 7 (seat 3) lives left 2
- t772 kill bot 4 (seat 1) → bot 7 (seat 3)
- later star pickups omitted (kept the first 8)
