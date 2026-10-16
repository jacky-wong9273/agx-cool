# Round 1600 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.444e-04. entropy 0.0086.

Partition: 2 1 6 5 / 7 3 0 4

PPO: 0:-0.095 1:-0.064 2:-0.068 3:-0.178 4:-0.115 5:0.028 6:-0.015 7:-0.109

Reward terms, mean per network seat: dense +1.69, taken_out -22.33, place -12.50, idle -5.94, star_denied -0.75, total -39.83, idle windows 11.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 548427417  ended tick 1200

2/pierce P2 12 (k2 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1) | 6/shield P3 6 (k0 s0 L3 d0) | 5/shield P1 14 (k0 s5 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 9 | 0.25 |
| 1 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 12 | -99.35 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 22 | -53.25 |
| 3 | 5 net 5 free | shield | P1 | 14 | 0 | 5 | 2 | 1 | 0 | 3 | True | 4 | 32.84 |

Highlights:
- t204 star bot 5 (seat 3)
- t479 star bot 5 (seat 3)
- t527 star bot 5 (seat 3)
- t748 died bot 1 (seat 1) lives left 2
- t748 kill bot 2 (seat 0) → bot 1 (seat 1)
- t893 died bot 5 (seat 3) lives left 2
- t893 kill bot 2 (seat 0) → bot 5 (seat 3)
- t975 star bot 5 (seat 3)
- t1010 star bot 5 (seat 3)

## Match 2  seed 516948742  ended tick 1200

7/shield P1 13 (k1 s3 L2 d1) | 3/cloak P3 4 (k0 s0 L2 d1) | 0/shield P4 4 (k0 s0 L2 d1) | 4/shield P2 5 (k1 s0 L1 d2)

m2 tally  kills=2 deaths=5 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 13 | 1 | 3 | 2 | 1 | 1 | 1 | True | 4 | 27.20 |
| 1 | 3 net 3 locked | cloak | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 21 | -84.91 |
| 2 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 13 | -77.16 |
| 3 | 4 net 4 free | shield | P2 | 5 | 1 | 0 | 1 | 2 | 2 | 2 | True | 10 | -64.23 |

Highlights:
- t321 star bot 7 (seat 0)
- t368 star bot 7 (seat 0)
- t400 star bot 7 (seat 0)
- t574 died bot 4 (seat 3) lives left 2 (own_bomb)
- t836 died bot 7 (seat 0) lives left 2 (own_bomb)
- t910 died bot 3 (seat 1) lives left 2
- t910 kill bot 7 (seat 0) → bot 3 (seat 1)
- t937 died bot 4 (seat 3) lives left 1 (own_bomb)
- t970 died bot 0 (seat 2) lives left 2
- t970 kill bot 4 (seat 3) → bot 0 (seat 2)
