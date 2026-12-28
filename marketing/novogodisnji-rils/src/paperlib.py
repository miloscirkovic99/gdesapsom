"""Cut-paper stop-motion kit on top of Blender/Cycles.

All drawing is done in reel pixels (1080x1920, y down); 100 px = 1 Blender unit.
The camera looks straight down at a table, like an animation rostrum.
"""
import bpy, math, os, random
import numpy as np
from mathutils import Vector, Matrix
from mathutils.geometry import delaunay_2d_cdt
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX = os.path.join(ROOT, 'tex')
FONTS = os.path.join(ROOT, 'fonts')
PX, CX, CY = 100.0, 540.0, 960.0
CAM_H = 40.0

# ── palette: the project's own tokens (tailwind.config.js, mobile styles.scss, logo) ──
C = dict(
    navy0='#0c1222', navy1='#162032', navy2='#1e293b', navy3='#2a3a55',
    mint='#7ecbbd', mint_l='#bde4dc', mint_xl='#dbf4ec',
    emerald='#10b981', emerald_d='#0a8f66', emerald_dd='#047857', forest='#065f46',
    white='#f8fafc', cream='#fbf3e4', slate='#e2e8f0', slate2='#cbd5e1',
    red='#e0413f', red_d='#b8302f', amber='#f59e0b', yellow='#fbbf24',
    # the beagle on the website's home page
    fur='#fbf5ea', brown='#9a5a3a', brown_d='#6e3d28', tan='#cf9463', ink='#1b1a1f',
    skin='#f3c6a5', skin2='#d99b72', wood='#c99a6b', wood_d='#a67648', kraft='#d8b48a', pink='#ef8f8f',
)


def lin(h):
    h = C.get(h, h).lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c)


def P(x, y):
    return ((x - CX) / PX, (CY - y) / PX)


# ── 2D shapes (lists of (x, y) in px) ─────────────────────────────────────────
def smooth(pts, closed=True, n=9, k=1.08):
    """Curve through the points; a point written (x, y, 1) stays a sharp corner."""
    q = [np.array(p[:2], float) for p in pts]
    corner = [len(p) > 2 and p[2] for p in pts]
    N = len(q)
    out = []
    for i in range(N if closed else N - 1):
        a, b = q[i], q[(i + 1) % N]
        L = np.linalg.norm(b - a)
        if L < 1e-6:
            continue

        def tan(j):
            if corner[j] or (not closed and j in (0, N - 1)):
                return (b - a) / L
            t = q[(j + 1) % N] - q[j - 1]
            return t / (np.linalg.norm(t) + 1e-9)
        m0, m1 = tan(i) * L * k, tan((i + 1) % N) * L * k
        for s in range(n):
            t = s / n
            t2, t3 = t * t, t * t * t
            out.append(tuple((2 * t3 - 3 * t2 + 1) * a + (t3 - 2 * t2 + t) * m0 + (-2 * t3 + 3 * t2) * b + (t3 - t2) * m1))
    if not closed:
        out.append(tuple(q[-1]))
    return out


def circle(cx, cy, r, ry=None, rot=0, n=None):
    ry = ry or r
    n = n or max(18, int(max(r, ry) * .7))
    a = math.radians(rot)
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        x, y = r * math.cos(t), ry * math.sin(t)
        out.append((cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)))
    return out


def rrect(x, y, w, h, r=0):
    if r <= 0:
        return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    r = min(r, w / 2, h / 2)
    out = []
    for cx, cy, a0 in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)):
        for i in range(7):
            a = math.radians(a0 + 15 * i)
            out.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return out


def star(cx, cy, r, r2=None, n=5, rot=-90):
    r2 = r2 or r * .5
    return [(cx + (r if i % 2 == 0 else r2) * math.cos(math.radians(rot + 180 * i / n)),
             cy + (r if i % 2 == 0 else r2) * math.sin(math.radians(rot + 180 * i / n))) for i in range(2 * n)]


