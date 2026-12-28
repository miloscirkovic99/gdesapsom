"""3. Neću spavati u krevetu."""
from cast import *
N = 48
G = {}
OFF, ON = 12, 24

def pawpad(name, x, y, s, z, parent, rot=0):
    """Sole of a paw with toe beans, facing the camera."""
    g = group(name, x, y, z, parent)
    T = lambda p: shift(p, x, y, s)
    sheet(name + '_a', T(smooth([(-44, 8), (-40, -30), (0, -46), (40, -30), (44, 8), (30, 42), (0, 50), (-30, 42)])), 'white', z=z, parent=g, thick=.05, cut=.7, seg=9)
    sheet(name + '_p', T(smooth([(-21, 16), (-11, -1), (11, -1), (21, 16), (12, 27), (-12, 27)])), 'pink', z=z + .02, parent=g, thick=.02, cut=.4, seg=7)
    for i, (a, b) in enumerate(((-27, -8), (-10, -24), (10, -24), (27, -8))):
        sheet(f'{name}_t{i}', T(circle(a, b, 7.5, 10)), 'pink', z=z + .02, parent=g, thick=.02, cut=.3, seg=5)
    g.rotation_euler.z = math.radians(-rot)
    g['tilt'] = tuple(g.rotation_euler)
    return g

def sleeper(name, x, y, z, s=1.0, rot=0, parent=None):
    """Somebody's human, asleep. (x, y) = middle of the face."""
    g = group(name, x, y + 90 * s, z, parent)
    T = lambda p: shift(p, x, y, s)
    kw = dict(cut=.8, seg=11)
    sheet(name + '_hb', T(smooth([(-104, 10), (-112, -58), (-70, -118), (0, -132), (70, -118), (112, -58), (104, 10), (60, 40), (-60, 40)])), 'navy1', z=z, parent=g, **kw)
    for sg in (-1, 1):
        sheet(f'{name}_ear{sg}', T(circle(sg * 88, 8, 17, 22)), 'skin', z=z + .03, parent=g, **kw)
    sheet(name + '_face', T(smooth([(-84, -30), (-60, -84), (0, -98), (60, -84), (84, -30), (78, 34), (44, 84), (0, 98), (-44, 84), (-78, 34)])), 'skin', z=z + .06, parent=g, **kw)
    sheet(name + '_fr', T(smooth([(-92, -18, 1), (-94, -72), (-46, -116), (18, -120), (76, -96), (97, -34), (90, -12, 1), (68, -54), (26, -62), (-14, -48), (-52, -58), (-76, -40)])), 'navy1', z=z + .10, parent=g, **kw)
    for sg in (-1, 1):
        line(f'{name}_e{sg}', T(smooth([(sg * 20, 4), (sg * 33, 14), (sg * 48, 12), (sg * 56, 2)], closed=False)), r=3.0 * s, z=z + .10, parent=g)
        sheet(f'{name}_ck{sg}', T(circle(sg * 50, 36, 15, 11)), 'pink', z=z + .085, parent=g, cut=.4, seg=6, thick=.01)
    sheet(name + '_n', T(smooth([(-7, 10), (0, 4), (8, 14), (12, 30), (0, 35), (-10, 30)])), 'skin2', z=z + .09, parent=g, thick=.02, cut=.4, seg=6)
    m = sheet(name + '_m', T(circle(2, 58, 11, 13)), 'red_d', z=z + .09, parent=g, thick=.012, cut=.4, seg=5)
    g.rotation_euler.z = math.radians(-rot)
    g['tilt'] = tuple(g.rotation_euler)
    return g, m

def quilt(name, outer, z, parent, cx, cy, rot=0, fold=None):
    """Emerald blanket with appliqué diamonds."""
    g = group(name, cx, cy, z, parent)
    sheet(name + '_q', smooth(outer), 'emerald_d', z=z, parent=g, thick=.07, warp=.012, tilt=.05, cut=1.3, seg=22, kind='felt', bump=.55)
    return g

