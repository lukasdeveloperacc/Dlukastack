# Omni One-Taker

요청 하나를 현재 세션이 끝까지 책임집니다. 메인은 간단한 수정을 직접 처리하고, 큰 구현은 같은 세션의 전문 에이전트에게 맡겨 결과를 통합하고 검증합니다.

## 이럴 때 씁니다

- 조사, 운영 작업, 코드 변경, 리뷰를 끝까지 맡기고 싶을 때
- 일이 UI, API, 문서처럼 여러 영역에 걸쳐 나눠 진행해야 할 때

스킬 자체에 대한 질문에는 쓰이지 않습니다.

## 사용법

```text
$omni-one-taker 결제 실패 버그 고쳐줘              # Codex
/dlukastack:omni-one-taker 결제 실패 버그 고쳐줘   # Claude Code
```

버그 수정이나 기능 구현은 짧게 요청해도 됩니다. 예를 들어 주문 목록에 표시된 항목을 CSV로 받기로 한 대화에서 “CSV 다운로드 구현해줘”라고 하면, Omni는 “주문 목록에서 다운로드한 CSV의 행이 화면에 표시된 주문과 일치하는지 확인하겠습니다”라고 목표를 잡고 진행합니다. 대상이나 기대 동작을 맥락에서 정할 수 있을 때는 다시 묻지 않습니다.

