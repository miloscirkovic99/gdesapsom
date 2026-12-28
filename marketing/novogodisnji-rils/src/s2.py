"""2. Neću žicati za stolom."""
from cast import *
N = 48
G = {}
TOP = 1236          # table edge

def sarma(name, x, y, z, parent=None):
    """Oval dish with a heap of sarma, sauce and parsley. (x, y) = middle of the rim."""
    g = group(name, x, y, z, parent)
    sheet(name + '_foot', smooth([(x - 74, y + 34, 1), (x + 74, y + 34, 1), (x + 60, y + 52, 1), (x - 60, y + 52, 1)]), 'slate2', z=z, parent=g)
    rolls = [(-108, -22, 4, 0), (0, -26, -3, 0), (108, -22, -5, 0), (-56, -76, -6, 1), (54, -78, 5, 1), (0, -130, -2, 2)]
    tone = ['#b9a95c', '#c6b768', '#ad9c50', '#bfae60']
    for i, (dx, dy, r, k) in enumerate(rolls):
        cx, cy = x + dx, y + dy
        gg = group(f'{name}_g{i}', cx, cy, z, g)
        body = smooth([(cx - 58, cy - 16), (cx - 40, cy - 31), (cx + 40, cy - 31), (cx + 58, cy - 16), (cx + 59, cy + 16), (cx + 40, cy + 31), (cx - 40, cy + 31), (cx - 59, cy + 16)])
        sheet(f'{name}_r{i}', body, tone[i % 4], z=z + .04 + k * .08, parent=gg, bend=(90, -.08), thick=.05, cut=.8, seg=9)
        # the folded leaf: a flap and two veins
        flap = smooth([(cx - 12, cy - 31), (cx + 40, cy - 31), (cx + 57, cy - 14), (cx + 58, cy + 14), (cx + 38, cy + 30), (cx + 10, cy + 30), (cx + 22, cy), (cx + 6, cy - 14)])
        sheet(f'{name}_f{i}', flap, tone[(i + 1) % 4], z=z + .075 + k * .08, parent=gg, bend=(0, .03), thick=.016, cut=.7, seg=9)
        line(f'{name}_v{i}', smooth([(cx - 50, cy + 6), (cx - 26, cy - 2), (cx - 4, cy + 4)], closed=False), r=1.6, col='#8d7d3a', z=z + .095 + k * .08, parent=gg)
        line(f'{name}_w{i}', smooth([(cx - 42, cy - 14), (cx - 22, cy - 18), (cx - 6, cy - 12)], closed=False), r=1.4, col='#8d7d3a', z=z + .095 + k * .08, parent=gg)
        gg.rotation_euler.z = math.radians(-r)
    sauce = smooth([(x - 150, y + 6), (x - 96, y - 4), (x - 40, y + 8), (x + 30, y - 2), (x + 96, y + 8), (x + 150, y + 2), (x + 140, y + 26), (x, y + 32), (x - 140, y + 26)])
    sheet(name + '_sauce', sauce, '#c4502c', z=z + .24, parent=g, thick=.02)
    for i, (px, py) in enumerate([(-20, -158), (10, -166), (-2, -148)]):
        lf = smooth([(x + px, y + py + 12), (x + px - 13, y + py + 3), (x + px - 9, y + py - 11), (x + px, y + py - 5), (x + px + 9, y + py - 12), (x + px + 14, y + py + 3)])
        sheet(f'{name}_pr{i}', lf, 'emerald', z=z + .30, parent=g, cut=.5, seg=6, thick=.016, bend=(0, .03))
    sheet(name + '_dish', smooth([(x - 186, y + 4, 1), (x - 90, y + 16), (x + 90, y + 16), (x + 186, y + 4, 1), (x + 150, y + 36), (x + 80, y + 46), (x - 80, y + 46), (x - 150, y + 36)]), 'white', z=z + .28, parent=g, thick=.04)
    for i in range(7):
        sheet(f'{name}_d{i}', circle(x - 114 + i * 38, y + 31 - abs(i - 3) * 1.6, 7, n=12), 'red' if i % 2 else 'emerald_d', z=z + .32, parent=g, cut=.2, seg=4, thick=.01)
    return g

def bread(name, x, y, z):
    """Česnica: round loaf with cut-out ornaments."""
    g = group(name, x, y, z)
    sheet(name + '_board', rrect(x - 168, y + 22, 336, 26, 10), 'wood_d', z=z, parent=g, kind='wood', thick=.05)
    sheet(name + '_loaf', smooth([(x - 146, y + 22, 1), (x - 150, y - 24), (x - 108, y - 78), (x, y - 98), (x + 108, y - 78), (x + 150, y - 24), (x + 146, y + 22, 1)]), '#c98645', z=z + .05, parent=g, thick=.05, bend=(0, -.08))
    for i, a in enumerate((-60, -20, 20, 60)):
        cx = x + a * 1.55
        cy = y - 52 + abs(a) * .36
        sheet(f'{name}_lf{i}', shift(smooth([(0, -30, 1), (15, -4), (0, 28, 1), (-15, -4)]), cx, cy, rot=a * .55), '#e6b877', z=z + .11, parent=g, cut=.6, seg=8, bend=(0, .03))
    sheet(name + '_rim', smooth([(x - 149, y - 2), (x, y - 12), (x + 149, y - 2), (x + 147, y + 14), (x, y + 6), (x - 147, y + 14)]), '#e6b877', z=z + .10, parent=g, thick=.03)
    return g

