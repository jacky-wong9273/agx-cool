# Main shipping log

Retired as the sole log. Append shipping entries to the competition report:

- Tank: [tank/REPORT.md](tank/REPORT.md)
- Poker: [poker/REPORT.md](poker/REPORT.md)

The v0 template bootstrap entry is in both reports. Models: [tank/MODEL.md](tank/MODEL.md), [poker/MODEL.md](poker/MODEL.md).


## 2026-10-15 — poker H1-v6 tip version 6 (git `main` not updated)

Poker only. Posted from SHA `3c5a8fb880395a6585b9bbd3fec49919831a62a6` (PR #26 head). The poker blob is `274bc2e062e870f301adb326b9997ec0e9e83f4d`, 17,404 bytes. Tank was not posted.

| agx version | code_hash | version_id | SHA | job id |
| --- | --- | --- | --- | --- |
| 6 | `3ae5c6f3b9701cfab299439b525323b06946c2515fa09d7688189ea3fa6b66a2` | `eaf01c27-fadc-4639-994c-544af260f60b` | `3c5a8fb880395a6585b9bbd3fec49919831a62a6` | `f7e5cd7d-a01a-4ea8-8f8c-12f34df3976f` |
| 6 | same | same | same | `a1196bdf-d4b0-4051-96b8-0658c33f37c4` |
| 6 | same | same | same | `9174921e-46dc-4eff-abcc-8162e19da38c` |
| 6 | same | same | same | `2b057587-c43c-411b-9793-34d8a875105a` |
| 6 | same | same | same | `81cf40b1-16b9-4eaf-ad30-08963038dfbc` |
| 6 | same | same | same | `5beb92b0-a19f-4a0d-9587-c937b77b4c6f` |
| 6 | same | same | same | `abb8d912-37a9-4976-8253-990126ac8023` |
| 6 | same | same | same | `f7577960-a275-47c1-a4f2-145cacaeb8c0` |

`request_id` `ffec7373-7011-5cd3-a98b-1e04c65a9494`. Confirm POST 201, entry `active`, `effective` `next_round`. Eight-match roll-up is a **GATE MISS** on fold-to-open (684/712, 96.1%, bar ≤ 95%). Median mbb −1.8125, place median 3, VPIP 8.91%, BB fold to a sized SB open 25/31, 3-bet fold-through 12/16, 4-bet 0/16, 8/8 above T30. `LATE_3BET` stays. Detail: [poker/REPORT.md](poker/REPORT.md). Traces: `docs/poker/traces/2026-10-15_h1v6_*`.

## 2026-10-15 08:00 HKT runscripts (PR #26 into `dev`)

No agx.cool submit from this branch (deploy agents post the SHA). Nothing on `main`.

- Tank **v6** = PR #24's D1–D4 (`8e3533c`, never posted) + D5 low-hp cover when no star is live. Smoke PASSED on 157 overnight traces (0 invalid, 0 thrown, p99 about 1.6 ms, every seat fires). Plan [tank/PLAN_v6.md](tank/PLAN_v6.md), log [tank/REPORT.md](tank/REPORT.md).
- Poker **H1-v6** = H1-v5.1 (`a8f39f5`) + `LATE_3BET` + `BTN_WIDE`. Smoke 36/36 PASS, 0 illegal on 20,173 recorded decisions. Plan [poker/PLAN_v6.md](poker/PLAN_v6.md), log [poker/REPORT.md](poker/REPORT.md).

## 2026-10-15 overnight export

Docs only. No agx.cool submit. Nothing on `main`.

- Tank, 157 matches from 2026-10-14 10:00Z through 23:00Z. Live version 5 star-farm `20c1914c` (135): place median 2, 54 wins, stars median 6, faults 0. Version 4 cloak (21): place median 4, 0 wins. Rating 1651 → 1091 across cloak, then 1059 → 1755 across the star-farm. Write-up: [tank/OVERNIGHT_2026-10-15.md](tank/OVERNIGHT_2026-10-15.md). Log: [tank/REPORT.md](tank/REPORT.md).
- Poker, 79 matches, live version 5 H1-v4 `4a0008f6fca3`. Median −83.3 mbb/hand, place median 4, 14 wins, fold-to-open 97.3%, faults 0. Rating 1262 → 1818. Write-up: [poker/OVERNIGHT_2026-10-15.md](poker/OVERNIGHT_2026-10-15.md). Log: [poker/REPORT.md](poker/REPORT.md).
