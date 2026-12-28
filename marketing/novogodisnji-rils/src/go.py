"""go.py <scene> <frames: 0,5,9 | 0-47 | 0-47/4:1> <scale%> <spp> <outdir> [threads]"""
import sys, time, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paperlib import *
name, spec, scale, spp, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
thr = int(sys.argv[6]) if len(sys.argv) > 6 else 1
m = importlib.import_module(name)
part = None
if ':' in spec: spec, r = spec.split(':'); part = int(r)
step = 1
if '/' in spec: spec, st = spec.split('/'); step = int(st)
fr = list(range(int(spec.split('-')[0]), int(spec.split('-')[1]) + 1)) if '-' in spec else [int(v) for v in spec.split(',')] if spec != 'all' else list(range(m.N))
if part is not None: fr = fr[part::step]
os.makedirs(out, exist_ok=True)
t = time.time(); reset(); m.setup(); print('setup', name, round(time.time() - t, 1), flush=True)
for f in fr:
    p = f'{out}/{name}_{f:03d}.png'
    if os.environ.get('SKIP') and os.path.exists(p) and os.path.getsize(p) > 5000: continue
    t = time.time(); m.pose_at(f); bpy.context.view_layer.update(); render(p, scale, spp, thr); print('frame', name, f, round(time.time() - t, 1), flush=True)
