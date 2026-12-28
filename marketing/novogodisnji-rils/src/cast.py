"""The dog, the logo pin and shared props, all as cut paper."""
import json, os, math
import numpy as np
from paperlib import *

_L = json.load(open(os.path.join(ROOT, 'src', 'logo.json')))
LC = (600.0, 480.0)          # centre of the pin's disc in the logo file
PIN, PIN_IN = '#79c8bc', '#bce4dd'


def _order(pts):
    """Skeleton pixels of an open stroke -> ordered path."""
    p = np.array(pts)
    d = np.hypot(*(p[:, None] - p[None]).transpose(2, 0, 1))
    ends = np.where((d < .36).sum(1) <= 2)[0]
    i = ends[0] if len(ends) else 0
    left = set(range(len(p))) - {i}
    out = [i]
    while left:
        l = np.array(sorted(left))
        j = l[np.argmin(d[out[-1], l])]
        if d[out[-1], j] > 3:
            break
        out.append(j)
        left.discard(j)
    q = p[out]
    return q[::6].tolist() + [q[-1].tolist()]


_main = [(205, 411), (180, 413), (152, 397), (136, 360), (146, 310), (190, 264), (230, 240), (258, 230), (284, 240), (320, 268), (352, 306),
         (365, 352), (352, 394), (320, 406), (285, 398), (255, 383), (226, 353), (212, 321), (222, 298), (242, 298), (257, 312), (264, 326),
         (258, 338), (250, 328), (258, 312), (272, 298), (293, 300), (300, 324), (284, 357), (255, 383), (234, 396)]
PAW_LINES = [_order(s) for s in _L['skel'] if len(s) < 1000]
PAW_LINES.sort(key=lambda s: np.mean([p[0] for p in s]))
PAW_LINES.append([(x_, y_) for x_, y_ in smooth([((x + 950) / 2, (y + 700) / 2) for x, y in _main], closed=False, n=6)])


def logo_pt(p, x, y, k):
    return (x + (p[0] - LC[0]) * k, y + (p[1] - LC[1]) * k)


def pin(name, x, y, w, z=.3, parent=None, paw='ink', thick=.03, tip=False):
    """The logo. (x, y) = centre of the disc, or the pin's tip if tip=True."""
    k = w / 444.0
    if tip:
        y = y - (948 - 480) * k
    g = group(name, x, y + (948 - 480) * k, z, parent)
    body = sheet(name + '_b', [logo_pt(p, x, y, k) for p in _L['pin']], PIN, z=z, parent=g, thick=thick, cut=.5, seg=max(8, 14 * k), warp=.006)
    ring = sheet(name + '_r', circle(x, y, 168 * k), 'white', z=z + thick, parent=g, cut=.35, seg=9, thick=.014, warp=.004)
    disc = sheet(name + '_d', circle(x, y, 149 * k), PIN_IN, z=z + thick + .014, parent=g, cut=.35, seg=9, thick=.014, warp=.004)
    parts = dict(group=g, body=body, ring=ring, disc=disc, k=k, x=x, y=y)
    if paw == 'ink':
        ls = [[logo_pt(p, x, y, k) for p in resample(l, max(1.5, 2.2 / k if k < 1 else 3))] for l in _L['ink']]
        parts['paw'] = sheet(name + '_p', ls, 'ink', z=z + thick + .024, parent=g, cut=0, thick=.006, warp=0, tilt=0, grid=999)
    return parts


def mir(pts):
    """Right half (top to bottom) -> closed symmetric outline."""
    return list(pts) + [(-p[0],) + tuple(p[1:]) for p in reversed(pts) if abs(p[0]) > .5]


