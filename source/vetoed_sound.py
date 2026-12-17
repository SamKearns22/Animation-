#!/usr/bin/env python3
"""vetoed_sound: Sam's sound effects (17 Dec: axe chop, match strike and light, pour, pistol shot, flames) placed on
Vetoed's beats (vetoed.T), mixed under Sam's two voice takes, and laid onto a clean render.

    python3 source/vetoed_sound.py mix CLEAN.mp4      the film's sound (voices + effects) replaces CLEAN.mp4's track

Each effect: (file, where its hit sits in the file, seconds kept from the hit, gain). Onsets measured on the files
(the loudest rise; the match: the third strike, the one that lights, with its flare after it).
The fire runs from T['fire'] to the end and is ducked under "Vetoed. I vetoed it." so the voice sits at least 6 dB
above it (rule: voice over everything).
"""
import os
import subprocess
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def _load(name, sr):
    import wave
    path = os.path.join(HERE, 'audio', f'vetoed-{name}.wav')
    w = wave.open(path)
    y = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    if w.getframerate() != sr:
        x = np.arange(0, len(y), w.getframerate() / sr)
        y = np.interp(x, np.arange(len(y)), y)
    return y


def _cut(y, sr, hit, pre, keep, fade=0.08):
    a, b = max(0, int((hit - pre) * sr)), int((hit + keep) * sr)
    seg = y[a:b].copy()
    n = int(fade * sr)
    if len(seg) > 2 * n:
        seg[:int(0.005 * sr)] *= np.linspace(0, 1, int(0.005 * sr))
        seg[-n:] *= np.linspace(1, 0, n)
    return seg, hit - a / sr                                    # the segment, and where the hit sits in it


def _db(seg, target):
    """seg scaled so its loud part (the louder half of its 20 ms windows) sits at `target` dB RMS."""
    w = max(1, len(seg) // 960)
    r = np.sqrt(np.mean(seg[:w * 960].reshape(w, 960) ** 2, axis=1))
    loud = np.sqrt(np.mean(np.sort(r)[w // 2:] ** 2)) if w > 1 else float(np.sqrt(np.mean(seg ** 2)))
    return 10 ** (target / 20) / max(1e-9, loud)


def _put(out, sr, seg, at, gain):
    i0 = int(round(at * sr))
    lo, hi = max(0, i0), min(len(out), i0 + len(seg))
    if hi > lo:
        out[lo:hi] += gain * seg[lo - i0:hi - i0]


def pour_flow(V):
    """(start, end) in film seconds of the kerosene flowing, read from the pour's own numbers (pourmatch: the bottle
    past FLOW_AT degrees), never from the beat it starts tipping on."""
    pm, T = V._pm(), V.T
    ts = [T['pour'] - 0.5 + i / 100 for i in range(int((T['matchbox'] - T['pour'] + 0.5) * 100))]
    on = [t for t in ts if abs(pm.tilt_at(t)) >= pm.FLOW_AT]
    return (on[0], on[-1]) if on else (T['pour'], T['matchbox'] - 0.05)


def effects(sr, dur):
    import vetoed as V
    T = V.T
    out = np.zeros(int(dur * sr) + 1)
    gun = _load('pistol', sr)
    shot, h = _cut(gun, sr, 0.16, 0.02, 1.0)
    for k in ('shot1', 'shot2', 'shot3', 'shot4'):
        _put(out, sr, shot, T[k] - h, _db(shot, -17))
    axe = _load('axe', sr)
    for k, hit in zip(('chop1', 'chop2', 'chop3'), (1.34, 3.62, 5.04)):  # three different chops from Sam's file
        seg, h = _cut(axe, sr, hit, 0.03, 0.6)
        _put(out, sr, seg, T[k] - h, _db(seg, -19))
    pour = _load('pour', sr)
    f0, f1 = pour_flow(V)                         # the gurgle while kerosene really leaves the bottle (Sam, 17 Dec: it
    seg, h = _cut(pour, sr, 4.36, 0.05, f1 - f0 + 0.15, fade=0.3)   # came in "a bit too soon, a little bit before the
    _put(out, sr, seg, f0 - h, _db(seg, -25))     # bottle gets tipped": it sat on the beat, the bottle at 40 degrees)
    match = _load('match', sr)
    seg, h = _cut(match, sr, 7.28, 0.15, 0.6 + (T['fire'] - T['strike']), fade=0.3)
    _put(out, sr, seg, T['strike'] - h, _db(seg, -22))
    fire = _load('fire', sr)
    n = len(out) - int(T['fire'] * sr)
    seg = fire[:n].copy()
    seg[:int(0.4 * sr)] *= np.linspace(0, 1, int(0.4 * sr))   # the whoosh as the desk goes up
    t = T['fire'] + np.arange(len(seg)) / sr
    L3 = V.L[3]
    duck = np.ones(len(seg))
    near = (t > L3['start'] - 0.3) & (t < L3['end'] + 0.3)
    duck[near] = 0.25
    duck = np.convolve(duck, np.ones(int(0.2 * sr)) / int(0.2 * sr), mode='same')
    _put(out, sr, seg * duck, T['fire'], _db(seg, -24))
    return out


def track(dur):
    import takes as TK
    import vetoed as V
    sr = TK.SR
    voice = V.voice_track(0.0, dur)
    sfx = effects(sr, dur)
    mix = voice + sfx
    return mix * min(1.0, 0.95 / max(1e-6, float(np.abs(mix).max()))), sr


def mix(clean):
    import audiokit as A
    import vetoed as V
    y, sr = track(V.DUR)
    tmp = tempfile.mkdtemp(prefix='vetoed-sound-')
    wav = os.path.join(tmp, 'mix.wav')
    A.write_wav(wav, y)
    out = os.path.join(tmp, 'out.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', clean, '-i', wav, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', out], check=True)
    os.replace(out, clean)
    print(clean)


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == 'mix':
        mix(sys.argv[2])
    else:
        print(__doc__)
