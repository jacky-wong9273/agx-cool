# Round 5820 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.354e-04. entropy 0.0048.

Partition: 3 2 5 0 / 7 4 6 1

PPO: 0:0.026 1:0.034 2:-0.161 3:-0.033 4:0.022 5:0.027 6:0.049 7:-0.307

Reward terms, mean per network seat: dense +4.12, taken_out -1.56, place -12.50, idle -4.06, star_denied -1.69, total -15.69, idle windows 8.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 304011530  ended tick 1200

3/cloak P2 12 (k0 s3 L3 d0) | 2/pierce P3 12 (k0 s3 L3 d0) | 5/shield P4 9 (k1 s0 L3 d0) | 0/shield P1 28 (k0 s12 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 1 | True | 5 | -21.25 |
| 1 | 2 net 2 locked | pierce | P3 | 12 | 0 | 3 | 3 | 0 | 0 | 2 | True | 9 | -22.75 |
| 2 | 5 net 5 free | shield | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 13 | -69.50 |
| 3 | 0 net 0 locked | shield | P1 | 28 | 0 | 12 | 2 | 1 | 0 | 3 | True | 2 | 57.51 |

Highlights:
- t268 star bot 0 (seat 3)
- t339 star bot 0 (seat 3)
- t350 star bot 0 (seat 3)
- t464 star bot 0 (seat 3)
- t507 star bot 0 (seat 3)
- t558 star bot 0 (seat 3)
- t580 star bot 0 (seat 3)
- t664 star bot 3 (seat 0)
- t1054 died bot 0 (seat 3) lives left 2
- t1054 kill bot 5 (seat 2) → bot 0 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 643618298  ended tick 1200

7/shield P1 6 (k0 s0 L3 d0) | 4/shield P2 6 (k0 s0 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 18 | -21.50 |
| 1 | 4 net 4 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 5 | -15.50 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 9 | -17.50 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 4 | -15.00 |

Highlights: none recorded.
