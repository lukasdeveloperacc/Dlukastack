# Main and native subagent contract

The user's current session is main and the sole coordinator. It owns the outcome, scope, file ownership, dependencies, integration, reporting and final completion. Apply the [implementation assignment rules](../SKILL.md#delegate-a-bounded-result). Native planner/frontend/backend/docs/reviewer agents are direct children doing scoped work. They do not spawn agents, message peers or users, invoke omni-one-taker recursively, or write Office/HTML/Notion.

## Inputs and results

Give each assignment its purpose, absolute workdir, goal/acceptance criteria, allowed files and non-goals, necessary context/dependencies and concrete verification commands. Review adds a comparison base, exact owned patch/revision/hash including new files, relevant existing check evidence and any fix delta. Use [briefs.md](briefs.md).

Each result returns status, changed files, actual check commands/results, required/advisory findings, unchecked items and next dependencies. Separate observed facts from inference. Save large logs in the task's existing evidence location; return the useful summary and path. Never claim a check from intent or a partial assertion.

Agents are not alone in the worktree. One current writer owns each file; main records handovers and prerequisite order. Preserve unrelated edits and staging. Report an ownership conflict or scope expansion here before changing that work. Continue independent tasks while a dependent task waits. Carry out only the assigned investigation, operation, edit or review. For edits, include necessary callers and verification.

## Changes during implementation

When the user adds or changes a requirement, main updates the existing requirements record and affected acceptance criteria. Send each affected owner the change, revised scope and checks, and the record link through the host's native agent messaging or follow-up tool. Ask a running owner to pause conflicting edits and confirm the updated brief before resuming that part. Give a settled owner a follow-up in the same agent context when available. If ownership must move, confirm the previous writer has stopped and hand off its partial diff and evidence before assigning a new writer. Independent work can continue. Update the affected work in the [existing progress record](reporting.md).

Collect results against the updated criteria and rerun affected checks before accepting the handoff. If review is already underway, preserve its frozen revision and submit the updated revision and criteria for review when ready.

## Host and capacity

Use the host's actual native agent tools and registered names from [omni-one-taker](../SKILL.md). Confirm role availability, return routing and available slots. Budget main and live agents together; start only ready work and reuse the same owner for follow-ups. No nested spawn or Agent Teams/tmux capability gate is needed. If native agents are unavailable, report that limitation without pretending the requested role ran.

Do not override user models/effort or permissions to enforce an old policy table. Claude role Markdown and generated Codex TOML are native definitions; skill UI YAML is not. Parent sandbox/approval/MCP settings apply; role instructions do not create a security boundary.

## Actor evidence

For each newly spawned actor's first report, main reads its actual model/effort from supported runtime metadata. Record canonical/native identity and reporting owner in existing task evidence, not a new registry. Reuse confirmed settings for the same instance; recheck only for a setting change or concrete mismatch. Requested settings are not observed settings. If metadata is unavailable, record the missing evidence and leave actual values unverified; never scan unrelated sessions or fill defaults to silence a warning.

Subagents notify main of actual start, completion, failure or blocked waiting. Main publishes meaningful transitions, not raw messages. Main validates their evidence and handles Office checks directly with the actor. A completed attempt is not an approval: main checks the outcome and resolves required findings when independent review applies. See [reporting.md](reporting.md).
