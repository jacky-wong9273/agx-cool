# Round 5020 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.472e-04. entropy 0.0055.

Partition: 2 0 7 6 / 5 3 1 4

PPO: 0:-0.069 1:-0.018 2:-0.025 3:-0.100 4:-0.021 5:-0.409 6:0.059 7:0.029

Reward terms, mean per network seat: dense +5.25, taken_out -24.10, place -12.50, idle -2.94, star_denied -1.41, total -35.70, idle windows 5.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 591990253  ended tick 1200

2/pierce P4 0 (k0 s0 L0 d3) | 0/shield P2 19 (k1 s6 L2 d1) | 7/shield P3 12 (k2 s1 L2 d1) | 6/shield P1 25 (k3 s6 L2 d1)

m1 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 4 | -182.76 |
| 1 | 0 net 0 locked | shield | P2 | 19 | 1 | 6 | 2 | 1 | 0 | 0 | False | 1 | 9.26 |
| 2 | 7 net 7 free | shield | P3 | 12 | 2 | 1 | 2 | 1 | 0 | 3 | True | 13 | -46.64 |
| 3 | 6 net 6 free | shield | P1 | 25 | 3 | 6 | 2 | 1 | 0 | 2 | True | 8 | 33.35 |

Highlights:
- t169 star bot 7 (seat 2)
- t335 star bot 0 (seat 1)
- t339 died bot 2 (seat 0) lives left 2
- t339 kill bot 7 (seat 2) → bot 2 (seat 0)
- t376 star bot 0 (seat 1)
- t387 star bot 6 (seat 3)
- t449 star bot 6 (seat 3)
- t450 star bot 6 (seat 3)
- t595 died bot 2 (seat 0) lives left 1
- t595 kill bot 6 (seat 3) → bot 2 (seat 0)
- t627 star bot 6 (seat 3)
- t675 died bot 2 (seat 0) lives left 0
- t675 kill bot 7 (seat 2) → bot 2 (seat 0)
- t682 star bot 6 (seat 3)
- t774 died bot 6 (seat 3) lives left 2
- t774 kill bot 0 (seat 1) → bot 6 (seat 3)
- t1161 died bot 7 (seat 2) lives left 2
- t1161 kill bot 6 (seat 3) → bot 7 (seat 2)
- t1179 died bot 0 (seat 1) lives left 2
- t1179 kill bot 6 (seat 3) → bot 0 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 439605566  ended tick 1200

5/shield P2 11 (k1 s1 L3 d0) | 3/cloak P1 12 (k0 s3 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 2 | 2.25 |
| 1 | 3 net 3 locked | cloak | P1 | 12 | 0 | 3 | 3 | 0 | 0 | 2 | True | 1 | 54.75 |
| 2 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 3 | -107.30 |
| 3 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 15 | -48.50 |

Highlights:
- t163 star bot 5 (seat 0)
- t313 star bot 3 (seat 1)
- t371 died bot 1 (seat 2) lives left 2
- t371 kill bot 5 (seat 0) → bot 1 (seat 2)
- t435 star bot 3 (seat 1)
- t827 star bot 3 (seat 1)
