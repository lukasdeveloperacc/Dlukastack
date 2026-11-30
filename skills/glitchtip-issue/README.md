# GlitchTip Issue

[GlitchTip Issue](SKILL.md)는 GlitchTip 이슈·이벤트를 사건 당시 release 코드와 로그로 추적해 원인을 **확정 / 추정 / 미검증**으로 구분해 보고하고, 요청한 범위(조사 → 수정 → PR)까지만 처리합니다.

이슈 번호나 URL과 함께 Codex에서 `$glitchtip-issue #299 원인 봐줘`라고 물어보세요. Claude Code에서는 `/dlukastack:glitchtip-issue`로 호출합니다.

- 조회에는 glitchtip MCP가 필요합니다. 꺼져 있으면 `mcp-setup`으로 켭니다. 연결이 끊기면 [포트포워딩 복구](references/port-forward.md)를 따릅니다.
- [projects.md](references/projects.md)의 값은 `glitchtip.thegame-sam.com` 인스턴스 전용입니다. Loki 교차 확인은 [loki.md](references/loki.md)를 봅니다.
- Slack 알림에서 시작한 사건은 [slack-issue-alert](../slack-issue-alert/README.md)를 사용합니다.
