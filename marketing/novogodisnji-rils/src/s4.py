"""4. Idem svuda sa svojim ljudima. – Mi znamo gde."""
from cast import *
N = 64
G = {}
GY = 1566          # pavement line
V = 33             # px the town moves per exposure

def window(name, x, y, w, h, par, z, frame='white', glow='#ffd584', e=.5, cols=2, rows=2, arch=False):
    pts = rrect(x, y, w, h, 4)
    if arch:
        pts = [(x, y + h, 1), (x, y + w * .42, 1), (x + w * .14, y + w * .12), (x + w / 2, y), (x + w * .86, y + w * .12), (x + w, y + w * .42, 1), (x + w, y + h, 1)]
        pts = smooth(pts)
    big = shift(pts, s=1 + 20 / w, about=(x + w / 2, y + h / 2))
    sheet(name + '_f', big, frame, z=z, parent=par, thick=.03, cut=.7)
    sheet(name + '_g', pts, glow, z=z + .02, parent=par, thick=.012, cut=.5, emit=e, bump=.15)
    for i in range(1, cols):
        sheet(f'{name}_v{i}', rrect(x + w * i / cols - 4, y, 8, h), frame, z=z + .05, parent=par, thick=.02, cut=.4)
    for j in range(1, rows):
        sheet(f'{name}_h{j}', rrect(x, y + h * j / rows - 4, w, 8), frame, z=z + .055, parent=par, thick=.02, cut=.4)

def snowcap(name, x0, x1, y, par, z, d=26):
    rng = random.Random(name)
    n = max(4, int((x1 - x0) / 52))
    low = [(x1 - (x1 - x0) * i / n, y + d * (rng.uniform(.75, 1.35) if i % 2 else .45)) for i in range(n + 1)]
    sheet(name, smooth([(x0 - 6, y - 4), (x0 + 14, y - 24), ((x0 + x1) / 2, y - 30), (x1 - 14, y - 24), (x1 + 6, y - 4)] + low), 'white', z=z, parent=par, thick=.05, cut=1, seg=13)

def wreath(name, x, y, r, par, z):
    for i in range(14):
        a = i * math.tau / 14
        sheet(f'{name}{i}', shift(smooth([(0, -r * .42, 1), (r * .2, 0), (0, r * .42, 1), (-r * .2, 0)]), x + r * math.cos(a), y + r * math.sin(a), rot=math.degrees(a) + 28), ['forest', 'emerald', 'emerald_d'][i % 3], z=z + (i % 3) * .015, parent=par, cut=.4, seg=6, thick=.02)
    for i in range(5):
        a = i * math.tau / 5 + .4
        sheet(f'{name}b{i}', circle(x + r * math.cos(a), y + r * math.sin(a), r * .14, n=9), 'red', z=z + .06, parent=par, cut=.2, seg=4)

def cup_sign(name, x, y, col, z, par):
    sheet(name + '_a', smooth([(x - 40, y - 26, 1), (x + 34, y - 26, 1), (x + 27, y + 10), (x + 8, y + 24), (x - 14, y + 24), (x - 33, y + 10)]), col, z=z, parent=par, cut=.5, seg=8)
    sheet(name + '_b', [smooth([(x + 26, y - 20), (x + 58, y - 22), (x + 62, y + 2), (x + 40, y + 13), (x + 22, y + 10)]), smooth([(x + 32, y - 9), (x + 47, y - 10), (x + 49, y - 1), (x + 38, y + 3), (x + 30, y + 1)])[::-1]], col, z=z - .02, parent=par, cut=.3, seg=5)
    sheet(name + '_c', smooth([(x - 58, y + 28), (x - 3, y + 26), (x + 52, y + 28), (x + 40, y + 37), (x - 46, y + 37)]), col, z=z, parent=par, cut=.4, seg=8)
    for sg in (-1, 1):
        a = x + sg * 118
        for q, (u, v, r) in enumerate(((0, 6, 14), (-17, -8, 6.5), (-6, -18, 6.5), (7, -18, 6.5), (18, -8, 6.5))):
            sheet(f'{name}_p{sg}{q}', circle(a + u, y + v, r, r * .9), 'mint', z=z, parent=par, cut=.3, seg=5)

