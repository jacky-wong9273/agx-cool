# Round 1820 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.285e-04. entropy 0.0084.

Partition: 2 7 0 6 / 4 1 3 5

PPO: 0:0.006 1:0.048 2:-0.025 3:-0.059 4:-0.105 5:0.071 6:0.565 7:-0.291

Reward terms, mean per network seat: dense +3.19, taken_out -12.36, place -12.50, idle -6.06, star_denied -1.22, total -28.95, idle windows 12.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 95337216  ended tick 1200

2/pierce P1 15 (k3 s0 L3 d0) | 7/shield P2 6 (k0 s0 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0) | 6/shield P4 0 (k0 s0 L0 d3)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 1 | True | 11 | 52.50 |
| 1 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -28.00 |
| 2 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 23 | -32.50 |
| 3 | 6 net 6 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 9 | -167.87 |

Highlights:
- t420 died bot 6 (seat 3) lives left 2
- t420 kill bot 2 (seat 0) → bot 6 (seat 3)
- t671 died bot 6 (seat 3) lives left 1
- t671 kill bot 2 (seat 0) → bot 6 (seat 3)
- t897 died bot 6 (seat 3) lives left 0
- t897 kill bot 2 (seat 0) → bot 6 (seat 3)

## Match 2  seed 275322955  ended tick 1200

4/shield P2 6 (k0 s0 L3 d0) | 1/boost P1 32 (k0 s13 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0) | 5/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 13 | -43.08 |
| 1 | 1 net 1 locked | boost | P1 | 32 | 0 | 13 | 3 | 0 | 0 | 2 | True | 1 | 75.00 |
| 2 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 4 | -39.58 |
| 3 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 21 | -48.08 |

Highlights:
- t304 star bot 1 (seat 1)
- t365 star bot 1 (seat 1)
- t376 star bot 1 (seat 1)
- t401 star bot 1 (seat 1)
- t526 star bot 1 (seat 1)
- t586 star bot 1 (seat 1)
- t606 star bot 1 (seat 1)
- t672 star bot 1 (seat 1)
- later star pickups omitted (kept the first 8)