def dog_front(x, y, s=1.0, z=.2, body=True, hat=False, prefix='dog', parent=None, scarf=False):
    """Beagle-ish mutt facing us. (x, y) = middle of the head, s = scale (head is 300 px wide at 1)."""
    T = lambda pts: shift(pts, x, y, s)
    A = lambda px, py: (x + px * s, y + py * s)
    n = prefix
    D = {}
    root = group(n, *A(0, 440), z, parent)
    D['root'] = root
    cut = max(.6, .85 * s)
    seg = max(8, 12.5 * s)
    kw = dict(cut=cut, seg=seg)
    if body:
        D['tail'] = group(n + '_tailg', *A(96, 400), z, root)
        t = smooth([(80, 392), (150, 376), (206, 330), (232, 262), (226, 216), (252, 206), (274, 262), (252, 342), (196, 404), (120, 432)])
        sheet(n + '_tail', T(t), 'brown', z=z - .06, parent=D['tail'], **kw)
        tt = smooth([(233, 262), (222, 212), (236, 190), (256, 204), (274, 262), (262, 290, 0)])
        sheet(n + '_tailt', T(tt), 'fur', z=z - .035, parent=D['tail'], **kw)
        for sg in (-1, 1):
            hp = smooth([(sg * 60, 300), (sg * 120, 308), (sg * 172, 356), (sg * 178, 416), (sg * 140, 452), (sg * 70, 452)])
            sheet(f'{n}_hip{sg}', T(hp), 'brown' if sg > 0 else 'fur', z=z, parent=root, **kw)
            ft = smooth([(sg * 88, 428), (sg * 140, 420), (sg * 186, 432), (sg * 192, 456), (sg * 150, 468), (sg * 90, 466)])
            sheet(f'{n}_foot{sg}', T(ft), 'fur', z=z + .05, parent=root, **kw)
            for q in (0, 1):
                line(f'{n}_ft{sg}{q}', T([(sg * (150 + q * 18), 440), (sg * (152 + q * 18), 460)]), r=1.7 * s, z=z + .085, parent=root)
        tor = mir([(0, 112), (62, 122), (96, 190), (120, 280), (132, 372), (112, 440), (52, 452), (0, 452)])
        sheet(n + '_torso', T(smooth(tor)), 'fur', z=z + .08, parent=root, **kw)
        sd = smooth([(58, 150), (98, 196), (122, 282), (134, 372), (114, 438), (92, 430), (96, 350), (78, 262), (54, 200)])
        sheet(n + '_side', T(sd), 'brown', z=z + .108, parent=root, **kw)
        D['legs'] = {}
        for sg in (-1, 1):
            g = group(f'{n}_leg{sg}', *A(sg * 44, 250), z, root)
            lg = smooth([(sg * 14, 236), (sg * 44, 222), (sg * 74, 240), (sg * 76, 330), (sg * 72, 412), (sg * 86, 440), (sg * 78, 464), (sg * 42, 470), (sg * 8, 464), (sg * 6, 436), (sg * 16, 400), (sg * 16, 320)])
            sheet(f'{n}_legp{sg}', T(lg), 'white', z=z + .17, parent=g, **kw)
            for q in (-1, 1):
                line(f'{n}_toe{sg}{q}', T([(sg * 44 + q * 14, 444), (sg * 44 + q * 15, 466)]), r=1.8 * s, z=z + .185, parent=g)
            D['legs'][sg] = g
        col = smooth([(-82, 148, 1), (-40, 172), (0, 180), (40, 172), (82, 148, 1), (88, 178, 1), (44, 203), (0, 212), (-44, 203), (-88, 178, 1)])
        D['collar'] = sheet(n + '_collar', T(col), 'red', z=z + .22, parent=root, **kw)
        D['tag'] = pin(n + '_tag', *A(0, 236), 70 * s, z=z + .28, parent=root, thick=.03)
    h = group(n + '_head', *A(0, 128), z, root)
    D['head'] = h
    zh = z + .34
    base = mir([(0, -172), (72, -166), (128, -128), (152, -64), (148, 4), (124, 64), (94, 116), (54, 154), (0, 166)])
    sheet(n + '_skull', T(smooth(base)), 'fur', z=zh, parent=h, warp=.004, tilt=.05, **kw)
    for sg in (-1, 1):
        pt = smooth([(sg * 22, -173), (sg * 74, -169), (sg * 130, -130), (sg * 155, -64), (sg * 151, 6), (sg * 125, 66), (sg * 98, 70), (sg * 72, 48), (sg * 50, 10), (sg * 36, -42), (sg * 26, -104)])
        sheet(f'{n}_patch{sg}', T(pt), 'brown', z=zh + .04, parent=h, warp=.005, tilt=.08, **kw)
    D['ears'] = {}
    for sg in (-1, 1):
        g = group(f'{n}_ear{sg}', *A(sg * 108, -138), zh, h)
        er = smooth([(sg * 78, -158), (sg * 116, -166), (sg * 160, -136), (sg * 200, -62), (sg * 222, 24), (sg * 214, 92), (sg * 180, 116), (sg * 150, 86), (sg * 138, 20), (sg * 126, -46), (sg * 100, -104)])
        sheet(f'{n}_earp{sg}', T(er), 'brown_d', z=zh + .10, parent=g, bend=(100, .06), **kw)
        D['ears'][sg] = g
    mz = mir([(0, 14), (40, 20), (78, 50), (98, 96), (84, 142), (44, 166), (0, 156)])
    D['tongue'] = sheet(n + '_tongue', T(smooth([(-24, 118), (0, 112), (24, 118), (30, 166), (18, 200), (0, 208), (-18, 200), (-30, 166)])), 'pink', z=zh + .05, parent=h, pivot=A(0, 120), **kw)
    show(D['tongue'], False)
    D['muzzle'] = sheet(n + '_muzzle', T(smooth(mz)), 'white', z=zh + .10, parent=h, thick=.03, warp=.005, tilt=.08, **kw)
    for sg in (-1, 1):
        for i, (px, py) in enumerate(((58, 84), (76, 94), (68, 74))):
            sheet(f'{n}_wh{sg}{i}', circle(*A(sg * px, py), 3.6 * s, n=10), 'brown_d', z=zh + .128, parent=h, cut=.2, seg=3, thick=.01, warp=0)
    line(n + '_mouth0', T([(0, 66), (0, 100)]), r=2.6 * s, z=zh + .125, parent=h)
    for sg in (-1, 1):
        line(f'{n}_mouth{sg}', T(smooth([(0, 100), (sg * 16, 116), (sg * 38, 118), (sg * 56, 106)], closed=False)), r=2.6 * s, z=zh + .125, parent=h)
    ns = mir([(0, 14), (30, 15), (46, 30), (38, 52), (16, 68), (0, 72)])
    D['nose'] = sheet(n + '_nose', T(smooth(ns)), 'ink', z=zh + .17, parent=h, thick=.05, warp=.004, tilt=.05, mat=material('ink', 'gloss', rough=.38, spec=.5), **kw)
    sheet(n + '_nosehl', T(smooth([(-26, 26), (-10, 22), (6, 26), (-8, 33)])), 'white', z=zh + .195, parent=h, thick=.008, tilt=0, cut=.3, seg=5, warp=0)
    D['eyes'], D['pupils'], D['lids'], D['closed'], D['brows'] = {}, {}, {}, {}, {}
    for sg in (-1, 1):
        ex, ey = sg * 64, -36
        ge = group(f'{n}_eye{sg}', *A(ex, ey), zh, h)
        sheet(f'{n}_scl{sg}', T(smooth([(ex - 33, ey), (ex - 22, ey - 28), (ex, ey - 37), (ex + 22, ey - 28), (ex + 33, ey), (ex + 22, ey + 27), (ex, ey + 35), (ex - 22, ey + 27)])), 'white', z=zh + .065, parent=ge, thick=.02, cut=.5 * s, seg=8, warp=.003)
        gp = group(f'{n}_pup{sg}', *A(ex, ey), zh, ge)
        bead(f'{n}_bead{sg}', *A(ex, ey), 23 * s, z=zh + .072, flat=.30, parent=gp)
        sheet(f'{n}_glint{sg}', circle(*A(ex - 7, ey - 9), 7.5 * s, n=12), 'white', z=zh + .072 + 23 * s / PX * .30 + .012, parent=gp, cut=.2, seg=4, thick=.006, warp=0, tilt=0)
        gl = group(f'{n}_lid{sg}', *A(ex, ey - 38), zh, ge)
        sheet(f'{n}_lidp{sg}', T(smooth([(ex - 40, ey - 8, 1), (ex - 32, ey - 34), (ex, ey - 46), (ex + 32, ey - 34), (ex + 40, ey - 8, 1), (ex, ey - 13)])), 'brown_d', z=zh + .165, parent=gl, thick=.02, cut=.5 * s, seg=9, warp=.003)
        gc = group(f'{n}_cl{sg}', *A(ex, ey), zh, ge)
        sheet(f'{n}_clp{sg}', circle(*A(ex, ey), 39 * s, 41 * s), 'brown', z=zh + .16, parent=gc, thick=.02, cut=.6 * s, seg=9, warp=.003)
        line(f'{n}_cll{sg}', T(smooth([(ex - 28, ey + 2), (ex - 12, ey + 13), (ex + 12, ey + 13), (ex + 28, ey + 2)], closed=False)), r=3.2 * s, z=zh + .185, parent=gc)
        gb = group(f'{n}_br{sg}', *A(sg * 62, -98), zh, h)
        sheet(f'{n}_brp{sg}', T(circle(sg * 62, -98, 23, 11, rot=sg * 14)), 'tan', z=zh + .06, parent=gb, thick=.02, cut=.5 * s, seg=7, warp=.003)
        D['eyes'][sg], D['pupils'][sg], D['lids'][sg], D['closed'][sg], D['brows'][sg] = ge, gp, gl, gc, gb
        show(gl, False)
        show(gc, False)
    if hat:
        g = group(n + '_hat', *A(0, -150), zh, h)
        cone = smooth([(-112, -152, 1), (-84, -232), (-24, -306), (58, -334), (140, -306), (196, -236), (206, -206, 1), (182, -204, 1), (140, -236), (112, -240), (118, -196), (116, -152, 1)])
        sheet(n + '_cone', T(cone), 'red', z=zh + .30, parent=g, kind='felt', bump=.5, **kw)
        band = smooth([(-134, -152), (-128, -182), (-60, -198), (0, -202), (60, -198), (128, -182), (134, -152), (124, -128), (60, -146), (0, -150), (-60, -146), (-124, -128)])
        sheet(n + '_band', T(band), 'white', z=zh + .36, parent=g, thick=.05, kind='felt', bump=.8, **kw)
        gp = group(n + '_pom', *A(198, -214), zh, g)
        sheet(n + '_pomp', T([(198 + (37 + (5 if i % 2 else 0)) * math.cos(i * math.pi / 13), -186 + (37 + (5 if i % 2 else 0)) * math.sin(i * math.pi / 13)) for i in range(26)]), 'white', z=zh + .40, parent=gp, thick=.06, kind='felt', bump=.8, cut=.5, seg=8)
        D['hat'], D['pom'] = g, gp
    D['s'] = s
    return D