def cutlery(name, x, y, col, z, par):
    F = [(-5, 38, 1), (-7, 6), (-19, -8), (-19, -38, 1), (-12, -38, 1), (-11, -14, 1), (-4, -14, 1), (-3.5, -38, 1), (3.5, -38, 1), (4, -14, 1), (11, -14, 1), (12, -38, 1), (19, -38, 1), (19, -8), (7, 6), (5, 38, 1)]
    K = [(-6, 38, 1), (-7, 4, 1), (-9, 2, 1), (-8, -22), (6, -40, 1), (7, 38, 1)]
    P = lambda pts, dx: smooth(shift(pts, x + dx, y))
    sheet(name + '_pl', circle(x, y, 33), 'mint', z=z - .01, parent=par, cut=.5, seg=8)
    sheet(name + '_pi', circle(x, y, 21), 'white', z=z + .015, parent=par, cut=.4, seg=7, thick=.012)
    sheet(name + '_f', P(F, -66), col, z=z, parent=par, cut=.4, seg=7)
    sheet(name + '_k', P(K, 66), col, z=z, parent=par, cut=.4, seg=7)
    for sg in (-1, 1):
        sheet(f'{name}_d{sg}', star(x + sg * 164, y, 24, 11), 'amber', z=z, parent=par, cut=.4, seg=9)

def bed_sign(name, x, y, col, z, par):
    sheet(name + '_h', rrect(x - 74, y - 28, 13, 58, 4), col, z=z, parent=par, cut=.4, seg=9)
    sheet(name + '_m', rrect(x - 66, y + 2, 138, 16, 3), col, z=z + .01, parent=par, cut=.4, seg=9)
    sheet(name + '_l', rrect(x + 60, y - 2, 13, 32, 3), col, z=z, parent=par, cut=.4, seg=9)
    sheet(name + '_p', rrect(x - 56, y - 15, 36, 18, 8), 'mint_l', z=z + .02, parent=par, cut=.4, seg=7)
    sheet(name + '_q', smooth([(x - 14, y + 4, 1), (x - 12, y - 14), (x + 20, y - 19), (x + 62, y - 10), (x + 66, y + 4, 1)]), 'red', z=z + .03, parent=par, cut=.5, seg=8)

def flag(name, P_, text, sz=66):
    """White paper ribbon tucked behind a pin, the way a map names a place."""
    x, y, r = P_['x'], P_['y'], 222 * P_['k']
    a, b = x + r + 14, x + r + 14 + text_width(text, 'bricolage700', sz)
    sheet(name + '_b', [(x + 10, y - 47), (b + 46, y - 51), (b + 20, y - 1), (b + 48, y + 47), (x + 10, y + 44)], 'white', z=.585, parent=P_['group'], thick=.03, cut=.8, seg=22, warp=.004, tilt=.1)
    letters(name + '_t', text, a, y + 20, sz, col='navy2', font='bricolage700', z=.60, align='l', parent=P_['group'], thick=.03, rot=.8, dy=.8)

def cafe(x, par):
    z = .10
    par = G['b0'] = group('b0', x, GY, 0, par)
    sheet('c_w', rrect(x - 290, 850, 580, GY - 850), 'cream', z=z, parent=par, cut=1, seg=40, thick=.06)
    sheet('c_c', rrect(x - 308, 838, 616, 34, 4), 'tan', z=z + .06, parent=par, thick=.06)
    snowcap('c_s', x - 310, x + 310, 838, par, z + .14)
    for i, dx in enumerate((-190, 0, 190)):
        window(f'c_u{i}', x + dx - 44, 912, 88, 112, par, z + .05, frame='emerald_dd')
    sheet('c_sign', rrect(x - 176, 1070, 352, 100, 10), 'navy2', z=z + .08, parent=par, thick=.06, kind='wood', tint=.5)
    cup_sign('c_l', x - 6, 1121, 'cream', z + .13, par)
    window('c_win', x - 236, 1286, 262, 190, par, z + .05, frame='brown_d', cols=3, rows=1)
    cup = smooth([(x - 142, 1386, 1), (x - 68, 1386, 1), (x - 76, 1440), (x - 105, 1452), (x - 134, 1440)])
    sheet('c_cup', cup, 'white', z=z + .10, parent=par)
    sheet('c_hd', smooth([(x - 70, 1396), (x - 46, 1398), (x - 46, 1424), (x - 76, 1430), (x - 74, 1420), (x - 58, 1416), (x - 58, 1408), (x - 72, 1406)]), 'white', z=z + .09, parent=par, cut=.4, seg=6)
    sheet('c_door', rrect(x + 84, 1270, 140, GY - 1270, 6), 'emerald_dd', z=z + .05, parent=par, kind='wood', tint=.6)
    sheet('c_dg', rrect(x + 106, 1294, 96, 120, 4), '#ffd584', z=z + .08, parent=par, emit=.5, cut=.5, thick=.012)
    wreath('c_wr', x + 154, 1354, 36, par, z + .12)
    sheet('c_kn', circle(x + 104, 1444, 8, n=10), 'amber', z=z + .10, parent=par, cut=.2)
    for i in range(10):
        a = x - 300 + i * 60
        sheet(f'c_a{i}', smooth([(a, 1190, 1), (a + 60, 1190, 1), (a + 60, 1250, 1), (a + 48, 1268), (a + 30, 1274), (a + 12, 1268), (a, 1250, 1)]), 'red' if i % 2 == 0 else 'white', z=z + .22 + (i % 2) * .01, parent=par, bend=(90, .06), thick=.03, cut=.7)
    snowcap('c_as', x - 302, x + 302, 1192, par, z + .30, d=18)
    # chalkboard
    bx = x - 330
    sheet('c_bf', [(bx - 58, GY + 8), (bx - 46, 1398), (bx + 46, 1398), (bx + 58, GY + 8)], 'wood_d', z=z + .36, parent=par, kind='wood', thick=.05)
    sheet('c_bb', [(bx - 44, GY - 14), (bx - 35, 1410), (bx + 35, 1410), (bx + 44, GY - 14)], 'navy1', z=z + .40, parent=par)
    for i, t in enumerate(('može', 'i pas')):
        letters(f'c_bt{i}', t, bx, 1454 + i * 38, 38, col='cream', font='caveatbrush', z=z + .425, parent=par, thick=.006, cut=.1, seg=5, split_marks=False, grid=999)

