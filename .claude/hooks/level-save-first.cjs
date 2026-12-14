#!/usr/bin/env node
/**
 * PreToolUse hook (matcher mcp__unreal__call_tool): denies loading a level that this session duplicated and has not
 * saved since. Why: on 2026-12-14 loading an unsaved in-memory copy of a level crashed the editor ("Old world ... not
 * cleaned up by garbage collection").
 * Reads AssetTools.duplicate (new_path), AssetTools.save_assets (asset_paths; empty = save all) and
 * SceneTools.load_level (level_path), called directly or inside an execute_tool_script (paths given as literals).
 * A script is taken to run duplicate, then save, then load. FAILS OPEN (exit 0) on any error.
 */
const fs = require('fs');

const ALL = '*';
const norm = p => String(p).replace(/\.[^/]*$/, '').replace(/\/$/, '');
const literals = (script, key) => [...script.matchAll(new RegExp(key + `['"]?\\s*[=:]\\s*['"]([^'"]+)['"]`, 'g'))]
  .map(m => norm(m[1]));

function events(input) {
  const tool = input && input.tool_name, args = (input && input.arguments) || {};
  if (tool === 'duplicate') return { dup: [norm(args.new_path)], save: [], load: [] };
  if (tool === 'save_assets') {
    const paths = Array.isArray(args.asset_paths) ? args.asset_paths.map(norm) : [];
    return { dup: [], save: paths.length ? paths : [ALL], load: [] };
  }
  if (tool === 'load_level') return { dup: [], save: [], load: [norm(args.level_path)] };
  if (tool === 'execute_tool_script' && typeof args.script === 'string') {
    const s = args.script;
    const saves = s.includes('save_assets') ? [...s.matchAll(/\/Game\/[^\s'"]+/g)].map(m => norm(m[0])) : [];
    return {
      dup: s.includes('duplicate') ? literals(s, 'new_path') : [],
      save: s.includes('save_assets') ? (saves.length ? saves : [ALL]) : [],
      load: s.includes('load_level') ? literals(s, 'level_path') : [],
    };
  }
  return { dup: [], save: [], load: [] };
}

function apply(unsaved, e) {
  e.dup.forEach(p => unsaved.add(p));
  if (e.save.includes(ALL)) unsaved.clear();
  else e.save.forEach(p => unsaved.delete(p));
}

try {
  const payload = JSON.parse(fs.readFileSync(0, 'utf8'));
  if (payload.tool_name !== 'mcp__unreal__call_tool') process.exit(0);
  const current = events(payload.tool_input);
  if (!current.load.length || !payload.transcript_path) process.exit(0);
  const unsaved = new Set();
  for (const line of fs.readFileSync(payload.transcript_path, 'utf8').split('\n')) {
    if (!line.includes('mcp__unreal__call_tool')) continue;
    let entry;
    try { entry = JSON.parse(line); } catch { continue; }
    const content = entry && entry.message && entry.message.content;
    if (!Array.isArray(content)) continue;
    for (const c of content) if (c && c.type === 'tool_use' && c.name === 'mcp__unreal__call_tool') apply(unsaved, events(c.input));
  }
  apply(unsaved, current);
  const bad = current.load.filter(p => unsaved.has(p));
  if (!bad.length) process.exit(0);
  process.stderr.write(`${bad.join(', ')} was duplicated this session and not saved since. Save it first with `
    + `AssetTools.save_assets asset_paths=["${bad[0]}"] (only that path, so unsaved levels such as Untitled are left `
    + 'alone), then load it. Loading an unsaved copy crashed the editor on 2026-12-14.');
  process.exit(2);
} catch {
  process.exit(0);
}
