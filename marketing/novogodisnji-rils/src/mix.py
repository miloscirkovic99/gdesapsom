"""Puts the score and the foley together. python src/mix.py <stems dir> <out.wav>"""
import sys, os
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt
import foley as F
from wavio import load, save, SR

STEMS, OUT = sys.argv[1], sys.argv[2]
E = SR / 12.0                              # samples per exposure
L = int(308 * E)
TAIL = SR                                  # room for ring-outs while mixing
s0, s1, s2, s3, s4, s5 = 0, 24, 72, 120, 168, 232
rng = np.random.default_rng(7)


def db(x):
    return 10 ** (x / 20)


def pan(x, p):
    a = (p + 1) * np.pi / 4
    return np.c_[x * np.cos(a), x * np.sin(a)] * 1.19


dry, roomy = np.zeros((L + TAIL, 2)), np.zeros((L + TAIL, 2))


def fx(t, x, g, p=0.0, room=.35):
    """t in exposures; g in dB below full scale (peak)."""
    i = int(t * E)
    y = pan(x * db(g), p)
    n = min(len(y), len(dry) - i)
    dry[i:i + n] += y[:n]
    roomy[i:i + n] += y[:n] * room


def letters(t, n, w=3.0, g=-16, p0=-.3, p1=.3):
    """n letters are put down, one after another, within w exposures."""
    for i in range(n):
        fx(t + w * i / max(1, n) + rng.uniform(0, .15), F.tap(rng.uniform(.6, 1)), g + rng.uniform(-2.5, 1), p0 + (p1 - p0) * i / max(1, n - 1))


# ── title ────────────────────────────────────────────────────────────────────
fx(s0 + .2, F.rustle(.28), -23, 0)
fx(s0 + 3, F.block(740), -17, -.25)                       # eyes left
fx(s0 + 10, F.block(930), -17, .25)                       # eyes right
fx(s0 + 16, F.block(1180, .03), -20, 0)                   # innocently up
for i in range(4):                                        # tail swishes in the snow
    fx(s0 + 16 + i * 2, F.whoosh(.13, 900, 2600), -33, .4)

# ── the tree ─────────────────────────────────────────────────────────────────
letters(s1 + 0, 5, 1.6, -17, 0, .3)
letters(s1 + 3, 5, 1.6, -17, -.2, .2)
fx(s1 + 9, F.rustle(.22), -30, -.2)
for t, f, g in ((14, 3150, -20), (18, 2790, -17)):        # tap ... tap
    fx(s1 + t, F.glass(f, .22), g, .12)
    fx(s1 + t, F.jingle(.25, 14, .04, t), g - 9, .2)
fx(s1 + 20.6, F.creak(.42), -15, .3)
fx(s1 + 23.2, F.whoosh(.26, 350, 1900), -17, .45)
fx(s1 + 26, F.crash(), -2.0, .42, .5)
fx(s1 + 27.2, F.roll(1.15), -23, .15)
fx(s1 + 28.6, F.roll(.95), -27, -.1)
fx(s1 + 27.4, F.whoosh(.24, 2600, 900), -29, -.2)
fx(s1 + 30, F.block(1040, .03), -12, -.2)                 # star on the head
fx(s1 + 30, F.glass(2093, .35), -19, -.2)
fx(s1 + 29.3, F.zipp(.31), -19, 0)
fx(s1 + 32, F.plop(), -11, .15)
fx(s1 + 32.1, F.rustle(.12), -27, .2)

# ── the table ────────────────────────────────────────────────────────────────
letters(s2 + 0, 5, 1.6, -17, 0, .3)
letters(s2 + 2, 2, 1.0, -17, -.3, -.2)
letters(s2 + 4, 7, 1.8, -17, -.1, .3)
fx(s2 + 5.5, F.rustle(.2), -29, 0)
fx(s2 + 14, F.rustle(.22), -28, 0)
fx(s2 + 17, F.flop(), -19, -.1); fx(s2 + 17, F.tap(), -21, -.1)     # one paw, the other paw
fx(s2 + 19, F.flop(), -19, .1); fx(s2 + 19, F.tap(), -21, .1)
fx(s2 + 18.6, F.whine([(0, 640), (.34, 1120), (.62, 1010), (1, 760)], .62), -17, 0, .5)
fx(s2 + 27.3, F.zipp(.31), -19, 0)
fx(s2 + 32, F.plop(300, 1050), -11, .12)
fx(s2 + 32.1, F.rustle(.12), -27, .2)
fx(s2 + 36, F.whoosh(.34, 700, 1500), -25, -.6)
fx(s2 + 38.4, F.whine([(0, 820), (.5, 1190), (1, 980)], .30), -24, 0, .5)
fx(s2 + 44, F.chomp(), -7, -.02)
fx(s2 + 45.4, F.crunch(), -17, 0); fx(s2 + 46.6, F.crunch(), -19, .04)

