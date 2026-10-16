# Round 7380 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.440e-04. entropy 0.0034.

Partition: 7 4 1 5 / 3 0 2 6

PPO: 0:0.003 1:-0.053 2:-0.017 3:-0.013 4:-0.443 5:-0.076 6:-0.060 7:0.466

Reward terms, mean per network seat: dense +3.75, taken_out -40.10, place -12.50, idle -3.31, star_denied -0.84, total -53.01, idle windows 6.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 270036840  ended tick 1200

7/shield P4 6 (k0 s1 L2 d1) | 4/shield P1 12 (k2 s1 L2 d1) | 1/boost P2 7 (k1 s0 L2 d1) | 5/shield P3 7 (k1 s0 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 9 | -87.98 |
| 1 | 4 net 4 free | shield | P1 | 12 | 2 | 1 | 2 | 1 | 0 | 3 | True | 7 | 41.33 |
| 2 | 1 net 1 locked | boost | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 8 | -62.49 |
| 3 | 5 net 5 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 10 | -65.76 |

Highlights:
- t309 star bot 4 (seat 1)
- t450 died bot 5 (seat 3) lives left 2
- t450 kill bot 1 (seat 2) → bot 5 (seat 3)
- t454 star bot 7 (seat 0)
- t511 died bot 1 (seat 2) lives left 2
- t511 kill bot 4 (seat 1) → bot 1 (seat 2)
- t883 died bot 7 (seat 0) lives left 2
- t883 kill bot 4 (seat 1) → bot 7 (seat 0)
- t1068 died bot 4 (seat 1) lives left 2
- t1068 kill bot 5 (seat 3) → bot 4 (seat 1)

## Match 2  seed 368060191  ended tick 1200

3/cloak P4 5 (k1 s0 L1 d2) | 0/shield P1 19 (k1 s6 L2 d1) | 2/pierce P2 10 (k2 s1 L1 d2) | 6/shield P3 10 (k2 s0 L2 d1)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 2 | True | 6 | -148.59 |
| 1 | 0 net 0 locked | shield | P1 | 19 | 1 | 6 | 2 | 1 | 0 | 2 | True | 3 | 28.02 |
| 2 | 2 net 2 locked | pierce | P2 | 10 | 2 | 1 | 1 | 2 | 0 | 1 | True | 3 | -68.16 |
| 3 | 6 net 6 free | shield | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 7 | -60.45 |

Highlights:
- t111 died bot 3 (seat 0) lives left 2
- t111 kill bot 6 (seat 3) → bot 3 (seat 0)
- t275 star bot 0 (seat 1)
- t378 star bot 0 (seat 1)
- t410 star bot 0 (seat 1)
- t444 died bot 2 (seat 2) lives left 2
- t444 kill bot 6 (seat 3) → bot 2 (seat 2)
- t495 star bot 0 (seat 1)
- t525 star bot 0 (seat 1)
- t557 star bot 0 (seat 1)
- t657 died bot 3 (seat 0) lives left 1
- t657 kill bot 2 (seat 2) → bot 3 (seat 0)
- t687 died bot 0 (seat 1) lives left 2
- t687 kill bot 2 (seat 2) → bot 0 (seat 1)
- t750 star bot 2 (seat 2)
- t808 died bot 2 (seat 2) lives left 1
- t808 kill bot 0 (seat 1) → bot 2 (seat 2)
- t950 died bot 6 (seat 3) lives left 2
- t950 kill bot 3 (seat 0) → bot 6 (seat 3)