def biscuit(name, x, y, z, parent):
    pts = smooth([(x - 40, y - 11), (x - 52, y - 32), (x - 80, y - 28), (x - 84, y - 6), (x - 74, y), (x - 84, y + 8), (x - 78, y + 30), (x - 52, y + 32), (x - 40, y + 12), (x + 40, y + 12), (x + 52, y + 32), (x + 80, y + 28), (x + 84, y + 6), (x + 74, y), (x + 84, y - 8), (x + 78, y - 30), (x + 52, y - 32), (x + 40, y - 11)])
    g = group(name, x, y, z, parent)
    sheet(name + '_b', pts, '#d9a05b', z=z, parent=g, thick=.05, cut=.6, seg=9)
    for i in range(3):
        sheet(f'{name}_h{i}', circle(x - 26 + i * 26, y, 4.4, n=10), 'brown', z=z + .02, parent=g, cut=.2, seg=3, thick=.01)
    return g

def setup():
    G['lo'], G['bg'] = lamps()
    sheet('wall', rrect(-200, -200, 1480, 1900), 'emerald_dd', z=-.08, cut=0, grid=200, warp=0, tilt=0)
    # paper-chain bunting
    bun = smooth([(-60, 92), (180, 214), (420, 196), (560, 120), (760, 220), (980, 200), (1140, 96)], closed=False, n=14)
    yarn('bun', bun, 'cream', r=3.6, z=.03, plies=2)
    b = resample(bun, 92, closed=False)
    for i, (x, y) in enumerate(b[1:-1]):
        c = ['red', 'mint', 'cream', 'amber'][i % 4]
        sheet(f'fl{i}', [(x - 34, y + 2), (x + 34, y + 4), (x + 2, y + 74)], c, z=.05, cut=.8, seg=16, pivot=(x, y), bend=(90, .06))
    # window with night outside
    G['t'], G['ext'] = words('t', [('Neću žicati', 412, 150), ('za stolom.', 562, 156)], 540, 150, 'cream', z=.03)
    G['dog'] = dog_front(520, 1066, 1.34, z=.10, body=False)
    # table
    sheet('cloth', rrect(-120, TOP, 1320, 900), 'white', z=.98, cut=1.0, seg=50, thick=.04, warp=.012)
    for i in range(10):
        sheet(f'cv{i}', rrect(-46 + i * 128, TOP + 4, 62, 900), '#ee9a96', z=1.03, cut=.8, seg=50, thick=.010, warp=0, tilt=0)
    for j in range(6):
        y = TOP + 74 + j * 128
        sheet(f'ch{j}', rrect(-120, y, 1320, 62), '#ee9a96', z=1.045, cut=.8, seg=50, thick=.010, warp=0, tilt=0)
        for i in range(10):
            sheet(f'cx{i}{j}', rrect(-46 + i * 128, y, 62, 62), 'red', z=1.06, cut=.7, seg=30, thick=.010, warp=0, tilt=0)
    # doily edge
    sc = []
    for i in range(27):
        x = -80 + i * 48
        sc += [(x, TOP + 40), (x + 12, TOP + 62), (x + 36, TOP + 62)]
    sheet('doily', [(-120, TOP - 12), (1220, TOP - 12), (1220, TOP + 40)] + sc[::-1] + [(-120, TOP + 40)], 'cream', z=1.09, cut=.5, seg=12, thick=.022, warp=.004, tilt=0)
    for i in range(26):
        sheet(f'dh{i}', circle(-32 + i * 48, TOP + 40, 7, n=12), '#d9cfbd', z=1.10, cut=.2, seg=4, thick=.006, warp=0, tilt=0)
    G['sarma'] = sarma('sarma', 850, TOP - 44, 1.22)
    G['bread'] = bread('bread', 172, TOP - 40, 1.2)
    # paws hooked over the edge
    G['paws'] = {}
    for sg in (-1, 1):
        x = 520 + sg * 152
        g = group(f'pw{sg}', x, TOP + 30, 1.2)
        sheet(f'pwp{sg}', smooth([(x - 48, TOP - 6), (x - 40, TOP - 34), (x, TOP - 44), (x + 40, TOP - 34), (x + 48, TOP - 6), (x + 44, TOP + 34), (x, TOP + 44), (x - 44, TOP + 34)]), 'white', z=1.18, parent=g, thick=.05)
        for q in (-1, 1):
            line(f'pwl{sg}{q}', [(x + q * 16, TOP + 8), (x + q * 17, TOP + 38)], r=2.4, z=1.225, parent=g)
        G['paws'][sg] = g
    # steam: three curls of tracing paper
    G['steam'] = []
    for i in range(3):
        x, y = 786 + i * 62, 1000 - (i % 2) * 30
        st = smooth([(x - 7, y + 58, 1), (x - 22, y + 24), (x + 12, y - 10), (x - 8, y - 48), (x + 4, y - 74, 1), (x + 10, y - 46), (x + 30, y - 8), (x - 2, y + 26), (x + 8, y + 58, 1)])
        G['steam'].append(sheet(f'steam{i}', st, 'white', z=1.6 + i * .02, bend=(90, .10), thick=.012, cut=.6, seg=10))
    # somebody's hand with a biscuit
    h = G['hand'] = group('hand', -120, 900, 1.9)
    S = lambda p: shift([(-q[0],) + tuple(q[1:]) for q in p], 322, 1096)
    sheet('sleeve', S(smooth([(196, -118, 1), (232, -40, 1), (600, -196, 1), (560, -330, 1)])), 'red', z=1.92, parent=h, kind='felt', bump=.6, thick=.06)
    sheet('cuff', S(smooth([(168, -112), (196, -128), (242, -38), (212, -20)])), 'red_d', z=1.97, parent=h, kind='felt', bump=.8, thick=.06)
    sheet('palm', S(smooth([(186, -88), (120, -78), (60, -52), (6, -34), (-6, -18), (10, -8), (62, -22), (52, -4), (30, 14), (36, 30), (62, 24), (110, -2), (166, -20), (208, -44)])), 'skin', z=1.88, parent=h, thick=.05, cut=.7, seg=10)
    line('fing', S(smooth([(62, -22), (96, -34), (124, -36)], closed=False)), r=2.0, col='skin2', z=1.915, parent=h)
    G['bis'] = biscuit('bis', 366, 1090, 1.80, h)
    G['strike'] = strike('strike', G['ext'], z=.12)
    G['say'] = bubble('say', 700, 722, 600, 176, (640, 868), '„Samo gledam.“', size=100, z=1.3, rot=2)
    G['crumb'] = [sheet(f'cr{i}', circle(520 + d, 1196 + e, r, n=8), '#d9a05b', z=1.3, cut=1, seg=4, thick=.02) for i, (d, e, r) in enumerate([(-58, 6, 7), (-20, 24, 5), (34, 12, 8), (72, 28, 5), (6, -4, 5)])]

