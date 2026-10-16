# Round 1080 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.744e-04. entropy 0.0090.

Partition: 1 7 0 6 / 4 5 2 3

PPO: 0:-0.001 1:-0.042 2:-0.115 3:-0.059 4:-0.402 5:-0.202 6:-0.095 7:-0.187

Reward terms, mean per network seat: dense +2.06, taken_out -24.11, place -12.50, idle -5.56, star_denied -0.56, total -40.67, idle windows 11.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 633803577  ended tick 1200

1/boost P1 9 (k1 s0 L3 d0) | 7/shield P2 7 (k1 s0 L2 d1) | 0/shield P4 4 (k0 s0 L2 d1) | 6/shield P3 7 (k1 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 13 | 46.00 |
| 1 | 7 net 7 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 7 | -48.30 |
| 2 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 22 | -114.98 |
| 3 | 6 net 6 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 12 | -67.90 |

Highlights:
- t407 died bot 6 (seat 3) lives left 2
- t407 kill bot 7 (seat 1) → bot 6 (seat 3)
- t442 died bot 0 (seat 2) lives left 2
- t442 kill bot 1 (seat 0) → bot 0 (seat 2)
- t836 died bot 7 (seat 1) lives left 2
- t836 kill bot 6 (seat 3) → bot 7 (seat 1)

## Match 2  seed 9743654  ended tick 1200

4/shield P2 11 (k1 s1 L3 d0) | 5/shield P1 18 (k2 s4 L2 d1) | 2/pierce P4 4 (k0 s1 L1 d2) | 3/cloak P3 6 (k0 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 3 | True | 4 | 0.75 |
| 1 | 5 net 5 free | shield | P1 | 18 | 2 | 4 | 2 | 1 | 0 | 3 | True | 2 | 21.76 |
| 2 | 2 net 2 locked | pierce | P4 | 4 | 0 | 1 | 1 | 2 | 0 | 3 | True | 8 | -110.22 |
| 3 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 21 | -52.50 |

Highlights:
- t357 star bot 5 (seat 1)
- t413 star bot 5 (seat 1)
- t502 star bot 5 (seat 1)
- t524 died bot 2 (seat 2) lives left 2
- t524 kill bot 5 (seat 1) → bot 2 (seat 2)
- t535 died bot 5 (seat 1) lives left 2
- t535 kill bot 4 (seat 0) → bot 5 (seat 1)
- t677 star bot 2 (seat 2)
- t764 star bot 4 (seat 0)
- t1147 died bot 2 (seat 2) lives left 1
- t1147 kill bot 5 (seat 1) → bot 2 (seat 2)
- t1175 star bot 5 (seat 1)