def shift(pts, dx=0, dy=0, s=1, rot=0, flip=False, about=(0, 0)):
    a = math.radians(rot)
    out = []
    for p in pts:
        x, y = (p[0] - about[0]) * s * (-1 if flip else 1), (p[1] - about[1]) * s
        q = (about[0] + dx + x * math.cos(a) - y * math.sin(a), about[1] + dy + x * math.sin(a) + y * math.cos(a))
        out.append(q + tuple(p[2:]))
    return out


def area(l):
    a = np.array([p[:2] for p in l])
    x, y = a[:, 0], a[:, 1]
    return .5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))


def resample(l, step, closed=True):
    a = np.array([p[:2] for p in l], float)
    if closed:
        a = np.vstack([a, a[:1]])
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(a, axis=0).T))]
    n = max(3 if closed else 2, int(round(d[-1] / step)) + (0 if closed else 1))
    t = np.linspace(0, d[-1], n, endpoint=not closed)
    return np.c_[np.interp(t, d, a[:, 0]), np.interp(t, d, a[:, 1])]


def handcut(loop, amp, seg, rng):
    """What scissors do to a drawn line: short straight snips that wander a little."""
    a = np.array([p[:2] for p in loop], float)
    keep = np.hypot(*(a - np.roll(a, 1, axis=0)).T) > 1e-3
    a = a[keep]
    n = len(a)
    if n < 3:
        return a
    d0, d1 = a - np.roll(a, 1, axis=0), np.roll(a, -1, axis=0) - a
    ang = np.abs((np.arctan2(d1[:, 1], d1[:, 0]) - np.arctan2(d0[:, 1], d0[:, 0]) + np.pi) % (2 * np.pi) - np.pi)
    cor = np.where(ang > math.radians(32))[0]
    if len(cor) == 0:
        cor = np.array([0])
    out = []
    for i, c in enumerate(cor):
        e = cor[(i + 1) % len(cor)]
        idx = np.arange(c, e + 1) if e > c else np.r_[np.arange(c, n), np.arange(0, e + 1)]
        s = a[idx]
        d = np.r_[0, np.cumsum(np.hypot(*np.diff(s, axis=0).T))]
        L = d[-1]
        m = max(1, int(round(L / seg)))
        t = np.linspace(0, L, m + 1)
        if m > 1:
            t[1:-1] += rng.uniform(-.28, .28, m - 1) * L / m
        q = np.c_[np.interp(t, d, s[:, 0]), np.interp(t, d, s[:, 1])]
        if len(q) > 2:
            tg = np.gradient(q, axis=0)
            nn = np.c_[-tg[:, 1], tg[:, 0]] / (np.hypot(*tg.T)[:, None] + 1e-9)
            ph = rng.uniform(0, 6.28, 2)
            wv = .7 * np.sin(t / 47 + ph[0]) + .5 * np.sin(t / 19 + ph[1]) + rng.normal(0, .45, len(t))
            wv[0] = wv[-1] = 0
            q = q + nn * (wv * amp)[:, None]
        out.append(q[:-1])
    r = np.vstack(out)
    return r + rng.normal(0, amp * .15, r.shape)


def _winding(pts, loops):
    w = np.zeros(len(pts), int)
    for l in loops:
        a, b = l, np.roll(l, -1, axis=0)
        for (x0, y0), (x1, y1) in zip(a, b):
            side = (x1 - x0) * (pts[:, 1] - y0) - (pts[:, 0] - x0) * (y1 - y0)
            w += ((y0 <= pts[:, 1]) & (y1 > pts[:, 1]) & (side > 0)).astype(int)
            w -= ((y0 > pts[:, 1]) & (y1 <= pts[:, 1]) & (side < 0)).astype(int)
    return w


# ── materials ────────────────────────────────────────────────────────────────
_mats, _imgs = {}, {}


def _img(name, noncolor=True):
    if name not in _imgs:
        im = bpy.data.images.load(os.path.join(TEX, name))
        im.colorspace_settings.name = 'Non-Color' if noncolor else 'sRGB'
        _imgs[name] = im
    return _imgs[name]


