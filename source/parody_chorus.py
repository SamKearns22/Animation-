"""Lay Huang's three sung lines over the Andy Williams backing track as the first chorus.
Beat grid: 68 bpm, first sung downbeat at 12.21 s, one line = two bars = 7.04 s."""
import subprocess, numpy as np, soundfile as sf, sys, os
SR = 44100
U = sys.argv[1]            # folder holding the four uploads' converted wavs
OUT = sys.argv[2]
BAR = 4 * 60 / 68.0
D0 = 12.21
def load(p):
    a, _ = sf.read(p, always_2d=True); return a.mean(1)
def clean(v):
    """Soften the phone's patchy highs, tame the bursts, add a little room so it blends with the band."""
    sf.write("/tmp/_c.wav", v, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/_c.wav", "-af",
        "highpass=f=90,equalizer=f=350:t=q:w=1.2:g=-2.5,lowpass=f=6500:p=2,lowpass=f=6500:p=2,"
        "adeclick=w=25:o=75,deesser=i=0.4:f=0.5,"
        "acompressor=threshold=-24dB:ratio=3:attack=8:release=120:makeup=4", "/tmp/_d.wav"], check=True)
    d = load("/tmp/_d.wav")
    # smooth air: lightly saturated copy of the mids, high-passed, replaces the broken highs
    ex = np.tanh(3 * d); sf.write("/tmp/_e.wav", ex, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/_e.wav", "-af",
        "highpass=f=3500,lowpass=f=9000", "/tmp/_f.wav"], check=True)
    d = d + 0.10 * load("/tmp/_f.wav")
    rng = np.random.default_rng(1); n = int(0.45 * SR)
    ir = rng.standard_normal(n) * np.exp(-np.linspace(0, 7, n)); ir[:int(.012 * SR)] = 0
    from scipy.signal import fftconvolve
    wet = fftconvolve(d, ir)[:len(d)]; wet *= np.abs(d).max() / (np.abs(wet).max() + 1e-9)
    return d + 0.16 * wet
def stretch(seg, ratio):  # ratio = new length / old length
    if abs(ratio - 1) < 0.02: return seg
    sf.write("/tmp/_s.wav", seg, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/_s.wav", "-af",
                    f"rubberband=tempo={1/ratio:.4f}:formant=preserved", "/tmp/_t.wav"], check=True)
    return load("/tmp/_t.wav")
def warp(v, anchors):
    """anchors: list of (clip_time, track_time), rising. Returns (audio, track_start)."""
    parts, fade = [], int(0.02 * SR)
    for (c0, t0), (c1, t1) in zip(anchors[:-1], anchors[1:]):
        parts.append(stretch(v[int(c0 * SR):int(c1 * SR)], (t1 - t0) / (c1 - c0)))
    out = parts[0]
    for p in parts[1:]:
        w = np.linspace(0, 1, fade)
        out = np.concatenate([out[:-fade], out[-fade:] * (1 - w) + p[:fade] * w, p[fade:]])
    return out, anchors[0][1]
lines = []
# clip 1 and 3: "most" on the line's first beat, "time" near beat 3, "year" on the next bar
def sung(v, c_start, most, time, year, c_end, L):
    return warp(v, [(c_start, L - (most - c_start)), (most, L), (time, L + 1.65),
                    (year, L + BAR), (c_end, L + BAR + (c_end - year))])
h1, h2, h3 = (clean(load(f"{U}/h{i}.wav")) for i in (1, 2, 3))
lines.append(sung(h1, 2.5, 3.1, 4.8, 7.25, 8.3, D0))
# clip 2: "congressional" on the first beat of line 2, rest keeps Huang's own pace
L2 = D0 + 2 * BAR
lines.append(warp(h2, [(0.4, L2 - 0.54), (0.94, L2), (7.45, L2 + 6.51)]))
L3 = D0 + 4 * BAR
lines.append(sung(h3, 1.1, 1.75, 3.38, 5.86, 7.6, L3))
k = load(f"{U}/k44.wav") if False else sf.read(f"{U}/k44.wav", always_2d=True)[0]
voice = np.zeros(len(k))
for a, t in lines:
    i = int(t * SR); n = len(a)
    a = a.copy(); a[:int(.03*SR)] *= np.linspace(0, 1, int(.03*SR)); a[-int(.08*SR):] *= np.linspace(1, 0, int(.08*SR))
    voice[i:i + n] += a
voice *= 0.9 / max(1e-9, np.abs(voice).max())
# duck the music while the voice is present, so the words sit on top
from scipy.ndimage import uniform_filter1d, maximum_filter1d
act = (uniform_filter1d(np.abs(voice), int(.05 * SR)) > 0.01).astype(float)
act = uniform_filter1d(maximum_filter1d(act, int(.3 * SR)), int(.25 * SR))
gain = 0.5 - 0.34 * act                       # 0.5 alone, 0.16 under the voice
mix = k * gain[:, None] + voice[:, None] * 1.0
mix /= max(1, np.abs(mix).max() / 0.97)
CUT = int(5.0 * SR)                           # drop the silent lead-in (music starts at 5.1 s)
mix, voice = mix[CUT:], voice[CUT:]
sf.write(OUT + "-mix.wav", mix, SR); sf.write(OUT + "-voice.wav", voice, SR)
print([(round(t, 2), round(t + len(a) / SR, 2)) for a, t in lines])
