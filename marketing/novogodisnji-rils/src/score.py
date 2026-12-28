"""The score. Time is counted in exposures (12 per second), the same numbers the animation uses.

A (0-168)    'Dance of the Sugar Plum Fairy' (Tchaikovsky, 1892) - quarter = 8 exposures
B (168-308)  'Jingle Bells' (Pierpont, 1857)                     - quarter = 4 exposures
Both tunes are in the public domain; the arrangement is ours.
"""
import os, random, subprocess, sys
import mido

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SF = '/usr/share/sounds/sf3/MuseScore_General_Full.sf3'
TPE = 160                      # ticks per exposure (960 per beat at 120 bpm)
N = {n: i for i, n in enumerate(['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'])}
N.update({'Eb': 3, 'Bb': 10, 'Ab': 8, 'Db': 1, 'Gb': 6})


def m(s):
    return s if isinstance(s, int) else 12 * (int(s[-1]) + 1) + N[s[:-1]]


# name: (bank, program, channel)
INS = dict(
    celesta=(0, 8, 0), glock=(0, 9, 0), musicbox=(0, 10, 0), harp=(0, 46, 0),
    pizz_v=(20, 45, 0), pizz_c=(40, 45, 0), pizz_b=(50, 45, 0), bassoon=(0, 70, 0), clarinet=(0, 71, 0),
    temple=(1, 115, 0), wood=(0, 115, 0), accordion=(8, 21, 0), accordion2=(0, 21, 0), mandolin=(16, 25, 0), ukulele=(8, 24, 0),
    bass=(0, 32, 0), tuba=(0, 58, 0), strings=(0, 49, 0), bells=(0, 14, 0), brush=(128, 40, 9), kit=(128, 0, 9),
)
T = {k: [] for k in INS}       # (start, duration, note, velocity)
rng = random.Random(5)


def p(ins, t, d, notes, v=80):
    for n in (notes if isinstance(notes, (list, tuple)) else [notes]):
        T[ins].append((t, d, m(n), v))


def oom(t, bass, chord, v=70, w=8):
    """One 'oom-pah' of plucked strings: bass on the beat, chord half-way."""
    if bass:
        p('pizz_b', t, 3, bass, v + 6)
        p('pizz_c', t, 3, m(bass) + 12, v)
    if chord:
        p('pizz_v', t + w / 2, 2, chord, v - 6)


Em, B7, Gd, A7, Am, Bm = ['G3', 'B3', 'E4'], ['A3', 'B3', 'D#4'], ['G3', 'B3', 'D4'], ['G3', 'A3', 'C#4'], ['A3', 'C4', 'E4'], ['F#3', 'B3', 'D#4']


def tune(t, line, v=84, a='celesta', b='glock', octave=0):
    for dt, d, n in line:
        k = m(n) + 12 * octave
        p(a, t + dt, d, k, v)
        p(a, t + dt, d, k + 12, v - 16)
        if b:
            p(b, t + dt, d, k + 12, v - 34)


def run(t, notes, land, v=88):
    """The bass clarinet's shrug: four quick notes and a landing."""
    for i, n in enumerate(notes):
        for ins, dv in (('bassoon', 0), ('clarinet', -12)):
            p(ins, t + i, .92, n, v - 10 + i * 3 + dv)
    p('bassoon', t + 4, 2.2, land, v + 4)
    p('clarinet', t + 4, 2.2, land, v - 8)


# ── 0-24 title ───────────────────────────────────────────────────────────────
for i, n in enumerate(['E4', 'G4', 'B4', 'E5', 'G5', 'B5', 'E6']):
    p('harp', i * .5, 6, n, 58 + i * 5)
p('celesta', 3.5, 6, ['B5', 'E6'], 86)
p('glock', 3.5, 6, 'E6', 58)
oom(0, 'E2', None, 74)
oom(8, 'E2', Em, 66)
oom(16, 'B1', Em, 66)

# ── 24-72 the tree ───────────────────────────────────────────────────────────
S = 24
oom(S, 'E2', Em); oom(S + 8, 'B1', Em)
oom(S + 16, 'B1', Em)
oom(S + 24, 'G2', None)
tune(S, [(4, 2, 'G5'), (6, 2, 'E5'), (8, 3.6, 'G5'), (12, 3.6, 'F#5'), (16, 3.6, 'D#5'), (20, 3.6, 'E5'), (24, 1.6, 'D5')])
run(S + 36, ['B3', 'A3', 'G3', 'F#3'], 'E3')
p('pizz_b', S + 44, 4, 'E2', 86); p('pizz_c', S + 44, 4, 'E3', 78); p('pizz_v', S + 44, 3, ['B3', 'E4'], 52)

