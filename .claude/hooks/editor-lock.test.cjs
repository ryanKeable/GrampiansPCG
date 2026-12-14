const { spawnSync } = require('child_process'), path = require('path'), fs = require('fs'), os = require('os');
const assert = require('assert');

const proj = fs.mkdtempSync(path.join(os.tmpdir(), 'editor-lock-'));
const lock = path.join(proj, 'Saved', 'claude-editor-lock.json');
const run = (session_id, tool_name = 'mcp__unreal__call_tool') => spawnSync('node', [path.join(__dirname, 'editor-lock.cjs')], {
  input: JSON.stringify({ tool_name, session_id, tool_input: {} }), encoding: 'utf8', env: { ...process.env, CLAUDE_PROJECT_DIR: proj } });

assert(run('A').status === 0 && JSON.parse(fs.readFileSync(lock, 'utf8')).session_id === 'A', 'first call takes the lock');
assert(run('A').status === 0, 'holder keeps going');
let r = run('B');
assert(r.status === 2 && r.stderr.includes('Session A') && r.stderr.includes(lock), 'other session refused, message names holder and fix');
assert(JSON.parse(fs.readFileSync(lock, 'utf8')).session_id === 'A', 'refused call does not take the lock');
fs.writeFileSync(lock, JSON.stringify({ session_id: 'A', time: Date.now() - 31 * 60000 }));
assert(run('B').status === 0 && JSON.parse(fs.readFileSync(lock, 'utf8')).session_id === 'B', 'stale lock is taken over');
fs.rmSync(lock);
assert(run('C').status === 0, 'deleted lock frees the editor');
assert(run('D', 'Bash').status === 0, 'other tools ignored');
assert(spawnSync('node', [path.join(__dirname, 'editor-lock.cjs')], { input: 'garbage{' }).status === 0, 'bad stdin fails open');
fs.rmSync(proj, { recursive: true, force: true });
console.log('editor-lock tests passed');
