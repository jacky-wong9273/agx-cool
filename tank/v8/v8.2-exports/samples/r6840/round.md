# Round 6840 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.042e-04. entropy 0.0038.

Partition: 0 5 2 6 / 7 3 4 1

PPO: 0:-0.047 1:0.002 2:0.088 3:-0.069 4:-0.029 5:-0.016 6:-0.425 7:0.079

Reward terms, mean per network seat: dense +6.12, taken_out -24.16, place -12.50, idle -3.19, star_denied -2.16, total -35.88, idle windows 6.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 485473449  ended tick 1200

0/shield P3 13 (k1 s4 L1 d2) | 5/shield P2 14 (k0 s5 L2 d1) | 2/pierce P4 4 (k0 s0 L2 d1) | 6/shield P1 17 (k3 s1 L3 d0)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 13 | 1 | 4 | 1 | 2 | 0 | 1 | True | 3 | -97.73 |
| 1 | 5 net 5 free | shield | P2 | 14 | 0 | 5 | 2 | 1 | 0 | 2 | True | 5 | -22.00 |
| 2 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 10 | -104.63 |
| 3 | 6 net 6 free | shield | P1 | 17 | 3 | 1 | 3 | 0 | 0 | 2 | True | 3 | 56.75 |

Highlights:
- t221 star bot 6 (seat 3)
- t222 star bot 5 (seat 1)
- t473 star bot 0 (seat 0)
- t534 star bot 5 (seat 1)
- t563 died bot 0 (seat 0) lives left 2
- t563 kill bot 6 (seat 3) → bot 0 (seat 0)
- t595 star bot 5 (seat 1)
- t600 star bot 5 (seat 1)
- t652 died bot 2 (seat 2) lives left 2
- t652 kill bot 6 (seat 3) → bot 2 (seat 2)
- t825 star bot 0 (seat 0)
- t837 died bot 5 (seat 1) lives left 2
- t837 kill bot 0 (seat 0) → bot 5 (seat 1)
- t880 died bot 0 (seat 0) lives left 1
- t880 kill bot 6 (seat 3) → bot 0 (seat 0)
- t961 star bot 5 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 355698172  ended tick 1200

7/shield P1 25 (k1 s9 L2 d1) | 3/cloak P3 9 (k1 s0 L3 d0) | 4/shield P2 12 (k0 s4 L2 d1) | 1/boost P4 4 (k0 s0 L2 d1)

m2 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 25 | 1 | 9 | 2 | 1 | 0 | 2 | True | 1 | 27.74 |
| 1 | 3 net 3 locked | cloak | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 10 | -45.75 |
| 2 | 4 net 4 free | shield | P2 | 12 | 0 | 4 | 2 | 1 | 1 | 3 | True | 7 | -15.09 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 12 | -86.31 |

Highlights:
- t332 star bot 7 (seat 0)
- t365 star bot 7 (seat 0)
- t502 died bot 7 (seat 0) lives left 2
- t502 kill bot 3 (seat 1) → bot 7 (seat 0)
- t627 star bot 4 (seat 2)
- t643 star bot 7 (seat 0)
- t719 star bot 4 (seat 2)
- t756 star bot 7 (seat 0)
- t841 star bot 7 (seat 0)
- t852 star bot 7 (seat 0)
- t1008 died bot 4 (seat 2) lives left 2 (own_bomb)
- t1019 died bot 1 (seat 3) lives left 2
- t1019 kill bot 7 (seat 0) → bot 1 (seat 3)
- later star pickups omitted (kept the first 8)
