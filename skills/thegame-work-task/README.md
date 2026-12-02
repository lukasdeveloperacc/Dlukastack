# TheGame Work Task

TheGame 업무 하나를 Notion TaskBoard의 Task 한 장으로 추적합니다. 시작할 때 Task와 오늘 Daily Scrum을 연결하고, 끝나면 둘 다 마감합니다.

## 이럴 때 씁니다

- TheGame 업무를 시작하거나 이어서 할 때
- 추적 중인 업무에 Slack 원문이나 PR을 연결할 때
- 업무를 끝내고 결과를 기록할 때

개인 작업과 다른 회사 업무는 선택한 Task Board에 연결할 수 있습니다. [일반 Task Board 연동](../omni-one-taker/references/notion-tracking.md)

## 사용법

```text
$thegame-work-task 이 작업 TheGame 업무로 기록해줘              # Codex
/dlukastack:thegame-work-task 이 작업 TheGame 업무로 기록해줘   # Claude Code
```

요청에 “이 작업을 TheGame 업무로 기록해줘”라고 명시해도 시작합니다. 이미 추적 중인 업무는 해당 Task를 이어서 작업하라고 요청하면 됩니다.

회사 업무를 주로 하는 CLI 세션에서 자동으로 먼저 물어보게 하려면 아래처럼 실행합니다. 그 세션에서 소속이 정해지지 않은 새 구현·수정·조사 요청은 추적 여부를 한 번 묻습니다. 평소 실행에서는 필요한 업무에만 명시적으로 호출합니다.

```sh
DLUKASTACK_THEGAME_INTAKE=1 codex
DLUKASTACK_THEGAME_INTAKE=1 claude
```

## 하는 일

| 시점 | Notion에서 일어나는 일 |
| --- | --- |
| 시작 | Task를 찾거나 새로 만들어 `IN PROGRESS`로 둡니다. 오늘 내 Daily의 "오늘 할 일"에 Task마다 카드 링크만 담은 체크박스 한 줄을 넣습니다 |
| 재개 | 기억해 둔 Task를 다시 씁니다. 날짜가 바뀌었으면 오늘 Daily에도 연결합니다 |
| 진행 중 | Omni를 쓸 때는 Office나 HTML 진행판의 실제 TODO와 체크 상태를 같은 Task 카드에 반영합니다. Slack 원문과 PR URL도 Task에 남깁니다. PR 본문의 관련 링크에는 Task와 Slack URL을 넣습니다 |
| 완료 | Task에 완료 요약을 쓰고 `DONE`으로 바꿉니다. 연결된 Daily의 체크박스를 체크합니다 |

Notion에 쓴 뒤에는 매번 다시 읽어 확인합니다. 본작업 전에 Task와 오늘 Daily 링크를 함께 보여 줍니다. 일부만 성공하면 확인된 것과 남은 것을 나눠 보고합니다.

## 준비물

- **Notion MCP**: [mcp-setup](../mcp-setup/README.md)으로 켭니다. 꺼져 있으면 추적이 보류됐다고 알리고 본업은 계속합니다.
- **Notion 권한**: TaskBoard와 Daily Scrum DB에 쓸 수 있는 계정으로 연결돼 있어야 합니다.

## 마일스톤 연결

연결은 선택이며 기본은 비워 둡니다. 아래 세 가지가 모두 확인될 때만 연결합니다.

- 업무 내용이 마일스톤 범위와 구체적으로 일치합니다.
- 마일스톤의 담당자나 참여자에 내가 들어 있습니다.
- 마일스톤이 아직 완료되지 않았습니다.

## Task 기억하기

[scripts/task_state.py](scripts/task_state.py)가 진행 중인 Task URL을 워크트리의 Git 디렉터리에 기억합니다. 추적되는 파일은 바뀌지 않습니다. 새 세션을 열면 훅이 이 URL을 재개 후보로 알려 줍니다.

```text
python3 scripts/task_state.py show                 # 기억된 Task URL 보기
python3 scripts/task_state.py remember <Task-URL>  # 기억하기
python3 scripts/task_state.py clear <Task-URL>     # 완료 후 해제하기
```

전체 절차는 [SKILL.md](SKILL.md)에 있습니다.
