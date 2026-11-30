# Optional Notion Task tracking

Use this board only for confirmed TheGame work when the user requests Notion tracking. Main alone mirrors the published tasks; native subagents never write Notion. Follow [reporting.md](reporting.md).

Root alone selects the reporting backend and mirrors its **published tasks** to Notion. Office is used when ready; HTML is selected only when Office is explicitly absent/disabled at startup. Keep that selection on resume and during outages. Normal Office runs create no HTML or full local snapshot. Notion never chooses the backend, schedules agents, or becomes a fallback source of truth. A Notion failure does not block product work. In the instructions below, “report” means the selected Office run or HTML page, and “report link” means its URL or absolute page path.

## Notion target

- Task Board data source: `collection://33b8a6cf-b7d4-8106-bca5-000bef4c35a9` (database https://app.notion.com/p/33b8a6cfb7d48026833cc7effb3b6111).
- Tools: Notion MCP `notion-fetch`, `notion-get-self`, `notion-create-pages`, `notion-update-page`. If they are unavailable, do not enable MCP or change shared configuration automatically; add a `Notion Task` decision saying so and run the rest of omni-one-taker normally.
- Properties used: `업무명` (title), `Status` (`TODO`, `IN PROGRESS`, `DONE`), `작성자` and `담당자` (the connected user from `notion-get-self`), `작업유형` (one of `feature`, `fix`, `refactor`, `docs`, `chore`, `uiux`), `프로젝트` (multi-select). Apply the [Milestone rules](../../thegame-work-task/SKILL.md#milestone) on creation, including checking the stored relation after creating the Task. Leave other unspecified properties empty. If a create call rejects a property or option, fetch the data source again and use what it shows; the schema may have changed.

## When to touch Notion

When this run also tracks the user's Daily Scrum through [thegame-work-task](../../thegame-work-task/SKILL.md), use one Task for both workflows. On confirmed intake, run the skill’s same-turn Task and Daily registration before product work, including its reporting and retry steps if Daily synchronization is blocked. At the published-task checkpoint, reuse that Task URL. Record that URL in the report and add the report link and checklist to the existing page, preserving its Scrum backlink, Slack and PR links. The skill handles the Scrum item and related links. At verified completion, sync the checklist first, then use thegame-work-task's completion sequence to write the conclusion, set DONE and check the Scrum item. If the same work reopens, restore the linked TODO to pending and remember the Task again.

**Create (published-task checkpoint, after the selected report first contains the task list).** One `notion-create-pages` call with parent `data_source_id` above, icon `✅`, no template (the default template adds a placeholder to-do):

- `업무명`: a short Korean summary of the requested outcome, the same as the run title.
- `Status`: `IN PROGRESS`. `작성자`, `담당자`: the connected user.
- `작업유형`: the closest single type for the request.
- `프로젝트`: the option whose name matches the repository directory name, if one exists. Otherwise leave it empty; do not invent options.
- Content (Notion markdown, nothing else):

```markdown
<one or two lines: the goal of the request>

진행 페이지: `<report link>`

### 작업
- [x] 로그인 오류 원인 확인
- [ ] 토큰 갱신 동작 검증
```

Mirror each published task once under `작업` using its exact `title`. Checked means the task is `완료` in the report. Then add a decision to the report: `{"title": "Notion Task", "body": "<page URL>"}`. That URL is how a resumed run finds the Task again; never create a second Task for the same run and never pick one by searching titles. If creation succeeded but recording the URL failed, retain the returned identity in the run evidence and retry that decision on the same run. An uncertain creation response requires reconciliation before any retry; do not risk creating another Task. If Office is unavailable on resume, leave Notion synchronization pending until the existing run identity and published tasks can be verified.

**Sync (published-task/status checkpoint).** After main successfully publishes a new task or status, edit the same Notion page with `notion-update-page` `update_content`. Update an existing checklist entry in place, including entries under earlier lane headings. Append new entries under `작업`, adding that heading at the end of the checklist if missing. Change `- [ ] <title>` to `- [x] <title>` on `완료` and back to `- [ ]` on reopen. A task that becomes `중단` stays unchecked with its title struck through (`- [ ] ~~<title>~~`); remove the strike-through on reopen. When a task reopens a completed run, separately call `update_properties` to restore `Status` to `IN PROGRESS`. Fetch the page first when unsure of its current text. Preserve the goal line, path line and user additions.

**Finish (verified-completion checkpoint).** After the final report is ready, make sure every to-do matches the report, then set `Status` to `DONE` with a separate `update_properties` call (`update_content` ignores `properties` passed alongside it), and fetch the page once to confirm the status and checkboxes. If the run stops blocked or the user cancels, keep `IN PROGRESS`, leave unfinished to-dos unchecked (struck through if `중단`, as in Sync), and insert one line at the top: `막힘: <reason>`. Include the Task URL in the final report.

## Keep it clean

The Task is read by teammates who did not watch the run: goal, link and checklist only. Do not copy model IDs, effort, owners, review findings, test output or file lists into Notion; those stay in the report and its evidence. Write in Korean unless the user asks otherwise. Do not mark Notion DONE while required reviews, final verification, or reporting synchronization are unresolved. A failed Notion write is noted in the next briefing and retried at the next checkpoint; it never pauses agents or repeats product work.
