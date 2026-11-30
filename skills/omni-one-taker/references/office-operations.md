# Office connection and display checks

Main is the only writer. Follow [reporting.md](reporting.md) for identity, schema, checks and completion. Use this reference for a concrete transport, actor placement or readback problem; routine status changes do not require a browser/full-state audit.

## Connection

Use supported discovery/reconnection first. A configured entry, HTTP homepage or one connection failure does not establish report/ask availability. If supported, direct configured MCP HTTP transport uses initialize → initialized notification → tools/list → tools/call with negotiated headers/authentication and advertised schemas. Inspect tool isError and returned run identity; HTTP 200 alone is insufficient. Do not guess REST writes, install clients, restart shared services or alter global settings.

Keep saved mode/run ID during outages. Retry only with new evidence; continue independent product work with explicit unsynchronized summaries. A stale session catalog may differ from the live server; use only callable supported transports and disclose limits. Never create another run to refresh tools.

## Actor identity and placement

Native IDs identify actual actors, while Office owner is a display key. Prefer deployed `get_office_rules` departments, owners and plan lane precedence. Main uses `leader`. Examples for real actors are `frontend-ui`, `backend-api`, `docs-contract` and `reviewer-basic`. Use the `plan` lane only for actual planning because it may override owner placement. Store a generic reviewer's verdict and evidence in its review task note. Use an external persona label only for that persona's actual review.

Read actual model/effort for each new actor once from supported runtime metadata per [team-contract.md](team-contract.md). Reuse for that instance, never requested/default settings as observation. Placement/rank/status is not runtime liveness or proof of model configuration. A missing value remains unverified; answer an actual Office check factually rather than fabricating settings.

After first actor publication or owner/model correction, check affected stored fields and advertised placements using report response or targeted get_run. Unexpected fallback/unassigned needs a rules/identity check; do not alias actors merely to force display. Aggregate gates have no actor/model. Keep task IDs stable and send only changed fields. Routine status patches need no repeated full readback, but every response's checks must be processed.

## Visible behavior and completion

Claim visible placement/text only after a supported browser check. API data success proves saved fields, not rendering. Report any browser limit separately. Do not create fake tasks or reopen completed tasks to change animation/title display.

`진행중` means actual work. A finished review attempt may be complete with CHANGES_REQUIRED while a required approval gate waits for fixes. Final completion requires verified work and the reporting contract's task, TODO, question and check audit. Send explicit `완료` once those conditions hold. Closing a legacy finish card can also end its run.