def material(col, kind='paper', bump=.35, rough=.9, spec=.25, tint=1.0, emit=0.0, scale=1.0):
    key = (col, kind, bump, rough, spec, tint, emit, scale)
    if key in _mats:
        return _mats[key]
    m = bpy.data.materials.new(f'{kind}_{col}')
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    rgb = lin(col)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Specular IOR Level'].default_value = spec
    if emit:
        b.inputs['Emission Color'].default_value = (*rgb, 1)
        b.inputs['Emission Strength'].default_value = emit
    if kind == 'gloss':
        b.inputs['Base Color'].default_value = (*rgb, 1)
        b.inputs['Coat Weight'].default_value = .6
        b.inputs['Coat Roughness'].default_value = .08
        _mats[key] = m
        return m
    uv = nt.nodes.new('ShaderNodeUVMap')
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (scale, scale, 1)
    nt.links.new(uv.outputs[0], mp.inputs[0])
    t = nt.nodes.new('ShaderNodeTexImage')
    t.image = _img({'wood': 'wood.png', 'felt': 'felt.png'}.get(kind, 'paper_tint.png'))
    nt.links.new(mp.outputs[0], t.inputs[0])
    mr = nt.nodes.new('ShaderNodeMapRange')
    lo, hi = {'wood': (.72, 1.12), 'felt': (.70, 1.15)}.get(kind, (.80, 1.06))
    mr.inputs['To Min'].default_value, mr.inputs['To Max'].default_value = 1 + (lo - 1) * tint, 1 + (hi - 1) * tint
    mr.clamp = False
    nt.links.new(t.outputs[0], mr.inputs[0])
    mul = nt.nodes.new('ShaderNodeVectorMath')
    mul.operation = 'SCALE'
    mul.inputs[0].default_value = rgb
    nt.links.new(mr.outputs[0], mul.inputs['Scale'])
    nt.links.new(mul.outputs[0], b.inputs['Base Color'])
    if bump:
        h = nt.nodes.new('ShaderNodeTexImage')
        h.image = _img('felt.png' if kind == 'felt' else 'paper_bump.png')
        nt.links.new(mp.outputs[0], h.inputs[0])
        bn = nt.nodes.new('ShaderNodeBump')
        bn.inputs['Strength'].default_value = bump
        bn.inputs['Distance'].default_value = .035 if kind != 'felt' else .08
        nt.links.new(h.outputs[0], bn.inputs['Height'])
        nt.links.new(bn.outputs[0], b.inputs['Normal'])
    _mats[key] = m
    return m


def rim_of(col):
    """Cut edges of coloured paper catch light: a paler version of the sheet."""
    c = C.get(col, col).lstrip('#')
    v = [int(c[i:i + 2], 16) for i in (0, 2, 4)]
    v = [int(x + (255 - x) * .28) for x in v]
    return '#%02x%02x%02x' % tuple(v)


# ── objects ──────────────────────────────────────────────────────────────────
_seed = [11]


def seed(n):
    _seed[0] = n


def _next():
    _seed[0] += 1
    return _seed[0]


def link(ob, parent=None):
    bpy.context.scene.collection.objects.link(ob)
    if parent:
        ob.parent = parent
        ob.location = ob.location - Vector(parent['world'])
    return ob


def register(ob, wx, wy, wz):
    ob['world'] = (wx, wy, wz)
    ob['rest'] = tuple(ob.location)
    return ob


def group(name, x, y, z=0.0, parent=None):
    """An invisible hinge at (x, y); children turn around it."""
    e = bpy.data.objects.new(name, None)
    wx, wy = P(x, y)
    e.location = (wx, wy, z)
    link(e, parent)
    return register(e, wx, wy, z)