기능 구현·버그 수정·리팩터링은 구현 전에 저장소의 문서 규칙에 맞춰 범위, 관련 설계, 완료 기준을 기록합니다. 마무리할 때 같은 문서를 다시 읽고 기준별 실제 결과와 근거를 남깁니다. 문서 체계가 없는 저장소에서는 작업 메모를 사용합니다. [요구사항 기록 절차](SKILL.md#record-requirements-before-implementation)

프로젝트 문서를 관리하는 원격 저장소에서는 [완료 전 문서 정합성 검사](SKILL.md#check-evidence-and-finish)가 필수입니다. 최종 변경분을 기준으로 처음에 링크하지 않은 명세·예시·가이드와 별도 문서 저장소까지 확인합니다. 검증한 동작과 문서 간 차이, 문서끼리의 모순, 필수 내용 누락을 바로잡고 근거를 남깁니다. 필수 불일치가 남거나 필요한 문서를 확인할 수 없으면 완료를 보류합니다.

요청 종류에 따라 끝나는 지점이 다릅니다.

| 요청 | 끝나는 지점 |
| --- | --- |
| 조사, 조언 | 결론과 근거, 남은 불확실성을 보고 |
| 기존 운영 작업 실행 | 실행한 뒤 결과를 확인 |
| 변경 | 영향받는 호출부를 확인하고 통합 결과를 검증 |
| 리뷰 | 요청 범위에 대한 근거 있는 지적을 보고 |

원인만 물으면 진단으로 끝냅니다. 커밋, 푸시, 배포, 공유 설정 변경은 따로 허락받은 경우에만 합니다.

## 전문 에이전트

코드를 바꾸기 전에 [구현 담당자](SKILL.md#delegate-a-bounded-result)를 정합니다. UI 한 영역이라도 구현 분량이 크면 전문 에이전트에게 맡깁니다. 파일 하나는 한 에이전트만 수정합니다. 진행 중 요구사항이 바뀌면 메인이 [기존 담당자에게 변경 범위와 확인 기준을 전달](references/team-contract.md#changes-during-implementation)합니다.

| 일 | Claude Code | Codex |
| --- | --- | --- |
| 기획 | `dlukastack:basic-planner` | `basic_planner` |
| UI | `dlukastack:basic-frontend` | `basic_frontend` |
| API, 데이터 | `dlukastack:basic-backend` | `basic_backend` |
| 문서 | `dlukastack:basic-docs` | `basic_docs` |
| 리뷰 | `dlukastack:basic-reviewer` | `basic_reviewer` |
| 리뷰 전 주석 점검 | `dlukastack:comment-lokas` | `comment_lokas` |

에이전트가 보이지 않으면 플러그인을 install 또는 reload한 뒤 새 세션을 엽니다.

## 플레이북

| 상황 | 따르는 문서 |
| --- | --- |
| Slack에 올라온 GlitchTip 오류 | [playbooks/incident-triage.md](playbooks/incident-triage.md) |
| 고장 난 동작을 고쳐 달라는 요청 | [playbooks/bug-fix.md](playbooks/bug-fix.md) |
| “에이전트가 자꾸 생성 파일을 직접 고쳐. 재발을 막아줘” | [반복 실수 방지](playbooks/recurring-mistakes.md)에서 Office 회고와 저장소 이력을 대조하고 번들 `correct`로 예방책 검증 |
| 파일·사이트의 동작 분석, 설치된 Mac 앱을 웹 개발에 참고 | [개발 참고 자료 분석](playbooks/reference-analysis.md) |
| 새 기능 구현, 제품 규칙 변경, 화면 디자인 개편 | [기능 구현](playbooks/feature.md)에서 바뀌는 동작과 관련된 과거 결함을 회귀 테스트에 반영 |
| 코드 구현 후 리뷰할 변경본을 확정할 때 | [리뷰 전 점검](playbooks/pre-review.md)에서 독립 스킬 `no-comments` 호출 |
| 기능 구현·버그 수정의 검증 | [verification](../verification/SKILL.md)으로 필수 사례의 기대값을 구현 전에 정합니다. HTML 진행판에서는 [필수 검증 TODO](references/progress-example.md#required-verification)에 통과 결과·관찰값·근거가 있어야 완료할 수 있습니다. |
| 사건 순서나 시작 상태에 따라 결과가 갈리는 변경 | [statechart](../statechart/SKILL.md)에서 검토한 경로에 실제 캡처·녹화 또는 실행 출력과 재현 순서를 연결합니다. 코드 변경을 Unpack으로 설명할 때 같은 경로와 근거를 보여줍니다. |
| 요청한 작업의 완료 기준과 필수 검증을 충족 | [완료 보고](playbooks/completed-work.md)에서 Unpack으로 변경 전후나 최종 결과와 근거를 보여줍니다. 결과 요약 아래에 검증한 파일의 절대경로를 제공합니다. 기본 형식은 인터랙티브 HTML이며 PR 생성이나 쇼츠 요청에는 MP4와 HTML 플레이어를 제공합니다. 채팅만 요청하면 채팅으로 요약합니다. |

출처가 불분명한 Slack 알림은 [slack-issue-alert](../slack-issue-alert/README.md)로 시작합니다. Slack 맥락 없는 GlitchTip 이슈는 [glitchtip-issue](../glitchtip-issue/README.md)로 바로 갑니다.

## 독립 리뷰

다음 변경은 크기와 무관하게 독립 리뷰를 거칩니다.

- 권한 경계 변경
- 데이터 마이그레이션
- 여러 호출부가 공유하는 계약 변경

리뷰 중에는 대상 내용을 수정하지 않습니다. 세 번 돌려도 수렴하지 않으면 수정을 멈추고 남은 지적과 대안을 보고합니다.

## 진행 기록

| 기록처 | 언제 쓰이나 |
| --- | --- |
| Office | [mcp-setup](../mcp-setup/README.md)으로 office MCP를 켜 둔 경우. 화면은 http://127.0.0.1:4780 입니다 |
| HTML | Office가 없거나 꺼져 있는 경우. [scripts/progress.py](scripts/progress.py)가 HTML 한 장을 만들고 갱신합니다 |
| Notion | 이번 작업에 요청한 보드나 프로젝트의 상시 추적 대상으로 지정한 개인·팀 보드에 목표, 완료 기준, 실제 TODO별 체크 상태와 검증 결과를 기록합니다. TheGame으로 확인된 업무는 기존 회사 Task와 Daily를 이어 씁니다. [Task Board 작성·동기화](references/notion-tracking.md) |

## 파일 구성

| 파일 | 내용 |
| --- | --- |
| [SKILL.md](SKILL.md) | 다음 행동 고르기, 위임, 검증 기준 |
| [playbooks/incident-triage.md](playbooks/incident-triage.md) | Slack에서 발견한 GlitchTip 오류의 조사와 해결 |
| [playbooks/bug-fix.md](playbooks/bug-fix.md) | 버그 재현, 수정, 확인 |
| [playbooks/feature.md](playbooks/feature.md) | 기준 문서에서 완료 조건을 정하고 화면·API의 실제 동작 확인 |
| [references/reporting.md](references/reporting.md) | 진행 기록 규칙과 Office, HTML 선택 기준 |
| [references/office-operations.md](references/office-operations.md) | Office 연결과 표시 문제 점검 |
| [references/progress-example.md](references/progress-example.md) | HTML 진행 기록 예시 |
| [references/team-contract.md](references/team-contract.md) | 메인 세션과 전문 에이전트의 역할 규칙 |
| [references/briefs.md](references/briefs.md) | 에이전트에게 일을 맡길 때 쓰는 지시문 틀 |
| [references/notion-tracking.md](references/notion-tracking.md) | Notion Task 기록 방법 |
| [scripts/progress.py](scripts/progress.py) | HTML 진행 기록 생성과 갱신 |
| [scripts/notion_todos.py](scripts/notion_todos.py) | Office 또는 HTML에 저장된 실제 TODO를 읽어 Notion 체크리스트로 변환 |
| [assets/progress-template.html](assets/progress-template.html) | HTML 진행 기록의 틀 |