def restaurant(x, par):
    z = .10
    par = G['b1'] = group('b1', x, GY, 0, par)
    sheet('r_w', rrect(x - 300, 780, 600, GY - 780), '#33507e', z=z, parent=par, cut=1, seg=40, thick=.06)
    sheet('r_g', [(x - 326, 792), (x, 664), (x + 326, 792)], 'red_d', z=z + .06, parent=par, thick=.06, cut=1, seg=30)
    sheet('r_gw', circle(x, 742, 28), '#ffd584', z=z + .11, parent=par, emit=.5, thick=.015, cut=.4)
    sheet('r_s1', smooth([(x - 336, 786), (x - 170, 716), (x, 640), (x + 170, 716), (x + 336, 786), (x + 300, 800), (x + 220, 758), (x + 150, 742), (x + 70, 698), (x, 686), (x - 60, 706), (x - 140, 734), (x - 230, 770), (x - 300, 798)]), 'white', z=z + .15, parent=par, thick=.05, cut=1, seg=13)
    for i, dx in enumerate((-196, -65, 65, 196)):
        window(f'r_u{i}', x + dx - 38, 846, 76, 130, par, z + .05, frame='cream', arch=True)
    sheet('r_sign', rrect(x - 256, 1036, 512, 104, 52), 'cream', z=z + .08, parent=par, thick=.06)
    cutlery('r_l', x, 1088, 'red_d', z + .13, par)
    window('r_win', x - 250, 1236, 230, 236, par, z + .05, frame='cream', cols=2, rows=1, arch=True)
    # laid table in the window
    sheet('r_t', rrect(x - 238, 1412, 206, 58), 'white', z=z + .10, parent=par)
    sheet('r_pl', smooth([(x - 176, 1406, 1), (x - 94, 1406, 1), (x - 108, 1420), (x - 162, 1420)]), 'mint', z=z + .12, parent=par, cut=.4)
    line('r_f1', [(x - 200, 1360), (x - 200, 1410)], r=3.4, col='brown_d', z=z + .11, parent=par)
    line('r_f2', [(x - 70, 1360), (x - 70, 1410)], r=3.4, col='brown_d', z=z + .11, parent=par)
    sheet('r_door', smooth([(x + 70, GY, 1), (x + 70, 1290, 1), (x + 96, 1238), (x + 150, 1218), (x + 204, 1238), (x + 230, 1290, 1), (x + 230, GY, 1)]), 'red', z=z + .05, parent=par, kind='wood', tint=.6)
    sheet('r_dg', smooth([(x + 98, 1400, 1), (x + 98, 1300, 1), (x + 118, 1266), (x + 150, 1252), (x + 182, 1266), (x + 202, 1300, 1), (x + 202, 1400, 1)]), '#ffd584', z=z + .08, parent=par, emit=.5, thick=.012, cut=.5)
    wreath('r_wr', x + 150, 1330, 34, par, z + .12)
    wire = smooth([(x - 306, 1172), (x - 150, 1206), (x, 1180), (x + 150, 1206), (x + 306, 1172)], closed=False, n=14)
    yarn('r_wire', wire, 'navy0', r=2.6, z=z + .16, parent=par, plies=2)
    for i, (a, b) in enumerate(resample(wire, 56, closed=False)[1:-1]):
        G['bulbs'].append(bulb(f'r_b{i}', a, b + 9, 9, ['yellow', 'amber', '#ff8a7a'][i % 3], z + .22, strength=5, parent=par))

