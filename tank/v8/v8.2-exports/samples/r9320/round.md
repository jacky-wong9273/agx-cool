# Round 9320 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.102e-04. entropy 0.0016.

Partition: 6 0 4 2 / 3 7 1 5

PPO: 0:-0.035 1:-0.124 2:-0.088 3:0.021 4:-0.002 5:-0.024 6:-0.391 7:-0.015

Reward terms, mean per network seat: dense +4.75, taken_out -23.13, place -12.50, idle -5.81, star_denied -1.50, total -38.19, idle windows 11.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 942073308  ended tick 1200

6/shield P1 10 (k0 s2 L3 d0) | 0/shield P2 6 (k0 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 3 | True | 10 | 49.00 |
| 1 | 0 net 0 locked | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -43.83 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -43.83 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -43.83 |

Highlights:
- t736 star bot 6 (seat 0)
- t750 star bot 6 (seat 0)

## Match 2  seed 732746889  ended tick 1200

3/cloak P2 17 (k1 s6 L1 d2) | 7/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 2 (k0 s0 L1 d2) | 5/shield P1 32 (k4 s8 L2 d1)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 17 | 1 | 6 | 1 | 2 | 0 | 3 | True | 2 | -79.76 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 4 | -46.50 |
| 2 | 1 net 1 locked | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 15 | -134.58 |
| 3 | 5 net 5 free | shield | P1 | 32 | 4 | 8 | 2 | 1 | 0 | 3 | True | 2 | 37.80 |

Highlights:
- t190 died bot 3 (seat 0) lives left 2
- t190 kill bot 5 (seat 3) → bot 3 (seat 0)
- t207 star bot 5 (seat 3)
- t278 star bot 3 (seat 0)
- t362 star bot 3 (seat 0)
- t400 star bot 5 (seat 3)
- t453 died bot 3 (seat 0) lives left 1
- t453 kill bot 5 (seat 3) → bot 3 (seat 0)
- t581 star bot 3 (seat 0)
- t610 died bot 5 (seat 3) lives left 2
- t610 kill bot 3 (seat 0) → bot 5 (seat 3)
- t626 star bot 3 (seat 0)
- t657 died bot 1 (seat 2) lives left 2
- t657 kill bot 5 (seat 3) → bot 1 (seat 2)
- t714 star bot 3 (seat 0)
- t785 star bot 5 (seat 3)
- t839 died bot 1 (seat 2) lives left 1
- t839 kill bot 5 (seat 3) → bot 1 (seat 2)
- later star pickups omitted (kept the first 8)