def setup():
    G['lo'], G['bg'] = lamps()
    sheet('floor', rrect(-200, -200, 1480, 2320), 'navy3', z=-.10, cut=0, grid=200, warp=0, tilt=0)
    G['t'], G['ext'] = words('t', [('Neću spavati', 400, 146), ('u krevetu.', 548, 154)], 540, 150, 'cream', z=.0)
    # rug, basket
    sheet('rug', circle(196, 1392, 236, 226), 'mint', z=-.06, cut=1.4, seg=18, thick=.03, kind='felt', bump=.6)
    sheet('rug2', circle(196, 1392, 196, 187), 'mint_l', z=-.02, cut=1.4, seg=18, thick=.03, kind='felt', bump=.6)
    # bed
    X0, X1 = 356, 1010
    sheet('hb', smooth([(X0 - 34, 792, 1), (X0 - 30, 700), (X0 + 60, 664), (683, 646), (X1 - 60, 664), (X1 + 30, 700), (X1 + 34, 792, 1)]), 'wood', z=.10, kind='wood', cut=1, seg=20, thick=.10)
    sheet('frame', rrect(X0 - 20, 720, X1 - X0 + 40, 1010, 14), 'wood_d', z=.12, kind='wood', cut=1, seg=30, thick=.08)
    sheet('mat', rrect(X0, 736, X1 - X0, 968, 26), 'white', z=.24, cut=1.2, seg=26, thick=.10, warp=.02)
    sheet('pil', smooth([(X0 + 34, 772), (X0 + 60, 756), (683, 764), (X1 - 60, 756), (X1 - 34, 772), (X1 - 40, 860), (X1 - 32, 950), (X1 - 60, 966), (683, 956), (X0 + 60, 966), (X0 + 32, 950), (X0 + 40, 860)]), PIN_IN, z=.40, cut=1.2, seg=18, thick=.12, warp=.05, bend=(0, -.10), kind='felt', bump=.25)
    # slippers
    for i, (x, r) in enumerate(((262, -10), (322, 6))):
        g = group(f'sl{i}', x, 1010, .1)
        sheet(f'sla{i}', smooth([(x - 27, 1050), (x - 30, 970), (x, 938), (x + 30, 970), (x + 27, 1050), (x, 1070)]), 'red_d', z=.02, parent=g, kind='felt', bump=.6)
        sheet(f'slb{i}', smooth([(x - 32, 1000), (x - 32, 966), (x, 930), (x + 32, 966), (x + 32, 1000), (x, 990)]), 'red', z=.08, parent=g, kind='felt', bump=.6, thick=.05)
        sheet(f'slc{i}', circle(x, 962, 13), 'white', z=.14, parent=g, kind='felt', bump=.8, thick=.05, cut=1, seg=6)
        g.rotation_euler.z = math.radians(-r)
    # ── lights on, act one: everybody where they should be
    A = G['A'] = group('A', 540, 960, 0)
    G['h1'], G['m1'] = sleeper('h1', 683, 850, .56, 1.0, rot=3, parent=A)
    q = [(X0 - 26, 992), (X0 + 120, 976), (683, 984), (X1 - 120, 974), (X1 + 26, 990), (X1 + 34, 1200), (X1 + 22, 1500), (X1 + 30, 1724), (683, 1736), (X0 - 30, 1722), (X0 - 20, 1450), (X0 - 34, 1200)]
    quilt('q1', q, .74, A, 683, 1360)
    dia = lambda nm, pts, par, z: [sheet(f'{nm}{i}', [(x, y - 54), (x + 40, y), (x, y + 54), (x - 40, y)], c, z=z, parent=par, cut=.9, seg=18, thick=.024, warp=.004) for i, (x, y, c) in enumerate(pts)]
    grid = [(X0 + 70 + i * 128 + (64 if j % 2 else 0), 1160 + j * 122, ['mint', 'cream', 'red'][(i + j) % 3]) for j in range(5) for i in range(5 if j % 2 == 0 else 4)]
    dia('dA', grid, A, .785)
    sheet('foldA', smooth([(X0 - 30, 984), (X0 + 120, 968), (683, 976), (X1 - 120, 966), (X1 + 30, 982), (X1 + 32, 1068), (683, 1082), (X0 - 32, 1070)]), 'mint_l', z=.86, parent=A, thick=.07, cut=1.2, seg=20, kind='felt', bump=.3)
    for sg in (-1, 1):
        x = 683 + sg * 128
        sheet(f'handA{sg}', smooth([(x - 30, 1012), (x - 24, 972), (x, 958), (x + 24, 972), (x + 30, 1012), (x, 1034)]), 'skin', z=.94, parent=A, thick=.04, cut=.6, seg=9)
    # basket (it stays, empty, when the light comes back) with the innocent party
    sheet('bk', smooth([(30, 1330), (60, 1270), (196, 1242), (332, 1270), (362, 1330), (356, 1470), (300, 1540), (196, 1556), (92, 1540), (36, 1470)]), 'kraft', z=.04, thick=.10, cut=1.2, seg=16, kind='wood', bump=.5)
    sheet('bk2', smooth([(62, 1340), (90, 1294), (196, 1272), (302, 1294), (330, 1340), (322, 1456), (280, 1508), (196, 1522), (112, 1508), (70, 1456)]), 'red', z=.10, thick=.05, cut=1.2, seg=16, kind='felt', bump=.6)
    G['d1'] = dog_front(196, 1378, .74, z=.20, body=False, prefix='d1', parent=A)
    # ── act two: the usual
    B = G['B'] = group('B', 540, 960, 0)
    G['h2'], G['m2'] = sleeper('h2', 930, 858, .56, .94, rot=17, parent=B)
    sheet('armB', smooth([(980, 1000), (1016, 990), (1050, 1070), (1062, 1180), (1052, 1262), (1016, 1262), (1010, 1170), (988, 1080)]), '#8fb7e8', z=.60, parent=B, thick=.05, cut=.9, seg=12)
    sheet('hanB', smooth([(1012, 1250), (1056, 1250), (1060, 1300), (1040, 1326), (1016, 1316), (1006, 1286)]), 'skin', z=.58, parent=B, thick=.04, cut=.6, seg=9)
    sheet('torB', smooth([(880, 960), (960, 950), (1006, 1000), (1016, 1200), (1000, 1400), (900, 1400), (872, 1200)]), '#8fb7e8', z=.52, parent=B, thick=.05, cut=.9, seg=16)
    qb = [(850, 1190), (930, 1230), (1030, 1200), (1048, 1400), (1036, 1730), (800, 1744), (560, 1734), (390, 1746), (350, 1700), (420, 1600), (600, 1560), (760, 1500), (820, 1360)]
    quilt('q2', qb, .66, B, 900, 1500)
    dia('dB', [(930, 1320, 'mint'), (966, 1450, 'cream'), (890, 1500, 'red'), (980, 1590, 'mint'), (860, 1630, 'cream'), (740, 1610, 'mint'), (630, 1660, 'red'), (930, 1690, 'red'), (770, 1700, 'cream'), (500, 1690, 'cream')], B, .705)
    # the dog: belly up, all four corners of the bed
    x, y = 590, 900
    dg = G['dogB'] = group('dogB', x, 1200, .8, B)
    kw = dict(cut=1.0, seg=14)
    tail = G['tailB'] = group('tailB', x - 10, 1590, .8, dg)
    sheet('tB', smooth([(x - 30, 1570), (x + 16, 1566), (x + 6, 1650), (x - 40, 1712), (x - 96, 1722), (x - 92, 1688), (x - 54, 1668)]), 'brown', z=.84, parent=tail, **kw)
    sheet('tB2', smooth([(x - 60, 1672), (x - 44, 1712), (x - 96, 1726), (x - 122, 1706), (x - 96, 1684)]), 'fur', z=.87, parent=tail, **kw)
    for sg in (-1, 1):                                          # hind legs
        g = G[f'hl{sg}'] = group(f'hl{sg}', x + sg * 74, 1500, .8, dg)
        sheet(f'hlp{sg}', smooth([(x + sg * 30, 1450), (x + sg * 96, 1404), (x + sg * 168, 1420), (x + sg * 206, 1500), (x + sg * 214, 1590), (x + sg * 168, 1606), (x + sg * 130, 1556), (x + sg * 60, 1580)]), 'brown' if sg > 0 else 'fur', z=.90, parent=g, **kw)
        pawpad(f'hf{sg}', x + sg * 196, 1604, 1.0, .97, g, rot=sg * -14)
    tor = [(x, 990), (x + 96, 1010), (x + 128, 1120), (x + 138, 1290), (x + 128, 1440), (x + 74, 1548), (x, 1572), (x - 74, 1548), (x - 128, 1440), (x - 138, 1290), (x - 128, 1120), (x - 96, 1010)]
    sheet('torD', smooth(tor), 'fur', z=1.00, parent=dg, thick=.05, bend=(0, -.12), **kw)
    sheet('sideD', smooth([(x + 40, 992), (x + 97, 1010), (x + 130, 1120), (x + 140, 1290), (x + 130, 1440), (x + 92, 1520), (x + 70, 1440), (x + 92, 1300), (x + 70, 1150)]), 'brown', z=1.045, parent=dg, thick=.03, bend=(0, -.06), **kw)
    sheet('sideE', smooth([(x - 138, 1240), (x - 96, 1262), (x - 84, 1340), (x - 104, 1420), (x - 130, 1420), (x - 140, 1330)]), 'brown', z=1.045, parent=dg, thick=.03, **kw)
    # a heart on the belly, like the one in the logo
    hx, hy = x - 14, 1300
    G['belly'] = sheet('belly', smooth([(hx, hy + 44, 1), (hx - 38, hy + 8), (hx - 44, hy - 20), (hx - 24, hy - 36), (hx, hy - 18, 1), (hx + 24, hy - 36), (hx + 44, hy - 20), (hx + 38, hy + 8)]), 'tan', z=1.07, parent=dg, thick=.03, cut=.7, seg=9)
    for sg in (-1, 1):                                          # forelegs flopped open
        g = G[f'fl{sg}'] = group(f'fl{sg}', x + sg * 84, 1080, 1.0, dg)
        sheet(f'flp{sg}', smooth([(x + sg * 48, 1052), (x + sg * 92, 1036), (x + sg * 150, 1086), (x + sg * 196, 1150), (x + sg * 178, 1190), (x + sg * 132, 1170), (x + sg * 70, 1118)]), 'white', z=1.12, parent=g, **kw)
        pawpad(f'ff{sg}', x + sg * 196, 1184, .92, 1.17, g, rot=sg * 150)
    G['d2'] = dog_front(x, y, 1.06, z=.86, body=False, prefix='d2', parent=dg)
    G['d2']['head'].rotation_euler.z = math.radians(9)
    col = smooth([(x - 84, 1012, 1), (x - 40, 1034), (x, 1040), (x + 40, 1034), (x + 84, 1012, 1), (x + 88, 1040, 1), (x + 44, 1064), (x, 1072), (x - 44, 1064), (x - 88, 1040, 1)])
    sheet('colB', col, 'red', z=1.16, parent=dg, **kw)
    # Z z z
    G['z'] = []
    for i, (zx, zy, zs) in enumerate(((800, 742, 60), (862, 690, 80), (938, 630, 104))):
        g = group(f'z{i}', zx, zy, .9)
        letters(f'zz{i}', 'z', zx, zy + zs * .28, zs, col='amber', z=.9, rot=6, parent=g)
        G['z'].append(g)
    # eyes in the dark (their own light)
    e = G['eyes'] = group('eyes', 196, 1351, 2.2)
    for sg in (-1, 1):
        sheet(f'ew{sg}', circle(196 + sg * 47, 1351, 25, 28), 'white', z=2.2, parent=e, emit=.95, cut=.5, seg=7, thick=.01)
        bead(f'eb{sg}', 196 + sg * 47, 1351, 16, z=2.22, flat=.2, parent=e)
    sl = G['sil'] = group('sil', 196, 1378, 2.1, e)
    for sg in (-1, 1):
        sheet(f'sle{sg}', shift(smooth([(sg * 78, -158), (sg * 116, -166), (sg * 160, -136), (sg * 200, -62), (sg * 222, 24), (sg * 214, 92), (sg * 180, 116), (sg * 150, 86), (sg * 138, 20), (sg * 126, -46), (sg * 100, -104)]), 196, 1378, .74), 'navy0', z=2.13, parent=sl, cut=.7, seg=9)
    sheet('slh', shift(smooth(mir([(0, -172), (72, -166), (128, -128), (152, -64), (148, 4), (124, 64), (94, 116), (54, 154), (0, 166)])), 196, 1378, .74), 'navy0', z=2.10, parent=sl, cut=.7, seg=9)
    for o in e.children_recursive: o.visible_shadow = False
    G['strike'] = strike('strike', G['ext'], z=.09)
    G['say'] = bubble('say', 206, 1196, 350, 316, (412, 1010), '„Bilo\nmi je\nhladno.“', size=88, z=1.75, rot=-3, lead=.92)

