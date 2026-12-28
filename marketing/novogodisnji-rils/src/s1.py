"""1. Neću dirati jelku."""
from cast import *
N = 48
G = {}

def setup():
    G['lo'], G['bg'] = lamps()
    sheet('wall', rrect(-200, -200, 1480, 1900), 'mint_xl', z=-.08, cut=0, grid=200, warp=0, tilt=0)
    for i in range(9):                                        # wallpaper strips
        sheet(f'st{i}', rrect(-60 + i * 146, -200, 62, 1900), '#cdeee3', z=-.05, cut=1.0, seg=60, thick=.02, warp=.002, tilt=0)
    sheet('floor', [(-200, 1490), (1280, 1478), (1280, 2300), (-200, 2300)], 'wood', z=.0, kind='wood', cut=.8, seg=70, thick=.05, bump=.25)
    for i, y in enumerate((1590, 1720, 1870)):
        line(f'fl{i}', [(-100, y), (1180, y - 6)], r=2.0, col='wood_d', z=.03)
    sheet('skirt', rrect(-200, 1452, 1480, 44), 'white', z=.05, cut=.8, seg=80, thick=.05)
    sheet('rug', circle(330, 1648, 300, 66), 'mint', z=.06, cut=1.2, seg=16, thick=.03)
    sheet('rug2', circle(330, 1648, 246, 46), 'mint_l', z=.10, cut=1.2, seg=16, thick=.02)
    G['t'], G['ext'] = words('t', [('Neću dirati', 400, 150), ('jelku.', 556, 172)], 540, 150, 'navy2', z=.03)
    G['tree'] = tree('tree', 756, 1622, 960, 560, z=.45)
    G['g1'] = gift('g1', 868, 1690, 150, 118, 'red', 'white', z=.78)
    G['g2'] = gift('g2', 590, 1700, 122, 90, 'kraft', 'emerald_d', z=.82)
    G['dog'] = dog_front(292, 1150, 1.02, z=.55, prefix='dog')
    # the poking paw replaces the right foreleg
    s, x, y = 1.02, 292, 1150
    g = G['paw'] = group('paw', x + 58 * s, y + 262 * s, 1.0)
    arm = smooth([(36, 250), (54, 236), (76, 244), (150, 250), (214, 246), (250, 236), (276, 250), (276, 282), (248, 296), (212, 288), (150, 292), (80, 292), (44, 284)])
    sheet('armp', shift(arm, x, y, s), 'white', z=1.0, parent=g, cut=.8, seg=12)
    for q in (0, 1):
        line(f'armt{q}', shift([(256, 256 + q * 15), (276, 257 + q * 15)], x, y, s), r=1.8, z=1.035, parent=g)
    show(g, False)
    G['strike'] = strike('strike', G['ext'], z=.12)
    G['say'] = bubble('say', 706, 884, 590, 206, (452, 1046), '„Sama je pala.“', size=102, z=1.5, rot=-3)
    st = G['fall'] = group('fallstar', 292, 960, 1.3)
    sheet('fst1', star(292, 960, 66, 30), 'amber', z=1.3, parent=st, cut=.6, seg=20, thick=.05, bend=(0, .05))
    sheet('fst2', star(292, 960, 36, 17), 'yellow', z=1.38, parent=st, cut=.5, seg=20, thick=.03)
    G['roll'] = [ball(f'rb{i}', *p, z=.10, string=0) for i, p in enumerate([(800, 1752, 33, 'red'), (900, 1806, 30, 'mint'), (760, 1838, 27, 'amber')])]