# ── the bed ──────────────────────────────────────────────────────────────────
letters(s3 + 0, 7, 1.6, -18, 0, .3)
letters(s3 + 2, 1, .5, -18, -.2, -.2)
letters(s3 + 4, 8, 1.8, -18, -.1, .3)
fx(s3 + 5.5, F.snore_out(.6), -31, .3)
fx(s3 + 11.7, F.switch(), -9, .1, .5)
for i, (p, f) in enumerate(((-.5, 620), (-.25, 690), (0, 770), (.1, 870))):       # four hops in the dark
    fx(s3 + 14 + i * 2, F.block(f, .03), -23, p)
    fx(s3 + 14 + i * 2 - .3, F.whoosh(.09, 300, 900), -31, p)
fx(s3 + 22.4, F.flop(), -13, .1)
fx(s3 + 23.7, F.switch(), -9, .1, .5)
fx(s3 + 24.4, F.jingle(.3, 16, .04, 9), -27, 0)
fx(s3 + 25.4, F.snore_in(.54), -9, -.05)
fx(s3 + 27.3, F.zipp(.31), -21, 0)
fx(s3 + 32, F.plop(310, 1100), -11, -.35)
fx(s3 + 32.1, F.rustle(.12), -27, -.3)
fx(s3 + 33.2, F.snore_out(.55), -15, -.05)
fx(s3 + 41, F.snore_in(.5), -14, -.05)

# ── the walk ─────────────────────────────────────────────────────────────────
letters(s4 + 0, 4, 1.2, -18, -.4, -.2)
letters(s4 + 2, 5, 1.4, -18, -.1, .2)
letters(s4 + 4, 15, 3.6, -19, -.3, .4)
for b in range(0, 64, 4):
    fx(s4 + b + rng.uniform(-.06, .06), F.step(rng.uniform(.75, 1)), -18, -.45 if b % 8 else -.15)
    fx(s4 + b + rng.uniform(.25, .5), F.step(rng.uniform(.6, .9)), -22.5, .35)
    fx(s4 + b + rng.uniform(1.8, 2.2), F.step(rng.uniform(.4, .7)), -24, .4)
    fx(s4 + b + .3, F.tag_jingle(), -27, .4)
for t, f in ((8, 1568), (28, 1976), (48, 2349)):          # g, b, d: the pins spell the chord
    fx(s4 + t - 1.9, F.whoosh(.17, 3000, 900), -25, .2)
    fx(s4 + t, F.thunk(), -10, .15)
    fx(s4 + t, F.glass(f, .30), -17, .15, .6)
fx(s4 + 22.2, F.zipp(.13), -23, .3); fx(s4 + 24, F.zipp(.24), -19, .4)            # the tick
fx(s4 + 26, F.glass(3136, .35), -21, .4, .6)
fx(s4 + 30.4, F.whoosh(.20, 900, 3600), -21, 0)
fx(s4 + 32, F.slap(), -7, 0, .4)

# ── the greeting ─────────────────────────────────────────────────────────────
letters(s5 + 0, 6, 1.5, -16, -.2, .2)
letters(s5 + 4, 12, 2.2, -18, -.3, .3)
letters(s5 + 7, 7, 2.2, -18, -.2, .2)
letters(s5 + 12, 9, 1.8, -16, -.3, .3)
fx(s5 + 22.2, F.whoosh(.17, 3000, 900), -27, -.2)
fx(s5 + 24, F.thunk(), -12, -.2); fx(s5 + 24, F.glass(1568, .3), -20, -.2, .6)
letters(s5 + 25, 9, 3.2, -19, -.2, .3)
letters(s5 + 31, 13, 2.6, -21, -.2, .3)
fx(s5 + 39.6, F.rustle(.2), -25, 0)
fx(s5 + 40.4, F.tag_jingle(), -26, 0)
fx(s5 + 43, F.flop(), -22, -.08); fx(s5 + 43, F.tap(), -23, -.08)
fx(s5 + 45, F.flop(), -22, .08); fx(s5 + 45, F.tap(), -23, .08)