def sheet(name, loops, col, z=0.0, parent=None, pivot=None, thick=.024, warp=.012, bend=None, tilt=.35,
          cut=1.0, seg=15, grid=46, kind='paper', mat=None, bump=.35, tint=1.0, rim=None, scale=1.0, emit=0.0):
    """One piece of paper. z = height above the table in units (100 px)."""
    rng = np.random.default_rng(_next())
    if len(loops) and not hasattr(loops[0][0], '__len__'):
        loops = [loops]
    per = max(np.sum(np.hypot(*(np.array([q[:2] for q in l], float) - np.roll(np.array([q[:2] for q in l], float), 1, axis=0)).T)) for l in loops)
    seg = min(seg, per / 9)
    L = [handcut(l, cut, seg, rng) if cut else np.array([p[:2] for p in l], float) for l in loops]
    allp = np.vstack(L)
    c = np.array(pivot if pivot is not None else (allp.min(0) + allp.max(0)) / 2, float)
    lo, hi = allp.min(0), allp.max(0)
    verts, edges = [], []
    for l in L:
        i0 = len(verts)
        verts += [tuple(p) for p in l]
        edges += [(i0 + i, i0 + (i + 1) % len(l)) for i in range(len(l))]
    size = float(max(hi - lo))
    if size > grid * 2.2:
        g = max(grid, size / 26)
        xs, ys = np.arange(lo[0] + g / 2, hi[0], g), np.arange(lo[1] + g / 2, hi[1], g)
        if len(xs) and len(ys):
            G = np.array([(x + (g / 2 if j % 2 else 0), y) for j, y in enumerate(ys) for x in xs])
            G += rng.uniform(-g * .18, g * .18, G.shape)
            ins = _winding(G, L) != 0
            G = G[ins]
            if len(G):
                B = np.array(verts)
                dm = np.array([np.min(np.hypot(*(B - q).T)) for q in G])
                verts += [tuple(p) for p in G[dm > g * .35]]
    # work in units, relative to the pivot, y up
    V = [Vector(((x - c[0]) / PX, (c[1] - y) / PX)) for x, y in verts]
    vo, _, fo, *_ = delaunay_2d_cdt(V, edges, [], 0, 1e-7)
    va = np.array([(v.x, v.y) for v in vo])
    fa = np.array([f for f in fo if len(f) == 3])
    cen = va[fa].mean(1)
    LL = [np.c_[(l[:, 0] - c[0]) / PX, (c[1] - l[:, 1]) / PX] for l in L]
    fa = fa[_winding(cen, LL) != 0]
    e1, e2 = va[fa[:, 1]] - va[fa[:, 0]], va[fa[:, 2]] - va[fa[:, 0]]
    neg = e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0] < 0
    fa[neg] = fa[neg][:, ::-1]
    # paper never lies flat
    zz = np.zeros(len(va))
    s = size / PX
    for k in range(3):
        a, ph = rng.uniform(0, 6.28, 2)
        fr = rng.uniform(1.2, 3.2) / max(s, .8)
        zz += warp * min(1, s / 2.5) * np.sin((va[:, 0] * math.cos(a) + va[:, 1] * math.sin(a)) * fr * 2.2 + ph) / (1 + k * .5)
    if bend:
        a = math.radians(bend[0])
        dd = (va[:, 0] * math.cos(a) + va[:, 1] * math.sin(a)) / (s / 2)
        zz += bend[1] * dd ** 2
    me = bpy.data.meshes.new(name)
    me.from_pydata(np.c_[va, zz].tolist(), [], fa.tolist())
    uvl = me.uv_layers.new(name='UVMap')
    off = rng.uniform(0, 1, 2)
    rot = rng.uniform(0, 6.28) if kind != 'wood' else 0
    li = np.empty(len(me.loops), int)
    me.loops.foreach_get('vertex_index', li)
    u = va[li] / 8.6
    u = np.c_[u[:, 0] * math.cos(rot) - u[:, 1] * math.sin(rot), u[:, 0] * math.sin(rot) + u[:, 1] * math.cos(rot)] + off
    uvl.data.foreach_set('uv', u.ravel())
    me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool))
    me.materials.append(mat or material(col, kind, bump=bump, tint=tint, scale=scale, emit=emit))
    me.materials.append(mat if (mat and rim is None) else material(rim or rim_of(col), 'paper', bump=.1))
    ob = bpy.data.objects.new(name, me)
    so = ob.modifiers.new('thick', 'SOLIDIFY')
    so.thickness, so.offset, so.use_rim, so.material_offset_rim = thick, -1, True, 1
    es = ob.modifiers.new('edge', 'EDGE_SPLIT')
    es.split_angle = math.radians(40)
    wx, wy = P(*c)
    ob.location = (wx, wy, z)
    if tilt:
        ob.rotation_euler = (math.radians(rng.normal(0, tilt)), math.radians(rng.normal(0, tilt)), 0)
    link(ob, parent)
    ob['tilt'] = tuple(ob.rotation_euler)
    return register(ob, wx, wy, z)


