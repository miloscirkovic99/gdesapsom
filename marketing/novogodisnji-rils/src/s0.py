"""Naslov: Novogodišnje odluke jednog psa"""
from cast import *
N = 24
G = {}

def setup():
    G['lo'], G['bg'] = lamps()
    sheet('bg', rrect(-200, -200, 1480, 2320), 'mint', z=-.05, cut=0, grid=200, warp=.03)
    # a hill of snow the dog peeks over
    sheet('back', smooth([(-120, 1380), (180, 1300), (560, 1340), (900, 1290), (1200, 1360), (1200, 2100, 1), (-120, 2100, 1)]), PIN_IN, z=.02, cut=1.4, seg=26)
    G['t'], G['ext'] = words('t', [('Novogodišnje', 366, 146), ('odluke', 546, 222), ('jednog psa', 694, 158)], 540, 150, 'navy2', z=.09)
    for o in G['t'][1]:
        o.data.materials[0] = material('white', 'paper', bump=.35)
        o.data.materials[1] = material('slate2', 'paper', bump=.1)
    G['dog'] = dog_front(540, 1330, 1.60, z=.35, hat=True)
    sheet('snow1', smooth([(-120, 1690), (120, 1640), (420, 1700), (700, 1655), (980, 1690), (1200, 1640), (1200, 2150, 1), (-120, 2150, 1)]), 'white', z=1.55, cut=1.6, seg=26, thick=.05)
    # far flakes fall behind the title, near ones only below it
    G['snow'] = snow('sb', 24, .000, .012, seed_=5, r=(5, 10), col='mint_l', y1=1420, tilt=3) + snow('sn', 9, 1.7, 3.2, seed_=8, y0=790) \
        + snow('sl', 3, 1.7, 3.2, seed_=2, x1=48) + snow('sr', 3, 1.7, 3.2, seed_=4, x0=1034)

def pose_at(f):
    flicker(G['lo'], f)
    snow_pose(G['snow'], f)
    pop_words(G['t'], f + 9, [0, 2, 4, 5], 't')
    D = G['dog']
    look = (0, 0) if f < 3 else (-15, 3) if f < 9 else (15, 3) if f < 15 else (0, -14) if f < 20 else (0, 2)
    dog_face(D, look=look, blink=f in (9, 20), lid=0 if 3 <= f < 15 else None, browrot=-7 if 3 <= f < 15 else 9 if f < 20 else 0, brow=0 if f < 15 else 9)
    a, b, c = nudge(f, 'head', .5)
    pose(D['root'], 0, keys(f, (0, 34), (2, -10), (4, 0)))
    pose(D['head'], a + keys(f, (3, 0), (5, -9), (8, -9), (11, 9), (14, 9), (17, 0)), b + keys(f, (14, 0), (16, -7), (20, -7), (22, 0)), c * .5 + keys(f, (3, 0), (5, -4), (8, -4), (11, 4.5), (14, 4.5), (17, 0)))
    pose(D['pom'], rot=keys(f, (0, 0), (4, -12), (6, 9), (9, 0), (11, 14), (13, -8), (16, 0)))
    pose(D['tail'], 0, keys(f, (0, 0), (3, -205)), [-9, 3, 12, 3][f % 4] if f >= 15 else 0)
    for sg in (-1, 1):
        pose(D['ears'][sg], rot=c * .8 + sg * keys(f, (0, 0), (2, -9), (4, 3), (6, 0), (10, -5), (13, 0), (16, -8), (20, 0)))