# ── a page is turned at every cut ────────────────────────────────────────────
for t in (s1, s2, s3, s4, s5):
    fx(t - 1.5, F.whoosh(.17, 900, 3800), -25, 0)
    fx(t - .9, F.rustle(.10), -26, .1)

# ── sleigh bells: on every beat of Jingle Bells ──────────────────────────────
for b in range(0, 112, 2):
    q = b % 4 == 0
    soft = 0 if b < 64 else -5
    fx(s4 + b, F.jingle(.32 if q else .2, 22 if q else 14, .045, b), (-29 if b % 8 == 4 else -31 if q else -32) + soft, .25, .5)
fx(s5 + 48, F.jingle(.9, 60, .30, 77), -24, .2, .6)

# ── score ────────────────────────────────────────────────────────────────────
#        target loudness of the loud parts (dB), pan, reverb send, high-pass
MIX = dict(
    celesta=(-19.5, .06, .55, 250), glock=(-31, .22, .6, 700), musicbox=(-21, 0, .6, 300), harp=(-25, -.28, .55, 90),
    pizz_v=(-24.5, -.28, .5, 150), pizz_c=(-24, .22, .45, 80), pizz_b=(-22.5, .05, .35, 45),
    bassoon=(-17.5, .10, .40, 90), clarinet=(-23.5, -.16, .45, 150),
    accordion=(-19.5, -.05, .32, 180), accordion2=(-26, .12, .32, 160), mandolin=(-24.5, .34, .35, 250), ukulele=(-24, -.38, .30, 140),
    bass=(-20.5, 0, .10, 45), tuba=(-26, .05, .25, 50), strings=(-26.5, 0, .7, 160), bells=(-28.5, .3, .9, 120), brush=(-25, .05, .22, 60), kit=(-32.5, .22, .35, 1200),
)
SHELF = dict(accordion=(1300, -13), accordion2=(1300, -9), mandolin=(2200, -7), clarinet=(1500, -6), strings=(2500, -4))
mus, msend = np.zeros((L + TAIL, 2)), np.zeros((L + TAIL, 2))
for k, (g, p, r, h) in MIX.items():
    x = load(f'{STEMS}/{k}.wav')
    x = np.vstack([x, np.zeros((max(0, L + TAIL - len(x)), 2))])[:L + TAIL]
    a = x.mean(1)
    env = np.sqrt(np.convolve(a ** 2, np.ones(4800) / 4800, 'same'))
    ref = np.percentile(env[env > env.max() * .05], 90)
    a = sosfilt(butter(2, h, 'high', fs=SR, output='sos'), a) / ref * db(g)
    if k in ('bass', 'pizz_b', 'tuba'):                   # upper partials, so that a phone can hear the bass
        b = np.tanh(a * 7) / 7
        a = a + 1.1 * sosfilt(butter(2, [260, 1500], 'band', fs=SR, output='sos'), b)
    side = (x - x.mean(1)[:, None]) / ref * db(g) * .5
    if k in SHELF:                                        # reeds and picked strings are tamed above their body
        f, cut = SHELF[k]
        sos = butter(1, f, 'low', fs=SR, output='sos')
        c = db(cut)
        a = sosfilt(sos, a) * (1 - c) + a * c
        side = sosfilt(sos, side, axis=0) * (1 - c) + side * c
    y = pan(a, p) * .8 + side
    if k in ('accordion', 'accordion2', 'strings', 'ukulele'):      # the last chord is let go, not held
        i = np.arange(len(y)) / E
        y *= (np.where(i < s5 + 52, 1, np.exp(-np.maximum(0, i - s5 - 52) / 6.5)))[:, None]
    mus += y
    if '-v' in sys.argv:
        q = y.mean(1)[int(168 * E):int(232 * E)]
        X = np.abs(np.fft.rfft(q)) ** 2; fr = np.fft.rfftfreq(len(q), 1 / SR)
        print(f'{k:11s}', ' '.join(f'{10 * np.log10(X[(fr >= f / 2 ** .5) & (fr < f * 2 ** .5)].sum() + 1e-9):6.1f}' for f in (125, 250, 500, 1000, 2000, 4000, 8000)))
    msend += y * r


def ir(rt, pre, bright, seed, d=None):
    r = np.random.default_rng(seed)
    n = int((d or rt * 1.3) * SR)
    t = np.arange(n) / SR
    out = []
    for c in (0, 1):
        x = r.standard_normal(n)
        lo = sosfilt(butter(1, bright, 'low', fs=SR, output='sos'), x)
        y = lo * np.exp(-6.91 * t / rt) * .8 + (x - lo) * np.exp(-6.91 * t / (rt * .45)) * .35
        y = sosfilt(butter(2, 220, 'high', fs=SR, output='sos'), y)
        out.append(np.r_[np.zeros(int(pre * SR)), y])
    h = np.array(out).T
    return h / np.sqrt((h ** 2).sum(0).mean())


