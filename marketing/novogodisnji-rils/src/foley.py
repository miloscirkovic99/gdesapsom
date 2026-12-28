"""Sound effects, all synthesised. Every function returns a mono float array at 48 kHz, peak about 1."""
import numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt, lfilter
SR = 48000
R = np.random.default_rng(12)


def T(d):
    return np.arange(int(d * SR)) / SR


def norm(x, pk=1.0):
    return x / (np.abs(x).max() + 1e-12) * pk


def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, min(hi, SR * .49)], 'band', fs=SR, output='sos'), x)


def hp(x, f, order=2):
    return sosfilt(butter(order, f, 'high', fs=SR, output='sos'), x)


def lp(x, f, order=2):
    return sosfilt(butter(order, f, 'low', fs=SR, output='sos'), x)


def add(a, b, at=0.0):
    i = int(at * SR)
    n = max(len(a), i + len(b))
    o = np.zeros(n)
    o[:len(a)] += a
    o[i:i + len(b)] += b
    return o


def reson(x, f, q):
    """Ring a resonator at f."""
    r = np.exp(-np.pi * f / q / SR)
    w = 2 * np.pi * f / SR
    return lfilter([1 - r], [1, -2 * r * np.cos(w), r * r], x)


def sweep_noise(d, f0, f1, width=.45, env=None):
    """Noise whose centre glides from f0 to f1 (STFT mask)."""
    n = int(d * SR)
    N, H = 1024, 256
    w = np.hanning(N)
    x = R.standard_normal(n + 2 * N)
    o = np.zeros_like(x)
    fr = np.fft.rfftfreq(N, 1 / SR) + 1
    for i in range(0, len(x) - N, H):
        t = np.clip((i - N / 2) / n, 0, 1)
        c = np.exp(np.log(f0) + (np.log(f1) - np.log(f0)) * t)
        g = np.exp(-.5 * (np.log(fr / c) / width) ** 2)
        o[i:i + N] += np.fft.irfft(np.fft.rfft(x[i:i + N] * w) * g) * w
    o = o[N:N + n]
    if env is not None:
        o = o * env(np.linspace(0, 1, n))
    return norm(o)


def cracks(d, rate, lo, hi, dec=.004, env=None):
    """A handful of tiny breaks: snow, crumbs, paper."""
    n = int(d * SR)
    imp = np.zeros(n)
    k = max(3, R.poisson(rate * d))
    pos = R.integers(0, max(1, n - 200), k)
    a = R.exponential(1, k) * R.choice([-1, 1], k)
    if env is not None:
        a = a * env(pos / n)
    np.add.at(imp, pos, a)
    b = R.standard_normal(int(dec * 6 * SR)) * np.exp(-np.arange(int(dec * 6 * SR)) / (dec * SR))
    return norm(bp(np.convolve(imp, b)[:n], lo, hi))


# ── paper ────────────────────────────────────────────────────────────────────
def tap(k=1.0):
    """A cut-out letter is put down on the table."""
    t = T(.09)
    x = bp(R.standard_normal(len(t)), 900, 6500) * np.exp(-t / .007)
    x += .55 * np.sin(2 * np.pi * (190 + 60 * R.random()) * t) * np.exp(-t / .016)
    x += .35 * bp(R.standard_normal(len(t)), 1500, 8000) * np.exp(-np.maximum(0, t - .021) / .006) * (t > .021)
    return norm(x) * k


def rustle(d=.25):
    e = lambda u: np.sin(np.pi * u) ** .7
    return norm(cracks(d, 520, 1800, 9500, .003, e) + .35 * sweep_noise(d, 3000, 5200, .5, e))


def slap():
    t = T(.22)
    x = bp(R.standard_normal(len(t)), 700, 7500) * np.exp(-t / .013)
    x += .8 * np.sin(2 * np.pi * (150 * t + 40 * np.exp(-t / .02) * .02)) * np.exp(-t / .035)
    x += .3 * bp(R.standard_normal(len(t)), 250, 1200) * np.exp(-t / .03)
    return norm(x)


def whoosh(d=.22, f0=500, f1=2600):
    return sweep_noise(d, f0, f1, .5, lambda u: np.sin(np.pi * u ** .8) ** 2)