# ── 72-120 the table ─────────────────────────────────────────────────────────
S = 72
oom(S, 'A1', A7); oom(S + 8, 'C2', Am)
oom(S + 16, 'B1', Em); oom(S + 24, 'B1', None)
tune(S, [(0, 2, 'C#5'), (2, 2, 'C#5'), (4, 3.6, 'C#5'), (8, 2, 'C5'), (10, 2, 'C5'), (12, 3.6, 'C5'),
         (16, 2, 'B4'), (18, 2, 'E5'), (20, 2, 'C5'), (22, 2, 'E5'), (24, 3.6, 'B4')])
run(S + 36, ['C4', 'B3', 'A3', 'G3'], 'F#3')

# ── 120-168 the bed ──────────────────────────────────────────────────────────
S = 120
p('harp', S, 8, 'E3', 66); p('harp', S + 4, 6, ['G3', 'B3', 'E4'], 48); p('harp', S + 8, 6, 'B2', 62)
tune(S, [(0, 1.8, 'B4'), (2, 1.8, 'E5'), (4, 2, 'G5'), (6, 2, 'E5'), (8, 3.6, 'G5')], v=80, a='musicbox', b=None)
for i, n in enumerate(['G3', 'A3', 'A#3', 'B3']):                     # tiptoe
    p('pizz_c', S + 14 + i * 2, 1, n, 62 + i * 7)
t = S + 24                                                            # ta-daa
p('pizz_b', t, 6, ['C2', 'C3'], 88); p('pizz_c', t, 6, ['G3', 'C4'], 84); p('pizz_v', t, 6, ['E4', 'G4', 'C5'], 88)
p('celesta', t, 3, ['G5', 'C6', 'E6'], 80); p('glock', t, 3, 'C6', 56); p('harp', t, 3, ['C4', 'E4', 'G4', 'C5'], 72)
run(S + 36, ['E4', 'D4', 'C4', 'B3'], 'A3')
p('pizz_b', S + 40, 3, 'D2', 84); p('pizz_v', S + 40, 3, ['F#3', 'C4'], 66)

# ── 168-308 Jingle Bells ─────────────────────────────────────────────────────
S = 168
A = S - 4                                                              # upbeat
p('accordion', A, 3.4, ['D4', 'F#4', 'C5'], 72); p('bass', A, 3, 'D2', 84); p('tuba', A, 3, 'D2', 66)
for i in range(4):
    p('brush', A + i, .8, 38, 44 + i * 13)
mel = [(0, 3.3, 'B4'), (4, 3.3, 'B4'), (8, 7, 'B4'), (16, 3.3, 'B4'), (20, 3.3, 'B4'), (24, 7, 'B4'),
       (32, 3.4, 'B4'), (36, 3.4, 'D5'), (40, 5.5, 'G4'), (46, 1.7, 'A4'), (48, 14, 'B4'),
       (64, 3.3, 'C5'), (68, 3.3, 'C5'), (72, 5.3, 'C5'), (78, 1.7, 'C5'), (80, 3.4, 'C5'), (84, 3.4, 'B4'), (88, 3.4, 'B4'), (92, 1.6, 'B4'), (94, 1.6, 'B4'),
       (96, 3.4, 'D5'), (100, 3.4, 'D5'), (104, 3.4, 'C5'), (108, 3.4, 'A4'), (112, 20, 'G4')]
low = {'B4': 'G4', 'D5': 'B4', 'G4': 'D4', 'A4': 'F#4', 'C5': 'A4'}
for dt, d, n in mel:
    acc = 6 if dt % 16 == 0 else 0
    soft = 0 if dt < 64 else -10
    p('accordion', S + dt, d, n, 88 + acc + soft)
    p('accordion', S + dt, d, m(n) + 12, 68 + acc + soft)
    p('accordion2', S + dt, d, 'G4' if dt == 84 else low[n] if n != 'C5' or dt < 104 else 'F#4', 62 + soft)
    if dt < 64:                                                        # tambura: fast picking on every note
        k = 0
        while k < d - .3:
            p('mandolin', S + dt + k, .7, m(n) + 12, int(74 + acc - (0 if k == 0 else 14) + (4 if k % 1.6 < .01 else 0)))
            k += .8
    else:
        p('celesta', S + dt, d, m(n) + 12, 84)
        p('glock', S + dt, d, m(n) + 12, 50)
# clarinet answers while the tune holds its breath
for dt, d, n in [(12, 1.6, 'D5'), (14, 1.6, 'E5'), (28, 1.6, 'D5'), (30, 1.6, 'C#5'), (52, 1.7, 'D5'), (54, 1.7, 'E5'), (56, 3.2, 'F5'), (60, 1.6, 'D5'), (62, 1.6, 'B4')]:
    p('clarinet', S + dt, d, n, 78)
# bass line  G F E Eb D E A D G
two = [(0, 'G2'), (8, 'D2'), (16, 'G2'), (24, 'D2'), (32, 'G2'), (40, 'B2'), (48, 'G2'), (56, 'F2'),
       (64, 'E2'), (72, 'Eb2'), (80, 'D2'), (88, 'E2'), (96, 'A2'), (104, 'D2'), (112, 'G1')]
