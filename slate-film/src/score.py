"""Procedural score + sound design for the Slate test film (B: job description 0-8.5s, A: birth 8.5-18.5s)."""
import numpy as np
from scipy.io import wavfile
from scipy.signal import fftconvolve, butter, sosfilt

SR = 48000
TOTAL = 18.5
N = int(SR * TOTAL)
rng = np.random.default_rng(7)
L = np.zeros(N); R = np.zeros(N)       # dry
WL = np.zeros(N); WR = np.zeros(N)     # send to reverb

def t_arr(d): return np.arange(int(SR * d)) / SR
def hz(note):  # 'A2' style -> Hz
    names = {'C':-9,'C#':-8,'D':-7,'D#':-6,'E':-5,'F':-4,'F#':-3,'G':-2,'G#':-1,'A':0,'A#':1,'B':2}
    n, o = note[:-1], int(note[-1]); return 440.0 * 2 ** ((names[n] + (o - 4) * 12) / 12)
def lp(x, f, order=2): return sosfilt(butter(order, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, order=2): return sosfilt(butter(order, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def place(sig, at, gain=1.0, pan=0.0, wet=0.0):
    i = int(at * SR); j = min(N, i + len(sig)); s = sig[:j - i] * gain
    gl, gr = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    L[i:j] += s * gl * (1 - wet * 0.5); R[i:j] += s * gr * (1 - wet * 0.5)
    WL[i:j] += s * gl * wet; WR[i:j] += s * gr * wet
def env(n, a, d_total, rel):
    e = np.ones(n); ai = int(a * SR); ri = int(rel * SR)
    if ai: e[:ai] = np.linspace(0, 1, ai)
    if ri: e[-ri:] *= np.linspace(1, 0, ri)
    return e

# ---------------- B: the job description (0 - 8.5) ----------------
# office room tone
rt = lp(rng.standard_normal(int(SR * 7.0)), 600) * 0.05
rt += lp(rng.standard_normal(len(rt)), 120) * 0.05
rt *= env(len(rt), 0.4, 7.0, 0.02)
place(rt, 0.0, 1.0)

# quirky plucked motif (Karplus-Strong), mockumentary-style
def pluck(f, d=1.2, bright=0.5):
    n = int(SR * d); p = int(SR / f); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = 0.996 * (bright * buf[i % p] + (1 - bright) * buf[(i + 1) % p])
    return out * np.exp(-t_arr(d) * 2.2)
motif = [('C5', 0.7), ('E5', 0.95), ('G5', 1.2), ('E5', 1.45), ('A5', 1.95), ('G5', 2.2),
         ('C5', 3.0), ('D5', 3.25), ('E5', 3.5), ('C5', 4.2), ('B4', 4.45), ('G4', 4.95)]
for n_, at in motif:
    place(pluck(hz(n_)), at, 0.16, pan=rng.uniform(-0.3, 0.3), wet=0.25)
for n_, at in [('C3', 0.7), ('A2', 1.95), ('F2', 3.0), ('G2', 4.2)]:
    place(pluck(hz(n_), 1.6, 0.3), at, 0.2, wet=0.2)

# scroll ticks: one per requirement crossing (matches scrollAt in shotB.html)
def scroll_items(t):
    u = np.clip(t - 1.1, 0, 6); return 1.05 * u + 0.12 * u ** 4
ts = np.arange(0, 7.0, 1 / SR)
items = np.floor(scroll_items(ts)); cross = np.nonzero(np.diff(items) > 0)[0]
tick = hp(rng.standard_normal(int(SR * 0.012)), 2500) * np.exp(-t_arr(0.012) * 400)
for c in cross:
    tt = c / SR
    place(tick, tt, 0.22 * (0.6 + 0.4 * min(1, tt / 6)), pan=rng.uniform(-0.15, 0.15))

# tension riser 3.4 -> 7.0 (hard cut)
d = 3.6; tt = t_arr(d); k = tt / d
noise = bp(rng.standard_normal(len(tt)), 400, 6000)
riser = noise * (k ** 2.5) * 0.35
f = 110 * 2 ** (k * 2.2); ph = 2 * np.pi * np.cumsum(f) / SR
riser += (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3.01 * ph)) * (k ** 2) * 0.12
riser[-int(SR * 0.004):] *= np.linspace(1, 0, int(SR * 0.004))
place(riser, 3.4, 1.0, wet=0.15)

# the two title hits: "312 requirements." / "0 applicants."
def piano(f, d=3.0):
    tt = t_arr(d); s = np.zeros_like(tt)
    for h, a in [(1, 1), (2, .5), (3, .25), (4, .12), (5, .06)]:
        s += a * np.sin(2 * np.pi * f * h * tt * (1 + 0.0004 * h)) * np.exp(-tt * (1.2 + h * 0.6))
    return s * np.minimum(1, tt / 0.004)
place(piano(hz('A2')) + piano(hz('E3')) * 0.6, 7.15, 0.32, wet=0.35)
place(piano(hz('D#3')) + piano(hz('A3')) * 0.5, 7.65, 0.3, wet=0.4)
boom = np.sin(2 * np.pi * np.cumsum(np.linspace(70, 32, int(SR * 1.5))) / SR) * np.exp(-t_arr(1.5) * 3)
place(boom, 7.65, 0.45)

# ---------------- A: the birth (8.5 - 18.5) ----------------
A0 = 8.5
# deep space drone
d = 10.0; tt = t_arr(d)
dr = (np.sin(2 * np.pi * hz('A1') * tt) + 0.6 * np.sin(2 * np.pi * hz('E2') * 1.002 * tt)
      + 0.3 * np.sin(2 * np.pi * hz('A2') * 0.998 * tt)) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.15 * tt))