def cabin(x, par):
    z = .10
    par = G['b2'] = group('b2', x, GY, 0, par)
    sheet('b_roofb', [(x - 372, GY + 6), (x, 760), (x + 372, GY + 6)], 'forest', z=z + .02, parent=par, thick=.06, cut=1, seg=40)
    sheet('b_w', [(x - 290, GY), (x, 905), (x + 290, GY)], 'wood', z=z + .10, parent=par, kind='wood', thick=.05, cut=1, seg=40)
    for i in range(6):
        y = 1050 + i * 92
        hw = 290 * (y - 905) / (GY - 905)
        line(f'b_p{i}', [(x - hw + 6, y), (x + hw - 6, y + 2)], r=1.9, col='wood_d', z=z + .145, parent=par)
    for sg in (-1, 1):
        sheet(f'b_sn{sg}', smooth([(x - sg * 14, 726), (x + sg * 40, 752), (x + sg * 200, 1096), (x + sg * 392, 1520), (x + sg * 384, 1556), (x + sg * 340, 1544), (x + sg * 300, 1424), (x + sg * 262, 1392), (x + sg * 206, 1240), (x + sg * 170, 1210), (x + sg * 108, 1040), (x + sg * 66, 990), (x + sg * 10, 838)]), 'white', z=z + .20 + (.012 if sg > 0 else 0), parent=par, thick=.06, cut=1.2, seg=14)
    window('b_u', x - 46, 1030, 92, 104, par, z + .16, frame='white')
    sheet('b_bal', rrect(x - 168, 1200, 336, 20, 4), 'wood_d', z=z + .20, parent=par, kind='wood', thick=.08)
    window('b_l', x - 190, 1326, 130, 130, par, z + .16, frame='white')
    window('b_r', x + 66, 1326, 130, 130, par, z + .16, frame='white')
    sheet('b_d', rrect(x - 48, 1330, 96, GY - 1330, 5), 'emerald_dd', z=z + .16, parent=par, kind='wood', tint=.6)
    wreath('b_wr', x, 1398, 27, par, z + .20)
    sheet('b_sg', rrect(x - 160, 1226, 320, 80, 8), 'brown_d', z=z + .26, parent=par, kind='wood', thick=.06)
    bed_sign('b_t', x, 1266, 'cream', z + .31, par)

def lamp_post(name, x, par):
    sheet(name + '_p', rrect(x - 7, 1180, 14, GY - 1176), 'navy1', z=.42, parent=par)
    sheet(name + '_b', rrect(x - 20, GY - 22, 40, 26, 4), 'navy1', z=.45, parent=par)
    sheet(name + '_h', smooth([(x - 34, 1130, 1), (x + 34, 1130, 1), (x + 22, 1184, 1), (x - 22, 1184, 1)]), '#ffd584', z=.46, parent=par, emit=.9)
    sheet(name + '_t', smooth([(x - 44, 1132, 1), (x, 1098, 1), (x + 44, 1132, 1)]), 'navy1', z=.49, parent=par)
    snowcap(name + '_s', x - 40, x + 40, 1112, par, .54, d=12)