def bead(name, x, y, r, col='ink', z=0.0, flat=.5, parent=None, ry=None):
    """Glossy button eye / nose: picks up a real highlight from the lamp."""
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=14, radius=1)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool))
    me.materials.append(material(col, 'gloss', rough=.22, spec=.6))
    ob = bpy.data.objects.new(name, me)
    ob.scale = (r / PX, (ry or r) / PX, r / PX * flat)
    ob['scale0'] = tuple(ob.scale)
    wx, wy = P(x, y)
    ob.location = (wx, wy, z)
    link(ob, parent)
    return register(ob, wx, wy, z)


def bulb(name, x, y, r, col, z, strength=14, parent=None, light=0):
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=8, radius=1)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool))
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*lin(col), 1)
    b.inputs['Emission Color'].default_value = (*lin(col), 1)
    b.inputs['Emission Strength'].default_value = strength
    me.materials.append(m)
    ob = bpy.data.objects.new(name, me)
    ob.scale = (r / PX,) * 3
    ob['scale0'] = tuple(ob.scale)
    wx, wy = P(x, y)
    ob.location = (wx, wy, z)
    link(ob, parent)
    register(ob, wx, wy, z)
    if light:
        l = bpy.data.lights.new(name + '_l', 'POINT')
        l.energy, l.color, l.shadow_soft_size = light, lin(col), .10
        lo = bpy.data.objects.new(name + '_l', l)
        lo.location = (wx, wy, z + .28)
        link(lo, parent)
        register(lo, wx, wy, z + .28)
        ob['lamp'] = lo.name
    return ob


def yarn_curve(name, pts, r=7.0, plies=3, t0=0.0, t1=1.0, zfun=None, twist=6.5, closed=False):
    """Twisted cord along a px path; t0..t1 is the part already laid down."""
    a = resample(pts, max(3.0, r * .55), closed=closed)
    if closed:
        a = np.vstack([a, a[:1]])
    n = len(a)
    i0, i1 = int(t0 * (n - 1)), int(round(t1 * (n - 1)))
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth, cu.bevel_resolution = r * .56 / PX, 2
    cu.use_fill_caps = True
    if i1 - i0 >= 2:
        d = np.r_[0, np.cumsum(np.hypot(*np.diff(a, axis=0).T))]
        tg = np.gradient(a, axis=0)
        nr = np.c_[-tg[:, 1], tg[:, 0]] / (np.hypot(*tg.T)[:, None] + 1e-9)
        for k in range(plies):
            ph = d / (r * twist) * 2 * math.pi + 2 * math.pi * k / plies
            q = a + nr * (np.cos(ph) * r * .48)[:, None]
            z = np.sin(ph) * r * .48 / PX + r / PX
            if zfun is not None:
                z = z + zfun(d / d[-1])
            q, z = q[i0:i1 + 1], z[i0:i1 + 1]
            sp = cu.splines.new('POLY')
            sp.points.add(len(q) - 1)
            co = np.c_[(q[:, 0] - CX) / PX, (CY - q[:, 1]) / PX, z, np.ones(len(q))]
            sp.points.foreach_set('co', co.ravel().tolist())
            sp.use_smooth = True
    return cu


