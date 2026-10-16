# Round 4080 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.783e-04. entropy 0.0063.

Partition: 3 6 7 1 / 2 5 4 0

PPO: 0:0.047 1:0.066 2:-0.005 3:-0.018 4:-0.122 5:-0.123 6:-0.009 7:0.018

Reward terms, mean per network seat: dense +0.94, taken_out -12.58, place -12.50, idle -4.25, star_denied -0.38, total -28.77, idle windows 8.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1063965080  ended tick 1200

3/cloak P2 6 (k0 s2 L1 d2) | 6/shield P4 4 (k0 s0 L2 d1) | 7/cloak P3 6 (k0 s0 L3 d0) | 1/boost P1 12 (k2 s0 L3 d0)

m1 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 6 | 0 | 2 | 1 | 2 | 0 | 3 | True | 2 | -46.75 |
| 1 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 1 | True | 0 | -83.46 |
| 2 | 7 net 7 free | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -52.00 |
| 3 | 1 net 1 locked | boost | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 7 | 52.00 |

Highlights:
- t147 star bot 3 (seat 0)
- t386 died bot 3 (seat 0) lives left 2
- t386 kill bot 1 (seat 3) → bot 3 (seat 0)
- t742 star bot 3 (seat 0)
- t938 died bot 6 (seat 1) lives left 2 (own_bomb)
- t1159 died bot 3 (seat 0) lives left 1
- t1159 kill bot 1 (seat 3) → bot 3 (seat 0)

## Match 2  seed 608675689  ended tick 1200

2/pierce P2 9 (k1 s0 L3 d0) | 5/shield P4 4 (k0 s0 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 0/shield P1 10 (k0 s2 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 10 | -2.50 |
| 1 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 3 | -97.94 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 12 | -47.00 |
| 3 | 0 net 0 locked | shield | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 12 | 47.50 |

Highlights:
- t280 star bot 0 (seat 3)
- t300 star bot 0 (seat 3)
- t682 died bot 5 (seat 1) lives left 2
- t682 kill bot 2 (seat 0) → bot 5 (seat 1)