def pose_at(f):
    T, D = G['tree'], G['dog']
    flicker(G['lo'], f)
    pop_words(G['t'], f, [-2, 0, 3], 't')
    crash = 26
    # tree
    ang = keys(f, (17, 0), (18, 3), (19, -1.5), (20, 1.5), (21, 5), (22, 10), (23, 20), (24, 38), (25, 62), (26, 86), (27, 80), (28, 87), (29, 85))
    a, b, c = nudge(f, 'tree', .10)
    pose(T['g'], 0, 0, ang + c * .4)
    for i, o in enumerate(T['balls']):
        sw = 0
        if i == 5:
            sw = keys(f, (14, 0), (15, 26), (16, -14), (17, 8), (18, 24), (19, -10))
        pose(o, rot=sw - ang * (.75 if ang < 60 else 1.0) * (1 if ang > 2 else 0) + nudge(f // 2, f'b{i}', .8)[0])
    for i, o in enumerate(T['bulbs']):
        on = (i + f // 4) % 2 == 0 and f < crash
        m = o.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        m.default_value = 7 if on else .55
        if 'lamp' in o:
            bpy.data.objects[o['lamp']].data.energy = 5 if on else .2
    show(T['star'], f < 24)
    # the paw: slow, slow, tap … tap
    pawing = 9 <= f < 28
    show(D['legs'][1], not pawing)
    show(G['paw'], pawing)
    pose(G['paw'], keys(f, (9, 0), (13, 6), (14, 26), (15, 10), (17, 8), (18, 34), (19, 16), (27, 8)), 0, keys(f, (9, 74), (11, 40), (13, 14), (14, 8), (15, 15), (17, 13), (18, 5), (19, 12), (24, 16), (27, 60)))
    # poker face
    if f < 5: look, lid = (0, 0), None
    elif f < 8: look, lid = (16, 4), None
    elif f < 20: look, lid = (0, 0), 0
    elif f < 25: look, lid = (15, -4), None
    elif f < 30: look, lid = (0, 0), None
    elif f < 37: look, lid = (0, 0), 2
    elif f < 42: look, lid = (16, 5), 0
    else: look, lid = (0, 0), 2
    dog_face(D, look=look, lid=lid, blink=f in (4, 30, 42), wide=.72 if 25 <= f < 30 else 1, brow=0 if f < 20 else 13 if f < 30 else 2, browrot=0 if f < 25 else 12)
    hit = keys(f, (29, 0), (30, 9), (32, 0))
    a, b, c = nudge(f // 2, 'h', .35)
    pose(D['head'], a, b + hit, c * .4 + keys(f, (30, 0), (33, -4)))
    for sg in (-1, 1):
        pose(D['ears'][sg], rot=sg * keys(f, (24, 0), (26, -22), (28, 5), (30, -9), (32, 0)))
    pose(D['tail'], rot=keys(f, (0, 0), (2, 6), (4, 0), (6, 6), (8, 0)) if f < 9 else 0)
    # the star comes back down
    show(G['fall'], f >= 27)
    pose(G['fall'], keys(f, (27, 60), (30, 0)), keys(f, (27, -560), (28, -400), (29, -170), (30, 12), (32, 0)), keys(f, (27, -80), (30, 12), (33, 9)))
    for i, o in enumerate(G['roll']):
        show(o, f >= 26)
        d = [(-560, 30), (-330, 60), (-520, 40)][i]
        t = ease(f, 26, 39 + i * 2)
        t = 1 - (1 - min(1, max(0, (f - 26) / (14 + i * 2)))) ** 2
        pose(o, d[0] * t, d[1] * t - abs(math.sin(min(1, t * 1.2) * 9)) * 40 * (1 - t), rot=0)
        o.rotation_euler.z = math.radians(-d[0] * t / 33 * 57)
    strike_to(G['strike'], keys(f, (29, 0), (33, 1)) if f > 29 else 0)
    show(G['say'], f >= 32)
    k = f - 32
    pose(G['say'], 0, 0, 0 if k > 1 else (-5 if k == 0 else 2), s=1.0 if k > 1 else (.86 if k == 0 else 1.05))
    # thud
    cam = bpy.data.objects['cam']
    q = max(0, 1 - (f - crash) / 5) if f >= crash else 0
    cam.location.x, cam.location.y = .09 * q * (-1) ** f, .16 * q * (-1) ** (f // 1 + 1)
