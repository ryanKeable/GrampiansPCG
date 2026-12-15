#!/usr/bin/env node
/**
 * PreToolUse hook (matcher mcp__unreal__call_tool): copy Unreal assets to Backup/snapshots/<timestamp>/ before a
 * write-mode MCP call. NEVER denies, FAILS OPEN (exit 0, no output) on any error.
 * Idea credit: klavdiy-core/asset-seatbelt (MIT, https://github.com/klavdiy-core/asset-seatbelt). Reimplemented in
 * Node. Differences: no shell-command handling (asset-guard.cjs covers file writes), no ask-prompt on big projects
 * (we never block), no git-state targets, plain file copies with no manifest/sha.
 *
 * Read-only vs write heuristic (AIAccessMode is only a client hint, so it is NOT trusted):
 *  - Collect tool-name strings: values of keys tool|tool_name|toolName|function|method|name (not toolset) anywhere in tool_input, split into
 *    words (PascalCase / snake / dots). Tool arguments' own free text is not used.
 *  - READ-ONLY (skip, no snapshot) only if at least one name was found AND every name's FIRST word is a read verb
 *    (get list describe find search query read is has discover count view) AND no name contains a write word.
 *  - Anything else, incl. no name found or unknown verbs (Run, Execute, Spawn...), is treated as WRITE -> snapshot.
 *
 * Targets: every /Game/... (or /<Plugin>/...) path string in tool_input maps to Content/...(.uasset|.umap) (a folder
 * maps to all files under it). If none resolve to existing files, fall back to every Content/ file modified since the
 * newest existing snapshot (all of Content/ on the first snapshot). Plugin mounts are not resolved (shortcut).
 * Project root: $CLAUDE_PROJECT_DIR, else payload cwd. Deletes snapshots older than KEEP_DAYS.
 */
const fs = require('fs'), path = require('path');
const KEEP_DAYS = 7;   // prune by age, not count: a busy session must not prune its own pre-session snapshot
const READ = new Set('get list describe find search query read is has discover count view'.split(' '));
const WRITE = new Set('add remove delete set create update save spawn execute run connect disconnect apply import move rename duplicate reposition draw reset clear modify edit write replace'.split(' '));

const words = s => s.replace(/([a-z0-9])([A-Z])/g, '$1 $2').split(/[^A-Za-z0-9]+/).filter(Boolean).map(w => w.toLowerCase());

function names(x, out = [], key = '') {
  if (typeof x === 'string') { if (/^(tool|tool_?name|function|method|name)$/i.test(key) && x.length < 120) out.push(x); }
  else if (Array.isArray(x)) x.forEach(v => names(v, out, key));
  else if (x && typeof x === 'object') for (const k of Object.keys(x)) names(x[k], out, k);
  return out;
}
function strings(x, out = []) {
  if (typeof x === 'string') out.push(x);
  else if (Array.isArray(x)) x.forEach(v => strings(v, out));
  else if (x && typeof x === 'object') Object.values(x).forEach(v => strings(v, out));
  return out;
}
function isReadOnly(ti) {
  const n = names(ti).map(words).filter(w => w.length);
  return n.length > 0 && n.every(w => READ.has(w[0]) && !w.some(x => WRITE.has(x)));
}
function walk(p, out = []) {
  let st; try { st = fs.statSync(p); } catch { return out; }
  if (st.isFile()) out.push(p);
  else if (st.isDirectory()) for (const f of fs.readdirSync(p)) walk(path.join(p, f), out);
  return out;
}
function targets(root, ti) {
  const content = path.join(root, 'Content'), found = new Set();
  for (const s of strings(ti)) for (const m of s.matchAll(/\/Game\/[^\s"',;)\]]*/g)) {
    const rel = m[0].replace(/^\/Game\/?/, '').replace(/\.[^/]*$/, '').replace(/\/$/, '');
    const base = path.join(content, rel);
    if (path.relative(content, base).startsWith('..')) continue;
    for (const f of [base + '.uasset', base + '.umap']) if (fs.existsSync(f)) found.add(f);
    if (rel === '' || (fs.existsSync(base) && fs.statSync(base).isDirectory())) walk(base).forEach(f => found.add(f));
  }
  if (found.size) return [...found];
  const snaps = path.join(root, 'Backup', 'snapshots');
  const since = fs.existsSync(snaps) ? Math.max(0, ...fs.readdirSync(snaps).map(d => fs.statSync(path.join(snaps, d)).mtimeMs)) : 0;
  return walk(content).filter(f => fs.statSync(f).mtimeMs > since);
}
function main() {
  const j = JSON.parse(fs.readFileSync(0, 'utf8'));
  if (j.tool_name !== 'mcp__unreal__call_tool') return;
  const ti = j.tool_input || {};
  if (isReadOnly(ti)) return;
  const root = process.env.CLAUDE_PROJECT_DIR || j.cwd;
  const files = targets(root, ti);
  if (!files.length) return;
  const d = new Date(), p = n => String(n).padStart(2, '0');
  const stamp = `${d.getFullYear()}${p(d.getMonth() + 1)}${p(d.getDate())}-${p(d.getHours())}${p(d.getMinutes())}${p(d.getSeconds())}-${String(d.getMilliseconds()).padStart(3, '0')}`;
  const dest = path.join(root, 'Backup', 'snapshots', stamp);
  for (const f of files) {
    const to = path.join(dest, path.relative(root, f));
    fs.mkdirSync(path.dirname(to), { recursive: true });
    fs.copyFileSync(f, to);
  }
  const all = path.join(root, 'Backup', 'snapshots');
  const cut = Date.now() - KEEP_DAYS * 864e5;
  for (const old of fs.readdirSync(all)) if (old !== stamp && fs.statSync(path.join(all, old)).mtimeMs < cut) fs.rmSync(path.join(all, old), { recursive: true, force: true });
}
try { main(); } catch { /* fail open */ }
process.exit(0);
