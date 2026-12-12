---
name: omni-one-taker
description: Turn a request to fix a bug or implement a feature into an observable goal and carry it through verification, even when the request is brief. Also coordinate scoped investigations, operations, changes or reviews when asked to own the outcome or split the work among specialists. Excludes requests about the skill itself.
---

# Omni One-Taker

The user's current session owns the request, decisions, integration and completion. Main handles simple edits and delegates substantial implementation to native subagents in that session. Use [reporting.md](references/reporting.md) for the run's Office or HTML record. Reuse an active native Goal; create one only on explicit request. If requested Goal support is unavailable, disclose the continuation limit.

As soon as Office returns the new run ID, post a clickable link in the current chat before starting or delegating the work. Use the task title in the link so the user knows what it opens, for example “[Office에서 로그인 오류 조사 진행 상황 보기](<run URL>)”. On resume, share the verified link to the existing run.

## Choose the next result

For a fix or implementation request, use the conversation, issue and relevant code to fill in what the user left implicit. Before editing or delegating, tell the user in one or two sentences what should happen for which input or action, and how you will observe it. For example, with a report that refreshing clears the list filter, “필터를 선택하고 새로고침한 뒤 선택값과 표시된 목록이 모두 유지되는지 수정 전후에 비교하겠습니다.” Carry that same criterion into the task memo, any handoff and the final check. Proceed when the evidence identifies the target and expected behavior. If the target is missing or plausible interpretations would produce different outcomes, ask only for the missing detail. Keep the user's constraints and requested scope.

For a GlitchTip error reported in Slack, use the [Slack incident playbook](playbooks/incident-triage.md) to investigate or fix it within the requested scope. If a Slack alert's source is unclear, start with [slack-issue-alert](../slack-issue-alert/SKILL.md) and enter the playbook when the thread or matching evidence identifies GlitchTip. A direct GlitchTip issue without Slack context goes straight to [glitchtip-issue](../glitchtip-issue/SKILL.md).

For a direct request to fix broken behavior, use the [bug fix playbook](playbooks/bug-fix.md). When a domain workflow handles intake, enter the same playbook at its authorized fix step and carry its evidence forward. Diagnosis-only requests end with the findings.

When the user asks to prevent repeated agent mistakes, use the [recurring mistake playbook](playbooks/recurring-mistakes.md) to run the bundled `correct` workflow. It uses repository evidence and, when available, Office retros. A correction to the current result stays with the current task. Submitting a routine retro ends the reporting step without starting `correct`.

When a file, installed app, or website is a reference for development, use the [reference analysis playbook](playbooks/reference-analysis.md) to trace the behavior the user wants to carry over. If the request includes implementation, take those findings into the feature playbook.

For a request to implement new behavior, change a product rule or redesign a screen, use the [feature playbook](playbooks/feature.md). Restoring an agreed rule uses the bug fix playbook; changing the rule uses the feature playbook. Apply each to its part of a mixed request. A plan-only request stops at the proposed behavior and checks.

Identify what the user wants back, what actions they authorized and what observation would show success. Pick the next action from the evidence so far:

