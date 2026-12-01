"""Full-film soundtrack: AI dialogue + procedural music + sound design, laid out from timeline.json."""
import json, os, subprocess
import numpy as np
from scipy.io import wavfile
from scipy.signal import fftconvolve, butter, sosfilt

ROOT = os.path.dirname(os.path.abspath(__file__)); AI = os.path.join(ROOT, '..', 'ai')
TL = json.load(open(os.path.join(ROOT, 'timeline.json')))
SEGS = {s['id']: s for s in TL['segments']}
st = lambda k: SEGS[k]['start']; en = lambda k: SEGS[k]['start'] + SEGS[k]['dur']
SR = 48000; TOTAL = TL['total'] + 0.5; N = int(SR * TOTAL)
rng = np.random.default_rng(11)
MUS = np.zeros((N, 2)); SFX = np.zeros((N, 2)); DLG = np.zeros((N, 2)); WET = np.zeros((N, 2))

def t_arr(d): return np.arange(int(SR * d)) / SR
def hz(note):
    names = {'C': -9, 'C#': -8, 'D': -7, 'D#': -6, 'E': -5, 'F': -4, 'F#': -3, 'G': -2, 'G#': -1, 'A': 0, 'A#': 1, 'B': 2}
    return 440.0 * 2 ** ((names[note[:-1]] + (int(note[-1]) - 4) * 12) / 12)
def lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def put(buf, sig, at, gain=1.0, pan=0.0, wet=0.0):
    i = int(at * SR)
    if i >= N or len(sig) == 0: return
    if i < 0: sig = sig[-i:]; i = 0
    j = min(N, i + len(sig)); s = sig[:j - i] * gain
    gl, gr = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    buf[i:j, 0] += s * gl; buf[i:j, 1] += s * gr
    if wet: WET[i:j, 0] += s * gl * wet; WET[i:j, 1] += s * gr * wet
def env(n, a, r):
    e = np.ones(n); ai, ri = int(a * SR), int(r * SR)
    if ai: e[:ai] = np.linspace(0, 1, ai)
    if ri: e[-ri:] *= np.linspace(1, 0, ri)
    return e
def mix(*xs):
    n = max(len(x) for x in xs); o = np.zeros(n)
    for x in xs: o[:len(x)] += x
    return o

# ---------- instruments ----------
_pl = {}
def pluck(f, d=1.2, bright=0.5):
    key = (round(f, 2), d, bright)
    if key in _pl: return _pl[key]
    n = int(SR * d); p = max(2, int(SR / f)); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        k = i % p; out[i] = buf[k]; buf[k] = 0.996 * (bright * buf[k] + (1 - bright) * buf[(i + 1) % p])
    out *= np.exp(-t_arr(d) * 2.2); _pl[key] = out; return out
def piano(f, d=3.0, bright=1.0):
    tt = t_arr(d); s = np.zeros_like(tt)
    for h, a in [(1, 1), (2, .5 * bright), (3, .25 * bright), (4, .12 * bright), (5, .06 * bright)]:
        s += a * np.sin(2 * np.pi * f * h * tt * (1 + 0.0004 * h)) * np.exp(-tt * (1.1 + h * 0.6))
    return s * np.minimum(1, tt / 0.004)
def organ(f, d):
    tt = t_arr(d); s = np.zeros_like(tt)
    for h, a in [(1, 1), (2, .55), (3, .3), (4, .22), (6, .1), (8, .06)]:
        s += a * np.sin(2 * np.pi * f * h * tt + rng.uniform(0, 6.28))
    return s * (1 + 0.003 * np.sin(2 * np.pi * 4.5 * tt))
def pad(notes, d, a=1.0, r=1.2):
    s = sum(organ(hz(n), d) for n in notes) / len(notes)
    return lp(s, 2200) * env(len(s), a, r)
