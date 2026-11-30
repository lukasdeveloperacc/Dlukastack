# GlitchTip Issue

GlitchTip 이슈 하나를 받아 원인을 찾고, 요청한 만큼만 처리합니다. 결론은 **확정 / 추정 / 미검증**으로 나눠 보고합니다.

## 이럴 때 씁니다

- GlitchTip 이슈 번호나 URL을 받았을 때 (`#299`, `glitchtip.thegame-sam.com/thegame/issues/297`)
- GlitchTip 이벤트 JSON을 가지고 있을 때
- GlitchTip 이벤트를 Loki 로그와 맞춰 보고 싶을 때

Slack 알림에서 시작한 사건이라면 [slack-issue-alert](../slack-issue-alert/README.md)로 시작합니다.

## 사용법

```text
$glitchtip-issue #299 원인 봐줘              # Codex
/dlukastack:glitchtip-issue #299 원인 봐줘   # Claude Code
```

요청하는 말에 따라 멈추는 지점이 달라집니다.

| 이렇게 요청하면 | 여기까지 합니다 |
| --- | --- |
| "원인 봐줘", "조사해줘" | 원인 보고와 다음 선택지 제시. 코드는 건드리지 않습니다 |
| "해결해줘", "고쳐줘" | 로컬 수정과 테스트. PR은 요청했거나 이미 허락한 경우에만 올립니다 |
| "PR 올려줘" | PR 생성과 CI 결과 확인 |

GlitchTip 이슈 상태(resolve, ignore)도 요청했을 때만 바꿉니다.

## 준비물

- **glitchtip MCP**: 기본으로 꺼져 있어 [mcp-setup](../mcp-setup/README.md)으로 켭니다. 셸에 `GLITCHTIP_MCP_TOKEN`이 있어야 하고, 현재 kube context로 클러스터에 접근할 수 있어야 합니다.
- **사건 당시 코드**: 이벤트의 release 커밋을 읽을 수 있는 저장소에서 실행합니다.
- MCP를 쓸 수 없으면 GlitchTip 화면이나 직접 준 이벤트 JSON으로 진행합니다.

## 조사 순서

1. **대상 고정**: 이슈와 대상 이벤트의 ID, 시각, 환경, release, request_id를 정리합니다. 시각이나 request_id가 다른 이벤트는 한 사건으로 섞지 않습니다.
2. **순서 재구성**: breadcrumb으로 외부 호출을 시간순으로 다시 그립니다.
3. **당시 코드 추적**: 현재 작업 트리가 아니라 이벤트 release 커밋의 코드를 읽습니다.
4. **이슈 간 비교**: 마지막 성공, 앱이 던진 오류, 입증된 원인, 데이터 상태를 칸을 나눠 비교합니다.
5. **원인 층 구분**: 확정할 수 없으면 실패 트리거, 앱 결함, 외부 원인(미검증)으로 나눠 적습니다.
6. **수정과 PR**: 요청한 경우에만 합니다. 깨끗한 base에서 시작하고 분기별 테스트를 붙입니다.

## 돌려받는 것

이슈별 비교 표, 증거 경계(확정 / 추정 / 미검증), 원인 층, 조치 또는 다음 선택지, 실제로 실행한 조회 기록을 담은 보고입니다.

## 파일 구성

| 파일 | 내용 |
| --- | --- |
| [SKILL.md](SKILL.md) | 전체 절차와 보고 형식 |
| [references/projects.md](references/projects.md) | 인스턴스, 조직, 프로젝트별 값. `glitchtip.thegame-sam.com` 전용입니다 |
| [references/loki.md](references/loki.md) | Loki로 이벤트를 교차 확인하는 방법 |
| [references/port-forward.md](references/port-forward.md) | GlitchTip MCP와 Loki 연결이 끊겼을 때 복구하는 방법 |