dr *= env(len(tt), 1.5, d, 1.2) * 0.13
place(dr, A0, 1.0, wet=0.3)
# sparkle grains: density follows the particles (0.2 - 4.4s)
for _ in range(260):
    at = rng.uniform(0.2, 4.6); dens = np.exp(-((at - 3.4) / 1.4) ** 2)
    if rng.uniform() > 0.35 + 0.65 * dens: continue
    f0 = rng.choice([hz('A5'), hz('B5'), hz('E6'), hz('C#6'), hz('E7'), hz('A6')]) * rng.uniform(0.995, 1.005)
    gd = rng.uniform(0.15, 0.6); g = t_arr(gd)
    s = np.sin(2 * np.pi * f0 * g) * np.exp(-g * rng.uniform(8, 20)) * np.minimum(1, g / 0.003)
    place(s, A0 + at, rng.uniform(0.02, 0.06), pan=rng.uniform(-0.9, 0.9), wet=0.6)

# organ swell (Am add9) building to the flash at 4.45
def organ(f, d):
    tt = t_arr(d); s = np.zeros_like(tt)
    for h, a in [(1, 1), (2, .55), (3, .3), (4, .22), (6, .1), (8, .06)]:
        s += a * np.sin(2 * np.pi * f * h * tt + rng.uniform(0, 6.28))
    vib = 1 + 0.003 * np.sin(2 * np.pi * 4.5 * tt); return s * vib
d = 3.3; k = t_arr(d) / d
sw = sum(organ(hz(n_), d) for n_ in ['A2', 'E3', 'A3', 'C4', 'E4', 'B4']) / 6
sw *= (k ** 3) * 0.55; sw[-int(SR * 0.01):] *= np.linspace(1, 0, int(SR * 0.01))
place(sw, A0 + 1.15, 1.0, wet=0.45)
# reverse-cymbal whoosh into the flash
d = 1.6; k = t_arr(d) / d
wh = hp(rng.standard_normal(len(k)), 3000) * (k ** 4) * 0.4
place(wh, A0 + 4.45 - d, 1.0, wet=0.3)
# the flash: boom + bright hit
d = 3.5; tt = t_arr(d)
bm = np.sin(2 * np.pi * np.cumsum(np.linspace(90, 28, len(tt))) / SR) * np.exp(-tt * 1.6)
bm += lp(rng.standard_normal(len(tt)), 300) * np.exp(-tt * 5) * 0.6
place(bm, A0 + 4.45, 0.75, wet=0.2)
hit = sum(organ(hz(n_), 5.0) for n_ in ['F2', 'C3', 'F3', 'A3', 'C4', 'G4']) / 6
hit *= np.exp(-t_arr(5.0) * 0.45) * np.minimum(1, t_arr(5.0) / 0.02)
place(hit, A0 + 4.45, 0.42, wet=0.55)
# warm resolve pad (C major) under "Day 1."
d = 3.0; tt = t_arr(d)
pad = sum(organ(hz(n_), d) for n_ in ['C3', 'G3', 'E4', 'G4']) / 4
pad *= env(len(tt), 1.0, d, 1.4) * 0.22
place(pad, A0 + 7.0, 1.0, wet=0.6)

# blinks: soft plush "pff" + tiny pitch-up blip
def blip(f0, f1, d=0.09):
    tt = t_arr(d); f = np.linspace(f0, f1, len(tt))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / d) ** 2
pff = bp(rng.standard_normal(int(SR * 0.08)), 300, 1800) * np.sin(np.pi * t_arr(0.08) / 0.08) ** 2
def mix(a, b):
    n = max(len(a), len(b)); out = np.zeros(n); out[:len(a)] += a; out[:len(b)] += b; return out
place(mix(blip(500, 900, 0.14) * 0.5, pff * 0.4), A0 + 6.12, 0.35, wet=0.2)
for at in (7.0, 7.45):
    place(mix(blip(700, 1100) * 0.5, pff * 0.35), A0 + at - 0.05, 0.3, wet=0.2)
# "Day 1." chime (inharmonic bell)
def bell(f, d=3.5):
    tt = t_arr(d); s = np.zeros_like(tt)
    for r, a, dec in [(1, 1, 1.4), (2.76, .45, 2.5), (5.4, .25, 4), (8.93, .12, 6)]:
        s += a * np.sin(2 * np.pi * f * r * tt) * np.exp(-tt * dec)
    return s * np.minimum(1, tt / 0.002)
place(bell(hz('E5')), A0 + 8.0, 0.12, pan=-0.15, wet=0.6)
place(bell(hz('B5')), A0 + 8.12, 0.08, pan=0.2, wet=0.6)

# ---------------- reverb + master ----------------
ir_len = int(SR * 2.8); ti = np.arange(ir_len) / SR
irL = rng.standard_normal(ir_len) * np.exp(-ti * 2.4); irR = rng.standard_normal(ir_len) * np.exp(-ti * 2.4)
irL = lp(irL, 5000); irR = lp(irR, 5000); irL /= np.abs(irL).sum() ** 0.5 * 6; irR /= np.abs(irR).sum() ** 0.5 * 6
outL = L + fftconvolve(WL, irL)[:N]; outR = R + fftconvolve(WR, irR)[:N]
# silence for the hard cut at 7.0 (except the hits that start after it) handled by envelopes; fade film out
fade = np.ones(N); fi = int(SR * 0.6); fade[-fi:] = np.linspace(1, 0, fi)
st = np.stack([outL * fade, outR * fade], axis=1)
st = np.tanh(st * 1.4) / np.tanh(1.4)               # gentle glue
st /= np.abs(st).max() / 0.89
wavfile.write('score.wav', SR, (st * 32767).astype(np.int16))
print('wrote score.wav', st.shape[0] / SR, 's')
