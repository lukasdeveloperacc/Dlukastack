# MCP Setup

[MCP Setup](SKILL.md)은 dlukastack이 제공하는 MCP 서버(notion, glitchtip, radar, gcloud, office, codegraph 등)의 on/off 목록을 보여주고 필요한 것만 켜고 끕니다. 이 서버들은 기본으로 꺼져 있어 `/mcp` 목록에 보이지 않는 것이 정상입니다.

Codex에서 `$mcp-setup notion MCP 켜줘`라고 요청하세요. Claude Code에서는 `/dlukastack:mcp-setup`으로 호출합니다.

- 실제 작업은 [scripts/mcp.sh](scripts/mcp.sh)가 합니다: `mcp.sh <claude|codex> list | enable <server...> | disable [server...]`. 설정은 도구마다 따로 저장됩니다.
- 켠 뒤에는 Claude는 `/mcp`에서 다시 연결하고, Codex는 새 세션을 엽니다.
- 서버별 용도와 켠 뒤 필요한 준비(인증, 환경변수, docker 등)는 [SKILL.md](SKILL.md)에 있습니다.