def dog_face(D, look=(0, 0), blink=False, lid=None, wide=1.0, brow=0.0, browrot=0.0, tongue=False, wink=0):
    """Expression for one exposure. look = pupil offset in design px."""
    s, both = D['s'], blink
    for sg in (-1, 1):
        blink = both or wink == sg
        pose(D['pupils'][sg], look[0] * s, look[1] * s, s=wide)
        show(D['closed'][sg], blink)
        show(D['pupils'][sg], not blink)
        for o in D['eyes'][sg].children:
            if '_scl' in o.name:
                show(o, not blink)
        show(D['lids'][sg], lid is not None and not blink)
        if lid is not None:
            pose(D['lids'][sg], 0, lid * s, rot=0)
        pose(D['brows'][sg], 0, -brow * s, rot=-sg * browrot)
    show(D['tongue'], tongue)


# ── props shared between scenes ───────────────────────────────────────────────
def bubble(name, cx, cy, w, h, tail, text, size=74, col='red_d', z=1.0, rot=-2, paper='white', lead=1.0, font='caveatbrush'):
    """Hand-cut speech bubble with brush-pen lettering; tail = tip (x, y)."""
    g = group(name, cx, cy, z)
    n = 44
    pts = [(cx + w / 2 * math.copysign(abs(math.cos(a)) ** .62, math.cos(a)), cy + h / 2 * math.copysign(abs(math.sin(a)) ** .62, math.sin(a)))
           for a in (2 * math.pi * i / n for i in range(n))]
    ta = math.atan2((tail[1] - cy) / h, (tail[0] - cx) / w)
    wrap = lambda v: math.atan2(math.sin(v), math.cos(v))
    i0 = min(range(n), key=lambda i: abs(wrap(math.atan2((pts[i][1] - cy) / h, (pts[i][0] - cx) / w) - ta)))
    out = [tuple(tail) + (1,) if i == i0 else p for i, p in enumerate(pts)]
    sheet(name + '_p', out, paper, z=z, parent=g, thick=.035, cut=.9, seg=14, warp=0, tilt=0)
    rows = text.split('\n')
    for i, t in enumerate(rows):
        yy = cy + (i - (len(rows) - 1) / 2) * size * lead + size * .26
        letters(f'{name}_t{i}', t, cx, yy, size, col=col, font=font, z=z + .02, thick=.008, cut=.12, seg=6, rot=.9, dy=1.2, parent=g, split_marks=False, grid=999)
    g.rotation_euler.z = math.radians(-rot)
    g['tilt'] = tuple(g.rotation_euler)
    return g


