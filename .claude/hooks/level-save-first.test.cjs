const { spawnSync } = require('child_process'), path = require('path'), fs = require('fs'), os = require('os');
const assert = require('assert');

const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'level-save-first-'));
const L = '/Game/PatchCompare/L_PatchCompare';
const call = (tool_name, args) => ({ toolset_name: 'editor_toolset.toolsets.x', tool_name, arguments: args });
const dup = call('duplicate', { path: '/PCGPrimitives_MeshPartitionInterop/Levels/L_MeshTerrain_Basic', new_path: L });
const save = paths => call('save_assets', { asset_paths: paths });
const load = p => call('load_level', { level_path: p });
const script = s => call('execute_tool_script', { script: s });
const run = (history, current) => {
  const tp = path.join(dir, `t${Math.random().toString(36).slice(2)}.jsonl`);
  fs.writeFileSync(tp, history.map(input => JSON.stringify({ type: 'assistant', message: { content: [
    { type: 'tool_use', id: 'x', name: 'mcp__unreal__call_tool', input }] } })).join('\n'));
  return spawnSync('node', [path.join(__dirname, 'level-save-first.cjs')], {
    input: JSON.stringify({ tool_name: 'mcp__unreal__call_tool', transcript_path: tp, tool_input: current }), encoding: 'utf8' });
};

let r = run([dup], load(L));
assert(r.status === 2 && r.stderr.includes(`save_assets asset_paths=["${L}"]`), 'duplicate then load: denied, message names the fix');
assert(run([dup, save([L])], load(L)).status === 0, 'duplicate, save that path, load: allowed');
assert(run([dup, save([])], load(L)).status === 0, 'save all counts as a save');
assert(run([dup, save(['/Game/Other'])], load(L)).status === 2, 'saving another path does not count');
assert(run([dup], load(L + '.L_PatchCompare')).status === 2, 'object path form matches the package');
assert(run([dup], load('/Game/Other')).status === 0, 'loading another level is allowed');
assert(run([], load(L)).status === 0, 'no duplicate this session: allowed');
assert(run([script(`T('asset.AssetTools.duplicate', path='/Game/A', new_path='${L}')`)],
  script(`T('scene.SceneTools.load_level', level_path='${L}')`)).status === 2, 'script duplicate then script load: denied');
assert(run([dup], script(`T('asset.AssetTools.save_assets', asset_paths=['${L}'])\nT('scene.SceneTools.load_level', level_path='${L}')`)).status === 0,
  'script that saves then loads: allowed');
assert(run([dup], call('get_properties', {})).status === 0, 'other tools ignored');
assert(spawnSync('node', [path.join(__dirname, 'level-save-first.cjs')], { input: 'garbage{' }).status === 0, 'bad stdin fails open');
fs.rmSync(dir, { recursive: true, force: true });
console.log('level-save-first tests passed');
