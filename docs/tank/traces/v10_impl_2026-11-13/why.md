# Why

Jacky authorized two things after the docs-only v10 proposal (PR #212): a tank simulator built from zero from the official rules, with section 13 of the official page as the primary specification, and the v10 training paradigm implemented on that simulator. The frozen v8 engine was not to be patched or renamed.

Evidence behind the decision to rebuild rather than patch:

- The official text retrieved on 2026-11-13 (`official_docs.json`; last modified 2026-11-11) states rules the frozen engine does not follow and that the PR #212 soft review had flagged from four exports: a moving rival's `cell`, the event payloads, supply timing and the crate rule, shell order.
- A simulator written from that text reproduces every tick of 30 official replays and every field of 5,973 official observations with supplies and maps generated from the seed alone (`sim_parity.json`). Changing any of ten behaviours one at a time breaks that agreement (`sim_knockouts.json`), so those behaviours are recovered rules and not assumptions.
- On 76 later official exports (2026-11-06 to 2026-11-09) map, spawn, observation format and the seat's own mechanics still agree (`sim_exports.json`).

What this does not establish is listed in `docs/tank/SIM_SPEC.md` section 5: the engine revision is not published, some rules are never exercised by the data, and the section 11 example outcomes cannot be reproduced (`sim_conformance_s11.json`).

Why the trainer is code and not another document: the request was for runnable training, evaluation and export, with tests and bounded CPU checks, and no GPU run. The CPU checks here show that the pipeline runs end to end and that the gradient reaches the policy. They do not show that the design reaches the strength of the scripted line.
