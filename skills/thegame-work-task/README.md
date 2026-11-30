# TheGame Work Task

[TheGame Work Task](SKILL.md)는 TheGame 업무를 Notion TaskBoard의 Task 한 장과 내 Daily Scrum의 "🎯 오늘 할 일"에 연결해 시작·재개하고, Slack 원문과 PR을 Task에 남기며, 완료하면 요약을 쓰고 Task와 Daily를 마감합니다. 개인 작업과 다른 회사 업무에는 쓰지 않습니다.

Codex에서 `$thegame-work-task 이 작업 TheGame 업무로 기록해줘`라고 요청하세요. Claude Code에서는 `/dlukastack:thegame-work-task`로 호출합니다. 새 작업을 시작할 때 "TheGame 업무로 기록할까요?"라는 질문에 그렇다고 답해도 시작됩니다.

- Notion MCP가 필요합니다. 꺼져 있으면 `mcp-setup`으로 켭니다.
- 진행 중인 Task URL은 [task_state.py](scripts/task_state.py)가 워크트리의 Git 디렉터리에 기억합니다(`show` / `remember <URL>` / `clear <URL>`).
