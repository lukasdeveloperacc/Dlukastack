# Slack Issue Alert

[Slack Issue Alert](SKILL.md)는 회사 Slack Issue 채널의 장애·오류 알림이나 제보 스레드에서 대상 사건을 특정하고, 원인·영향·기존 조치를 확인해 요청한 범위(조사 → 수정 → PR)까지 처리합니다.

Slack 메시지 링크와 함께 Codex에서 `$slack-issue-alert 이 알림 원인 봐줘`라고 물어보세요. Claude Code에서는 `/dlukastack:slack-issue-alert`로 호출합니다.

- GlitchTip 이벤트와 당시 코드 대조에는 [glitchtip-issue](../glitchtip-issue/README.md)를 함께 사용합니다. Slack 맥락 없이 GlitchTip 이슈만 받았다면 처음부터 그 스킬을 씁니다.
- Slack 게시, PR 생성, 배포, 운영 작업 재실행은 요청받았을 때만 합니다.