def bell(f, d=3.0):
    tt = t_arr(d); s = np.zeros_like(tt)
    for r_, a, dec in [(1, 1, 1.4), (2.76, .45, 2.5), (5.4, .25, 4), (8.93, .12, 6)]:
        s += a * np.sin(2 * np.pi * f * r_ * tt) * np.exp(-tt * dec)
    return s * np.minimum(1, tt / 0.002)
def blip(f0, f1, d=0.09):
    tt = t_arr(d); f = np.linspace(f0, f1, len(tt))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / d) ** 2
def click(d=0.012, f=2500, dec=400): return hp(rng.standard_normal(int(SR * d)), f) * np.exp(-t_arr(d) * dec)
def thump(f0=90, f1=40, d=0.5, dec=6): return np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f1, int(SR * d))) / SR) * np.exp(-t_arr(d) * dec)
def boom(d=3.0): tt = t_arr(d); return np.sin(2 * np.pi * np.cumsum(np.linspace(90, 28, len(tt))) / SR) * np.exp(-tt * 1.6) + lp(rng.standard_normal(len(tt)), 300) * np.exp(-tt * 5) * 0.6
def notif(): return mix(blip(880, 880, 0.07) * 0.6, np.concatenate([np.zeros(int(SR * 0.08)), blip(1320, 1320, 0.1) * 0.5]))
def whoosh(d=0.6, up=True):
    k = t_arr(d) / d; s = bp(rng.standard_normal(len(k)), 600, 7000); return s * (k ** 3 if up else (1 - k) ** 2) * np.sin(np.pi * k) ** 0.5
def keys(d, rate, at, gain):
    t = 0.0
    while t < d:
        put(SFX, click(0.02, 1800, 250) * rng.uniform(0.5, 1), at + t, gain, pan=rng.uniform(-0.6, 0.6)); t += rng.exponential(1 / rate)
def applause(d, at, gain):
    for _ in range(int(d * 220)):
        c = bp(rng.standard_normal(int(SR * 0.015)), 800, 5000) * np.exp(-t_arr(0.015) * 220)
        put(SFX, c, at + rng.uniform(0, d), gain * rng.uniform(0.3, 1) * min(1, (rng.uniform() + 0.2)), pan=rng.uniform(-0.9, 0.9), wet=0.4)

# ---------- 1. dialogue + ambience from the AI clips ----------
for s in TL['segments']:
    if s['kind'] != 'ai': continue
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', f"{s['in']:.3f}", '-t', f"{s['dur']:.3f}", '-i', os.path.join(AI, s['src'] + '.mp4'),
                          '-ac', '2', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(float).reshape(-1, 2) / 32768
    x *= env(len(x), 0.02, 0.03)[:, None]
    rms = np.sqrt(np.mean(x ** 2)) + 1e-9; x *= min(4.0, 0.09 / rms)
    i = int(s['start'] * SR); DLG[i:i + len(x)] += x[:N - i]
duck = np.ones(N)
for s in TL['segments']:
    lvl = {'01_dana': 0.28, '03_dana': 0.28, '06_priya': 0.28, '11_tom': 0.28, '09_party': 0.6}.get(s['id'])
    if lvl:
        a, b = int(s['start'] * SR), int((s['start'] + s['dur']) * SR); duck[a:b] = lvl
from scipy.ndimage import uniform_filter1d
duck = uniform_filter1d(duck, int(SR * 0.25), mode='nearest')

# ---------- 2. cold open ----------
S2 = st('02_jd') - 0.6            # shotB time origin
rt = (lp(rng.standard_normal(int(SR * 6.4)), 600) + lp(rng.standard_normal(int(SR * 6.4)), 120)) * 0.05
put(SFX, rt * env(len(rt), 0.2, 0.05), st('02_jd'), 1.0)
for n_, at in [('C5', 0.7), ('E5', 0.95), ('G5', 1.2), ('E5', 1.45), ('A5', 1.95), ('G5', 2.2), ('C5', 3.0), ('D5', 3.25), ('E5', 3.5), ('C5', 4.2), ('B4', 4.45), ('G4', 4.95)]:
    put(MUS, pluck(hz(n_)), S2 + at, 0.16, pan=rng.uniform(-0.3, 0.3), wet=0.25)
