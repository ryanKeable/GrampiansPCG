# Run ~10-15 s after place_heightfield.py (the terrain rebuilds on the editor thread; do not sleep inside a script).
# Reads terrain height with a downward line trace at 5 heightfield positions. World = (heightfield metres - 2000) * 100 cm.
import json, math
def T(_tool, **kw):
    return execute_tool(_tool, json.dumps(kw))['returnValue']
def hf(x, y):
    return 200.0*x/4000.0 + 100.0*math.exp(-(((x-3000.0)**2 + (y-1000.0)**2)/(2*400.0**2)))
PTS = [('P1 SW',200,200), ('P2 NW',200,3800), ('P3 centre',2000,2000), ('P4 bump peak',3000,1000), ('P5 east off-node',3730,2910)]
def run():
    rows = []
    ok = True
    for name, x, y in PTS:
        wx = (x-2000)*100.0; wy = (y-2000)*100.0
        d = T('editor_toolset.toolsets.scene.SceneTools.trace_world', start={'x': wx, 'y': wy, 'z': 200000.0}, end={'x': wx, 'y': wy, 'z': -200000.0})
        z = None if d is None else 200000.0 - d
        e = hf(x, y)*100.0
        err = None if z is None else z - e
        if err is None or abs(err) > 100.0: ok = False
        rows.append({'point': name, 'expected_cm': round(e, 1), 'measured_cm': None if z is None else round(z, 1), 'error_cm': None if err is None else round(err, 1)})
    return {'tolerance_cm': 100.0, 'pass': ok, 'rows': rows}