def pose_at(f):
    dark = OFF <= f < ON
    lo, bg = G['lo'], G['bg']
    flicker(lo, f)
    lo.data.color = lin('#fff0dc')
    bg.inputs[1].default_value = .36
    if dark:
        lo.data.energy = lo['base'] * .018
        lo.data.color = lin('#9db8ff')
        bg.inputs[0].default_value = (*lin('#5a7ad0'), 1)
        bg.inputs[1].default_value = .085
    else:
        bg.inputs[0].default_value = (*lin('#d3e2ff'), 1)
    pop_words(G['t'], f, [-2, 0, 2, 4], 't')
    show(G['A'], f < ON)
    show(G['B'], f >= ON)
    show(G['eyes'], dark)
    if f < ON:
        dog_face(G['d1'], look=(0, 0) if f < 4 else (15, -9) if f < 8 else (0, 0), blink=f == 4 or dark, lid=0 if 8 <= f else None)
        for o in G['d1']['root'].children_recursive:
            if dark and f - OFF >= 2: o.hide_render = True
    if dark:
        k = f - OFF
        path = [(0, 0), (0, 0), (118, -46), (118, -46), (236, -150), (236, -150), (352, -300), (352, -300), (398, -462), (398, -462), (398, -462), (398, -462)]
        dx, dy = path[k]
        hop = -16 if k in (2, 4, 6, 8) else 0
        pose(G['eyes'], dx, dy + hop, 5 if k in (2, 6) else -5 if k in (4, 8) else 0)
        for o in G['eyes'].children:
            if o.name != 'sil':
                pose(o, sy=.12 if k in (1, 10) else 1, sx=1)
        show(G['eyes'], k < 11)
        show(G['sil'], 2 <= k < 11)
    if f >= ON:
        k = f - ON
        br = math.sin(k * .55)
        pose(G['belly'], 0, 0, 0, sx=1 + .025 * br, sy=1 + .008 * br)
        dog_face(G['d2'], blink=True, tongue=True)
        kick = (k % 9) in (5, 7)
        pose(G['hl1'], rot=-9 if kick else 0)
        pose(G['hl-1'], rot=5 if (k % 9) in (6,) else 0)
        pose(G['fl-1'], rot=4 * br)
        pose(G['tailB'], rot=6 * math.sin(k * .8))
        G['d2']['head'].rotation_euler.z = math.radians(9 + br * 1.2)
        for sg in (-1, 1):
            pose(G['d2']['ears'][sg], rot=sg * -14 + br)
        if k == 0:
            G['dogB'].location.y = G['dogB']['rest'][1] + .12
        else:
            pose(G['dogB'], 0, 0)
    for i, g in enumerate(G['z']):
        q = (f // 3) % 4
        show(g, (not dark) and i < q + (0 if f < ON else 1) and f < 47)
        a, b, c = nudge(f // 2, f'z{i}', 1.0)
        pose(g, a - (0 if f < ON else 0), b, c * 3)
    sn = 1 + .35 * math.sin(f * .8)
    pose(G['m1'], s=1, sy=sn); pose(G['m2'], s=1, sy=sn)
    strike_to(G['strike'], keys(f, (27, 0), (31, 1)) if f > 27 else 0)
    k = f - 32
    show(G['say'], k >= 0)
    pose(G['say'], 0, 0, 0 if k > 1 else (-5 if k == 0 else 2), s=1.0 if k > 1 else (.86 if k == 0 else 1.05))
