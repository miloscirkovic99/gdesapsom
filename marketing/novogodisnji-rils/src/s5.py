"""Kraj: Srećni novogodišnji i božićni praznici!"""
from cast import *
from s4 import person, pine, snowcap, window
N = 76
G = {}

def person_back(name, x, y, coat, hat, brim, scarf, hair, long=False, z=.9):
    """Seated on the bench, seen from behind. (x, y) = nape of the neck."""
    g = group(name, x, y + 250, z)
    T = lambda pts: shift(pts, x, y)
    kw = dict(cut=.8, seg=12)
    sheet(name + '_b', T(smooth([(-58, 6), (0, -6), (58, 6), (104, 48), (122, 150), (120, 330, 1), (-120, 330, 1), (-122, 150), (-104, 48)])), coat, z=z, parent=g, kind='felt', bump=.35, thick=.05, **kw)
    line(name + '_s', T([(0, 60), (1, 320)]), r=2.2, col='navy0', z=z + .055, parent=g)
    h = group(name + '_h', x, y, z, g)
    if long:
        sheet(name + '_hr', T(smooth([(-64, -84), (0, -104), (64, -84), (76, -20), (72, 76), (36, 92), (0, 86), (-36, 92), (-72, 76), (-76, -20)])), hair, z=z + .16, parent=h, **kw)
    else:
        sheet(name + '_hr', T(smooth([(-58, -84), (0, -104), (58, -84), (62, -40), (48, 2), (0, 14), (-48, 2), (-62, -40)])), hair, z=z + .08, parent=h, **kw)
        for sg in (-1, 1):
            sheet(f'{name}_e{sg}', T(circle(sg * 64, -42, 12, 17)), 'skin', z=z + .07, parent=h, **kw)
    sheet(name + '_hat', T(smooth([(-70, -72, 1), (-60, -134), (-22, -166), (22, -166), (60, -134), (70, -72, 1), (0, -82)])), hat, z=z + .20, parent=h, kind='felt', bump=.6, thick=.05, **kw)
    sheet(name + '_br', T(smooth([(-76, -80), (-68, -106), (0, -114), (68, -106), (76, -80), (68, -58), (0, -68), (-68, -58)])), brim, z=z + .25, parent=h, kind='felt', bump=.7, thick=.05, **kw)
    sheet(name + '_pm', T([((27 + (4 if i % 2 else 0)) * math.cos(i * math.pi / 10), -184 + (27 + (4 if i % 2 else 0)) * math.sin(i * math.pi / 10)) for i in range(20)]), 'cream', z=z + .28, parent=h, kind='felt', bump=.8, thick=.05, cut=.4, seg=6)
    if not long:
        sheet(name + '_sc', T(smooth([(-66, -4), (0, 8), (66, -4), (74, 22), (62, 44), (0, 54), (-62, 44), (-74, 22)])), scarf, z=z + .14, parent=g, kind='felt', bump=.7, thick=.05, **kw)
        sheet(name + '_sd', T(smooth([(24, 34), (56, 32), (66, 130), (60, 172), (26, 174), (30, 120)])), scarf, z=z + .11, parent=g, kind='felt', bump=.7, thick=.05, **kw)
    return dict(root=g, head=h)

