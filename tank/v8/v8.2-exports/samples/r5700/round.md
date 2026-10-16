# Round 5700 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.519e-04. entropy 0.0049.

Partition: 2 4 0 1 / 5 3 7 6

PPO: 0:-0.064 1:-0.058 2:-0.083 3:-0.056 4:-0.255 5:0.082 6:-0.102 7:-0.041

Reward terms, mean per network seat: dense +3.06, taken_out -5.08, place -12.50, idle -5.31, star_denied -1.22, total -21.05, idle windows 10.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 476017417  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0) | 0/shield P1 8 (k0 s1 L3 d0) | 1/boost P2 8 (k0 s1 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 4 | -52.50 |
| 1 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 11 | -56.50 |
| 2 | 0 net 0 locked | shield | P1 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 15 | 18.25 |
| 3 | 1 net 1 locked | boost | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 18 | 16.75 |

Highlights:
- t115 star bot 1 (seat 3)
- t1165 star bot 0 (seat 2)

## Match 2  seed 643883957  ended tick 1200

5/shield P3 6 (k0 s0 L3 d0) | 3/cloak P1 23 (k1 s8 L2 d1) | 7/pierce P4 6 (k0 s0 L3 d0) | 6/shield P2 13 (k1 s3 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 19 | -62.75 |
| 1 | 3 net 3 locked | cloak | P1 | 23 | 1 | 8 | 2 | 1 | 0 | 2 | True | 3 | 34.61 |
| 2 | 7 net 7 free | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 13 | -60.25 |
| 3 | 6 net 6 free | shield | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 3 | True | 2 | -5.98 |

Highlights:
- t307 star bot 6 (seat 3)
- t497 star bot 6 (seat 3)
- t500 star bot 6 (seat 3)
- t691 star bot 3 (seat 1)
- t756 star bot 3 (seat 1)
- t758 died bot 3 (seat 1) lives left 2
- t758 kill bot 6 (seat 3) → bot 3 (seat 1)
- t929 star bot 3 (seat 1)
- t1037 star bot 3 (seat 1)
- t1050 star bot 3 (seat 1)
- t1080 died bot 6 (seat 3) lives left 2
- t1080 kill bot 3 (seat 1) → bot 6 (seat 3)
- later star pickups omitted (kept the first 8)