def strike(name, segs, col='red', r=9, z=.42):
    """Cord that gets whipped through the words; one unbroken line over all rows."""
    pts = []
    for i, (x0, x1, y) in enumerate(segs):
        a, b = (x0 - 34, x1 + 34)
        row = [(a, y + 9), (a + (b - a) * .3, y - 7), (a + (b - a) * .66, y + 6), (b, y - 8)]
        if i % 2:
            row = [(x, yy) for x, yy in row[::-1]]
        pts += row
    path = smooth(pts, closed=False, n=14)
    ob = yarn(name, path, col, r=r, z=z)
    ob['path'] = json.dumps([list(map(float, p)) for p in path])
    ob['r'] = r
    return ob


def strike_to(ob, t):
    show(ob, t > .02)
    if t > .02 and abs(ob.get('t', -1) - t) > 1e-4:
        redraw_yarn(ob, json.loads(ob['path']), ob['r'], t1=min(1, t))
        ob['t'] = t


def words(name, rows, x, size, col, z=.07, font='bricolage800', lead=1.0, align='c', **kw):
    """rows = [(text, baseline_y[, size])]; returns list of words, each a list of objects, plus row extents."""
    ws, ext = [], []
    for i, r in enumerate(rows):
        t, y = r[0], r[1]
        sz = r[2] if len(r) > 2 else size
        wd = text_width(t, font, sz)
        ext.append((x - wd / 2 if align == 'c' else x, x + wd / 2 if align == 'c' else x + wd, y - sz * .25))
        cur = []
        for ch, obs in letters(f'{name}{i}', t, x, y, sz, col=col, font=font, z=z, align=align, **kw):
            if ch == ' ':
                ws.append(cur)
                cur = []
            else:
                cur += obs
        ws.append(cur)
    return ws, ext


