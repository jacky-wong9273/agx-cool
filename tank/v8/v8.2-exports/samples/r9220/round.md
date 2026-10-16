# Round 9220 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.134e-04. entropy 0.0017.

Partition: 4 6 3 1 / 5 7 0 2

PPO: 0:0.024 1:-0.008 2:-0.009 3:0.052 4:0.200 5:0.069 6:-0.095 7:-0.032

Reward terms, mean per network seat: dense +3.88, taken_out -13.87, place -12.50, idle -4.94, star_denied -1.22, total -28.65, idle windows 9.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 828920985  ended tick 1200

4/shield P4 4 (k0 s0 L2 d1) | 6/shield P2 9 (k1 s0 L3 d0) | 3/cloak P1 10 (k0 s3 L2 d1) | 1/boost P3 9 (k1 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 22 | -105.42 |
| 1 | 6 net 6 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 6 | -21.75 |
| 2 | 3 net 3 locked | cloak | P1 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 3 | 34.98 |
| 3 | 1 net 1 locked | boost | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 22 | -29.75 |

Highlights:
- t345 star bot 3 (seat 2)
- t540 star bot 3 (seat 2)
- t644 star bot 3 (seat 2)
- t724 died bot 4 (seat 0) lives left 2
- t724 kill bot 1 (seat 3) → bot 4 (seat 0)
- t976 died bot 3 (seat 2) lives left 2
- t976 kill bot 6 (seat 1) → bot 3 (seat 2)

## Match 2  seed 190920807  ended tick 1200

5/shield P4 4 (k0 s0 L2 d1) | 7/shield P3 7 (k1 s0 L2 d1) | 0/shield P1 24 (k0 s10 L2 d1) | 2/pierce P2 12 (k2 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 6 | -77.40 |
| 1 | 7 net 7 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 4 | -48.59 |
| 2 | 0 net 0 locked | shield | P1 | 24 | 0 | 10 | 2 | 1 | 0 | 3 | True | 0 | 23.26 |
| 3 | 2 net 2 locked | pierce | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 16 | -4.50 |

Highlights:
- t137 star bot 0 (seat 2)
- t158 star bot 0 (seat 2)
- t233 star bot 0 (seat 2)
- t258 star bot 0 (seat 2)
- t285 died bot 0 (seat 2) lives left 2
- t285 kill bot 7 (seat 1) → bot 0 (seat 2)
- t523 star bot 0 (seat 2)
- t660 star bot 0 (seat 2)
- t704 star bot 0 (seat 2)
- t897 star bot 0 (seat 2)
- t1081 died bot 5 (seat 0) lives left 2
- t1081 kill bot 2 (seat 3) → bot 5 (seat 0)
- t1139 died bot 7 (seat 1) lives left 2
- t1139 kill bot 2 (seat 3) → bot 7 (seat 1)
- later star pickups omitted (kept the first 8)
