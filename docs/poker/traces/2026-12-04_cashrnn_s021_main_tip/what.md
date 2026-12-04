# What was prepared

`poker/runscript.js` is an exact byte copy of the authorized cashrnn s021 int8 export. It was not re-exported and it was not edited. Written size 443,741 bytes. sha256 `4dcd1948c957eb77327cf1acec19aacb6916eb96bc8e0a7e09338cb30f825f2c`. The copy was hashed after the write and matched that sha256 and size before this receipt was committed.

The JS header still contains the exporter's stock sentence "Not a tip." Those bytes were left unchanged.

Identity recorded with the file: snapshot s021, job 146966, int8 export of the #253 rnn-distill student, best.pt weights sha256 `631283eabfcbb227b7f344a79d8feb7c4b736deed3b0ca782db36ef8fcd44a03`, teacher cash24 s011 weights `729309bd0fb4c2feea8a4e005199b148b65cf128c583610045b8f463d07c0a0f`.

`tank/runscript.js` was not edited. It remains sha256 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, 17,631 bytes. The tank competition `4e549814-238e-529f-a048-6dc71fadd109` is left unused. No seat bar and no time bar in this repository is loosened.

The branch starts from git main `bf7f57c370a27b06306fcccabb8b688919493db5` only. The submission notes field is the receipt PR number only. That number is written into `tip.json` after the PR exists and before the POST.

## Local reference gates

These are local measurements. They are not agx.cool admission results.

`box_cashrnn_best_report.json` is the box report (`export/cashrnn_best_report.json`). Its int8 attempt is 443,741 bytes. The admitted-v10 load gate passed (`init.pass` true, init failures empty, init ratio 0.5486722964735201). The tighter margin check failed. Report failure lines: init ratio 0.549 > 0.5, act_max ratio 0.696 > 0.6, act_mean ratio 0.796 > 0.65, seat ratio 0.750 > 0.65. Ratios in that file: init 0.5486722964735201, act_max 0.6956217164174037, act_mean 0.7961370997481134, seat 0.7501917032443186. Limits in that file: init 0.5, act_max 0.6, act_mean 0.65, seat 0.65.

`it191_cashrnn_best_report.json` is the IT-191 report (`it191-export/cashrnn_best_report.json`). The same int8 size passed the admitted-v10 load gate (`init.pass` true, init failures empty). Tighter load missed: init ratio 0.75, failure line "init ratio 0.750 > 0.5". The other tighter margins passed there: act_max 0.5 (limit 0.6), act_mean 0.4259259259259259 (stated 0.426, limit 0.65), seat 0.4359838274932615 (stated 0.436, limit 0.65).

`REPORT.md` is the 2026-12-04 inspection note. Its export section quotes the box int8 ratios above and says the margin result is machine-dependent. It is not a platform measurement.

## What agx.cool returned

Submission notes were `257` only. POST 202 `admission_checking` at `2026-12-04T03:00:40.183269+00:00`, `x-request-id` `4a0d969d78d04463a8b5ecfcf5629be9`, `request_id` `bd3920fd-ac65-5b2e-93b7-e6967f0a09c5`, `source_sha256` `4dcd1948c957eb77327cf1acec19aacb6916eb96bc8e0a7e09338cb30f825f2c`. Six polls were `checking`. The seventh was `passed` (`x-request-id` `0925a2afc2024436a8aadc38e32a35c3`). There is no reject detail.

Confirm POST 201 at `2026-12-04T03:01:21.858420+00:00`, `x-request-id` `dbb7edd9099a4fbdaa1aa0823f6423bd`. Official poker version 12, `code_hash` `4dcd1948c957eb77327cf1acec19aacb6916eb96bc8e0a7e09338cb30f825f2c`, `code_hash_short` `4dcd1948c957`, `created_at` `2026-12-04T03:01:21.688371+00:00`, entry `active`, `effective` `next_round`. `GET /me/competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e/versions/12` (`x-request-id` `cb5025142a234166b56a43a59e8b43bb`) returns the same sha256, 443,741 bytes, notes `257`.

After the attempt, authenticated `GET /api/v1/me` is 404 (`x-request-id` `87a8e1a7cb10415fa481324e9576bf51`). Authenticated `GET /me/competitions` (`x-request-id` `3e968debf7e949f5ae257b9a89f09946`) shows poker version 12 `4dcd1948c957`. Public entries for `jacky-wong9273` (`x-request-id` `8211b013a13b42c29e1a2900cda6b08f`) show version 12, `code_hash_short` `4dcd1948c957`. The public entries row does not include the full hash. The full hash is the version `code_hash` above.

Tank stayed version 13, `code_hash_short` `3f7fbae51da5`, `created_at` `2026-12-02T09:41:24.734075+00:00`. `tank/runscript.js` was not edited and was not posted.
