# Round 4520 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.177e-04. entropy 0.0059.

Partition: 7 0 2 5 / 3 4 1 6

PPO: 0:0.020 1:-0.036 2:-0.095 3:0.025 4:0.085 5:0.080 6:-0.079 7:-0.196

Reward terms, mean per network seat: dense +4.94, taken_out -13.64, place -12.50, idle -5.75, star_denied -1.97, total -28.92, idle windows 11.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 855641106  ended tick 1200

7/shield P2 9 (k1 s0 L3 d0) | 0/shield P1 14 (k0 s5 L2 d1) | 2/pierce P3 6 (k0 s0 L3 d0) | 5/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 5 | -1.25 |
| 1 | 0 net 0 locked | shield | P1 | 14 | 0 | 5 | 2 | 1 | 0 | 2 | True | 1 | 12.64 |
| 2 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 22 | -63.25 |
| 3 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 24 | -64.25 |

Highlights:
- t303 died bot 0 (seat 1) lives left 2
- t303 kill bot 7 (seat 0) → bot 0 (seat 1)
- t436 star bot 0 (seat 1)
- t781 star bot 0 (seat 1)
- t938 star bot 0 (seat 1)
- t950 star bot 0 (seat 1)
- t1006 star bot 0 (seat 1)

## Match 2  seed 369468166  ended tick 1200

3/cloak P1 38 (k0 s16 L3 d0) | 4/shield P2 7 (k1 s0 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 38 | 0 | 16 | 3 | 0 | 0 | 3 | True | 0 | 81.50 |
| 1 | 4 net 4 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 1 | 2 | True | 20 | -55.12 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 6 | -47.00 |
| 3 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 14 | -94.66 |

Highlights:
- t88 star bot 3 (seat 0)
- t273 star bot 3 (seat 0)
- t299 star bot 3 (seat 0)
- t350 star bot 3 (seat 0)
- t400 star bot 3 (seat 0)
- t418 died bot 4 (seat 1) lives left 2 (own_bomb)
- t542 star bot 3 (seat 0)
- t554 star bot 3 (seat 0)
- t605 star bot 3 (seat 0)
- t910 died bot 6 (seat 3) lives left 2
- t910 kill bot 4 (seat 1) → bot 6 (seat 3)
- later star pickups omitted (kept the first 8)
