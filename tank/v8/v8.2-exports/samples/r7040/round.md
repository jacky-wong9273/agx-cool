# Round 7040 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.810e-04. entropy 0.0037.

Partition: 2 4 1 0 / 3 5 6 7

PPO: 0:0.016 1:-0.058 2:0.007 3:-0.161 4:-0.256 5:0.065 6:-0.029 7:-0.175

Reward terms, mean per network seat: dense +6.25, taken_out -14.61, place -12.50, idle -4.12, star_denied -2.25, total -27.23, idle windows 8.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 884906925  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 4/shield P2 11 (k1 s2 L2 d1) | 1/boost P4 6 (k0 s0 L3 d0) | 0/shield P1 15 (k1 s4 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 16 | -59.50 |
| 1 | 4 net 4 free | shield | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 3 | True | 2 | -9.96 |
| 2 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 18 | -61.00 |
| 3 | 0 net 0 locked | shield | P1 | 15 | 1 | 4 | 2 | 1 | 0 | 3 | True | 5 | 17.73 |

Highlights:
- t371 star bot 0 (seat 3)
- t534 died bot 0 (seat 3) lives left 2
- t534 kill bot 4 (seat 1) → bot 0 (seat 3)
- t686 star bot 0 (seat 3)
- t700 star bot 0 (seat 3)
- t823 star bot 0 (seat 3)
- t884 star bot 4 (seat 1)
- t943 star bot 4 (seat 1)
- t1041 died bot 4 (seat 1) lives left 2
- t1041 kill bot 0 (seat 3) → bot 4 (seat 1)

## Match 2  seed 567021280  ended tick 1200

3/cloak P4 9 (k1 s0 L3 d0) | 5/shield P3 10 (k0 s4 L1 d2) | 6/shield P1 26 (k0 s11 L2 d1) | 7/shield P2 18 (k2 s3 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 16 | -70.50 |
| 1 | 5 net 5 free | shield | P3 | 10 | 0 | 4 | 1 | 2 | 0 | 3 | True | 6 | -86.36 |
| 2 | 6 net 6 free | shield | P1 | 26 | 0 | 11 | 2 | 1 | 0 | 2 | True | 1 | 46.48 |
| 3 | 7 net 7 free | shield | P2 | 18 | 2 | 3 | 3 | 0 | 0 | 1 | True | 2 | 5.25 |

Highlights:
- t164 star bot 6 (seat 2)
- t189 star bot 6 (seat 2)
- t331 star bot 5 (seat 1)
- t350 star bot 6 (seat 2)
- t461 star bot 5 (seat 1)
- t505 star bot 5 (seat 1)
- t532 star bot 6 (seat 2)
- t581 star bot 6 (seat 2)
- t657 died bot 5 (seat 1) lives left 2
- t657 kill bot 7 (seat 3) → bot 5 (seat 1)
- t941 died bot 6 (seat 2) lives left 2
- t941 kill bot 3 (seat 0) → bot 6 (seat 2)
- t1087 died bot 5 (seat 1) lives left 1
- t1087 kill bot 7 (seat 3) → bot 5 (seat 1)
- later star pickups omitted (kept the first 8)