for n_, at in [('C3', 0.7), ('A2', 1.95), ('F2', 3.0), ('G2', 4.2)]:
    put(MUS, pluck(hz(n_), 1.6, 0.3), S2 + at, 0.2, wet=0.2)
ts = np.arange(0, 7.0, 1 / SR); u = np.clip(ts - 1.1, 0, 6); items = np.floor(1.05 * u + 0.12 * u ** 4)
for c in np.nonzero(np.diff(items) > 0)[0]:
    tt = c / SR
    if tt > 0.6: put(SFX, click(), S2 + tt, 0.22 * (0.6 + 0.4 * min(1, tt / 6)), pan=rng.uniform(-0.15, 0.15))
d = 3.6; k = t_arr(d) / d
riser = bp(rng.standard_normal(len(k)), 400, 6000) * k ** 2.5 * 0.35
ph = 2 * np.pi * np.cumsum(110 * 2 ** (k * 2.2)) / SR; riser += (np.sin(ph) + 0.4 * np.sin(2 * ph)) * k ** 2 * 0.12
riser[-200:] *= np.linspace(1, 0, 200); put(MUS, riser, S2 + 3.4, 1.0, wet=0.15)
put(MUS, piano(hz('A2')) + piano(hz('E3')) * 0.6, st('04_titles') + 0.15, 0.32, wet=0.35)
put(MUS, piano(hz('D#3')) + piano(hz('A3')) * 0.5, st('04_titles') + 0.65, 0.3, wet=0.4)
put(SFX, thump(70, 32, 1.5, 3), st('04_titles') + 0.65, 0.45)

# ---------- 3. the birth ----------
A0 = st('05_birth')
dr_t = t_arr(10.0)
dr = (np.sin(2 * np.pi * hz('A1') * dr_t) + 0.6 * np.sin(2 * np.pi * hz('E2') * 1.002 * dr_t) + 0.3 * np.sin(2 * np.pi * hz('A2') * 0.998 * dr_t)) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.15 * dr_t))
put(MUS, dr * env(len(dr), 1.5, 1.2) * 0.13, A0, 1.0, wet=0.3)
for _ in range(260):
    at = rng.uniform(0.2, 4.6)
    if rng.uniform() > 0.35 + 0.65 * np.exp(-((at - 3.4) / 1.4) ** 2): continue
    f0 = rng.choice([hz('A5'), hz('B5'), hz('E6'), hz('C#6'), hz('E7'), hz('A6')]); gd = rng.uniform(0.15, 0.6); g = t_arr(gd)
    put(SFX, np.sin(2 * np.pi * f0 * g) * np.exp(-g * rng.uniform(8, 20)) * np.minimum(1, g / 0.003), A0 + at, rng.uniform(0.02, 0.06), pan=rng.uniform(-0.9, 0.9), wet=0.6)