def zipp(d=.36):
    """Wool pulled quickly through card."""
    n = int(d * SR)
    x = sweep_noise(d, 1100, 3900, .38)
    u = np.linspace(0, 1, n)
    ph = np.cumsum(70 + 120 * u) / SR
    grain = .35 + .65 * np.maximum(0, np.sin(2 * np.pi * ph)) ** 2
    e = np.minimum(1, u / .08) * np.minimum(1, (1 - u) / .06) * (.6 + .4 * u)
    return norm(x * grain * e)


# ── wood, glass, metal ───────────────────────────────────────────────────────
def block(f=820, dec=.045):
    """Temple block."""
    t = T(.3)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / dec) + .45 * np.sin(2 * np.pi * f * 1.52 * t) * np.exp(-t / (dec * .6)) + .18 * np.sin(2 * np.pi * f * 2.71 * t) * np.exp(-t / (dec * .35))
    x += .25 * bp(R.standard_normal(len(t)), 1200, 5000) * np.exp(-t / .003)
    return norm(x)


def glass(f, dec=.16):
    t = T(dec * 6)
    x = sum(a * np.sin(2 * np.pi * f * r * t + R.random() * 6.28) * np.exp(-t / (dec / r ** .7)) for r, a in ((1, 1), (2.32, .5), (4.25, .28), (6.6, .12)) if f * r < 20000)
    return norm(x * np.minimum(1, t / .0006))


def jingle(d=.35, n=26, spread=.05, seed=0):
    """A shake of sleigh bells: many small, slightly wrong bells."""
    r = np.random.default_rng(100 + seed)
    o = np.zeros(1)
    for i in range(n):
        f = r.uniform(3200, 9200)
        dec = r.uniform(.04, .13) * d / .35
        t = T(dec * 6)
        s = np.sin(2 * np.pi * f * t + r.random() * 6) * np.exp(-t / dec) * r.uniform(.3, 1) / (f / 4500)
        o = add(o, s, abs(r.normal(0, spread / 2)))
    return norm(hp(o, 2500))


def sine_drop(f0, f1, d, tau):
    t = T(d)
    f = f1 + (f0 - f1) * np.exp(-t / tau)
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def crash():
    """The tree: a swish of branches, a thump, and baubles all over the floor."""
    t = T(1.1)
    x = sine_drop(120, 48, 1.1, .05) * np.exp(-t / .13) * 1.15
    x += .75 * bp(R.standard_normal(len(t)), 160, 1500) * np.exp(-t / .055)
    x += .42 * bp(R.standard_normal(len(t)), 2200, 9000) * np.exp(-t / .12)
    x = add(x, .28 * jingle(.6, 40, .25, 3), .03)
    for i in range(17):
        at = .02 + R.exponential(.16)
        x = add(x, R.uniform(.10, .30) * glass(R.uniform(2300, 6800), R.uniform(.03, .16)), min(at, .62))
    return norm(x)


def creak(d=.40):
    """Trunk leaning over: stick-slip through a wooden body."""
    n = int(d * SR)
    u = np.linspace(0, 1, n)
    f = 26 + 62 * u ** 1.6
    ph = np.cumsum(f * (1 + .05 * np.sin(2 * np.pi * 7 * u))) / SR
    imp = np.diff(np.floor(ph), prepend=0) * (.6 + .8 * R.random(n))
    x = reson(imp, 430, 14) + .9 * reson(imp, 910, 18) + .6 * reson(imp, 1740, 22) + .3 * reson(imp, 2950, 22)
    return norm(x * np.sin(np.pi * np.clip(u * 1.02, 0, 1)) ** .5 * (.4 + .6 * u))


def roll(d=1.1):
    """A bauble rolling on floorboards."""
    n = int(d * SR)
    u = np.linspace(0, 1, n)
    x = bp(R.standard_normal(n), 380, 1500) * (1 + .5 * np.sin(2 * np.pi * np.cumsum(17 * (1 - .75 * u)) / SR))
    o = norm(x * (1 - u) ** 1.7 * np.minimum(1, u / .04))
    for k in (.10, .27, .52):
        o = add(o, .5 * (1 - k) * glass(R.uniform(2600, 4200), .04), k * d)
    return norm(o)


# ── mouths ───────────────────────────────────────────────────────────────────
def plop(f0=330, f1=1150):
    """Finger out of a cheek: the speech bubble."""
    d = .085
    t = T(d)
    f = f0 * (f1 / f0) ** np.clip(t / .05, 0, 1)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t / .004) * np.exp(-np.maximum(0, t - .03) / .012)
    x += .25 * bp(R.standard_normal(len(t)), 800, 4000) * np.exp(-t / .003)
    return norm(x)


