# Round 3400 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.669e-04. entropy 0.0069.

Partition: 4 1 6 7 / 2 3 0 5

PPO: 0:-0.136 1:-0.025 2:-0.029 3:-0.053 4:0.015 5:-0.019 6:-0.071 7:-0.414

Reward terms, mean per network seat: dense +2.00, taken_out -15.24, place -12.50, idle -5.31, star_denied -0.62, total -31.68, idle windows 10.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 122664557  ended tick 1200

4/shield P2 9 (k1 s0 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0) | 7/pierce P1 10 (k0 s3 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 15 | -6.75 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -61.25 |
| 2 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 19 | -61.25 |
| 3 | 7 net 7 free | pierce | P1 | 10 | 0 | 3 | 2 | 1 | 0 | 0 | False | 4 | 52.12 |

Highlights:
- t405 star bot 7 (seat 3)
- t461 star bot 7 (seat 3)
- t557 star bot 7 (seat 3)
- t1196 died bot 7 (seat 3) lives left 2
- t1196 kill bot 4 (seat 0) → bot 7 (seat 3)

## Match 2  seed 969647787  ended tick 1200

2/pierce P4 3 (k1 s0 L0 d3) | 3/cloak P3 10 (k0 s2 L3 d0) | 0/shield P1 12 (k2 s0 L3 d0) | 5/shield P2 11 (k1 s2 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 0 | False | 10 | -154.48 |
| 1 | 3 net 3 locked | cloak | P3 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 4 | -39.00 |
| 2 | 0 net 0 locked | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 5 | 52.00 |
| 3 | 5 net 5 free | shield | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 1 | True | 8 | -34.82 |

Highlights:
- t186 star bot 5 (seat 3)
- t200 star bot 5 (seat 3)
- t311 star bot 3 (seat 1)
- t529 died bot 2 (seat 0) lives left 2
- t529 kill bot 0 (seat 2) → bot 2 (seat 0)
- t660 died bot 5 (seat 3) lives left 2
- t660 kill bot 2 (seat 0) → bot 5 (seat 3)
- t685 died bot 2 (seat 0) lives left 1
- t685 kill bot 0 (seat 2) → bot 2 (seat 0)
- t1020 died bot 2 (seat 0) lives left 0
- t1020 kill bot 5 (seat 3) → bot 2 (seat 0)
- t1186 star bot 3 (seat 1)
