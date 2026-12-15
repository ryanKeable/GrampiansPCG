const { spawnSync } = require('child_process'), path = require('path'), assert = require('assert');
const hook = path.join(__dirname, 'asset-guard.cjs');
const run = input => spawnSync('node', [hook], { input: typeof input === 'string' ? input : JSON.stringify(input), encoding: 'utf8' });
const denied = r => r.status === 0 && /"permissionDecision":"deny"/.test(r.stdout) && /mcp__unreal__call_tool/.test(r.stdout);
const allowed = r => r.status === 0 && r.stdout.trim() === '';

assert(denied(run({ tool_name: 'Write', tool_input: { file_path: 'Content/test.uasset' } })), 'Write .uasset denied');
assert(denied(run({ tool_name: 'Edit', tool_input: { file_path: 'Content/A.UMAP' } })), 'Edit .UMAP denied');
assert(allowed(run({ tool_name: 'Edit', tool_input: { file_path: 'Source/x.cpp' } })), 'Edit .cpp allowed');
assert(denied(run({ tool_name: 'Bash', tool_input: { command: 'echo x > Content/a.umap' } })), 'redirect denied');
assert(denied(run({ tool_name: 'Bash', tool_input: { command: 'rm Content/a.uasset' } })), 'rm denied');
assert(allowed(run({ tool_name: 'Bash', tool_input: { command: 'ls Content' } })), 'ls allowed');
assert(allowed(run({ tool_name: 'Bash', tool_input: { command: 'cat Content/a.uasset' } })), 'cat allowed');
assert(allowed(run('garbage{')), 'garbage allowed');
console.log('asset-guard tests passed');