def setup():
    G['lo'], G['bg'] = lamps(key=.80, fill=.36, cool='#b9cdf5')
    sheet('sky', rrect(-200, -200, 1480, 2320), 'navy2', z=-.60, cut=0, grid=200, warp=0, tilt=0)
    rng = random.Random(8)
    G['stars'] = []
    for i in range(46):
        x, y = rng.uniform(20, 1060), rng.uniform(30, 1010)
        if 240 < y < 1030 and 90 < x < 990: continue
        r = rng.uniform(4, 8)
        G['stars'].append(sheet(f'st{i}', star(x, y, r * 2, r * .8, n=4) if i % 4 == 0 else circle(x, y, r, n=9), ['cream', 'yellow', 'mint_l'][i % 3], z=-.56, cut=.2, seg=4, thick=.02, emit=.12))
    # Beograd in the distance: Avalski toranj, Hram, Geneks – and Petrovaradin's clock
    c1, c2 = '#3a4f78', '#324567'
    sheet('hills', smooth([(-100, 1700, 1), (-100, 1270), (90, 1225), (300, 1250), (560, 1215), (820, 1250), (1000, 1230), (1200, 1260), (1200, 1700, 1)]), '#2a3a5a', z=-.52, cut=1.2, seg=26, warp=.004)
    av = [(150, 1240), (158, 1010), (146, 1004), (146, 960), (158, 952), (163, 860), (167, 780), (171, 860), (176, 952), (188, 960), (188, 1004), (176, 1010), (184, 1240)]
    av = shift(av, -52, 150)
    sheet('avala', av, c1, z=-.46, cut=.6, seg=40, warp=.003)
    sheet('avr', rrect(94, 1126, 42, 9), 'amber', z=-.43, cut=.3, thick=.012, emit=.5)
    ge = [(286, 1260), (286, 1000), (300, 990), (344, 990), (358, 1000), (358, 1046), (392, 1046), (392, 1030), (404, 1022), (436, 1022), (448, 1030), (448, 1260)]
    ge = shift(ge, 132, 62)
    sheet('genex', ge, c1, z=-.45, cut=.6, seg=40, warp=.003)
    sheet('genx2', shift(smooth([(296, 992), (300, 966), (344, 966), (348, 992)]), 132, 62), c1, z=-.44, cut=.5, seg=9)
    # Petrovaradin's 'drunk' clock: the long hand tells the hours, the short one the minutes
    kx = 190
    sheet('sat', [(kx - 33, 1440), (kx - 31, 1130), (kx + 31, 1130), (kx + 33, 1440)], '#4a628f', z=-.44, cut=.6, seg=40, warp=.003)
    sheet('satg', rrect(kx - 40, 1124, 80, 11, 2), '#56709f', z=-.41, cut=.5, seg=20, thick=.03)
    sheet('satr', smooth([(kx - 38, 1125, 1), (kx - 18, 1090), (kx - 11, 1072, 1), (kx + 11, 1072, 1), (kx + 18, 1090), (kx + 38, 1125, 1)]), 'red_d', z=-.42, cut=.6, seg=10)
    sheet('satl', smooth([(kx - 10, 1074, 1), (kx - 10, 1058, 1), (kx, 1040, 1), (kx + 10, 1058, 1), (kx + 10, 1074, 1)]), 'red_d', z=-.40, cut=.4, seg=8)
    sheet('satf', circle(kx, 1166, 25), '#ffe9b0', z=-.40, cut=.4, seg=7, thick=.015, emit=.55)
    line('sath', [(kx, 1170), (kx, 1145)], r=2.4, col='navy0', z=-.36)
    mh = G['minute'] = group('minute', kx, 1166, -.36)
    line('satm', [(kx, 1169), (kx, 1152)], r=2.2, col='red_d', z=-.355, parent=mh)
    hx, hy = 946, 1152
    sheet('hram', smooth([(hx - 150, 1270, 1), (hx - 150, hy + 40, 1), (hx - 122, hy + 14), (hx - 94, hy + 40, 1), (hx - 78, hy + 40, 1), (hx - 78, hy + 6, 1), (hx - 70, hy - 46), (hx - 38, hy - 82), (hx, hy - 94), (hx + 38, hy - 82), (hx + 70, hy - 46), (hx + 78, hy + 6, 1), (hx + 78, hy + 40, 1), (hx + 94, hy + 40, 1), (hx + 122, hy + 14), (hx + 150, hy + 40, 1), (hx + 150, 1270, 1)]), c1, z=-.45, cut=.6, seg=12, warp=.003)
    for i, (a, b, k) in enumerate(((0, -94, 1), (-122, 14, .6), (122, 14, .6))):
        sheet(f'crx{i}', rrect(hx + a - 2.5 * k, hy + b - 36 * k, 5 * k, 38 * k), 'amber', z=-.42, cut=.1, thick=.012, emit=.25)
        sheet(f'cry{i}', rrect(hx + a - 10 * k, hy + b - 25 * k, 20 * k, 5 * k), 'amber', z=-.415, cut=.1, thick=.012, emit=.25)
    blocks = [(-30, 1190, 92), (150, 1176, 78), (232, 1220, 90), (330, 1190, 74), (584, 1160, 84), (672, 1206, 70), (742, 1170, 66)]
    for i, (x, y, w) in enumerate(blocks):
        sheet(f'bl{i}', rrect(x, y, w, 1420 - y), c2, z=-.40 + (i % 2) * .03, cut=.7, seg=40, warp=.003)
    G['win'] = []
    lit = [(x + 12 + a * 22, y + 16 + b * 28) for (x, y, w) in blocks for a in range(int((w - 14) // 22)) for b in range(5)]
    lit += [(432 + a * 18, 1078 + b * 26) for a in range(3) for b in range(8)] + [(536 + a * 18, 1132 + b * 26) for a in range(2) for b in range(6)]
    lit += [(hx - 48 + a * 24, hy + 62 + b * 34) for a in range(5) for b in range(3)] + [(hx - 40 + a * 20, hy - 14) for a in range(5)]
    for i, (x, y) in enumerate(lit):
        if rng.random() < .50:
            G['win'].append(sheet(f'w{i}', rrect(x, y, 9, 13), '#ffd584', z=-.345 if i < 90 else -.415, cut=.2, seg=6, thick=.008, warp=0, tilt=0, emit=.55))
    # park
    sheet('sn0', smooth([(-120, 2100, 1), (-120, 1380), (140, 1346), (420, 1384), (760, 1340), (1000, 1378), (1200, 1350), (1200, 2100, 1)]), '#c8dcea', z=-.18, cut=1.4, seg=24)
    for i, (x, y, h) in enumerate(((28, 1500, 340), (118, 1474, 220), (1046, 1500, 330), (962, 1470, 210))):
        pine(f'pn{i}', x, y, h, -.05 + (i % 2) * .1)
    sheet('sn1', smooth([(-120, 2100, 1), (-120, 1550), (200, 1506), (540, 1540), (860, 1502), (1200, 1550), (1200, 2100, 1)]), 'white', z=.22, cut=1.4, seg=24)
    # bench
    for sg in (-1, 1):
        sheet(f'bl_l{sg}', rrect(540 + sg * 318 - 13, 1400, 26, 280), 'navy1', z=.42, cut=.6)
        sheet(f'bl_f{sg}', smooth([(540 + sg * 318 - 40, 1688, 1), (540 + sg * 318 - 18, 1660), (540 + sg * 318 + 18, 1660), (540 + sg * 318 + 40, 1688, 1)]), 'navy1', z=.44, cut=.6)
    G['a'] = person_back('a', 296, 1290, 'amber', 'emerald_d', 'mint_l', 'mint_l', '#3a2419', long=True, z=.62)
    G['b'] = person_back('b', 786, 1276, '#c8453f', '#46689e', 'yellow', 'yellow', '#5a3a26', z=.66)
    # the dog between them, back to us
    x, y, s = 540, 1356, .66
    A = lambda px, py: (x + px * s, y + py * s)
    T = lambda p: shift(p, x, y, s)
    kw = dict(cut=.8, seg=11)
    d = G['d'] = group('d', *A(0, 420), .70)
    sheet('d_b', T(smooth(mir([(0, 96), (60, 108), (104, 170), (126, 280), (132, 400), (0, 408)]))), 'emerald_d', z=.78, parent=d, kind='felt', bump=.6, thick=.05, **kw)
    for i, yy in enumerate((196, 262, 328)):
        sheet(f'd_v{i}', T(smooth([(-128 + i * -2, yy), (0, yy - 8), (128 + i * 2, yy), (128 + i * 2, yy + 20), (0, yy + 12), (-128 - i * 2, yy + 20)])), 'mint_l', z=.815, parent=d, kind='felt', bump=.6, **kw)
    sheet('d_c', T(smooth([(-84, 124, 1), (0, 148), (84, 124, 1), (90, 152, 1), (0, 178), (-90, 152, 1)])), 'red', z=.86, parent=d, **kw)
    hb = G['hback'] = group('hback', *A(0, 128), .7, d)
    sheet('hb_s', T(smooth(mir([(0, -172), (72, -166), (128, -128), (152, -64), (148, 4), (118, 70), (70, 120), (0, 138)]))), 'brown', z=1.0, parent=hb, **kw)
    sheet('hb_w', T(smooth([(-20, -172), (20, -172), (30, -60), (16, 40), (0, 72), (-16, 40), (-30, -60)])), 'fur', z=1.035, parent=hb, **kw)
    G['eb'] = {}
    for sg in (-1, 1):
        g = G['eb'][sg] = group(f'eb{sg}', *A(sg * 108, -138), .7, hb)
        sheet(f'eb_{sg}', T(smooth([(sg * 78, -158), (sg * 116, -166), (sg * 160, -136), (sg * 200, -62), (sg * 222, 24), (sg * 214, 92), (sg * 180, 116), (sg * 150, 86), (sg * 138, 20), (sg * 126, -46), (sg * 100, -104)])), 'brown_d', z=1.10, parent=g, bend=(100, .06), **kw)
    def hat(par, z):
        g = group(f'hat{z}', *A(0, -150), .7, par)
        sheet(f'hc{z}', T(smooth([(-112, -152, 1), (-84, -232), (-24, -306), (58, -334), (140, -306), (196, -236), (206, -206, 1), (182, -204, 1), (140, -236), (112, -240), (118, -196), (116, -152, 1)])), 'red', z=z, parent=g, kind='felt', bump=.5, **kw)
        sheet(f'hb{z}', T(smooth([(-134, -152), (-128, -182), (-60, -198), (0, -202), (60, -198), (128, -182), (134, -152), (124, -128), (60, -146), (0, -150), (-60, -146), (-124, -128)])), 'white', z=z + .06, parent=g, thick=.05, kind='felt', bump=.8, **kw)
        gp = group(f'hp{z}', *A(198, -214), .7, g)
        sheet(f'hq{z}', T([(198 + (37 + (5 if i % 2 else 0)) * math.cos(i * math.pi / 13), -186 + (37 + (5 if i % 2 else 0)) * math.sin(i * math.pi / 13)) for i in range(26)]), 'white', z=z + .10, parent=gp, thick=.06, kind='felt', bump=.8, cut=.5, seg=8)
        return gp
    G['pomb'] = hat(hb, 1.25)
    G['front'] = dog_front(x, y, s, z=.76, body=False, hat=True, prefix='df', parent=d)
    # his paws come up over the backrest when he turns
    G['pw'] = []
    for sg in (-1, 1):
        px = 540 + sg * 74
        g = group(f'pw{sg}', px, 1476, 1.85)
        sheet(f'pwp{sg}', smooth([(px - 28, 1462), (px - 23, 1444), (px, 1437), (px + 23, 1444), (px + 28, 1462), (px + 26, 1488), (px, 1495), (px - 26, 1488)]), 'white', z=1.86, parent=g, thick=.05, cut=.7, seg=9)
        for q in (-1, 1):
            line(f'pwl{sg}{q}', [(px + q * 9, 1472), (px + q * 10, 1491)], r=1.8, z=1.895, parent=g)
        G['pw'].append(g)
    # slats in front of everybody
    for i, yy in enumerate((1462, 1524, 1586)):
        sheet(f'sl{i}', rrect(196, yy, 688, 46, 6), 'wood', z=1.62 + i * .004, kind='wood', cut=.9, seg=60, thick=.07, tilt=.05)
        for sg in (-1, 1):
            sheet(f'nl{i}{sg}', circle(540 + sg * 318, yy + 23, 6, n=9), 'navy1', z=1.70, cut=.2, seg=4)
        snowcap(f'sc{i}', 200, 880, yy + 4, None, 1.69, d=8) if i == 0 else None
    # tail, below the backrest
    tl = G['tail'] = group('tl', 538, 1640, 1.0)
    U = lambda p: shift(p, 0, 60)
    sheet('tl1', U(smooth([(516, 1568), (560, 1568), (572, 1616), (612, 1652), (660, 1654), (664, 1688), (604, 1694), (546, 1664)])), 'brown', z=1.50, parent=tl, **kw)
    sheet('tl2', U(smooth([(628, 1648), (664, 1650), (690, 1664), (686, 1684), (654, 1692), (628, 1690), (638, 1668)])), 'fur', z=1.54, parent=tl, **kw)
    sheet('sn2', smooth([(-120, 2150, 1), (-120, 1772), (200, 1746), (520, 1780), (840, 1744), (1200, 1786), (1200, 2150, 1)]), 'white', z=1.75, cut=1.5, seg=26, thick=.05, warp=.01, tilt=0)
    for i, (px, py) in enumerate([(210, 1852), (300, 1824), (404, 1858), (500, 1830), (604, 1864), (700, 1834), (800, 1868)]):
        for q, (a, b, r) in enumerate(((0, 0, 13), (-14, -15, 6), (-5, -23, 6), (7, -23, 6), (16, -13, 6))):
            sheet(f'pr{i}{q}', circle(px - b, py + a, r, r * .85), '#b9c8da', z=1.775, cut=.3, seg=5, thick=.006, warp=0, tilt=0)
    # greeting: coloured kvačice
    M = ['red', 'amber', 'mint', 'emerald']
    t = []
    for nm, txt, yy, sz in (('g0', 'Srećni', 398, 186), ('g1', 'novogodišnji', 520, 128), ('g2', 'i božićni', 640, 128), ('g3', 'praznici!', 798, 186)):
        ws, _ = words(nm, [(txt, yy)], 540, sz, 'cream', z=-.53, marks=M)
        t += ws
    G['t'] = t
    # lock-up from the app: pin + name, then the address
    sz = 84
    w = text_width('Gde sa psom', 'bricolage700', sz)
    x0 = 540 - (w + 88) / 2
    G['pin'] = pin('lg', x0 + 28, 896, 82, z=-.50, thick=.05)
    G['nm'] = flat(letters('nm', 'Gde sa psom', x0 + 88, 936, sz, col='white', font='bricolage700', z=-.53, align='l'))
    G['url'] = flat(letters('url', 'gdesapsom.com', 540, 1012, 62, col='mint', font='bricolage700', z=-.53, track=1.5))
    # a string of lamps, zig-zagging over the street
    wire = smooth([(-60, 66), (150, 176), (400, 196), (540, 120), (690, 196), (930, 178), (1140, 60)], closed=False, n=14)
    yarn('wire', wire, 'navy0', r=3.2, z=-.40, plies=2)
    G['bulbs'] = []
    for i, (a, b) in enumerate(resample(wire, 82, closed=False)[1:-1]):
        G['bulbs'].append(bulb(f'lb{i}', a, b + 15, 12, ['yellow', 'red', 'emerald', 'amber'][i % 4], -.30, strength=3, light=6 if i % 3 == 1 else 0))
    G['snow'] = snow('sb', 26, -.590, -.580, seed_=5, r=(4, 7), col='#6075a3', y1=1300, tilt=2) + snow('sn', 17, 2.0, 3.4, r=(5, 10), y0=1060) \
        + snow('sl', 4, 2.0, 3.4, seed_=2, r=(5, 10), x1=56) + snow('sr', 4, 2.0, 3.4, seed_=4, r=(5, 10), x0=1024)

def pose_at(f):
    flicker(G['lo'], f)
    snow_pose(G['snow'], f * .8)
    pop_words(G['t'], f, [0, 4, 7, 8, 12], 't')
    P_ = G['pin']
    pin_drop(P_, f, 22, h=360)
    for i, o in enumerate(G['nm']):
        k = f - 25 - i // 3
        show(o, k >= 0)
        pose(o, 0, -10 if k == 0 else 0, dz=.3 if k == 0 else 0)
    for i, o in enumerate(G['url']):
        k = f - 31 - i // 5
        show(o, k >= 0)
        pose(o, 0, -8 if k == 0 else 0, dz=.2 if k == 0 else 0)
    for i, o in enumerate(G['win']):
        o.hide_render = (i * 7 + f // 6) % 23 == 0
    for i, o in enumerate(G['stars']):
        pose(o, s=1.25 if (i * 5 + f // 3) % 9 == 0 else 1, rot=(i * 5 + f // 3) % 9 * 5)
    for i, b in enumerate(G['bulbs']):
        on = (i + f // 4) % 2 == 0
        b.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3 if on else .8
        if 'lamp' in b:
            bpy.data.objects[b['lamp']].data.energy = 6 if on else 1.5
    # tail: metronome
    fast = f >= 40
    pose(G['tail'], rot=([-16, -4, 10, -4][f % 4] if fast else [-10, -6, 0, 6, 0, -6][(f // 2) % 6]))
    turn = 40
    lean = keys(f, (52, 0), (58, 1))
    a, b, c = nudge(f // 2, 'a', .3)
    pose(G['a']['root'], a, 0, 3.2 * lean + .5 * math.sin(f * .26))
    pose(G['b']['root'], b, 0, -3.2 * lean + .5 * math.sin(f * .26 + 2))
    pose(G['a']['head'], rot=5 * lean + keys(f, (12, 0), (16, -4), (24, -4), (28, 0)))
    pose(G['b']['head'], rot=-5 * lean + keys(f, (14, 0), (18, 4), (26, 4), (30, 0)))
    show(G['hback'], f < turn)
    show(G['front']['root'], f >= turn)
    for i, g in enumerate(G['pw']):
        q = f - turn - 3 - i * 2
        show(g, q >= 0)
        pose(g, 0, -12 if q == 0 else 3 if q == 1 else 0)
    pose(G['minute'], rot=-30 if f < 16 else -20 if f < 32 else -10 if f < 48 else 0)      # midnight falls on the last chord
    pose(G['hback'], rot=keys(f, (8, 0), (12, -7), (20, -7), (24, 6), (33, 6), (36, 0)))
    pose(G['pomb'], rot=8 * math.sin(f * .9))
    for o in G['d'].children:                       # he sits up to look over the backrest
        if o.name.split('_')[0] == 'd':
            pose(o, 0, keys(f, (turn, 0), (turn + 3, -38), (turn + 5, -32)) if f >= turn else 0)
    D = G['front']
    if f >= turn:
        k = f - turn
        dog_face(D, look=(0, 0), blink=k in (0, 9), tongue=k >= 12, wink=1 if 62 <= f < 67 else 0, brow=keys(k, (2, 0), (5, 11), (20, 6)), browrot=5, wide=1.08)
        pose(D['head'], 0, keys(k, (0, 8), (3, -58), (5, -50)), keys(k, (0, -8), (3, 3), (5, 0), (11, 0), (14, 9), (26, 9), (30, 0)))
        pose(D['pom'], rot=[12, -10, 6, -3][k] if k < 4 else 5 * math.sin(f * .8))
        for sg in (-1, 1):
            pose(D['ears'][sg], rot=sg * keys(k, (0, -26), (2, 8), (4, -5), (6, 0)))
