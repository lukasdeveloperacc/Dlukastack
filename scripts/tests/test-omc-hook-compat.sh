#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
SANDBOX="$(mktemp -d)"
trap 'rm -rf "$SANDBOX"' EXIT
export CLAUDE_CONFIG_DIR="$SANDBOX/claude"
export PATH="$SANDBOX/bin:$PATH"
PLUGIN="$CLAUDE_CONFIG_DIR/plugins/cache/omc/oh-my-claudecode/5.26.0"
HOOK="$PLUGIN/hooks/jev-compaction.mjs"
REGISTRY="$CLAUDE_CONFIG_DIR/plugins/installed_plugins.json"
mkdir -p "$PLUGIN/hooks" "$SANDBOX/bin"
cat > "$SANDBOX/original" <<'SOURCE'
async function checkpointRun($, e, cfg, record, decision) {
  if (typeof $.model?.complete !== 'function') return fail('no_model_api');
  return $.model.complete({});
}
SOURCE
sed '/no_model_api/d' "$SANDBOX/original" > "$SANDBOX/expected"
cp "$SANDBOX/original" "$HOOK"
jq -n --arg plugin "$PLUGIN" '{plugins:{"oh-my-claudecode@omc":[{scope:"user",version:"5.26.0",installPath:$plugin}]}}' > "$REGISTRY"
cat > "$SANDBOX/bin/claude" <<'STUB'
#!/usr/bin/env bash
set -euo pipefail
[[ "$1 $2" == 'plugin validate' ]]
if [[ "${ACCEPT_ORIGINAL:-0}" == 1 ]]; then exit 0; fi
if grep -Fq 'no_model_api' "$3/hooks/jev-compaction.mjs"; then
  echo '$.model is used as a value'
  exit 1
fi
[[ "${REJECT_REPAIR:-0}" == 0 ]]
STUB
chmod +x "$SANDBOX/bin/claude"

repair() { node "$ROOT_DIR/scripts/omc-hook-compat.mjs"; }
repair
cmp "$HOOK" "$SANDBOX/expected"
repair
cmp "$HOOK" "$SANDBOX/expected"

cp "$SANDBOX/original" "$HOOK"
ACCEPT_ORIGINAL=1 repair
cmp "$HOOK" "$SANDBOX/original"
if REJECT_REPAIR=1 repair > "$SANDBOX/rejected.log" 2>&1; then
  echo 'Expected validation failure' >&2
  exit 1
fi
cmp "$HOOK" "$SANDBOX/original"

jq '.plugins["oh-my-claudecode@omc"][0].version = "5.27.0"' "$REGISTRY" > "$SANDBOX/new-registry"
mv "$SANDBOX/new-registry" "$REGISTRY"
repair
cmp "$HOOK" "$SANDBOX/original"
echo 'ok'