def conv(x, h):
    return np.c_[fftconvolve(x[:, 0], h[:, 0])[:len(x)], fftconvolve(x[:, 1], h[:, 1])[:len(x)]]


mus += conv(msend, ir(1.25, .016, 3800, 1)) * .42
foley = dry + conv(roomy, ir(.42, .004, 5200, 2)) * .40

# the band ducks a little when something falls over
duck = np.ones(L + TAIL)
for t, dep, w in ((s1 + 26, .6, 5), (s2 + 44, .25, 2.5), (s3 + 12, .35, 1.5), (s4 + 32, .18, 1.5)):
    i = np.arange(int((t - .4) * E), int((t + w) * E))
    u = (i / E - t)
    duck[i] = np.minimum(duck[i], 1 - dep * np.where(u < 0, 1 + u / .4, np.exp(-u / (w * .35))))
# plucked notes are choked by the crash and by the light switch
for a, b in ((s1 + 26, s1 + 34), (s3 + 12, s3 + 13.6), (s3 + 22, s3 + 23.9)):
    i = np.arange(int(a * E), int(b * E))
    duck[i] *= np.exp(-(i / E - a) / .9)
mus *= duck[:, None]
i = np.arange(L + TAIL) / E                              # the solo opening is lifted, so that it holds its own on a phone
mus *= db(np.interp(i, [s1 - 2, s1 + 8], [3.5, 0]))[:, None]
x = mus + foley
if '-v' in sys.argv:
    q = foley.mean(1)[int(168 * E):int(232 * E)]
    X = np.abs(np.fft.rfft(q)) ** 2; fr = np.fft.rfftfreq(len(q), 1 / SR)
    print(f'{"foley":11s}', ' '.join(f'{10 * np.log10(X[(fr >= f / 2 ** .5) & (fr < f * 2 ** .5)].sum() + 1e-9):6.1f}' for f in (125, 250, 500, 1000, 2000, 4000, 8000)))
if __name__ == '__main__':
    np.save(OUT + '.mus.npy', mus[:L].astype(np.float32)); np.save(OUT + '.fx.npy', foley[:L].astype(np.float32))

# ── master ───────────────────────────────────────────────────────────────────
x = sosfilt(butter(2, 38, 'high', fs=SR, output='sos'), x, axis=0)
x = x[:L]
fade = np.ones(L); n = int(3.2 * E); fade[-n:] = np.cos(np.linspace(0, np.pi / 2, n)) ** 1.5
x *= fade[:, None]


def limiter(x, ceil=db(-1.4), look=.004, rel=.07):
    n = int(look * SR)
    pk = np.abs(x).max(1)
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    need = np.minimum(1, ceil / np.maximum(maximum_filter1d(pk, 2 * n + 1), 1e-9))
    g = np.empty_like(need)                                # instant attack inside the look-ahead, slow release
    c = np.exp(-1 / (rel * SR)); v = 1.0
    for i, q in enumerate(need):
        v = q if q < v else 1 - (1 - v) * c if q >= 1 else min(q, 1 - (1 - v) * c)
        g[i] = v
    return x * uniform_filter1d(g, n)[:, None]


def kw(x):                                                 # BS.1770 loudness, integrated with gating
    from scipy.signal import lfilter
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585]
    b2, a2 = [1, -2, 1], [1, -1.99004745483398, .99007225036621]
    y = lfilter(b2, a2, lfilter(b1, a1, x, axis=0), axis=0)
    w, h = int(.4 * SR), int(.1 * SR)
    z = np.array([(y[i:i + w] ** 2).mean(0).sum() for i in range(0, len(y) - w, h)])
    l = -.691 + 10 * np.log10(z + 1e-12)
    z = z[l > -70]; l = l[l > -70]
    r = -.691 + 10 * np.log10(z.mean()) - 10
    return -.691 + 10 * np.log10(z[l > r].mean())


TARGET = -14.0
g = TARGET - kw(x)
for _ in range(4):
    y = limiter(np.tanh(x * db(g) * .9) / .9)
    g += (TARGET - kw(y)) * .9
print('gain', round(g, 2), 'dB, loudness', round(kw(y), 2), 'LUFS, peak', round(20 * np.log10(np.abs(y).max()), 2), 'dBFS')
save(OUT, y)
