# Round 8800 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.316e-04. entropy 0.0021.

Partition: 6 2 3 5 / 7 4 0 1

PPO: 0:0.127 1:-0.017 2:-0.043 3:-0.047 4:-0.075 5:0.045 6:-0.045 7:0.112

Reward terms, mean per network seat: dense +5.50, taken_out -31.86, place -12.50, idle -5.69, star_denied -1.66, total -46.21, idle windows 11.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 898002936  ended tick 1200

6/shield P2 9 (k1 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0) | 3/cloak P1 16 (k0 s7 L1 d2) | 5/shield P3 9 (k1 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 21 | -30.25 |
| 1 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -73.25 |
| 2 | 3 net 3 locked | cloak | P1 | 16 | 0 | 7 | 1 | 2 | 0 | 2 | True | 5 | -3.43 |
| 3 | 5 net 5 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 7 | -22.75 |

Highlights:
- t380 died bot 3 (seat 2) lives left 2
- t380 kill bot 5 (seat 3) → bot 3 (seat 2)
- t680 star bot 3 (seat 2)
- t745 star bot 3 (seat 2)
- t750 star bot 3 (seat 2)
- t838 star bot 3 (seat 2)
- t850 star bot 3 (seat 2)
- t971 died bot 3 (seat 2) lives left 1
- t971 kill bot 6 (seat 0) → bot 3 (seat 2)
- t1107 star bot 3 (seat 2)
- t1116 star bot 3 (seat 2)

## Match 2  seed 145721697  ended tick 1200

7/shield P4 0 (k0 s0 L0 d3) | 4/shield P3 2 (k0 s0 L1 d2) | 0/shield P1 32 (k2 s11 L2 d1) | 1/boost P2 18 (k4 s0 L3 d0)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 7 | -149.98 |
| 1 | 4 net 4 free | shield | P3 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 20 | -126.82 |
| 2 | 0 net 0 locked | shield | P1 | 32 | 2 | 11 | 2 | 1 | 0 | 2 | True | 1 | 31.58 |
| 3 | 1 net 1 locked | boost | P2 | 18 | 4 | 0 | 3 | 0 | 0 | 2 | True | 7 | 5.25 |

Highlights:
- t93 star bot 0 (seat 2)
- t121 star bot 0 (seat 2)
- t345 died bot 0 (seat 2) lives left 2
- t345 kill bot 1 (seat 3) → bot 0 (seat 2)
- t450 died bot 7 (seat 0) lives left 2
- t450 kill bot 1 (seat 3) → bot 7 (seat 0)
- t498 died bot 4 (seat 1) lives left 2
- t498 kill bot 0 (seat 2) → bot 4 (seat 1)
- t746 died bot 4 (seat 1) lives left 1
- t746 kill bot 0 (seat 2) → bot 4 (seat 1)
- t764 star bot 0 (seat 2)
- t770 died bot 7 (seat 0) lives left 1
- t770 kill bot 1 (seat 3) → bot 7 (seat 0)
- t797 star bot 0 (seat 2)
- t807 star bot 0 (seat 2)
- t903 star bot 0 (seat 2)
- t951 star bot 0 (seat 2)
- t1022 star bot 0 (seat 2)
- t1109 died bot 7 (seat 0) lives left 0
- t1109 kill bot 1 (seat 3) → bot 7 (seat 0)
- later star pickups omitted (kept the first 8)
