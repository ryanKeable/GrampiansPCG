#!/usr/bin/env node
/**
 * PreToolUse guard: no direct file writes to Unreal binary assets (.uasset .umap .ubulk .uexp); use the unreal MCP.
 * Matcher Edit|Write|NotebookEdit|Bash. Bash is best effort: a write verb or redirect plus a guarded token. Reads pass.
 * Fails open (exit 0) on any error.
 */
const fs = require('fs');
const EXT = 'uasset|umap|ubulk|uexp';
const MSG = '[asset-guard] Unreal binary assets cannot be edited as files. Edit assets through the unreal MCP (mcp__unreal__call_tool), not files.';

function main() {
  let j; try { j = JSON.parse(fs.readFileSync(0, 'utf8')); } catch { return; }
  const tool = j.tool_name, ti = j.tool_input || {};
  let hit = false;
  if (/^(Edit|Write|NotebookEdit)$/.test(tool)) hit = new RegExp('\\.(' + EXT + ')$', 'i').test(String(ti.file_path || ti.notebook_path || '').trim());
  else if (tool === 'Bash') hit = bashWrites(String(ti.command || ''));
  if (hit) console.log(JSON.stringify({ hookSpecificOutput: { hookEventName: 'PreToolUse', permissionDecision: 'deny', permissionDecisionReason: MSG } }));
}

// shortcut: regex heuristic, misses indirect writes (variables, scripts); upgrade if agents route around it.
function bashWrites(cmd) {
  const tok = '[^\\s"\'<>|;&(),=]+\\.(?:' + EXT + ')(?![\\w.])';
  if (!new RegExp(tok, 'i').test(cmd)) return false;
  if (new RegExp('>>?\\s*["\']?' + tok, 'i').test(cmd)) return true;
  const verb = /\b(tee|cp|mv|rm|sed\s+(-\w*\s+)*-\w*i|perl\s+-\w*i|truncate|install|dd|copy|move|del|erase|ren|rename|Set-Content|Add-Content|Out-File|Remove-Item|Move-Item|Copy-Item|New-Item|Rename-Item)\b|\bwriteFile|\.write\(|\[IO\.File\]::Write/i;
  return verb.test(cmd);
}

try { main(); } catch { /* fail open */ }
process.exit(0);