def yarn(name, pts, col='red', r=7.0, z=.1, parent=None, **kw):
    cu = yarn_curve(name, pts, r, **kw)
    m = _mats.get(('yarn', col))
    if not m:
        m = bpy.data.materials.new('yarn_' + col)
        m.use_nodes = True
        nt = m.node_tree
        b = nt.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = (*lin(col), 1)
        b.inputs['Roughness'].default_value = .95
        b.inputs['Specular IOR Level'].default_value = .15
        b.inputs['Sheen Weight'].default_value = .35
        tc = nt.nodes.new('ShaderNodeTexCoord')
        no = nt.nodes.new('ShaderNodeTexNoise')
        no.inputs['Scale'].default_value = 26
        bn = nt.nodes.new('ShaderNodeBump')
        bn.inputs['Strength'].default_value, bn.inputs['Distance'].default_value = .5, .02
        nt.links.new(tc.outputs['Object'], no.inputs[0])
        nt.links.new(no.outputs[0], bn.inputs['Height'])
        nt.links.new(bn.outputs[0], b.inputs['Normal'])
        _mats[('yarn', col)] = m
    cu.materials.append(m)
    ob = bpy.data.objects.new(name, cu)
    ob.location = (0, 0, z)
    link(ob, parent)
    return register(ob, 0, 0, z)


def redraw_yarn(ob, pts, r=7.0, **kw):
    """Replace the cord's path (a new pose for the next exposure)."""
    old = ob.data
    cu = yarn_curve(old.name, pts, r, **kw)
    for m in old.materials:
        cu.materials.append(m)
    ob.data = cu
    bpy.data.curves.remove(old)


def line(name, pts, r=2.6, col='ink', z=.05, parent=None):
    """Thin waxed thread: mouths, eyelids, whisker lines."""
    a = resample(pts, 5, closed=False)
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = '3D', r / PX, 2, True
    sp = cu.splines.new('POLY')
    sp.points.add(len(a) - 1)
    c = a.mean(0)
    sp.points.foreach_set('co', np.c_[(a[:, 0] - c[0]) / PX, (c[1] - a[:, 1]) / PX, np.zeros(len(a)), np.ones(len(a))].ravel().tolist())
    cu.materials.append(material(col, 'gloss', rough=.6, spec=.3))
    ob = bpy.data.objects.new(name, cu)
    wx, wy = P(*c)
    ob.location = (wx, wy, z)
    link(ob, parent)
    return register(ob, wx, wy, z)


# ── lettering ────────────────────────────────────────────────────────────────
_fonts = {}


def _font(name):
    if name not in _fonts:
        path = os.path.join(FONTS, name + '.ttf')
        tt = TTFont(path)
        face = hb.Face(hb.Blob.from_file_path(path))
        _fonts[name] = (tt, tt.getGlyphSet(), hb.Font(face), tt['head'].unitsPerEm)
    return _fonts[name]


