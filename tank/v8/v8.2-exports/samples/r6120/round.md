# Round 6120 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.950e-04. entropy 0.0045.

Partition: 0 3 2 5 / 4 1 6 7

PPO: 0:0.010 1:-0.062 2:0.141 3:-0.062 4:-0.049 5:0.020 6:-0.325 7:-0.089

Reward terms, mean per network seat: dense +4.69, taken_out -26.77, place -12.50, idle -4.06, star_denied -1.50, total -40.14, idle windows 8.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 710832130  ended tick 1200

0/shield P4 4 (k0 s0 L2 d1) | 3/cloak P2 23 (k1 s8 L2 d1) | 2/pierce P1 24 (k2 s7 L2 d1) | 5/shield P3 7 (k1 s0 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 7 | -106.23 |
| 1 | 3 net 3 locked | cloak | P2 | 23 | 1 | 8 | 2 | 1 | 0 | 3 | True | 2 | -23.80 |
| 2 | 2 net 2 locked | pierce | P1 | 24 | 2 | 7 | 2 | 1 | 0 | 3 | True | 2 | 36.13 |
| 3 | 5 net 5 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 16 | -76.60 |

Highlights:
- t247 star bot 2 (seat 2)
- t250 star bot 2 (seat 2)
- t333 star bot 2 (seat 2)
- t401 star bot 2 (seat 2)
- t405 star bot 3 (seat 1)
- t430 star bot 2 (seat 2)
- t519 star bot 2 (seat 2)
- t541 died bot 3 (seat 1) lives left 2
- t541 kill bot 2 (seat 2) → bot 3 (seat 1)
- t602 died bot 0 (seat 0) lives left 2
- t602 kill bot 5 (seat 3) → bot 0 (seat 0)
- t642 star bot 2 (seat 2)
- t785 died bot 2 (seat 2) lives left 2
- t785 kill bot 3 (seat 1) → bot 2 (seat 2)
- t835 died bot 5 (seat 3) lives left 2
- t835 kill bot 2 (seat 2) → bot 5 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 924457359  ended tick 1200

4/shield P2 6 (k0 s1 L2 d1) | 1/boost P4 2 (k0 s0 L1 d2) | 6/shield P1 12 (k2 s0 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 6 | 0 | 1 | 2 | 1 | 1 | 3 | True | 9 | -39.09 |
| 1 | 1 net 1 locked | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 7 | -115.56 |
| 2 | 6 net 6 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 2 | 54.25 |
| 3 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -50.25 |

Highlights:
- t353 star bot 4 (seat 0)
- t402 died bot 1 (seat 1) lives left 2
- t402 kill bot 6 (seat 2) → bot 1 (seat 1)
- t640 died bot 4 (seat 0) lives left 2 (own_bomb)
- t1131 died bot 1 (seat 1) lives left 1
- t1131 kill bot 6 (seat 2) → bot 1 (seat 1)