def person(name, x, coat, hat, scarf, trousers, boots, hair, h=1.0, z=.9, long=True, skin='skin'):
    """Walks to the right; feet at GY + 8. Hinges: hips, shoulders, neck."""
    y0 = GY + 10
    T = lambda pts: [(x + p[0] * h, y0 + p[1] * h) + tuple(p[2:]) for p in pts]
    n, D = name, {}
    kw = dict(cut=.8, seg=12)
    r = D['root'] = group(n, x, y0, z)
    D['legs'] = []
    for i, near in enumerate((0, 1)):
        g = group(f'{n}_l{i}', *T([(4 if near else 14, -250)])[0], z, r)
        ox = 0 if near else 12
        sheet(f'{n}_lt{i}', T(smooth([(ox - 32, -290), (ox + 36, -290), (ox + 32, -140), (ox + 24, -44), (ox - 22, -44), (ox - 30, -140)])), trousers if near else '#1a2436' if trousers.startswith('navy') else '#8d6a4a', z=z + (.06 if near else 0), parent=g, **kw)
        sheet(f'{n}_lb{i}', T(smooth([(ox - 28, -84, 1), (ox + 28, -84, 1), (ox + 30, -34), (ox + 66, -20), (ox + 70, 0), (ox + 20, 4), (ox - 28, 2)])), boots, z=z + (.10 if near else .03), parent=g, thick=.05, **kw)
        sheet(f'{n}_lc{i}', T(smooth([(ox - 33, -96), (ox + 32, -98), (ox + 33, -74), (ox - 33, -72)])), 'cream', z=z + (.14 if near else .07), parent=g, kind='felt', bump=.7, thick=.05, **kw)
        D['legs'].append(g)
    a = D['armf'] = group(n + '_armf', *T([(26, -462)])[0], z, r)          # far arm
    sheet(n + '_af', T(smooth([(4, -486), (48, -480), (56, -400), (50, -300), (14, -296), (6, -390)])), coat, z=z + .02, parent=a, tint=1.6, **kw)
    sheet(n + '_hf', T(circle(32, -284, 20, 22)), hat, z=z + .0, parent=a, kind='felt', bump=.6, **kw)
    low = -196 if long else -262
    sheet(n + '_coat', T(smooth([(-40, -506), (0, -520), (44, -506), (70, -440), (82, -330), (102 if long else 86, low, 1), (0, low + 14), (-100 if long else -84, low, 1), (-80, -330), (-66, -440)])), coat, z=z + .18, parent=r, thick=.05, kind='felt', bump=.35, **kw)
    line(n + '_zip', T([(30, -500), (38, -330), (44, low + 8)]), r=2.4, col='navy0', z=z + .24, parent=r)
    for i, yy in enumerate((-440, -380, -320)):
        sheet(f'{n}_bt{i}', T(circle(22 + i * 3, yy, 7, n=10)), 'amber', z=z + .25, parent=r, cut=.2, seg=4, thick=.03)
    hd = D['head'] = group(n + '_head', *T([(4, -512)])[0], z, r)
    if hair[1] == 'long':
        sheet(n + '_hr', T(smooth([(-64, -610), (-20, -660), (40, -640), (30, -560), (-6, -500), (-20, -430), (-66, -424), (-84, -500)])), hair[0], z=z + .20, parent=hd, **kw)
    sheet(n + '_face', T(smooth([(-54, -580), (-42, -636), (4, -656), (50, -636), (62, -596), (76, -576), (64, -562), (56, -528), (14, -504), (-34, -520)])), skin, z=z + .24, parent=hd, **kw)
    if hair[1] == 'beard':
        sheet(n + '_brd', T(smooth([(-36, -566), (-12, -548), (14, -556), (36, -548), (58, -556), (54, -520), (22, -492), (-22, -504)])), hair[0], z=z + .27, parent=hd, **kw)
        sheet(n + '_hrs', T(smooth([(-58, -616), (-28, -620), (-26, -574), (-40, -556), (-58, -572)])), hair[0], z=z + .27, parent=hd, **kw)
    bead(n + '_eye', *T([(38, -592)])[0], 6.4 * h, z=z + .275, flat=.5, parent=hd)
    sheet(n + '_chk', T(circle(18, -566, 13, 10)), 'pink', z=z + .27, parent=hd, cut=.3, seg=5, thick=.012)
    line(n + '_sm', T(smooth([(30, -548), (42, -542), (54, -550)], closed=False)), r=2.4, col='brown_d', z=z + .295, parent=hd)
    sheet(n + '_hat', T(smooth([(-62, -622, 1), (-54, -680), (-14, -716), (34, -708), (62, -668), (62, -618, 1), (0, -634)])), hat, z=z + .30, parent=hd, thick=.05, kind='felt', bump=.6, **kw)
    sheet(n + '_htb', T(smooth([(-68, -628), (-60, -652), (0, -660), (62, -650), (70, -624), (60, -606), (0, -616), (-60, -608)])), scarf, z=z + .34, parent=hd, thick=.05, kind='felt', bump=.7, **kw)
    sheet(n + '_pom', T([(-2 + (25 + (4 if i % 2 else 0)) * math.cos(i * math.pi / 10), -730 + (25 + (4 if i % 2 else 0)) * math.sin(i * math.pi / 10)) for i in range(20)]), 'cream', z=z + .36, parent=hd, thick=.05, kind='felt', bump=.8, cut=.4, seg=6)
    sheet(n + '_sc', T(smooth([(-54, -520), (-10, -506), (44, -524), (62, -506), (54, -474), (0, -462), (-56, -480)])), scarf, z=z + .32, parent=r, thick=.05, kind='felt', bump=.7, **kw)
    t = D['tail'] = group(n + '_sct', *T([(-44, -492)])[0], z, r)
    sheet(n + '_scp', T(smooth([(-34, -500), (-60, -508), (-118, -490), (-172, -500), (-178, -462), (-120, -452), (-62, -462), (-34, -472)])), scarf, z=z + .29, parent=t, thick=.05, kind='felt', bump=.7, **kw)
    a = D['armn'] = group(n + '_armn', *T([(-6, -462)])[0], z, r)           # near arm
    sheet(n + '_an', T(smooth([(-32, -484), (14, -486), (24, -400), (18, -300), (-20, -298), (-30, -390)])), coat, z=z + .30, parent=a, thick=.05, kind='felt', bump=.35, **kw)
    sheet(n + '_hn', T(circle(0, -284, 21, 23)), hat, z=z + .28, parent=a, kind='felt', bump=.6, thick=.05, **kw)
    D['h'], D['x'] = h, x
    return D