d = 3.3; k = t_arr(d) / d
sw = sum(organ(hz(n_), d) for n_ in ['A2', 'E3', 'A3', 'C4', 'E4', 'B4']) / 6 * k ** 3 * 0.55; sw[-480:] *= np.linspace(1, 0, 480)
put(MUS, sw, A0 + 1.15, 1.0, wet=0.45)
put(SFX, whoosh(1.6), A0 + 4.45 - 1.6, 0.5, wet=0.3)
put(SFX, boom(3.5), A0 + 4.45, 0.75, wet=0.2)
hit = sum(organ(hz(n_), 5.0) for n_ in ['F2', 'C3', 'F3', 'A3', 'C4', 'G4']) / 6 * np.exp(-t_arr(5.0) * 0.45) * np.minimum(1, t_arr(5.0) / 0.02)
put(MUS, hit, A0 + 4.45, 0.42, wet=0.55)
put(MUS, pad(['C3', 'G3', 'E4', 'G4'], 3.0, 1.0, 1.4), A0 + 7.0, 0.22, wet=0.6)
pff = bp(rng.standard_normal(int(SR * 0.08)), 300, 1800) * np.sin(np.pi * t_arr(0.08) / 0.08) ** 2
put(SFX, mix(blip(500, 900, 0.14) * 0.5, pff * 0.4), A0 + 6.12, 0.35, wet=0.2)
for at in (7.0, 7.45): put(SFX, mix(blip(700, 1100) * 0.5, pff * 0.35), A0 + at - 0.05, 0.3, wet=0.2)
put(MUS, bell(hz('E5')), A0 + 8.0, 0.12, pan=-0.15, wet=0.6); put(MUS, bell(hz('B5')), A0 + 8.12, 0.08, pan=0.2, wet=0.6)

# ---------- 4. act three: the mockumentary bed (interviews, coffee, night, CV, tabs) ----------
def arp_bed(t0, t1, chords, beat=0.6, gain=0.1, bright=0.55):
    bar = beat * 4; t = t0; ci = 0
    while t < t1:
        ch = chords[ci % len(chords)]; tones = [hz(n) for n in ch]
        pat = [0, 2, 1, 2, 3, 2, 1, 2]
        for j, p in enumerate(pat):
            at = t + j * beat / 2
            if at < t1: put(MUS, pluck(tones[p], 0.9, bright), at, gain * (1.0 if j % 2 == 0 else 0.7), pan=(-0.35 if j % 2 else 0.35), wet=0.3)
        for j in (0, 2):
            if t + j * beat < t1: put(MUS, pluck(tones[0] / 2, 1.4, 0.3), t + j * beat, gain * 1.3, wet=0.2)
        t += bar; ci += 1
arp_bed(st('06_priya'), st('10_night'), [['C4', 'E4', 'G4', 'C5'], ['A3', 'C4', 'E4', 'A4'], ['F3', 'A3', 'C4', 'F4'], ['G3', 'B3', 'D4', 'G4']], gain=0.09)
# coffee: mug slide + ceramic set-down + steam hiss; the stare gets a tiny 'tink'
put(SFX, bp(rng.standard_normal(int(SR * 1.1)), 300, 2500) * np.sin(np.pi * t_arr(1.1) / 1.1) * 0.25, st('07_coffee') + 0.6, 0.8)
put(SFX, mix(click(0.05, 900, 80) * 0.8, thump(300, 200, 0.12, 30) * 0.3), st('07_coffee') + 1.68, 0.6)
put(SFX, mix(blip(1200, 1250, 0.08)), st('07_coffee') + 3.0, 0.1, wet=0.3)
put(SFX, mix(blip(700, 1100) * 0.5, pff * 0.35), st('07_coffee') + 3.5, 0.25)
# night: hush, distant party thump through walls, keyboard-less refresh ticks
nd = SEGS['10_night']['dur']; n0 = st('10_night')
for b in np.arange(0, nd, 0.5): put(SFX, lp(thump(70, 45, 0.25, 12), 180), n0 + b, 0.25)
put(SFX, lp(rng.standard_normal(int(SR * nd)), 400) * 0.03 * env(int(SR * nd), 0.3, 0.3), n0, 1.0)
put(MUS, pad(['A2', 'E3', 'C4'], nd, 0.6, 0.8), n0, 0.12, wet=0.5)
for i in range(30): put(SFX, click(0.008, 4000, 600), n0 + 0.3 + i * 0.105, 0.08, pan=0.4)
put(SFX, bell(hz('E6'), 1.2), n0 + 3.45, 0.05, pan=0.4, wet=0.4)
# Tom interview: bed continues (ducked)
arp_bed(st('11_tom'), en('13_tabs'), [['F3', 'A3', 'C4', 'F4'], ['G3', 'B3', 'D4', 'G4'], ['E3', 'G3', 'B3', 'E4'], ['A3', 'C4', 'E4', 'A4']], gain=0.09)
# CV: pen ticks + marker sweeps + HIRED stamp
c0 = st('12_cv')
for i in range(4):
    put(SFX, click(0.03, 1500, 150), c0 + 0.7 + i * 0.75, 0.3)
    put(SFX, bp(rng.standard_normal(int(SR * 0.4)), 2000, 6000) * np.sin(np.pi * t_arr(0.4) / 0.4) * 0.12, c0 + 0.9 + i * 0.75, 0.6)
