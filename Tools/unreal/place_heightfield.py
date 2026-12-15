# Runs through ProgrammaticToolset.execute_tool_script (sandboxed python, execute_tool only).
# Tracked copy of the spike importer (data/spike_heightfield/place_heightfield.py, gitignored). Puts EXPORT's heightfield_16bit.png into a copy of L_MeshTerrain_Basic as Mesh Terrain heights.
# Prep first (see step 2): the new level copy must already be loaded. LEVEL is only used in the log.
import json
LEVEL = 'L_HFSpike_Run2'
FOLDER = '/Game/Spikes/HeightfieldImport'
EXPORT = 'D:/Unreal/Projects/PGenAusLandscape/Tools/data/relief_out/rank5_before/seed_42'   # a relief export folder (heightfield.json + heightfield_16bit.png). For the spike folder use heightfield_201.json / heightfield_201.png instead
SRC_PNG = EXPORT + '/heightfield_16bit.png'
# Sizes come from heightfield.json (contract block). The spike used 400000 / 201 / 32000 (hmax 320 m). Reading the file inside the
# editor script sandbox is unverified (editor was down when this copy was made); if open() is refused, paste the values here.
_m = json.load(open(EXPORT + '/heightfield.json'))
SIZE_CM = _m['size_m'] * 100.0
SAMPLES = _m['samples']
HMAX_CM = _m['hmax_m'] * 100.0       # png 65535 = hmax
PRE = 'editor_toolset.toolsets.'
def T(_tool, **kw):
    return execute_tool(_tool, json.dumps(kw))['returnValue']
def ref(p): return {'refPath': p}
def run():
    log = []
    # 1. texture: re-imported every run (replaces any earlier T_TestHeightfield, so a new export is never silently ignored)
    tex = FOLDER + '/T_TestHeightfield'
    if T(PRE+'asset.AssetTools.exists', path=tex):
        T(PRE+'asset.AssetTools.delete', path=tex)  # tool name unverified: check describe_toolset on asset.AssetTools
    T(PRE+'texture.TextureTools.import_file', folder_path=FOLDER, asset_name='T_TestHeightfield', source_file=SRC_PNG)
    texo = tex + '.T_TestHeightfield'
    T(PRE+'object.ObjectTools.set_properties', instance=ref(texo), values=json.dumps({'sRGB': False, 'compressionSettings': 'TC_Displacementmap', 'mipGenSettings': 'TMGS_NoMipmaps'}))
    # 2. save, copy L_MeshTerrain_Basic to FOLDER/LEVEL and load it. load_level refuses while the level is dirty: then save_assets([]) and rerun.
    T(PRE+'asset.AssetTools.save_assets', asset_paths=[])
    T(PRE+'asset.AssetTools.duplicate', path='/PCGPrimitives_MeshPartitionInterop/Levels/L_MeshTerrain_Basic', new_path=FOLDER+'/'+LEVEL)
    T(PRE+'scene.SceneTools.load_level', level_path=FOLDER+'/'+LEVEL)
    # 3. find terrain actor and the 16 base-mesh provider actors
    mp = T(PRE+'scene.SceneTools.find_actors', name='', tag='', collision_channels=[], actor_type=ref('/Script/MeshPartition.MeshPartition'))[0]['refPath']
    actors = [a['refPath'] for a in T(PRE+'scene.SceneTools.find_actors', name='', tag='', collision_channels=[])]
    n = 0
    for a in actors:
        if ':PersistentLevel.Actor_UAID_' not in a: continue
        comps = [c['refPath'] for c in T(PRE+'actor.ActorTools.get_components', actor=ref(a))]
        if not any(c.endswith('.MegaMeshMeshProvider') for c in comps): continue
        x = T(PRE+'actor.ActorTools.get_actor_transform', actor=ref(a))
        if x['scale']['x'] == 8: continue   # already scaled by an earlier run on this level copy
        T(PRE+'actor.ActorTools.set_actor_transform', actor=ref(a), worldspace=True, xform={'location': {'x': x['location']['x']*8, 'y': x['location']['y']*8, 'z': 0}, 'rotation': {'pitch': 0, 'yaw': 0, 'roll': 0}, 'scale': {'x': 8, 'y': 8, 'z': 1}})
        n += 1
    log.append('providers scaled: %d (0 means an earlier run on this level copy did it)' % n)
    # 4. patch actor + Texture Patch Modifier
    pa = T(PRE+'scene.SceneTools.add_to_scene_from_class', actor_type=ref('/Script/Engine.Actor'), name='HeightfieldPatch', xform={'location': {'x': 0, 'y': 0, 'z': 0}, 'rotation': {'pitch': 0, 'yaw': 0, 'roll': 0}, 'scale': {'x': 1, 'y': 1, 'z': 1}})['refPath']
    pc = T(PRE+'actor.ActorTools.add_component', owner=ref(pa), component_type=ref('/Script/MeshPartitionEditor.TexturePatchModifier'), name='HFPatch')['refPath']
    hc = pc + '.HeightChannel'
    T(PRE+'object.ObjectTools.set_properties', instance=ref(hc), values=json.dumps({'textureAsset': ref(texo), 'encodingScale': HMAX_CM, 'zeroInEncoding': 0, 'alphaMode': 'AlwaysOne', 'blendMode': 'AlphaBlend', 'falloffDistance': 0}))
    cov = SIZE_CM * SAMPLES / (SAMPLES - 1)   # = samples * cell_m: pixel registration, whole texture edge to edge (contract.texture_patch_registration)
    T(PRE+'object.ObjectTools.set_properties', instance=ref(pc), values=json.dumps({'affectedMegaMesh': ref(mp), 'type': {'name': 'Rough'}, 'unscaledPatchCoverage': {'x': cov, 'y': cov}, 'verticalPatchExtentUp': 100000, 'verticalPatchExtentDown': 100000}))
    log.append('patch: ' + pc)
    T(PRE+'asset.AssetTools.save_assets', asset_paths=[])
    return {'log': log}