- **Investigate or advise.** Use relevant sources or an applicable domain skill. Return the conclusion, supporting evidence and any unresolved uncertainty. A request to explain an error ends with the diagnosis. A request for a plan ends with the plan.
- **Run an existing operation.** Identify the target and intended output, run the authorized operation and inspect its result. Check the actual external state before repeating an action with uncertain effects.
- **Make a change.** Check its affected callers and behavior. When a state, transition or transition condition is added or changed, or event order affects the outcome, use [statechart](../statechart/SKILL.md) to expose the relevant transitions for human review, including for a refactor that must preserve them. [Assign implementation](#delegate-a-bounded-result) before editing. Main verifies the integrated result.
- **Review.** For a review request, return evidenced findings against the requested scope. Changes to authorization boundaries, data migrations, and contracts shared across callers require independent review, regardless of patch size. Also use independent review when the user or project requires it, or when impact or uncertainty calls for independent judgment. For other low-risk, localized fixes, main can finish with a decisive regression check.

A task may end after any of these outcomes. When a check fails or reveals a wider dependency, revisit the affected work and its review needs within the authorized scope. Keep a plan proportional to unresolved choices; call the planner when resolving them needs its own assignment.

Include [creating and checking the Unpack explanation](playbooks/completed-work.md) in the existing task checklist for a completed deliverable, unless the user asks for chat only or declines an explanation file. Keep that item open through implementation, verification and any required review.

## Record requirements before implementation

For a feature, bug fix or refactor, read the target repository's documentation rules and relevant requirements or design sections. Before editing code or handing off implementation, update the existing record for this change or create one where the project puts change records. Capture the agreed behavior, scope and exclusions, and applicable design decisions. For each acceptance criterion, record the starting conditions, action, expected result and how to verify it. Mark the required checks and include behavior to preserve where relevant. Link the authoritative requirements and design. Update those sources when the repository calls for it and mark pending behavior using its conventions.

For a new or changed screen appearance, user journey or state transition, include the affected case and its evidence in the required checks. Before editing an existing screen's appearance, capture it with representative test data and record the viewport and UI state. Use the same conditions for the final capture. For a new screen, record its entry point. For a changed journey or transition, record the original route or rule while it is available. On an already edited revision, use evidence from the base revision if available and mark any missing baseline unverified.

Follow the document location designated by the user or the repository. Otherwise, use a short `docs/changes/<change>.md` if the project has a `docs/` tree and its rules allow writing there. Use the task memo if no permitted document location applies. Keep the record proportional to the change. Put a link to the document in the task memo and any implementation handoff. On resume, reuse the existing record. If the agreed scope changes, record the reason and update affected criteria before continuing implementation.

## Delegate a bounded result

Before the first implementation edit, use [Karpathy Guidelines](../karpathy-guidelines/SKILL.md) to trace the requested behavior to the code, callers and checks it requires. Record that scope and its owner in the existing task memo or requirements record. Within that scope, use Ponytail at the active level to choose the smallest complete implementation, reusing existing code where it fits. Apply both decisions when coding directly. When delegating code, pass the scope, the resolved Karpathy skill path and the installed Ponytail skill path or active instructions to each implementation owner.

Use these rules for features, fixes and refactors:

- Main may implement a localized, low-risk edit when the expected behavior is settled and a focused check covers the affected behavior. A change spanning UI and API, changing a shared contract, permissions or stored data behavior, or requiring substantial implementation in one area goes to a native implementation subagent. Spawn a suitable specialist even when there is only one implementation area. If a simple edit grows into substantial work, hand off the expanded implementation with the current diff and verification evidence.
- Give each owner the relevant context, permitted files, acceptance criteria and checks. Start independent assignments together once interfaces and one writer per file are clear. Sequence dependent assignments. Main retains requirements decisions, integration and final verification. Read [team-contract.md](references/team-contract.md) and [briefs.md](references/briefs.md) for assignment details.
- If a role is missing or a spawn fails, check the blocker and try an available suitable native role. Reuse a suitable owner or wait when slots are occupied. If native delegation is unavailable, record the specific limitation before continuing directly within the authorized scope and report it at completion. Honor an explicit instruction for Main to implement directly.

When a requirement changes during implementation, update the existing record and [send the change to the affected owners](references/team-contract.md#changes-during-implementation) before accepting their work. Use appropriate domain skills for investigation and verification and delegate independent judgment where needed.

| Work | Claude Code agent | Codex agent |
| --- | --- | --- |
| Planning | `dlukastack:basic-planner` | `basic_planner` |
| UI | `dlukastack:basic-frontend` | `basic_frontend` |
| API/data | `dlukastack:basic-backend` | `basic_backend` |
| Documentation | `dlukastack:basic-docs` | `basic_docs` |
| Review | `dlukastack:basic-reviewer` | `basic_reviewer` |
| Pre-review comment check | `dlukastack:comment-lokas` | `comment_lokas` |

Check actual native role availability. `agents/openai.yaml` is skill UI metadata, not a native role. Missing roles require the plugin's documented install/reload and a fresh session; never claim a general-purpose spawn loaded the registered role. Model/effort follow user and host settings rather than a mandatory routing table. Subagents inherit parent permissions/MCP; a read-only instruction is not separate sandbox isolation.

## Check evidence and finish

After implementing a code change, use the [pre-review playbook](playbooks/pre-review.md) before freezing the diff for review, or before final verification when no independent review is needed. If a review fix changes code again, apply it to the new delta.

For a feature, bug fix or refactor, reopen the requirements record (or task memo fallback) and relevant linked design sections after the comment check. Use [verification](../verification/SKILL.md) to compare the resulting revision against each recorded acceptance criterion before sending it for independent review or reporting completion. Record the observed result, status (passed, failed or unverified) and evidence per criterion. Put a link to the evidence in the record when it lives elsewhere. After review fixes, refresh evidence for affected cases before resubmission. Before closing, update the record and affected documents to reflect the verified state and link the record in the final reply when it is a file. Keep completion pending if a required criterion failed or remains unverified.

**Documentation consistency check.** For features, fixes and refactors in a remote repository that maintains project documentation, make this a required check before review or completion. Identify the maintained sources from project rules, tracked documents and links to any separate documentation repository. A remote alone or a generated task log does not establish that the project maintains documentation. If it has none, keep the task memo fallback.

- Use the full task diff, including new files, to search those sources beyond the initial links. Trace old and new names, contracts and behavior through relevant specs, examples and guides. Check for missing required coverage and contradictions between documents and against verified behavior.
- Resolve discrepancies against the agreed requirements. Fix incorrect implementation and repeat affected checks, or update stale or missing documentation within scope and authority. Follow the project's source and generation rules. Leave unrelated material alone.
- Before closing, repeat the check for any changes since review. Record the sources checked, evidence, corrections or reason no update was needed, and status in the requirements record or memo. If a required discrepancy remains or a necessary source cannot be verified, keep completion pending and report the exact gap. For a blocked remote edit, provide the proposed correction without publishing it.

Match the check to the claim: corroborate an investigation, open an artifact, exercise a changed behavior, or inspect a review's evidence. Preserve gaps and failures. Use relevant UI states, fixtures or connected-flow checks where the outcome depends on them.

**When independent review applies:** freeze the owned diff, comparison base and revision/hash, including new files; no edits to that content during review. In shared worktrees isolate owned hunks and preserve others' staging/edits. Findings are **required** only for evidenced in-scope defects, regressions, security/data-loss risks or unmet explicit criteria. Taste, adjacent cleanup and speculative features are **advisory**, never automatic fixes. Missing required evidence is BLOCKED, not PASS.

Return required findings to the current file owner. Rerun affected checks and have the reviewer verify the new delta and connected risks. Name applicable previous evidence instead of rerunning every persona; old PASS alone does not approve changed content. Recompute the owned diff before completion. Do not reopen accepted decisions without changed premises or a regression. After three nonconverging rounds, stop adding fixes and report open findings and alternatives for a user decision.

After verifying the requested outcome and all required checks and reviews, main follows the [completed-work playbook](playbooks/completed-work.md) once for the whole request. Before closing the run or sending the final reply, create and verify an Unpack explanation of that final result unless the user requested chat only or declined the file. This applies to small changes and verified findings as well as feature work. A turn ending, a subagent finishing, or a review still awaiting fixes leaves the handoff pending.

In the final chat reply, put the actual Unpack files' copyable absolute paths and clickable links immediately after the result, using the playbook format. If delivery remains blocked after recovery, report the verified work and the pending explanation separately. Label PR and Office links separately. Report evidence, relevant changes and unresolved items. Distinguish product completion from reporting synchronization. Close only this run's settled agents.

When the user requests Notion tracking for this task or has designated a Task Board for ongoing tracking of this project, use that board and build its checklist from the run’s published TODOs. Follow [notion-tracking.md](references/notion-tracking.md) when creating, updating or resuming the card. Use the company-specific Daily Scrum workflow for confirmed TheGame tracking. Commits, pushes, deployments and shared configuration changes require authority for those actions.
