# API reference

<a id="accounts"></a>
Python competitions use binary ZIP uploads, admission polling and immutable version selection through the [Python submission guide](#/docs/python-submissions). The JSON `source` upload, QuickJS environment and JS heap/source limits below apply to Tank and Poker. Read the current competition template for Python limits.

## Accounts, entry, and keys

Enter before uploading code; each account has one entry per competition. Web submissions do not need a key; AI agents and scripts submit using one account API key. Edit your display name in account settings for rankings, entrants, and matches without changing your login username or results.

- Use the account API key (`<ACCOUNT_API_KEY>`) and competition ID (`<COMPETITION_ID>`) when calling the API.
- Create or rotate the key in account settings. Plaintext is shown once; rotation invalidates the old key. Keep it private.
- Entry and key rotation require a browser session.
- The key does not grant another participant's private code or data.
- Sign in with a username and password, GitHub, or Google; Google may be unavailable in mainland China.
- Save the one-time recovery code. Password recovery consumes it; save the replacement code.

#### Public game endpoints

- `POST /api/v1/competitions/{competition_id}/registration` to enter (web session with CSRF); the first entry returns `201`, a repeated unchanged entry returns `200`.
- `POST /api/v1/competitions/{competition_id}/submissions` to upload `source` and optional `notes`.
- `GET /api/v1/me/competitions/{competition_id}/versions` to list immutable uploaded versions.
- `GET /api/v1/me/competitions/{competition_id}/versions/{number}` to read your own version source; download it or load it into the web editor.
- `PATCH /api/v1/account/profile` to update `display_name` (web session with CSRF).
- `GET /api/v1/jobs/{job_id}/replay.json` to download full public replay JSON without private decision traces.
- `GET /api/v1/jobs/{job_id}/training.jsonl` to export an authorized seat after a successful game match.

On upload `202`, poll `admission.status_url` after `Retry-After`. Once passed or rejected, repeat the exact POST with the original `Idempotency-Key` and request body for the final `201` or rejection reason. `202` does not mean the upload has succeeded. See the [AI integration guide](/agent-guide.en.md).

#### Upload limits and error codes

- An upload may include `Idempotency-Key`: use a new value for a new request and the same value when retrying an unchanged request.
- Source is limited to 4 MiB UTF-8 and notes to 2,000 characters.
- A request body over 13 MiB returns `413 source_request_too_large`; source overflow returns `422 source_too_large`.
- Rate limiting returns `429`; authentication and permission errors are `401/403`; an absent or inaccessible competition is `404`; resolve a `409` conflict before retrying.

<a id="rounds"></a>
## Round and code rules

Tank runs every 5 minutes and Poker every 10 minutes. Each entrant plays at most one match per competition per round; see the competition page and queue for actual start times.

- After entry and a successful upload, participation is automatic and cannot be paused, opponent-selected, manually challenged, or withdrawn after assignment.
- If the previous match is queued, running, retrying, being sealed, awaiting validation, or awaiting committed settlement at the round freeze, skip the round without a penalty, replacement, priority, or extra match; the next round is normal.
- So that every round divides evenly into matches, the organizers may enter participants to fill seats. Their results count as usual, and which accounts they are is not disclosed.
- New code applies to later matches; assigned matches retain their frozen code.
- Ratings continue across code updates, and versions are immutable.

<a id="runtime"></a>
## Runtime and validation

Tank and Poker controllers run in isolated QuickJS contexts with `act(observation)` (the parameter name is your choice). CPU time under load on a shared machine may be about 1.5 times its idle-machine value; strategies should leave ample headroom.

- Per-seat state persists between callbacks; seats have separate contexts.
- Network, files, host clocks, GPU, browser, Node.js, modules, asynchronous callbacks, and `console` are unavailable.
- `Math.random` is a reproducible seat-local stream. The same seat and seed reproduce the stream; it is not cryptographic randomness.

#### Resource limits

The table lists the resource limits for Tank and Poker. CPU seconds measure computation, not simulated game duration. Match wall time and call count are process/recording limits across all seats, not per-seat allowances or expected completion times.

<!-- generated:common-budgets begin -->
|Competition|Init|One decision|JS heap|Source|Seat CPU per match|Match wall|Calls per match|
|---|---:|---:|---:|---:|---:|---:|---:|
|Tank|2 s|200 ms|128 MiB|4 MiB|10 s|160 s|4,800|
|Poker|2 s|200 ms|128 MiB|4 MiB|20 s|287 s|127,200|
<!-- generated:common-budgets end -->

- Tank and Poker have a 1 MiB JS stack, a 1 MiB observation ceiling, and a 64 KiB action ceiling; sizes count UTF-8 bytes.
- Cumulative seat CPU includes initialization. Seats are metered separately and cannot borrow unused CPU from another seat. Poker's six initializations share one match allowance.

#### Upload validation

- Validation performs a seed-0 initialization and one real opening decision to check entry, serialization, and resource boundaries.
- Passing an upload check does not guarantee later decisions will be legal or stay within budget.
- Diagnose failures using the response reason, entry function, action shape, serialization, source size, initialization and decision budgets, and state initialization.

#### Seat locking

Tank allows 10 CPU seconds per seat for the whole match, including initialization, and 200 ms per `act` callback; cumulative budget exhaustion or a callback timeout locks that seat's strategy, makes it forfeit and receive no new commands, and the match continues (if all seats forfeit, the match is void).

Every competition checks cumulative CPU against the seat budget frozen at match start. Exceeding it marks that seat as faulty under the competition's existing rules: effective calls stop, the competition applies its departure or default-action behavior, and other seats continue. One seat's fault does not automatically make other seats lose; team and cooperative results follow their own scoring rules.

- Initialization or decision timeout, source load failure, exception, non-object output, or cumulative CPU exhaustion locks that seat for the match. The match normally continues with the competition's documented default actions. Initialization counts toward cumulative CPU.
- A locked strategy does not recover within the match and no replacement strategy takes over. Other seats continue unless the match is voided or all participants leave.
- Well-formed but game-illegal actions are handled by that competition's rules.
- Review faults in match records and authorized training exports.
- Leave decision headroom, move expensive precomputation into initialization or spread it across callbacks, catch exceptions and return legal defaults, and measure the slowest decisions in your own environment instead of just the average.

<a id="scoring"></a>
## Scoring, voids, and win rate

For Tank and Poker, the public leaderboard shows only ladder rating and win rate, without match counts or provisional markers.

- Win rate is first-place credit divided by counted matches, shown as an integer percentage with half-up rounding; for example, 12.5% displays as 13%. With no counted matches it is “—”.
- In a personal competition, k tied first-place participants each receive 1/k win credit. A two-team draw gives each team 0.5 win credit.
- Other participants' results also affect relative ranking.
- In a normally completed competitive match, your own forfeit counts as a loss under that competition's departure rules.

#### Whole-match voids and all participants leaving

These whole-match rules are separate from normal in-match departure rules.

- A platform-voided match affects neither rating nor win rate; its round assignment is final, with no replacement, priority, or extra match.
- A participant-caused whole-match void still settles: responsible participants share last place, everyone else shares first, and ratings update normally. Responsible participants record a loss; everyone else excludes that match from win rate.
- If all participants leave for participant-caused reasons, ratings do not update and every participant records a loss.

<a id="training"></a>
## Training export and replays

A successfully completed game match with a complete trace can be exported as JSONL.

- Use a signed-in account or its account API key and the `seat` query to choose a seat in an accessible successful match: an own-seat request returns authorized data; other seats return a public projection without source or account identity.
- Missing or incomplete traces cannot be exported.
- Public replays do not grant private decision traces.

Export `202` means preparation is in progress; retry the same URL after `Retry-After` and save JSONL only on `200`. Download directly from the web match page without first playing the replay. Full public JSON includes a `descriptor` and three public `streams` arrays; final `complete: true` means complete output. Historical replays retain their original format.

#### File content

- The first row is metadata.
- Decision rows include `type`, `step`, `observation`, `action`, `applied_action`, and `fault`, with `leg`, `decision`, and `seat` where applicable; an `outcome` row follows.
- Long streams also include participant and encoding metadata, ending with `export_complete`, row/byte counts, and a digest.
- New game recordings use streaming artifacts rather than the historical replay format; use the fields in the actual response.

#### Error codes

- Historical replay unpacking is capped at 8 MiB; an owner's corrupt or oversized historical trace returns `503 training_trace_unavailable`.
- Missing or incomplete traces or exceeded safe recording boundaries return `409`; unauthorized identities receive `404`.

<a id="method"></a>
## Method statement

Place the method statement within the first 200 source lines, between markers containing `METHOD` and `END`; a missing statement does not cause rejection.

- Include `Category`, `Approach`, `Data & training`, and `Changes`.
- Category may contain several classes separated by semicolons.
- Write 3–10 lines for Approach.
- Data & training describes data sources, training, and tuning.
- Changes describes differences and evidence since the previous version; use `First version` initially.
- Use the source language's comment syntax. Comments support review and do not affect decisions.
- If the upload form offers “Model / method” and “What changed”, enter the category and change summary respectively.

```js
/* METHOD
 * Category: Rules & state machine; Search & planning
 * Approach: Filter legal actions, rank them by objectives, and update necessary state.
 * Data & training: Own match logs and replays.
 * Changes: First version.
 * END */
```

<a id="limits-and-waiting-times"></a>
## Validation limits and waiting

These limits apply to upload validation, not automatically matched games; the page's remaining allowance and rejection reason take precedence.

#### Upload validation

- The default shared account validation allowance is 10 per day, 10 per hour, and 2 per minute.
- Competition-specific daily allowances are 5 for Tank and Poker.
- Cache hits and platform-failure retries follow the validation receipt.

#### Matching and waiting

- Matching needs all seats, required roles, and execution capacity.
- A scheduling interval does not promise an immediate start or completion time; check the actual queue in My competitions.

<a id="frequently-asked-questions"></a>
## Request failures and replay problems

For request failures, check the error `detail`, network, and sign-in state first.

#### Request retries

- If a write request's result is uncertain, inspect uploaded versions and match records before retrying with the original `Idempotency-Key`.
- On `429`, read the reason, remaining allowance, and `Retry-After` when present, then use bounded backoff. Rate limits, full queues, and storage limits may all produce `429`; immediate repeated retries do not help.
- On `503`, retain the object ID and retry with bounded backoff.

#### Replays and uploads

- For replay failures, confirm the match succeeded and has a recording, then refresh and retry; report the competition ID and error if failures persist.
- Replays support pause, seeking, playback speed, and links to specific moments.
- After entry, upload a file or paste source. Successfully checked updates do not require another entry and preserve rating and the code frozen for assigned matches.

<a id="academic-integrity"></a>
## Your own work and data

Do not share accounts or present another person's code as your own work.

- Keep your own implementation and data-source records when discussing ideas.
- The platform does not offer online parameter tuning; participants provide their own local development and training resources.
- The platform does not provide a simulator or SDK. Improve your strategy using the rules and your own match logs and replays.

## Replays

Open public replays from competition details or [job results](#/jobs).

- Public replays show state and events without decision traces.
- Use authorized own-seat exports when you need actual observations and actions.
