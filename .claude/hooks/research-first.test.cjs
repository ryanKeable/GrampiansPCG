const { spawnSync } = require('child_process'), path = require('path'), fs = require('fs'), os = require('os');
const assert = require('assert');

const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'research-first-'));
const transcript = lines => {
  const p = path.join(dir, `t${Math.random().toString(36).slice(2)}.jsonl`);
  fs.writeFileSync(p, lines.map(l => JSON.stringify(l)).join('\n'));
  return p;
};
const use = (name, input) => ({ type: 'assistant', message: { content: [{ type: 'tool_use', id: 'x', name, input }] } });
const run = (tp, tool = 'mcp__unreal__call_tool') => spawnSync('node', [path.join(__dirname, 'research-first.cjs')], {
  input: JSON.stringify({ tool_name: tool, transcript_path: tp, tool_input: {} }), encoding: 'utf8' });

const note = 'D:\\Unreal\\Projects\\PGenAusLandscape\\Resources\\Docs\\Research\\m02-research-phase-2026-11-11--pcg-meshterrain-engine.md';
let r = run(transcript([use('Read', { file_path: 'D:\\x\\CLAUDE.md' })]));
assert(r.status === 2 && /Resources\/Docs\/Research/.test(r.stderr), 'no note opened: denied, message names the fix');
assert(run(transcript([use('Read', { file_path: note })])).status === 0, 'Read of a note (Windows path) allows');
assert(run(transcript([use('Bash', { command: 'cat Resources/Docs/Research/pcg-landscape-5.8.md' })])).status === 0,
  'Bash cat of a note allows');
assert(run(transcript([use('Bash', { command: 'ls Resources/Docs/Research/' })])).status === 2, 'listing the folder is not reading a note');
assert(run(transcript([{ type: 'user', message: { content: 'see Resources/Docs/Research/a.md' } }])).status === 2,
  'a note named in a user message does not count');
assert(run(transcript([]), 'Bash').status === 0, 'other tools ignored');
assert(run(path.join(dir, 'missing.jsonl')).status === 0, 'missing transcript fails open');
assert(spawnSync('node', [path.join(__dirname, 'research-first.cjs')], { input: 'garbage{' }).status === 0, 'bad stdin fails open');
fs.rmSync(dir, { recursive: true, force: true });
console.log('research-first tests passed');