for dt, n in two:
    p('bass', S + dt, 5.5 if dt < 112 else 18, n, 92)
    if dt < 64:
        p('tuba', S + dt, 2.6, n, 78)
p('bass', S + 112, 18, 'G2', 84)
G, G7, C, Cm6, E7, Am7, D7 = ['B3', 'D4', 'G4'], ['B3', 'D4', 'F4'], ['G3', 'C4', 'E4'], ['A3', 'C4', 'Eb4'], ['G#3', 'B3', 'D4'], ['G3', 'C4', 'E4'], ['F#3', 'C4', 'D4']
har = [(0, G), (8, G), (16, G), (24, G), (32, G), (40, G), (48, G), (56, G7), (64, C), (72, Cm6), (80, G), (88, E7), (96, Am7), (104, D7)]
for dt, ch in har:
    if dt < 64:
        p('ukulele', S + dt + 4, 2, ch + [m(ch[0]) + 12], 84)
        p('pizz_v', S + dt + 4, 1.5, ch, 66)
        p('accordion2', S + dt + 4, 1.3, ch, 54)
    else:                                                              # quiet street: strings and a rolling harp
        p('strings', S + dt, 8.6, [m(x) + 12 if i == 0 else m(x) for i, x in enumerate(ch)], 60)
        for i, x in enumerate([ch[0], ch[1], ch[2], m(ch[0]) + 12]):
            p('harp', S + dt + i * 2, 7, x, 58 if i else 66)
        p('ukulele', S + dt + 4, 3, ch, 58)
e = S + 112
p('strings', e, 20, ['G3', 'D4', 'B4', 'E5'], 62)
for i, x in enumerate(['G3', 'D4', 'G4', 'B4', 'D5', 'G5', 'B5', 'D6', 'G6']):
    p('harp', e + i * .75, 20 - i, x, 70 - i)
p('bells', e, 22, 'G4', 58); p('bells', e + 8, 16, 'G4', 46)          # midnight
p('ukulele', e, 10, ['G3', 'B3', 'D4', 'G4'], 72)
p('celesta', e + 14, 12, ['D7', 'G6'], 92); p('glock', e + 14, 12, ['G6'], 78)      # the wink
# brushes
for b in range(0, 64, 4):
    p('brush', S + b, .8, 36 if b % 8 == 0 else 38, 62 if b % 8 == 0 else 58)
    if b % 16 == 12:
        p('brush', S + b + 2, .8, 38, 40)
for b in range(64, 112, 8):
    p('brush', S + b + 4, .8, 38, 36)
for b in range(0, 112, 4):                                             # sleigh bells (the sample swells for 40 ms)
    p('kit', S + b - .5, 1.6, 83, (104 if b % 8 == 4 else 84) - (0 if b < 64 else 14))


def write(ins, path):
    bank, prog, ch = INS[ins]
    mf = mido.MidiFile(ticks_per_beat=960)
    tr = mido.MidiTrack()
    mf.tracks.append(tr)
    tr.append(mido.MetaMessage('set_tempo', tempo=500000, time=0))
    if ch != 9:
        tr.append(mido.Message('control_change', channel=ch, control=0, value=bank, time=0))
    tr.append(mido.Message('program_change', channel=ch, program=prog, time=0))
    ev = []
    for t, d, n, v in T[ins]:
        j = 0 if t < .3 else rng.gauss(0, .035)                        # about 3 ms of human
        a = max(0, t + j)
        vv = max(8, min(127, int(v + rng.gauss(0, 3))))
        ev.append((a, 1, n, vv)); ev.append((a + d, 0, n, 0))
    ev.sort(key=lambda e: (e[0], e[1]))
    last = 0
    for t, on, n, v in ev:
        tk = int(round(t * TPE))
        tr.append(mido.Message('note_on' if on else 'note_off', channel=ch, note=n, velocity=v if on else 0, time=tk - last))
        last = tk
    tr.append(mido.MetaMessage('end_of_track', time=int(30 * TPE)))
    mf.save(path)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    pr = []
    for k in INS:
        if T[k]:
            write(k, f'{out}/{k}.mid')
            pr.append((k, subprocess.Popen(['fluidsynth', '-ni', '-R', '0', '-C', '0', '-g', '0.7', '-r', '48000', '-O', 's24', '-T', 'wav', '-F', f'{out}/{k}.wav', SF, f'{out}/{k}.mid'],
                                           stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)))
            if len(pr) % 4 == 0:
                [q.wait() for _, q in pr]
    for k, q in pr:
        err = q.communicate()[1].decode()
        if q.returncode or 'error' in err.lower():
            print(k, q.returncode, err[-300:])
    print('stems', len(pr))