put(SFX, mix(thump(120, 50, 0.4, 10), click(0.04, 600, 60) * 0.6), c0 + 4.75, 0.8, wet=0.2)
# tabs: one tick per closing tab (same curve as the render), plus a soft 'all clear' chord
t0 = st('13_tabs')
for i in range(47): put(SFX, mix(click(0.01, 3500, 500), blip(1600, 1500, 0.03) * 0.3), t0 + 0.8 + (i / 47) ** 0.75 * 4.2 + 0.1, 0.18, pan=rng.uniform(-0.7, 0.7))
put(MUS, pad(['C4', 'E4', 'G4', 'B4'], 2.0, 0.05, 1.5), t0 + 5.2, 0.12, wet=0.6)

# ---------- 5. act four: the crisis and the click ----------
c0 = st('14_crisis')
put(SFX, notif(), c0 + 0.7, 0.35)
put(MUS, pad(['D3', 'A3', 'D#4'], SEGS['14_crisis']['dur'], 0.3, 0.2), c0, 0.14, wet=0.3)
keys(SEGS['14_crisis']['dur'] - 1.8, 22, c0 + 1.8, 0.12)
d0 = st('15_dm')
put(SFX, notif(), d0 + 0.45, 0.25); put(SFX, blip(990, 990, 0.06), d0 + 1.1, 0.12)
put(MUS, pad(['D3', 'A3', 'E4'], 6.0, 0.5, 0.3), d0, 0.12, wet=0.4)
put(SFX, whoosh(1.0), d0 + 4.5, 0.12)
put(SFX, click(0.02, 1200, 300), d0 + 5.88, 0.5)
put(SFX, mix(bell(hz('C6'), 1.5), bell(hz('G6'), 1.5) * 0.6), d0 + 6.0, 0.12, wet=0.5)
# the win: brighter groove from the click through graph and hearts
arp_bed(d0 + 6.0, en('17_hearts'), [['F3', 'A3', 'C4', 'F4'], ['G3', 'B3', 'D4', 'G4'], ['A3', 'C4', 'E4', 'A4'], ['C4', 'E4', 'G4', 'C5']], beat=0.5, gain=0.11, bright=0.7)
g0 = st('16_graph')
for i, n_ in enumerate(['C5', 'D5', 'E5', 'G5', 'A5', 'C6']): put(MUS, pluck(hz(n_), 0.8, 0.7), g0 + 0.7 + i * 0.5, 0.09, wet=0.4)
put(SFX, notif(), g0 + 3.7, 0.25)
h0 = st('17_hearts')
put(SFX, thump(110, 60, 0.18, 18), h0 + 1.05, 0.5); put(SFX, thump(110, 60, 0.18, 18), h0 + 1.28, 0.4)
put(SFX, mix(bell(hz('A6'), 0.8) * 0.5, blip(1400, 2200, 0.2) * 0.3), h0 + 1.05, 0.1, wet=0.5)