def pose_at(f):
    flicker(G['lo'], f)
    pop_words(G['t'], f, [-2, 0, 2, 4], 't')
    D = G['dog']
    up = keys(f, (4, 440), (7, 138), (8, 150), (13, 150), (16, -12), (17, 0))
    tilt = keys(f, (18, 0), (21, 9), (24, 9), (27, -10), (40, -9), (42, 0))
    chew = f >= 44
    a, b, c = nudge(f // 2, 'h', .35)
    pose(D['root'], a, up + b + (5 if chew and f % 2 else 0), 0)
    pose(D['head'], 0, 0, tilt + c * .4)
    for sg in (-1, 1):
        pose(D['ears'][sg], rot=-tilt * .7 + sg * keys(f, (4, -20), (8, 4), (13, 0), (16, -20), (18, 5), (20, 0)))
    big = keys(f, (18, .92), (23, 1.36), (42, 1.36), (44, .9))
    if f < 9: look = (-14, 2)
    elif f < 13: look = (15, 3)
    elif f < 22: look = (13, 9)
    elif f < 37: look = (0, -7)
    elif f < 44: look = (-12, 8)
    else: look = (0, 0)
    dog_face(D, look=look, wide=big, blink=f in (12, 31) or chew, brow=keys(f, (18, 0), (23, 15), (42, 15), (44, 2)), browrot=keys(f, (18, 0), (23, 20), (42, 20), (44, 0)))
    for sg in (-1, 1):
        for o in D['eyes'][sg].children:
            if '_scl' in o.name:
                pose(o, s=keys(f, (18, 1), (23, 1.20), (42, 1.20), (44, 1)))
        k = f - (17 if sg < 0 else 19)
        show(G['paws'][sg], k >= 0)
        pose(G['paws'][sg], 0, -16 if k == 0 else (4 if k == 1 else 0))
    for i, o in enumerate(G['steam']):
        q = (f // 2 + i) % 4
        pose(o, [0, 5, 0, -5][q], -q * 5, [0, 5, 0, -5][q], sx=[1, 1.08, 1, .92][q])
    show(G['hand'], 35 <= f)
    t = keys(f, (35, 1), (40, 0), (44, 0), (47, 1.1))
    a, b, c = nudge(f, 'hand', .8)
    pose(G['hand'], 24 - 470 * t + a, 52 - 60 * t + b, c * .3)
    show(G['bis'], 35 <= f < 44)
    show(G['crumb'], f >= 44)
    for i, o in enumerate(G['crumb']):
        pose(o, 0, min(0, (f - 46) * 8), rot=i * 40)
    strike_to(G['strike'], keys(f, (27, 0), (31, 1)) if f > 27 else 0)
    k = f - 32
    show(G['say'], k >= 0)
    pose(G['say'], 0, 0, 0 if k > 1 else (5 if k == 0 else -2), s=1.0 if k > 1 else (.86 if k == 0 else 1.05))