def pop_words(ws, f, starts, key='w', jitter=.0):
    """Words are dropped onto the table one after the other."""
    for i, w in enumerate(ws):
        k = f - starts[i]
        show(w, k >= 0)
        for j, o in enumerate(w):
            a, b, c = nudge(f // 2 if k > 2 else f, f'{key}{i}{j}', .35 + jitter)
            if k == 0:
                pose(o, a * 3, -14 + b * 3, c * 3, dz=.5)
            elif k == 1:
                pose(o, a, 2 + b, c * 1.4)
            else:
                pose(o, a, b, c * .8)


def ball(name, x, y, r, col, z, parent=None, string=34):
    """Flat paper bauble with a cap, a band and a hanging thread."""
    g = group(name, x, y - r - string, z, parent)
    line(name + '_s', [(x, y - r - string), (x, y - r)], r=1.8, col='white', z=z + .02, parent=g)
    sheet(name + '_b', circle(x, y, r), col, z=z + .03, parent=g, cut=.8, seg=10)
    sheet(name + '_c', rrect(x - r * .24, y - r - r * .20, r * .48, r * .34, 3), 'amber', z=z + .05, parent=g, cut=.4, seg=6)
    bnd = [(x - r * .96, y - r * .16), (x - r * .3, y + r * .06), (x + r * .3, y + r * .06), (x + r * .96, y - r * .16), (x + r * .97, y + r * .14), (x + r * .3, y + r * .36), (x - r * .3, y + r * .36), (x - r * .97, y + r * .14)]
    sheet(name + '_n', smooth(bnd), 'white' if col != 'white' else 'red', z=z + .06, parent=g, cut=.5, seg=8, thick=.014)
    return g


def tree(name, cx, base, h, w, z=.5, tiers=5, lights=True, parent=None):
    """Fringed tiers, cord of real lamps, baubles. Hinge at the foot."""
    g = group(name, cx, base, z, parent)
    rng = random.Random(4)
    sheet(name + '_trunk', rrect(cx - w * .055, base - h * .16, w * .11, h * .14), 'brown_d', z=z - .1, parent=g)
    pot = [(cx - w * .17, base - h * .085, 1), (cx + w * .17, base - h * .085, 1), (cx + w * .13, base, 1), (cx - w * .13, base, 1)]
    sheet(name + '_pot', smooth(pot), 'red', z=z + .02, parent=g)
    sheet(name + '_potr', rrect(cx - w * .19, base - h * .105, w * .38, h * .034, 4), 'red_d', z=z + .06, parent=g)
    cols = ['forest', 'emerald_dd', 'emerald_d', 'emerald', 'emerald']
    top = base - h
    body = h * .89
    for i in range(tiers):
        k = tiers - 1 - i                                   # bottom tier first
        y1 = top + body * (k + 1) / tiers
        y0 = top + body * max(0, (k - .62)) / tiers
        hw = w / 2 * (.30 + .70 * ((k + 1) / tiers) ** .92)
        tw = hw * (.10 if k == 0 else .34)
        left = [(cx - tw, y0 + (0 if k else 0), 1), (cx - (tw + hw) * .45, (y0 * .45 + y1 * .55)), (cx - hw, y1 - 8, 1)]
        right = [(2 * cx - p[0],) + p[1:] for p in reversed(left)]
        teeth = max(7, int(hw / 15))
        fr = []
        for q in range(teeth * 2 + 1):
            t = q / (teeth * 2)
            x = cx + hw - 2 * hw * t
            sag = 26 * math.sin(math.pi * t)
            fr.append((x + rng.uniform(-3, 3), y1 + sag + (15 if q % 2 else -13) + rng.uniform(-4, 4), 1))
        sh = smooth(left, closed=False) + fr[::-1] + smooth(right, closed=False)
        sheet(f'{name}_t{k}', sh, cols[min(i, 4)], z=z + .10 + i * .085, parent=g, bend=(90, .07), cut=.8, seg=14, thick=.026)
    zt = z + .10 + tiers * .085 + .06
    D = dict(g=g, bulbs=[], balls=[])
    if lights:
        for i in range(4):
            v = (.24, .44, .64, .83)[i]
            yy = top + body * v
            hw = w / 2 * (.30 + .70 * v ** .92) * .80
            sg = 1 if i % 2 else -1
            path = smooth([(cx - sg * hw, yy - 34), (cx - sg * hw * .4, yy + 16), (cx + sg * hw * .25, yy + 22), (cx + sg * hw * .98, yy - 26)], closed=False, n=12)
            yarn(f'{name}_wire{i}', path, 'navy2', r=3.2, z=zt - .06, parent=g, plies=2)
            a = resample(path, 76 + i * 5, closed=False)
            for j, (bx, by) in enumerate(a):
                if 0 < j < len(a) - (0 if i else 0):
                    b = bulb(f'{name}_l{i}{j}', bx, by + 9, 9.5, 'yellow', zt + .06, strength=7, parent=g, light=5 if (j % 2 == i % 2) else 0)
                    D['bulbs'].append(b)
    spots = [(-.10, .33, 25, 'red'), (.20, .47, 28, 'white'), (-.36, .56, 27, 'amber'), (.02, .63, 31, 'red'), (.47, .70, 28, 'mint'), (-.56, .80, 31, 'red'), (-.10, .86, 28, 'mint_l'), (.34, .89, 33, 'amber'), (.72, .92, 27, 'red')]
    for i, (u, v, r, c) in enumerate(spots):
        hw = w / 2 * (.30 + .70 * v ** .92)
        D['balls'].append(ball(f'{name}_o{i}', cx + u * hw, top + body * v + 14, r, c, zt + .02, parent=g, string=16))
    D['star'] = group(name + '_starg', cx, top + 6, zt, g)
    sheet(name + '_star', star(cx, top - 18, 66, 30), 'amber', z=zt + .05, parent=D['star'], cut=.6, seg=20, thick=.05, bend=(0, .05))
    sheet(name + '_star2', star(cx, top - 18, 36, 17), 'yellow', z=zt + .12, parent=D['star'], cut=.5, seg=20, thick=.03)
    return D


def gift(name, x, y, w, h, col, rib, z=.6, parent=None):
    """(x, y) = bottom-left corner."""
    g = group(name, x + w / 2, y, z, parent)
    sheet(name + '_b', rrect(x, y - h, w, h, 3), col, z=z, parent=g, thick=.05)
    sheet(name + '_v', rrect(x + w * .42, y - h, w * .16, h), rib, z=z + .03, parent=g, thick=.014)
    sheet(name + '_h', rrect(x, y - h * .62, w, h * .15), rib, z=z + .045, parent=g, thick=.014)
    cx, cy = x + w / 2, y - h
    for sg in (-1, 1):
        lp = smooth([(cx, cy + 4, 1), (cx + sg * w * .16, cy - w * .20), (cx + sg * w * .34, cy - w * .20), (cx + sg * w * .33, cy - w * .02), (cx + sg * w * .16, cy + w * .02)])
        sheet(f'{name}_w{sg}', lp, rib, z=z + .07, parent=g, bend=(0, .05))
    sheet(name + '_k', circle(cx, cy - 1, w * .07), rib, z=z + .11, parent=g)
    return g


def snow(name, n, z0=1.2, z1=3.0, seed_=3, r=(7, 15), col='white', y0=-60, y1=1980, x0=-20, x1=1100, tilt=14):
    """Dots from a hole punch."""
    rng = random.Random(seed_)
    fl = []
    for i in range(n):
        x, y, rr = rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(*r)
        o = sheet(f'{name}{i}', circle(x, y, rr, n=14), col, z=rng.uniform(z0, z1), cut=.3, seg=5, thick=.012, tilt=tilt)
        o.visible_shadow = False
        o['v'] = (rng.uniform(8, 17), rng.uniform(0, 6.28), rng.uniform(3, 9), float(y0), float(y1), y)
        fl.append(o)
    return fl


def snow_pose(fl, f):
    for o in fl:
        v, ph, a, y0, y1, y = o['v']
        yy = y0 + (y - y0 + v * f) % (y1 - y0)
        pose(o, a * math.sin(f * .33 + ph), yy - y, rot=(f * 9 + ph * 50) % 360)


def dog_side(x, y, s=1.0, z=.9, prefix='ds', parent=None):
    """The same dog walking to the right. (x, y) = middle of the body; feet at y + 190*s."""
    T = lambda pts: shift(pts, x, y, s)
    A = lambda px, py: (x + px * s, y + py * s)
    n, D = prefix, {}
    kw = dict(cut=max(.6, .8 * s), seg=max(8, 12 * s))
    root = D['root'] = group(n, x, y, z, parent)
    D['tail'] = group(n + '_tail', *A(-146, -34), z, root)
    sheet(n + '_t1', T(smooth([(-132, -52), (-176, -84), (-204, -140), (-198, -192), (-170, -196), (-172, -146), (-146, -98), (-118, -34)])), 'brown', z=z + .02, parent=D['tail'], **kw)
    sheet(n + '_t2', T(smooth([(-205, -146), (-204, -192), (-184, -212), (-166, -196), (-170, -146), (-188, -156)])), 'fur', z=z + .05, parent=D['tail'], **kw)
    D['legs'] = []
    front = [(-23, -20), (23, -20), (24, 60), (18, 118), (32, 136), (28, 154), (-16, 154), (-22, 136), (-18, 116), (-26, 60)]
    hind = [(-42, -34), (36, -30), (38, 34), (12, 86), (14, 124), (30, 138), (26, 154), (-18, 154), (-24, 134), (-18, 92), (-44, 38)]
    for i, (px, sh, near) in enumerate(((122, front, 0), (-84, hind, 0), (92, front, 1), (-114, hind, 1))):
        g = group(f'{n}_leg{i}', *A(px, 26), z, root)
        c = ('white' if sh is front else 'fur') if near else '#e2d6c3'
        sheet(f'{n}_lp{i}', T(smooth([(px + a, 36 + b) for a, b in sh])), c, z=z + (.20 if near else -.06), parent=g, **kw)
        D['legs'].append(g)
    sheet(n + '_body', T(smooth([(-152, -40), (-104, -68), (-20, -64), (70, -74), (130, -62), (156, -10), (134, 50), (66, 70), (-20, 50), (-90, 58), (-146, 40), (-166, 0)])), 'fur', z=z + .08, parent=root, **kw)
    sheet(n + '_rump', T(smooth([(-154, -40), (-104, -70), (-56, -68), (-62, -20), (-92, 22), (-146, 38), (-168, 0)])), 'brown', z=z + .11, parent=root, **kw)
    sheet(n + '_neck', T(smooth([(84, -66), (136, -150), (214, -116), (186, -30), (138, 26), (100, 0)])), 'fur', z=z + .115, parent=root, **kw)
    v = smooth([(-66, -76), (0, -76), (92, -84), (122, -44), (122, 40), (62, 80), (-10, 62), (-70, 64), (-78, 0)])
    sheet(n + '_vest', T(v), 'emerald_d', z=z + .16, parent=root, kind='felt', bump=.6, thick=.05, **kw)
    for i, px in enumerate((-40, 8, 56)):
        sheet(f'{n}_vs{i}', T(smooth([(px - 9, -78 - i * 2), (px + 9, -79 - i * 2), (px + 12, 0), (px + 9, 60 + i * 4), (px - 9, 60 + i * 3), (px - 7, 0)])), 'mint_l', z=z + .19, parent=root, kind='felt', bump=.6, thick=.03, **kw)
    h = D['head'] = group(n + '_head', *A(150, -80), z, root)
    zh = z + .24
    D['tongue'] = sheet(n + '_tng', T(smooth([(276, -96), (304, -100), (314, -66), (304, -40), (286, -44), (276, -70)])), 'pink', z=zh - .03, parent=h, pivot=A(290, -96), **kw)
    sheet(n + '_skull', T(smooth([(140, -150), (158, -198), (206, -217), (252, -198), (276, -162), (320, -144), (340, -114), (328, -88), (282, -74), (226, -68), (172, -80), (146, -112)])), 'fur', z=zh, parent=h, **kw)
    sheet(n + '_mask', T(smooth([(137, -152), (156, -201), (206, -220), (252, -201), (268, -172), (254, -140), (216, -120), (182, -98), (148, -106)])), 'brown', z=zh + .04, parent=h, **kw)
    sheet(n + '_nose', T(smooth([(312, -148), (334, -148), (350, -130), (340, -112), (320, -118)])), 'ink', z=zh + .06, parent=h, thick=.05, mat=material('ink', 'gloss', rough=.38, spec=.5), **kw)
    line(n + '_mouth', T(smooth([(330, -96), (302, -88), (272, -92), (254, -108)], closed=False)), r=2.6 * s, z=zh + .045, parent=h)
    sheet(n + '_scl', T(circle(234, -156, 20, 22)), 'white', z=zh + .07, parent=h, cut=.4, seg=6, thick=.02)
    g = D['pupil'] = group(n + '_pup', *A(238, -155), zh, h)
    bead(n + '_bead', *A(238, -155), 14.5 * s, z=zh + .08, flat=.3, parent=g)
    sheet(n + '_gl', circle(*A(233, -161), 5 * s, n=10), 'white', z=zh + .08 + 14.5 * s / PX * .3 + .012, parent=g, cut=.1, seg=3, thick=.006, warp=0, tilt=0)
    D['closed'] = group(n + '_cl', *A(234, -156), zh, h)
    sheet(n + '_clp', T(circle(234, -156, 24, 26)), 'brown', z=zh + .15, parent=D['closed'], cut=.4, seg=6)
    line(n + '_cll', T(smooth([(218, -156), (228, -147), (242, -147), (252, -156)], closed=False)), r=2.6 * s, z=zh + .175, parent=D['closed'])
    show(D['closed'], False)
    sheet(n + '_brow', T(circle(236, -194, 15, 8, rot=8)), 'tan', z=zh + .07, parent=h, cut=.3, seg=6, thick=.02)
    D['ear'] = group(n + '_ear', *A(178, -194), zh, h)
    sheet(n + '_earp', T(smooth([(154, -200), (198, -200), (208, -152), (194, -94), (160, -58), (124, -72), (118, -118), (134, -170)])), 'brown_d', z=zh + .12, parent=D['ear'], bend=(100, .05), **kw)
    sheet(n + '_col', T(smooth([(112, -104, 1), (150, -70), (196, -58, 1), (188, -32, 1), (140, -44), (96, -80, 1)])), 'red', z=zh - .04, parent=root, **kw)
    D['tag'] = pin(n + '_tag', *A(196, -14), 46 * s, z=zh + .02, parent=root, thick=.02)
    D['hook'] = A(128, -86)
    D['s'] = s
    return D


def pine(name, x, y, h, z, parent=None, cols=('forest', 'emerald_dd', 'emerald_d'), snowy=True):
    """Little three-tier pine, foot at (x, y)."""
    g = group(name, x, y, z, parent)
    sheet(name + '_t', rrect(x - h * .03, y - h * .14, h * .06, h * .14), 'brown_d', z=z, parent=g)
    for i in range(3):
        y1 = y - h * (.12 + .25 * i)
        y0 = y1 - h * (.40 - .01 * i)
        w = h * (.26 - .055 * i)
        pts = [(x, y0, 1), (x + w * .55, (y0 + y1) / 2 + 4), (x + w, y1, 1), (x + w * .5, y1 + h * .025), (x, y1 + h * .01), (x - w * .5, y1 + h * .025), (x - w, y1, 1), (x - w * .55, (y0 + y1) / 2 + 4)]
        sheet(f'{name}_{i}', smooth(pts), cols[i], z=z + .03 + i * .05, parent=g, bend=(90, .03), cut=.8, seg=12)
        if snowy:
            sheet(f'{name}_s{i}', smooth([(x, y0 - 3, 1), (x + w * .34, y0 + (y1 - y0) * .42), (x + w * .12, y0 + (y1 - y0) * .36), (x - w * .06, y0 + (y1 - y0) * .46), (x - w * .34, y0 + (y1 - y0) * .42)]), 'white', z=z + .06 + i * .05, parent=g, cut=.7, seg=9, thick=.02)
    return g


def pin_drop(P_, f, f0, h=420):
    """A logo pin falls out of the sky and sticks."""
    k = f - f0
    show(P_['group'], k >= 0)
    dy = [-h, -h * .34, 10, -26, 4, 0]
    ro = [6, 4, 0, -5, 2, 0]
    i = min(max(k, 0), 5)
    pose(P_['group'], 0, dy[i], ro[i], sy=.90 if i == 2 else 1, sx=1.07 if i == 2 else 1)