def setup():
    G['lo'], G['bg'] = lamps()
    G['bulbs'] = []
    sheet('sky', rrect(-200, -200, 1480, 2320), '#d4efe8', z=-.60, cut=0, grid=200, warp=0, tilt=0)
    far = G['far'] = group('far', 0, 960, -.5)
    # first the city, then the hills
    sil = [(-80, 1600), (-80, 1130), (40, 1130), (40, 1040), (150, 1040), (150, 1120), (230, 1120), (230, 900), (300, 900), (300, 870), (340, 870), (340, 900), (404, 900), (404, 1140), (520, 1140), (520, 1010), (640, 1010), (640, 1150), (760, 1150), (760, 1060), (850, 1060), (850, 1600)]
    sheet('city', sil, PIN_IN, z=-.50, parent=far, cut=.8, seg=50, warp=.004)
    sheet('hill1', smooth([(660, 1620, 1), (860, 1180), (1010, 1060), (1130, 1150), (1300, 900), (1440, 1010), (1580, 860), (1760, 1060), (1960, 980), (2200, 1200), (2300, 1620, 1)]), PIN, z=-.46, parent=far, cut=1.2, seg=30, warp=.006)
    for i, (x, y, w) in enumerate(((1010, 1058, 90), (1300, 898, 120), (1580, 858, 130), (1960, 978, 100))):
        sheet(f'cap{i}', smooth([(x - w, y + w * .95), (x - w * .4, y + w * .3), (x, y - 5), (x + w * .4, y + w * .3), (x + w, y + w * .95), (x + w * .5, y + w * .72), (x + w * .2, y + w * .95), (x - w * .15, y + w * .68), (x - w * .5, y + w * .98)]), 'white', z=-.43, parent=far, cut=1, seg=13)
    wo = G['world'] = group('world', 0, 960, 0)
    sheet('ground', rrect(-300, GY - 8, 3900, 700), 'white', z=.0, parent=wo, cut=1.2, seg=70, grid=300, thick=.05, warp=0, tilt=0)
    sheet('walk', rrect(-300, GY - 4, 3900, 74), 'slate2', z=.05, parent=wo, cut=1, seg=70, grid=300, thick=.03, warp=0, tilt=0)
    for i in range(24):
        line(f'wk{i}', [(-200 + i * 150, GY), (-212 + i * 150, GY + 66)], r=1.8, col='#9fb0c4', z=.085, parent=wo)
    XS = (850, 1560, 2300)
    cafe(XS[0], wo); restaurant(XS[1], wo); cabin(XS[2], wo)
    KS = (.94, .82, .86)
    for i, k_ in enumerate(KS):
        G[f'b{i}'].scale = (k_, k_, 1)
    lamp_post('lp0', 1212, wo); lamp_post('lp1', 1880, wo)
    for i, (x, h) in enumerate(((250, 470), (356, 350), (1950, 380), (2660, 500), (2770, 390), (2890, 540), (3010, 420), (3130, 520), (3260, 460))):
        pine(f'pn{i}', x, GY + 6, h, .30 + (i % 2) * .12, wo)
    G['pins'] = [pin(f'P{i}', XS[i], GY - (GY - y) * KS[i], 156, z=.62, parent=wo, tip=True, thick=.05) for i, y in enumerate((822, 668, 752))]
    for P_, t in zip(G['pins'], ('kafić', 'restoran', 'smeštaj')):
        flag('fl_' + t[0], P_, t)
    for i in range(22):
        x, y = -40 + i * 158, 1702 + (16 if i % 2 else -14)
        for q, (a, b, r) in enumerate(((0, 0, 11), (-13, -13, 5), (-5, -20, 5), (6, -20, 5), (14, -12, 5))):
            u, v_ = -b, a
            sheet(f'pr{i}{q}', circle(x + u, y + v_, r, r * .8), '#b9c8da', z=.012, parent=wo, cut=.3, seg=5, thick=.006, warp=0, tilt=0)
    fg = G['fg'] = group('fg', 0, 960, 1.9)
    bank = [(-300, 2100, 1), (-300, 1760)] + [(-100 + i * 230, 1742 + (34 if i % 2 else -16) + (i * 37 % 23)) for i in range(24)] + [(5400, 1760), (5400, 2100, 1)]
    sheet('bank', smooth(bank), 'white', z=1.9, parent=fg, cut=1.4, seg=30, grid=260, thick=.06, warp=.01, tilt=0)
    for i in range(9):
        x = 120 + i * 560
        for q in range(5):
            a = math.radians(-90 + (q - 2) * 24)
            L_ = 150 - abs(q - 2) * 22
            tip = (x + L_ * math.cos(a), 1800 + L_ * math.sin(a))
            line(f'tw{i}{q}', smooth([(x, 1810), (x + L_ * .5 * math.cos(a) + 5, 1800 + L_ * .5 * math.sin(a)), tip], closed=False), r=3, col='brown_d', z=1.80, parent=fg)
            sheet(f'by{i}{q}', circle(tip[0], tip[1], 12), 'red', z=1.84, parent=fg, cut=.4, seg=5, thick=.05)
    # the company
    G['p1'] = person('p1', 118, 'amber', 'emerald_d', 'mint_l', 'navy2', 'brown_d', ('#3a2419', 'long'), h=.93, z=.78, long=True)
    G['p2'] = person('p2', 352, '#c8453f', '#46689e', 'yellow', 'navy3', 'navy0', ('#5a3a26', 'beard'), h=1.0, z=1.00, long=False)
    G['p2']['tail'].scale = (.62, .9, 1)
    G['dog'] = dog_side(637, GY - 142, .82, z=1.34)
    G['leash'] = yarn('leash', [(500, 1290), (600, 1400), (700, 1350)], 'red', r=5.5, z=1.67)
    # lettering
    w1, w2 = text_width('Idem svuda', 'bricolage800', 146), 178
    x1 = 540 - (w1 + 22 + w2) / 2 + w1 / 2
    G['t'], ext = words('t', [('Idem svuda', 404, 146)], x1, 146, 'navy2', z=-.52)
    t2, _ = words('u', [('sa svojim ljudima.', 540, 112)], 540, 112, 'navy2', z=-.52)
    G['t'] += t2
    ox = x1 + w1 / 2 + 22
    chk = smooth([(ox + 6, 352), (ox + 34, 372), (ox + 60, 408), (ox + 84, 352), (ox + 122, 288), (ox + 178, 236)], closed=False, n=14)
    k = G['check'] = yarn('check', chk, 'emerald', r=13, z=-.44)
    k['path'], k['r'] = json.dumps([list(map(float, p)) for p in chk]), 13
    g = G['tag'] = group('tag', 540, 440, 1.0)
    SZ = 118
    tw = text_width('Mi znamo gde.', 'bricolage800', SZ)
    X0, X1 = 540 - (tw + 116) / 2 - 40, 540 + (tw + 116) / 2 + 40
    sheet('tg_b', smooth([(X0, 366, 1), (X1, 356, 1), (X1 + 32, 440, 1), (X1 - 4, 526, 1), (X0 + 4, 532, 1), (X0 - 32, 448, 1)]), 'emerald_dd', z=1.0, parent=g, thick=.05, cut=1.1, seg=24, warp=.004, tilt=.1)
    pin('tg_p', X0 + 66, 424, 96, z=1.06, parent=g, thick=.03)
    letters('tg_t', 'Mi znamo gde.', X0 + 128, 484, SZ, col='white', z=1.06, align='l', parent=g)
    G['snow'] = snow('sb', 22, -.590, -.580, seed_=5, r=(4, 8), y1=1500, tilt=2) + snow('sn', 24, 2.2, 3.4, r=(6, 13), y0=800)

