# Main shipping log

Retired as the sole log. Append shipping entries to the competition report:

- Tank: [tank/REPORT.md](tank/REPORT.md)
- Poker: [poker/REPORT.md](poker/REPORT.md)

The v0 template bootstrap entry is in both reports. Models: [tank/MODEL.md](tank/MODEL.md), [poker/MODEL.md](poker/MODEL.md).


## 2026-10-15 08:00 HKT runscripts (PR #26 into `dev`)

No agx.cool submit from this branch (deploy agents post the SHA). Nothing on `main`.

- Tank **v6** = PR #24's D1–D4 (`8e3533c`, never posted) + D5 low-hp cover when no star is live. Smoke PASSED on 157 overnight traces (0 invalid, 0 thrown, p99 about 1.6 ms, every seat fires). Plan [tank/PLAN_v6.md](tank/PLAN_v6.md), log [tank/REPORT.md](tank/REPORT.md).
- Poker **H1-v6** = H1-v5.1 (`a8f39f5`) + `LATE_3BET` + `BTN_WIDE`. Smoke 36/36 PASS, 0 illegal on 20,173 recorded decisions. Plan [poker/PLAN_v6.md](poker/PLAN_v6.md), log [poker/REPORT.md](poker/REPORT.md).

## 2026-10-15 overnight export

Docs only. No agx.cool submit. Nothing on `main`.

- Tank, 157 matches from 2026-10-14 10:00Z through 23:00Z. Live version 5 star-farm `20c1914c` (135): place median 2, 54 wins, stars median 6, faults 0. Version 4 cloak (21): place median 4, 0 wins. Rating 1651 → 1091 across cloak, then 1059 → 1755 across the star-farm. Write-up: [tank/OVERNIGHT_2026-10-15.md](tank/OVERNIGHT_2026-10-15.md). Log: [tank/REPORT.md](tank/REPORT.md).
- Poker, 79 matches, live version 5 H1-v4 `4a0008f6fca3`. Median −83.3 mbb/hand, place median 4, 14 wins, fold-to-open 97.3%, faults 0. Rating 1262 → 1818. Write-up: [poker/OVERNIGHT_2026-10-15.md](poker/OVERNIGHT_2026-10-15.md). Log: [poker/REPORT.md](poker/REPORT.md).