def _contours(gs, gname):
    pen = DecomposingRecordingPen(gs)
    gs[gname].draw(pen)
    loops, cur, p0 = [], [], None
    for op, args in pen.value:
        if op == 'moveTo':
            cur, p0 = [args[0]], args[0]
        elif op == 'lineTo':
            cur.append(args[0]); p0 = args[0]
        elif op == 'qCurveTo':
            pts = list(args)
            if pts[-1] is None:
                pts = pts[:-1]
                s = ((pts[-1][0] + pts[0][0]) / 2, (pts[-1][1] + pts[0][1]) / 2)
                cur, p0 = [s], s
                pts.append(s)
            off, end = pts[:-1], pts[-1]
            segs = []
            for i, o in enumerate(off):
                e = end if i == len(off) - 1 else ((o[0] + off[i + 1][0]) / 2, (o[1] + off[i + 1][1]) / 2)
                segs.append((o, e))
            for o, e in segs:
                for t in (.2, .4, .6, .8, 1):
                    cur.append(((1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * o[0] + t * t * e[0], (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * o[1] + t * t * e[1]))
                p0 = e
        elif op == 'curveTo':
            a, b, e = args
            for t in (.15, .3, .45, .6, .75, .9, 1):
                u = 1 - t
                cur.append(tuple(u ** 3 * p0[i] + 3 * u * u * t * a[i] + 3 * u * t * t * b[i] + t ** 3 * e[i] for i in (0, 1)))
            p0 = e
        elif op in ('closePath', 'endPath'):
            if len(cur) > 2:
                if np.hypot(cur[0][0] - cur[-1][0], cur[0][1] - cur[-1][1]) < 1e-6:
                    cur = cur[:-1]
                loops.append(cur)
            cur = []
    return loops


def shape(text, font, size, track=0.0):
    tt, gs, hf, upm = _font(font)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(hf, buf, {'kern': True, 'liga': False})
    k = size / upm
    x, out = 0.0, []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        g = tt.getGlyphName(info.codepoint)
        loops = [[(x + (px + pos.x_offset) * k, -(py + pos.y_offset) * k) for px, py in l] for l in _contours(gs, g)]
        out.append((text[info.cluster], loops))
        x += pos.x_advance * k + track
    return out, x - track


def text_width(text, font, size, track=0.0):
    return shape(text, font, size, track)[1]


def letters(name, text, x, y, size, col='navy2', font='bricolage800', z=.10, align='c', track=0.0, rot=1.6, dy=1.6,
            thick=.045, cut=.8, seg=11, parent=None, split_marks=True, cols=None, marks=None, **kw):
    """Every letter (and every kvačica) is its own scrap of paper. Returns [(char, [objects])]."""
    cut, seg = cut * min(1, size / 135), max(4, seg * min(1, size / 135))
    gl, wid = shape(text, font, size, track)
    x0 = x - wid / 2 if align == 'c' else x - wid if align == 'r' else x
    rng = random.Random(_next())
    out = []
    for i, (ch, loops) in enumerate(gl):
        if not loops:
            out.append((ch, []))
            continue
        L = [[(px + x0, py + y) for px, py in l] for l in loops]
        # islands = separate scraps: dots, accents, quote marks
        big = sorted(L, key=lambda l: -abs(area(l)))
        isl = []
        for l in big:
            for g in isl:
                if _winding(np.array([l[0]]), [np.array(g[0])])[0] != 0:
                    g.append(l)
                    break
            else:
                isl.append([l])
        obs = []
        r0, d0 = rng.gauss(0, rot), rng.gauss(0, dy)
        bx = [p for l in isl[0] for p in l]
        cxy = ((min(p[0] for p in bx) + max(p[0] for p in bx)) / 2, (min(p[1] for p in bx) + max(p[1] for p in bx)) / 2)
        for j, g in enumerate(isl):
            c = cols[i % len(cols)] if cols else col
            if marks and j:
                c = marks[_seed[0] % len(marks)]
            o_ = dict(warp=.006 if thick > .02 else 0, tilt=.8 if thick > .02 else 0)
            o_.update(kw)
            ob = sheet(f'{name}_{i}_{j}', g, c, z=z + (rng.uniform(0, .012) if thick > .02 else 0), parent=parent, thick=thick,
                       cut=cut, seg=seg, pivot=cxy if j == 0 or not split_marks else None, **o_)
            ob.rotation_euler.z = math.radians(r0 + (rng.gauss(0, rot * 2.2) if j else 0))
            ob.location.y += d0 / PX
            ob['tilt'] = tuple(ob.rotation_euler)
            ob['rest'] = tuple(ob.location)
            obs.append(ob)
        out.append((ch, obs))
    return out


def flat(lts):
    return [o for _, obs in lts for o in obs]


# ── posing (called once per exposure) ─────────────────────────────────────────
def pose(ob, dx=0.0, dy=0.0, rot=0.0, dz=0.0, s=None, sx=None, sy=None):
    r, t = ob['rest'], ob.get('tilt', (0, 0, 0))
    ob.location = (r[0] + dx / PX, r[1] - dy / PX, r[2] + dz)
    ob.rotation_euler = (t[0], t[1], t[2] - math.radians(rot))
    if s is not None or sx is not None or sy is not None:
        b = ob.get('scale0', (1, 1, 1))
        s = 1 if s is None else s
        ob.scale = (b[0] * s * (1 if sx is None else sx), b[1] * s * (1 if sy is None else sy), b[2] * s)


def show(obs, on):
    for o in (obs if isinstance(obs, (list, tuple)) else [obs]):
        o.hide_render = not on
        for c in o.children_recursive:
            c.hide_render = not on
        if 'lamp' in o:
            bpy.data.objects[o['lamp']].hide_render = not on


def nudge(f, key, a=1.0):
    """An animator's fingers: tiny misplacement, new every exposure."""
    r = random.Random(f * 7919 + hash_(key))
    return r.gauss(0, a), r.gauss(0, a), r.gauss(0, a)


def hash_(s):
    h = 0
    for ch in str(s):
        h = (h * 131 + ord(ch)) % 1000003
    return h


def ease(t, a=0.0, b=1.0):
    t = min(1, max(0, (t - a) / (b - a) if b != a else float(t >= a)))
    return t * t * (3 - 2 * t)


def keys(f, *kv):
    """keys(f, (0, 0), (6, 10), (9, 10)) – eased between the given frames."""
    if f <= kv[0][0]:
        return kv[0][1]
    for (a, va), (b, vb) in zip(kv, kv[1:]):
        if f <= b:
            return va + (vb - va) * ease(f, a, b)
    return kv[-1][1]


# ── set, camera, lamps ────────────────────────────────────────────────────────
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _mats.clear()
    _imgs.clear()
    seed(11)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    c = sc.cycles
    c.device = 'CPU'
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces = 3, 2, 1, 0
    c.use_adaptive_sampling = False
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect = 3
    c.use_denoising = True
    c.denoiser = 'OPENIMAGEDENOISE'
    c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
    c.denoising_prefilter = 'FAST'
    sc.render.use_persistent_data = True
    sc.view_settings.view_transform = 'Standard'
    sc.view_settings.look = 'None'
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.compression = 15
    cam = bpy.data.cameras.new('cam')
    co = bpy.data.objects.new('cam', cam)
    sc.collection.objects.link(co)
    sc.camera = co
    co.location = (0, 0, CAM_H)
    cam.sensor_fit = 'VERTICAL'
    cam.angle = 2 * math.atan(9.6 / CAM_H)
    cam.dof.use_dof = True
    cam.dof.focus_distance = CAM_H - .4
    cam.dof.aperture_fstop = .22
    return sc


def lamps(key=1.0, warm='#fff0dc', fill=.36, cool='#d3e2ff', size=6.0, pos=(-13, 17, 34)):
    sc = bpy.context.scene
    L = bpy.data.lights.new('key', 'AREA')
    L.shape, L.size, L.color, L.energy = 'DISK', size, lin(warm), 15500 * key
    lo = bpy.data.objects.new('key', L)
    lo.location = pos
    lo.rotation_euler = (Vector((0, -1, 0)) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
    sc.collection.objects.link(lo)
    lo['base'] = L.energy
    w = bpy.data.worlds.new('w')
    sc.world = w
    w.use_nodes = True
    b = w.node_tree.nodes['Background']
    b.inputs[0].default_value = (*lin(cool), 1)
    b.inputs[1].default_value = fill
    return lo, b


def flicker(lo, f, amt=.012):
    lo.data.energy = lo['base'] * (1 + random.Random(f * 31 + 5).gauss(0, amt))


def render(path, scale=100, spp=16, threads=1):
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, scale
    sc.cycles.samples = spp
    sc.cycles.seed = hash_(path) % 9999
    sc.render.threads_mode, sc.render.threads = 'FIXED', threads
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