def whine(notes, d):
    """A small dog who only looks: nearly a pure tone, breathy, wobbling."""
    n = int(d * SR)
    u = np.linspace(0, 1, n)
    f = np.interp(u, *zip(*notes)) * (1 + .012 * np.sin(2 * np.pi * 7.5 * u * d + 1) * np.clip(u * 3 - .6, 0, 1))
    f *= 1 + .006 * lp(R.standard_normal(n), 22) / .02
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + .30 * np.sin(2 * ph + .5) + .13 * np.sin(3 * ph + 1) + .05 * np.sin(4 * ph)
    x *= 1 + .10 * lp(R.standard_normal(n), 60) / .035
    x += .05 * bp(R.standard_normal(n), 900, 4200)
    e = np.minimum(1, u / .12) ** 1.5 * np.minimum(1, (1 - u) / .28) ** 1.4
    return norm(x * e)


def chomp():
    t = T(.07)
    x = .7 * sine_drop(210, 120, .07, .02) * np.exp(-t / .02)
    x = add(x, cracks(.075, 900, 700, 6500, .004, lambda u: np.exp(-u * 3)), .004)
    return norm(add(x, .8 * cracks(.06, 700, 900, 5200, .004, lambda u: np.exp(-u * 3)), .085))


def crunch(d=.085):
    return cracks(d, 420, 600, 3600, .005, lambda u: np.sin(np.pi * u ** .6))


def snore_in(d=.62):
    n = int(d * SR)
    u = np.linspace(0, 1, n)
    f = 27 + 7 * np.sin(np.pi * u) + lp(R.standard_normal(n), 9) / .02 * .8
    ph = np.cumsum(f) / SR
    fl = np.maximum(0, np.sin(2 * np.pi * ph)) ** 3
    x = R.standard_normal(n) * (.12 + fl)
    y = 1.1 * bp(x, 160, 420) + .8 * bp(x, 520, 900) + .35 * bp(x, 1200, 2100) + .12 * bp(x, 2600, 4200)
    return norm(y * np.sin(np.pi * np.clip(u, 0, 1) ** 1.25) ** .8)


def snore_out(d=.62):
    n = int(d * SR)
    u = np.linspace(0, 1, n)
    x = bp(R.standard_normal(n), 500, 1700) + .4 * bp(R.standard_normal(n), 2200, 5200)
    w = np.sin(2 * np.pi * np.cumsum(1080 - 330 * u) / SR) * .35 * np.sin(np.pi * np.clip(u * 1.3, 0, 1)) ** 2
    return norm((norm(x) * .7 + w) * np.sin(np.pi * u ** .55) ** 1.4)


# ── the rest ─────────────────────────────────────────────────────────────────
def switch():
    def one(k):
        n = int(.06 * SR)
        imp = np.zeros(n); imp[0] = 1; imp[int(.0011 * SR)] = -.6
        return norm(reson(imp, 1750, 9) + .8 * reson(imp, 3300, 12) + .5 * reson(imp, 5400, 12) + .5 * reson(imp, 420, 5)) * k
    return norm(add(one(.5), one(1), .028))


def step(k=1.0):
    """A boot in dry snow."""
    d = R.uniform(.085, .115)
    x = cracks(d, 750, 500, 5200, .0035, lambda u: np.sin(np.pi * u ** .55) ** 1.1)
    t = T(d)
    x[:len(t)] += .35 * np.sin(2 * np.pi * 95 * t) * np.exp(-t / .02)
    return norm(x) * k


def tag_jingle():
    x = np.zeros(1)
    for f in (4180, 6270, 7930):
        x = add(x, R.uniform(.4, 1) * glass(f * R.uniform(.985, 1.015), .035), R.uniform(0, .018))
    return norm(x)


def thunk():
    """A pin goes in."""
    t = T(.16)
    x = sine_drop(620, 210, .16, .012) * np.exp(-t / .028)
    x += .5 * bp(R.standard_normal(len(t)), 1500, 7000) * np.exp(-t / .004)
    return norm(x)


def flop():
    """Something heavy and asleep lands on a mattress."""
    t = T(.35)
    x = sine_drop(130, 60, .35, .04) * np.exp(-t / .07) + .35 * bp(R.standard_normal(len(t)), 150, 900) * np.exp(-t / .05)
    return norm(x)
