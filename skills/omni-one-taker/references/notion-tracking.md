# Optional Notion Task tracking

Use when the user requests Notion tracking for this run or has explicitly designated a default Task Board for this project. Main writes to Notion and uses the reporting backend already selected in [reporting.md](reporting.md). Office is the source of truth when selected. Use the saved progress page only for a run that already selected HTML. An unavailable report or Notion tool leaves synchronization pending. Continue independent work and report what could not be synchronized.

## Target and identity

- Use the Task Board data source or parent page the user supplied or already designated for the same project. Fetch that target before the first write. For a data source, use the returned title property and map active and completed to unambiguous existing status options. Set other fields only when the schema and task establish their meaning. For a parent page, create a child page titled with the requested outcome. If the destination is unclear, ask for the target and continue the report meanwhile.
- Only for confirmed TheGame work, follow [thegame-work-task](../../thegame-work-task/SKILL.md) for company properties, the existing Task URL, and Daily Scrum. Reuse that Task if the workflow registered one, preserving its Scrum backlink, Slack and PR links. Keep that adapter's same-turn intake and completion order. Other destinations use their own schema.
- Use the report decision titled `Notion Task` to record the page URL. Put a link to the selected report in the card. Confirm the link is usable by the intended audience. For a local URL or path, label it as local and include accessible evidence separately when available.
- Resume using the recorded URL and run marker. Fetch the page before writing. If a creation response is lost, reconcile the exact run marker in the selected destination before retrying, or leave synchronization pending if the result is uncertain. A matching card title is insufficient. If the URL was returned but recording it failed, keep that URL and record it on the same run on retry. An explicitly linked or adapter-confirmed earlier card can receive the run marker on its first sync. If it already points to another run, reconcile the report identity before editing its checklist.

## Read the published actions

After the first actual actions are published and whenever actions change, read back the selected report. Use Office `get_run` without `task_ids` and confirm the saved project and run ID. For older Office, use the exact read-only run lookup in [reporting.md](reporting.md) and normalize the verified run object to `{run_id, state}`, retaining `state.tasks[].todos`. For HTML, use the saved progress page.

Run the read-only [TODO projection](../scripts/notion_todos.py). For Office, pass the verified JSON run object on stdin without saving the full report to disk. For HTML, the script uses the embedded saved report.

```bash
uv run <skill-dir>/scripts/notion_todos.py --office <run-id>
uv run <skill-dir>/scripts/notion_todos.py --html <saved-progress-page>
```

Use the generated `items` in report order. These come from `tasks[].todos[]`, with each item's actual action text and its own checked state. Actor/card titles, card status and the run's top-level `todo` (user action or decision) never supply checklist text or completion. A stopped action stays unchecked and displays `(중단)`; a completed action stays checked. Report any projected `missing_text` entries as a sync gap, then correct their action text in the report before syncing. If Office does not support itemized TODOs, leave the checklist pending and disclose the limitation. If actions are not published yet, omit the checklist. A new generic card can wait for the first published action. A card that the adapter already registered can receive the known outcome and report link first.

## Card template

Use Notion-flavored Markdown and Korean unless the user requests another language. Use the requested outcome as the title and the content below as the card's working structure. Write concrete statements supported by the task and evidence. Include optional sections only when there is information to convey.

| Section | What to write |
| --- | --- |
| 목표와 배경 | What needs to change and why it matters to the reader. |
| 범위와 완료 기준 | The affected flow and observable acceptance criteria. Mention scope boundaries when agreed. |
| 작업 체크리스트 | One real published action per checkbox using the generated Markdown. |
| 검증 결과 | The observed result, revision or environment when material, and a link to the evidence a reviewer can open. |
| 결정과 남은 일 | Material decisions, unresolved risks, blockers, or the next action when known. |
| 관련 링크 | The report and relevant spec, issue, PR, or evidence. |

For example, a refund CSV card can state “부분 환불한 주문의 CSV에서 환불 행을 확인할 수 있어야 한다” under **범위와 완료 기준**, then include the actual action “같은 주문의 화면과 CSV 환불액 대조” from the report. Once verified, record “부분 환불 1건과 전체 환불 1건에서 CSV 환불액이 주문 상세와 일치했다” under **검증 결과** and link the actual test evidence. Keep raw logs, model settings, private artifacts and detailed review transcripts in the report.

## Sync and finish

1. Consult the Notion MCP docs for `notion://docs/notion-flavored-markdown-spec` before writing body content. Create with the generated content and confirmed schema. Use the existing page if linked. Avoid templates that insert example tasks. Put the generated `tracking_markdown` at the bottom of the card. This collapsible block contains the run marker and the label fingerprints. Add only one per run.
2. Fetch the page and identify each managed checkbox by its muted inline reference, for example `API/RETRY·8de4f3`. Match the exact run marker in **동기화 기록**. Each affected reference must identify a single checkbox on the card and have no metadata entry belonging to a different run. The reference identifies the run, report task ID and TODO ID, even when a card explicitly tracks two runs with identical titles or TODO IDs. Wording edits and reopen use that same reference. Separate actions with identical text have separate references.
3. Update only the matching checkbox, using its actual fetched block representation and a unique exact `content_updates` match with `replace_all_matches` disabled. Take the checked flag from the report even when it changes back to unchecked. For a label change, use `uv run <skill-dir>/scripts/notion_todos.py --label '<visible label>'` on the fetched checkbox text without its reference. If it matches that item's saved fingerprint in **동기화 기록**, replace the checkbox label and fingerprint in the same update. If the fetched label already matches the report, reconcile missing or stale metadata with the matching row. If the fetched label differs from both, preserve the human edit and sync the check flag only if it can be isolated. Preserve surrounding notes, manually added checkboxes and links. For duplicate references, ambiguous matches or conflicting edits, leave that item pending and record why.
4. Insert new items under **작업 체크리스트** using a unique anchor or a new section if missing. Add each new item's `metadata` to the run's existing **동기화 기록** block, preserving prior entries. Entries from older versions without references stay intact. If an unmarked entry could be the same action, use a confirmed identity before attaching a reference or adding another row. A source item omitted from a read or a previously synchronized block missing from Notion needs reconciliation before removal or reinsertion.
5. Fetch again after writes and compare references, checked flags and generated content that should have changed. Add the verified result and accessible evidence to the card when available, preserving human additions. After verified project completion and a matching checklist, separately update the mapped board property if available, then confirm it by fetch. In TheGame mode, run the adapter’s completion sequence after this checklist sync. On interruption, preserve unfinished items and record the known blocker or next action. On reopen, restore the mapped active status if available and follow the adapter's linked Daily reopening steps when applicable. Keep manual body edits and property mappings from the fetched schema.
6. Include the card URL and any outstanding synchronization in the final report. When a write fails or its response is uncertain, read both sources again before retrying at the next checkpoint.
