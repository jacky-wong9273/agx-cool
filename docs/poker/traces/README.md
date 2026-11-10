# poker traces

`main` does not store match dumps. Training and match data live on the revision’s train branch, inside that version’s folder.

`2026-11-06_20hkt_readonly.json` is the 20:32 HKT read-only health snapshot for MAIN v10 and the TEST fold/check tip. It is not a match dump.

`2026-11-07_12hkt_readonly.json` is the 12:40 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump.

`2026-11-07_16hkt_readonly.json` is the 16:24 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump.

`2026-11-07_20hkt_readonly.json` is the 20:31 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-08_08hkt_readonly.json` is the 08:18 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-08_12hkt_readonly.json` is the 12:22 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-08_16hkt_readonly.json` is the 16:12 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-08_20hkt_readonly.json` is the 20:36 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-09_04hkt_readonly.json` is the 04:47 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-09_08hkt_readonly.json` is the 08:46 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-09_12hkt_readonly.json` is the 12:43 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-09_16hkt_readonly.json` is the 16:45 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

Daily consolidate previously used `data/poker/` on `dev`. That path is retired for new runs.

`2026-11-10_08hkt_readonly.json` is the 08:46 HKT read-only snapshot for MAIN v10. It hash-checks one completed export and does not recompute the mbb window. It is not a match dump.

`w2_2026-11-10/` is the Plan A W2 ablation archive. `w2_log.json` is the LF run log, sha256 `742409bb89864e1c61bfa30cf6bd5fa24aa7c66c54e876a1a93b30c052e13a08`. `w2_kept.json` is the LF kept residual, sha256 `091ca4c56e547a5e28f52aa0263e67271a9a17f5e9ff5ed8d368628efb578beb`, the same digest as `log["weights"]["sha256"]`. `why.md` and `what.md` are the short note. The keep set is M1_SB, M4_2p, M5, M6, M8. M1_SB, M6, and M8 are vacuous zero-delta keeps on the 3000-deal dev panels. Fresh G2 fails versus W0 and versus v10 LIVE. The directory is not a match dump. The weights are not registered. W3 is not opened. Nothing in this directory is a tip.
