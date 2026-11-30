# Omni One-Taker

[Omni One-Taker](SKILL.md)는 조사·운영·변경·리뷰 요청 하나를 현재 세션이 끝까지 책임지고 처리합니다. 필요하면 전문 에이전트(기획, UI, API/데이터, 문서, 리뷰)에게 범위를 나눠 맡기고, 근거를 확인한 뒤 마무리합니다.

Codex에서 `$omni-one-taker 결제 실패 버그 고쳐줘`처럼 요청하세요. Claude Code에서는 `/dlukastack:omni-one-taker`로 호출합니다.

- Slack으로 들어온 GlitchTip 장애는 [incident-triage](playbooks/incident-triage.md), 버그 수정은 [bug-fix](playbooks/bug-fix.md) 플레이북을 따릅니다.
- 진행 상황은 Office(TaskReporter) 또는 HTML로 기록합니다. Office를 쓰려면 `mcp-setup`으로 office MCP를 켭니다. 기록 규칙은 [reporting.md](references/reporting.md)에 있습니다.
- 전문 에이전트가 보이지 않으면 플러그인을 install/reload한 뒤 새 세션을 엽니다.
