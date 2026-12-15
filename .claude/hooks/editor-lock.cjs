#!/usr/bin/env node
/**
 * PreToolUse hook (matcher mcp__unreal__call_tool): one session drives the editor at a time. Each call records
 * {session_id, time} in Saved/claude-editor-lock.json; a call from another session is refused while that record is
 * under HOLD_MIN minutes old. Why: on 2026-12-14 a second session saved a patch into the level another session was
 * measuring, and the editor ran out of memory. FAILS OPEN (exit 0) on any error.
 */
const fs = require('fs'), path = require('path');

const HOLD_MIN = 30;

try {
  const payload = JSON.parse(fs.readFileSync(0, 'utf8'));
  if (payload.tool_name !== 'mcp__unreal__call_tool' || !payload.session_id) process.exit(0);
  const root = process.env.CLAUDE_PROJECT_DIR || payload.cwd;
  const lock = path.join(root, 'Saved', 'claude-editor-lock.json');
  const now = Date.now();
  let held = null;
  try { held = JSON.parse(fs.readFileSync(lock, 'utf8')); } catch { /* no lock yet */ }
  const ageMin = held ? (now - held.time) / 60000 : Infinity;
  if (held && held.session_id !== payload.session_id && ageMin < HOLD_MIN) {
    process.stderr.write(`Session ${held.session_id} used the editor ${Math.floor(ageMin)} min ago, so it holds the `
      + `editor for ${Math.ceil(HOLD_MIN - ageMin)} more min. Ask the author whether that session is finished; if it `
      + `is, delete ${lock} and retry.`);
    process.exit(2);
  }
  fs.mkdirSync(path.dirname(lock), { recursive: true });
  fs.writeFileSync(lock, JSON.stringify({ session_id: payload.session_id, time: now }));
  process.exit(0);
} catch {
  process.exit(0);
}