def pose_at(f):
    flicker(G['lo'], f)
    pose(G['world'], -V * f)
    pose(G['far'], -V * .34 * f)
    pose(G['fg'], -V * 1.5 * f)
    snow_pose(G['snow'], f)
    for o in G['snow']:
        o.location.x -= .12 * f % 1
    pop_words(G['t'], f, [0, 2, 4, 5, 6], 't')
    ph = (f + 2) / 8 * math.tau          # heels touch the ground on the beat
    for key, off, a in (('p1', 0, 19), ('p2', math.pi, 21)):
        D = G[key]
        s = math.sin(ph + off)
        c = abs(math.cos(ph + off))
        bob = -7 * c
        n1, n2, n3 = nudge(f, key, .5)
        pose(D['root'], n1, bob + n2, 1.2 * s)
        for i, lg in enumerate(D['legs']):
            sg = 1 if i else -1
            lift = max(0, math.cos(ph + off) * sg)
            pose(lg, 0, -bob - 12 * lift * (abs(s) < .8), -a * s * sg)
        pose(D['armn'], rot=(a * .9 * s) if key == 'p1' else -56 + 3 * s)
        pose(D['armf'], rot=(-a * .9 * s) if key == 'p1' else (-a * .8 * s))
        pose(D['head'], rot=2.0 * math.sin(ph + off + 1) + (5 if key == 'p2' and f > 30 else 0))
        pose(D['tail'], rot=[-9, 3, 9, -2][(f // 2 + (key == 'p2')) % 4])
    d = G['dog']
    q = ph * 1.0
    dy = -9 * abs(math.sin(q))
    pose(d['root'], 6 * math.sin(q), dy, 2.2 * math.sin(q))
    for i, lg in enumerate(d['legs']):
        phs = q + (0 if i in (0, 3) else math.pi)
        pose(lg, 0, -dy * .8, -27 * math.sin(phs))
    pose(d['tail'], rot=[-20, 4, 24, 4][f % 4])
    pose(d['head'], rot=-3 + 3 * math.sin(q + 1) + (-9 if 34 <= f < 46 else 0))
    pose(d['ear'], rot=[10, -4, -14, 2][(f // 1) % 4])
    pose(d['tongue'], rot=[-8, 4, 12, 2][f % 4])
    show(d['closed'], f % 26 in (12,))
    show(d['pupil'], f % 26 not in (12,))
    # lead: hand -> sag -> collar, read off the posed puppets
    bpy.context.view_layer.update()
    hw = bpy.data.objects['p2_hn'].matrix_world.translation
    cw = bpy.data.objects['ds_col'].matrix_world.translation
    hx, hy = hw.x * PX + CX, CY - hw.y * PX
    kx, ky = cw.x * PX + CX - 8, CY - cw.y * PX + 2
    sag = 34 + 14 * math.sin(q * 2)
    redraw_yarn(G['leash'], smooth([(hx - 4, hy + 4), (hx + (kx - hx) * .35, (hy * .65 + ky * .35) + sag), (hx + (kx - hx) * .72, (hy * .28 + ky * .72) + sag * .7), (kx, ky)], closed=False, n=12), 5.5)
    for P_, f0 in zip(G['pins'], (6, 26, 46)):
        pin_drop(P_, f, f0)
    for i, b in enumerate(G['bulbs']):
        b.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 5 if (i + f // 4) % 2 else .8
    k = G['check']
    t = keys(f, (22, 0), (26, 1)) if f > 22 else 0
    strike_to(k, t)
    out = f - 31                      # the sentence is lifted off, the answer slaps down
    if out >= 0:
        for w in G['t']:
            show(w, out < 2)
            for o in w:
                pose(o, 0, -60 - 150 * out, 0, dz=.6 + out)
        pose(k, 0, -60 - 150 * out, 0, dz=.6 + out)
        show(k, out < 2)
    n = f - 32
    show(G['tag'], n >= 0)
    a, b, c = nudge(f // 2, 'tag', .4)
    pose(G['tag'], a, (b if n > 1 else -18 if n == 0 else 5), (-1.6 + c * .3) if n > 1 else (-7 if n == 0 else 1), s=1 if n > 1 else (1.12 if n == 0 else .97))