# ---------- 6. act five: life back ----------
p0 = st('18_ooo'); p1 = en('21_quote')
prog = [['C3', 'G3', 'E4', 'G4'], ['B2', 'G3', 'D4', 'G4'], ['A2', 'E3', 'C4', 'E4'], ['F2', 'C3', 'A3', 'C4']]
bar = 3.2; t = p0; i = 0
while t < p1:
    ch = prog[i % 4]
    for j, n_ in enumerate(ch): put(MUS, piano(hz(n_), 3.6, 0.7), t + j * 0.04, 0.12, pan=(j - 1.5) * 0.2, wet=0.5)
    put(MUS, pad(ch, bar + 0.6, 0.8, 0.8), t, 0.07, wet=0.5)
    mel = {0: ['E5', 'G5'], 1: ['D5', 'B4'], 2: ['C5', 'E5'], 3: ['A4', 'C5']}[i % 4]
    put(MUS, piano(hz(mel[0]), 2.0), t + 1.6, 0.07, wet=0.6); put(MUS, piano(hz(mel[1]), 2.0), t + 2.4, 0.06, wet=0.6)
    t += bar; i += 1
o0 = st('18_ooo'); put(SFX, blip(700, 760, 0.05), o0 + 0.8, 0.12); put(SFX, blip(800, 900, 0.05), o0 + 1.7, 0.12); put(SFX, notif(), o0 + 2.6, 0.18)
s0 = st('19_saturday')
for _ in range(10):  # birds outside
    at = s0 + rng.uniform(0.2, 4.0); f0 = rng.uniform(2800, 4200)
    put(SFX, blip(f0, f0 * 1.25, 0.06), at, 0.05, pan=-0.6, wet=0.4); put(SFX, blip(f0 * 1.1, f0, 0.05), at + 0.08, 0.04, pan=-0.6, wet=0.4)
l0 = st('20_lock'); applause(SEGS['20_lock']['dur'], l0, 0.16); put(SFX, notif(), l0 + 1.0, 0.25)
q0 = st('21_quote'); put(MUS, bell(hz('E5'), 3.0), q0 + 1.5, 0.06, wet=0.7)

# ---------- 7. end card ----------
e0 = st('22_endcard'); ed = SEGS['22_endcard']['dur']
put(MUS, pad(['F2', 'C3', 'F3', 'A3', 'C4'], 3.6, 0.4, 1.2), e0, 0.22, wet=0.6)
put(MUS, pad(['C3', 'G3', 'C4', 'E4', 'G4'], ed - 3.2, 1.0, 2.5), e0 + 3.2, 0.24, wet=0.6)
put(SFX, mix(bell(hz('E6'), 1.6), bell(hz('B6'), 1.6) * 0.5), e0 + 2.55, 0.06, wet=0.6)
for at in (1.6, 4.85, 7.2): put(SFX, mix(blip(700, 1100) * 0.5, pff * 0.35), e0 + at - 0.05, 0.22)
put(SFX, thump(60, 30, 2.0, 1.5), e0 + 0.05, 0.3)

# ---------- reverb + mix ----------
ir_len = int(SR * 2.6); ti = np.arange(ir_len) / SR
ir = np.stack([lp(rng.standard_normal(ir_len) * np.exp(-ti * 2.6), 5000) for _ in range(2)], 1); ir /= np.abs(ir).sum(0) ** 0.5 * 6
wet = np.stack([fftconvolve(WET[:, c], ir[:, c])[:N] for c in range(2)], 1)
music = (MUS + wet * 0.8) * duck[:, None] * 1.75
out = DLG * 1.0 + music + SFX * np.clip(duck[:, None] * 1.6, 0.5, 1.0) * 1.45
fade = np.ones(N); fade[-int(SR * 1.6):] = np.linspace(1, 0, int(SR * 1.6)); out *= fade[:, None]
out = np.tanh(out * 1.3) / np.tanh(1.3); out /= np.abs(out).max() / 0.89
wavfile.write(os.path.join(ROOT, 'film_audio.wav'), SR, (out * 32767).astype(np.int16))
print('wrote film_audio.wav', N / SR, 's')
