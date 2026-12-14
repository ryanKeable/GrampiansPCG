#!/usr/bin/env node
/**
 * PreToolUse hook (matcher mcp__unreal__call_tool): denies an Unreal MCP call until this session has opened a note
 * in Resources/Docs/Research/ (any tool call whose input names a .md file there: Read, Grep, Bash cat...).
 * Why: on 2026-12-14 the Mesh Terrain play-mode fault took ~6 tries; the answer was already in a research note that
 * was read only after the author asked. FAILS OPEN (exit 0) on any error or missing transcript.
 */
const fs = require('fs');

const NOTE = /Resources[\\/]+Docs[\\/]+Research[\\/]+[^"*?<>|\n]+?\.md/i;
const MESSAGE = 'Before driving the editor, open the research note for this topic: list Resources/Docs/Research/ and '
  + 'read the matching note (e.g. m02-research-phase-2026-11-11--pcg-meshterrain-engine.md for Mesh Terrain), then '
  + 'retry. If none covers it, read the closest and tell the author no note covers this.';

function openedNote(transcript) {
  for (const line of transcript.split('\n')) {
    if (!line.includes('Research') || !line.includes('tool_use')) continue;
    let entry;
    try { entry = JSON.parse(line); } catch { continue; }
    const content = entry && entry.message && entry.message.content;
    if (!Array.isArray(content)) continue;
    for (const c of content) if (c && c.type === 'tool_use' && NOTE.test(JSON.stringify(c.input || {}))) return true;
  }
  return false;
}

try {
  const payload = JSON.parse(fs.readFileSync(0, 'utf8'));
  if (payload.tool_name !== 'mcp__unreal__call_tool' || !payload.transcript_path) process.exit(0);
  if (openedNote(fs.readFileSync(payload.transcript_path, 'utf8'))) process.exit(0);
  process.stderr.write(MESSAGE);
  process.exit(2);
} catch {
  process.exit(0);
}
