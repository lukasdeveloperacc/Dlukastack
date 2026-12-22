import { spawnSync } from 'node:child_process';
import { randomUUID } from 'node:crypto';
import { existsSync, readFileSync, renameSync, rmSync, statSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';
import { join, resolve } from 'node:path';

const config = resolve(process.env.CLAUDE_CONFIG_DIR || join(homedir(), '.claude'));
const registry = join(config, 'plugins', 'installed_plugins.json');
const version = '5.26.0';
const plugin = join(config, 'plugins', 'cache', 'omc', 'oh-my-claudecode', version);
const hook = join(plugin, 'hooks', 'jev-compaction.mjs');
const invalidProbe = "  if (typeof $.model?.complete !== 'function') return fail('no_model_api');\n";

function validate() {
  const result = spawnSync('claude', ['plugin', 'validate', plugin], { encoding: 'utf8' });
  if (result.error) throw result.error;
  return { ok: result.status === 0, output: result.stdout + result.stderr };
}

function replaceHook(source, mode) {
  const temporary = `${hook}.${randomUUID()}.tmp`;
  try {
    writeFileSync(temporary, source, { mode, flag: 'wx' });
    renameSync(temporary, hook);
  } finally {
    rmSync(temporary, { force: true });
  }
}

function repair() {
  if (!existsSync(registry)) return;
  const installed = JSON.parse(readFileSync(registry, 'utf8'));
  const entry = installed.plugins?.['oh-my-claudecode@omc']?.find(item => item.scope === 'user');
  if (entry?.version !== version || resolve(entry.installPath) !== plugin) return;
  const original = readFileSync(hook, 'utf8');
  if (!original.includes(invalidProbe)) return;

  // Remove when OMC ships a corrected release. The direct model call already handles rejection.
  const before = validate();
  if (before.ok || !before.output.includes('$.model is used as a value')) return;
  const mode = statSync(hook).mode;
  replaceHook(original.replace(invalidProbe, ''), mode);
  try {
    const after = validate();
    if (!after.ok) throw new Error(after.output);
  } catch (error) {
    replaceHook(original, mode);
    throw error;
  }
  console.log(`Repaired and validated OMC ${version} compaction hook: ${hook}`);
}

repair();
