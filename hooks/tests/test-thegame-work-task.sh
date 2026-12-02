#!/usr/bin/env bash
set -eu
plugin=$(cd "$(dirname "$0")/../.." && pwd)
helper="$plugin/skills/thegame-work-task/scripts/task_state.py"
command=$(python3 -c 'import json,sys; print(next(h["command"] for group in json.load(open(sys.argv[1]))["hooks"]["SessionStart"] for h in group["hooks"] if "task_state.py" in h["command"]))' "$plugin/hooks/hooks.json")
intake=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["hooks"]["UserPromptSubmit"][0]["hooks"][0]["command"])' "$plugin/hooks/hooks.json")
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
task() { python3 "$helper" "$@"; }
hook() {
  python3 -c 'import json,sys;print(json.dumps({"cwd":sys.argv[1]}))' "$1" | bash -c "$command"
}
export PLUGIN_ROOT="$plugin"
unset CLAUDE_PLUGIN_ROOT DLUKASTACK_THEGAME_INTAKE
[[ -z "$(hook "$tmp")" ]]
git init -q repo
cd repo
git -c user.email=test@example.test -c user.name=test commit --allow-empty -qm initial
git worktree add -q --detach ../other
url=https://www.notion.so/11223344556677889900aabbccddeeff
other=https://www.notion.so/11223344556677889900aabbccddeeee
[[ -z "$(task show)" ]]
task remember 'https://app.notion.com/p/My-Task-11223344556677889900aabbccddeeff?source=copy_link'
task remember "$url"
[[ "$(task show)" = "$url" ]]
if task remember "$other" || task clear "$other"; then exit 1; fi
mkdir child
cd child
[[ "$(task show)" = "$url" ]]
for host in codex claude; do
  if [[ "$host" = claude ]]; then unset PLUGIN_ROOT; export CLAUDE_PLUGIN_ROOT="$plugin"; fi
  bash -c "$intake" | python3 -c '
import json, sys
h = json.load(sys.stdin)["hookSpecificOutput"]
assert h["hookEventName"] == "UserPromptSubmit"
context = h["additionalContext"]
assert "thegame-work-task를 호출" in context
assert "소속이 정해지지 않은 새 작업도 바로 진행" in context
assert "사용자가 지정한 다른 Notion Task Board" in context
assert "이번 작업을 TheGame 업무로 기록할까요" not in context
assert "카드 멘션 체크박스 한 줄" in context
'
  hook "$PWD" | python3 -c '
import json, sys
h = json.load(sys.stdin)["hookSpecificOutput"]
assert h["hookEventName"] == "SessionStart"
context = h["additionalContext"]
assert sys.argv[1] in context and "thegame-work-task" in context
assert "이 Task의 재개나 마감을 요청한 경우에만" in context
assert "새 작업은 현재 요청에 확인된 소속" in context
assert "이번 작업을 TheGame 업무로 기록할까요" not in context
' "$url"
  [[ "$(DLUKASTACK_THEGAME_INTAKE=0 hook "$PWD")" = "$(hook "$PWD")" ]]
  for cwd in "$tmp" "$tmp/other" "$PWD"; do
    expected_url=""
    if [[ "$cwd" = "$PWD" ]]; then expected_url="$url"; fi
    DLUKASTACK_THEGAME_INTAKE=1 hook "$cwd" | python3 -c '
import json, sys
h = json.load(sys.stdin)["hookSpecificOutput"]
assert h["hookEventName"] == "SessionStart"
context = h["additionalContext"]
assert "이번 작업을 TheGame 업무로 기록할까요?" in context
assert "소속이 정해지지 않은 새 구현·수정·조사 요청만" in context
assert "답을 기다리세요" in context
assert "기존 업무의 재개·조회·마감에는 질문을 생략" in context
assert ("TheGame 업무 재개 후보" in context) == bool(sys.argv[1])
assert sys.argv[1] in context
' "$expected_url"
  done
done
[[ -z "$(hook "$tmp/other")" ]]
[[ -z "$(git status --porcelain)" ]]
task clear "$url"
task clear "$url"
[[ -z "$(hook "$PWD")" ]]
if task remember 'https://example.org/11223344556677889900aabbccddeeff'; then exit 1; fi
echo "thegame-work-task tests passed"
