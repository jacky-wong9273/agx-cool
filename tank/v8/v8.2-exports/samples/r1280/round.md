# Round 1280 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.642e-04. entropy 0.0088.

Partition: 5 7 4 1 / 2 3 0 6

PPO: 0:0.010 1:-0.094 2:-0.098 3:0.018 4:0.032 5:-0.123 6:0.025 7:-0.047

Reward terms, mean per network seat: dense +3.12, taken_out -20.90, place -12.50, idle -4.12, star_denied -1.22, total -35.61, idle windows 8.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1065420039  ended tick 1200

5/shield P3 7 (k1 s0 L2 d1) | 7/shield P4 2 (k0 s0 L1 d2) | 4/shield P2 8 (k0 s2 L2 d1) | 1/boost P1 15 (k1 s3 L3 d0)

m1 tally  kills=2 deaths=4 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 1 | 3 | True | 9 | -71.89 |
| 1 | 7 net 7 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 2 | True | 9 | -114.36 |
| 2 | 4 net 4 free | shield | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 7 | -47.70 |
| 3 | 1 net 1 locked | boost | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 2 | True | 4 | 56.00 |

Highlights:
- t250 died bot 4 (seat 2) lives left 2
- t250 kill bot 1 (seat 3) → bot 4 (seat 2)
- t439 star bot 1 (seat 3)
- t493 star bot 1 (seat 3)
- t689 died bot 7 (seat 1) lives left 2
- t689 kill bot 5 (seat 0) → bot 7 (seat 1)
- t716 star bot 1 (seat 3)
- t810 died bot 5 (seat 0) lives left 2 (own_bomb)
- t866 star bot 4 (seat 2)
- t1021 star bot 4 (seat 2)
- t1061 died bot 7 (seat 1) lives left 1 (own_bomb)

## Match 2  seed 419348735  ended tick 1200

2/pierce P1 13 (k1 s3 L2 d1) | 3/cloak P4 6 (k0 s0 L3 d0) | 0/shield P3 11 (k1 s1 L3 d0) | 6/shield P2 12 (k0 s4 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 13 | 1 | 3 | 2 | 1 | 0 | 3 | True | 6 | 42.14 |
| 1 | 3 net 3 locked | cloak | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 20 | -73.50 |
| 2 | 0 net 0 locked | shield | P3 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 6 | -40.75 |
| 3 | 6 net 6 free | shield | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 2 | True | 5 | -34.85 |

Highlights:
- t240 star bot 0 (seat 2)
- t399 star bot 6 (seat 3)
- t400 star bot 6 (seat 3)
- t511 star bot 6 (seat 3)
- t561 star bot 6 (seat 3)
- t577 died bot 6 (seat 3) lives left 2
- t577 kill bot 2 (seat 0) → bot 6 (seat 3)
- t629 star bot 2 (seat 0)
- t717 star bot 2 (seat 0)
- t907 star bot 2 (seat 0)
- t1072 died bot 2 (seat 0) lives left 2
- t1072 kill bot 0 (seat 2) → bot 2 (seat 0)
