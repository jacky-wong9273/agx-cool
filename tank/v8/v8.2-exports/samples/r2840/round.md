# Round 2840 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.325e-04. entropy 0.0074.

Partition: 2 7 5 4 / 1 6 0 3

PPO: 0:-0.065 1:-0.135 2:-0.039 3:-0.071 4:-0.098 5:-0.121 6:0.215 7:-0.077

Reward terms, mean per network seat: dense +2.19, taken_out -11.13, place -12.50, idle -5.56, star_denied -0.75, total -27.76, idle windows 11.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1004826763  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 7/shield P4 6 (k0 s0 L3 d0) | 5/boost P1 7 (k1 s0 L2 d1) | 4/shield P2 7 (k1 s0 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 17 | -59.00 |
| 1 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 18 | -60.00 |
| 2 | 5 net 5 free | boost | P1 | 7 | 1 | 0 | 2 | 1 | 0 | 0 | False | 8 | 21.17 |
| 3 | 4 net 4 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 2 | -4.13 |

Highlights:
- t769 died bot 4 (seat 3) lives left 2
- t769 kill bot 5 (seat 2) → bot 4 (seat 3)
- t1186 died bot 5 (seat 2) lives left 2
- t1186 kill bot 4 (seat 3) → bot 5 (seat 2)

## Match 2  seed 289237305  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 6/shield P2 7 (k1 s0 L2 d1) | 0/shield P4 6 (k0 s0 L3 d0) | 3/cloak P1 23 (k1 s8 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 18 | -62.00 |
| 1 | 6 net 6 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 10 | -23.41 |
| 2 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 14 | -59.50 |
| 3 | 3 net 3 locked | cloak | P1 | 23 | 1 | 8 | 2 | 1 | 0 | 1 | True | 2 | 24.83 |

Highlights:
- t268 star bot 3 (seat 3)
- t345 star bot 3 (seat 3)
- t457 star bot 3 (seat 3)
- t471 died bot 3 (seat 3) lives left 2
- t471 kill bot 6 (seat 1) → bot 3 (seat 3)
- t610 star bot 3 (seat 3)
- t673 star bot 3 (seat 3)
- t705 star bot 3 (seat 3)
- t908 star bot 3 (seat 3)
- t952 star bot 3 (seat 3)
- t985 died bot 6 (seat 1) lives left 2
- t985 kill bot 3 (seat 3) → bot 6 (seat 1)
