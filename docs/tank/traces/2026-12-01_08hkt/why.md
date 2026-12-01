# Why this directory is the train set

The fine-tune reads this window, not the smaller 30 Nov one-shot. The window is 08:00 HKT 30 Nov 2026 through 08:00 HKT 1 Dec 2026. Live official MAIN for the train rows is version 12, code hash `0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe`. The 41 version-11 matches in the same window (hash `f597fd34…`) stay out of the update.

The collection on the Grok Bot box was reported complete: 272 job, training, and replay triples, 0 HTTP failures, 129,317 decision rows, of which 231 matches and 109,650 rows are version 12 (places 50 / 64 / 66 / 51). Sixteen of 288 five-minute slots have no `mine=true` job. Those figures are the collection report. This checkout has not re-verified them.

A re-fetch from this VM stopped before any body was saved. `GET /api/v1/me/competitions` with `agx_cool_api_key` returned HTTP 401 `invalid_api_key` (`x-request-id` `efd6a38e771d4ea5aaec7dba2b1669e4`). The inventory file was not on this VM. The box path `/workspace/tank-v10-official-traces/2026-12-01_08hkt/` is not mounted here. The TEST key still works and was not used. No rows were invented.
