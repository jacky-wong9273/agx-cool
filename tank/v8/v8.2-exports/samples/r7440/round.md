# Round 7440 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.379e-04. entropy 0.0033.

Partition: 3 6 4 0 / 2 5 7 1

PPO: 0:0.021 1:0.086 2:-0.019 3:-0.018 4:-0.100 5:-0.015 6:-0.367 7:1.341

Reward terms, mean per network seat: dense +2.06, taken_out -14.19, place -12.50, idle -4.62, star_denied -0.75, total -30.00, idle windows 9.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 325791437  ended tick 1200

3/cloak P4 4 (k0 s0 L2 d1) | 6/shield P1 11 (k1 s1 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 0/shield P2 10 (k0 s2 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 17 | -86.02 |
| 1 | 6 net 6 free | shield | P1 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 8 | 49.50 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 11 | -46.75 |
| 3 | 0 net 0 locked | shield | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 12 | -2.75 |

Highlights:
- t352 star bot 6 (seat 1)
- t915 star bot 0 (seat 3)
- t1023 died bot 3 (seat 0) lives left 2
- t1023 kill bot 6 (seat 1) → bot 3 (seat 0)
- t1192 star bot 0 (seat 3)

## Match 2  seed 630893925  ended tick 1200

2/pierce P2 11 (k1 s2 L2 d1) | 5/shield P1 13 (k1 s2 L3 d0) | 7/shield P3 7 (k1 s1 L1 d2) | 1/boost P4 6 (k0 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 1 | True | 3 | -37.20 |
| 1 | 5 net 5 free | shield | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 2 | True | 6 | 52.75 |
| 2 | 7 net 7 free | shield | P3 | 7 | 1 | 1 | 1 | 2 | 0 | 2 | True | 1 | -99.29 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 16 | -70.25 |

Highlights:
- t222 star bot 5 (seat 1)
- t258 star bot 5 (seat 1)
- t292 died bot 7 (seat 2) lives left 2
- t292 kill bot 2 (seat 0) → bot 7 (seat 2)
- t321 star bot 2 (seat 0)
- t512 died bot 2 (seat 0) lives left 2
- t512 kill bot 7 (seat 2) → bot 2 (seat 0)
- t633 star bot 2 (seat 0)
- t1031 died bot 7 (seat 2) lives left 1
- t1031 kill bot 5 (seat 1) → bot 7 (seat 2)
- t1150 star bot 7 (seat 2)
