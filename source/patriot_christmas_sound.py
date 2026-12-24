#!/usr/bin/env python3
"""MAP  patriot_christmas_sound: the film's sound (The Patriot Christmas Special). Voices only (rule 26).

  voices() ......... {line n: (his take cleaned the shared way (takes.clean), cut to that line, the second on the film's clock it
                     starts)}; one take can hold two lines (Santa_6: "Ho ho ho..." and "Now, get the f***...")
  LEAD, TAIL ....... how much is kept before a line's first word and after its last
  BEEP ............. {line n: [(start, end) in the take]}: the 1 kHz beep over the middle of a swear, set by the sound itself
  give(lines) ...... every line with a take gets `_voice`, `start` and `bleep`, so the voice check reads exactly what the film plays
  soundtrack() ..... the whole film's sound, mastered (audiokit.master); silent where a line has no take yet
"""
import os

import numpy as np

import audiokit as A
import takes as TK

HERE = os.path.dirname(os.path.abspath(__file__))
SOUNDS = os.path.join('..', '..', 'sounds', 'patriot-christmas', '')      # from source/audio, where takes.clean looks
SR = A.SR
LEAD, TAIL = .07, .22
BEEP = {'Now,': [(6.69, 6.94)]}                # "fuck" in Santa_6: its f and its k are heard, the middle is not


def voices(lines):
    have = sorted({ln['take'] for ln in lines if ln.get('take')})
    if not have:
        return {}
    clean, cut = TK.clean(SOUNDS, {i: [name] for i, name in enumerate(have)})
    out = {}
    for ln in lines:
        if not ln.get('take'):
            continue
        i = have.index(ln['take'])
        x, off = clean[i], cut[(i, ln['take'])]
        a, b = ln['heard'][0][0] - LEAD - off, ln['heard'][-1][1] + TAIL - off
        i0, i1 = max(0, int(a * SR)), min(len(x), int(b * SR))
        v = x[i0:i1].copy()
        beeps = []
        for s, e in BEEP.get(ln['text'].split()[0], ()):
            s, e = s - off - i0 / SR, e - off - i0 / SR
            k = np.arange(int(s * SR), int(e * SR))
            ramp = np.minimum(1, np.minimum(k - k[0], k[-1] - k) / (.006 * SR))
            v[k] = v[k] * (1 - ramp) + .18 * np.sin(2 * np.pi * 1000 * k / SR) * ramp
            beeps.append((s, e))
        n = int(.01 * SR)
        v[:n] *= np.linspace(0, 1, n)
        v[-4 * n:] *= np.linspace(1, 0, 4 * n)
        out[ln['n']] = (v, ln['start'] - (ln['heard'][0][0] - off - i0 / SR), beeps)
    return out


def give(lines):
    for n, (v, t, beeps) in voices(lines).items():
        ln = next(q for q in lines if q['n'] == n)
        ln.update(_voice=v, said=ln['start'], start=t, audio=f"{ln['take']}#{n}", bleep=beeps)
    return lines


def soundtrack(lines, dur):
    mix = np.zeros(int(round(dur * SR)))
    for v, t, _ in voices(lines).values():
        i = int(round(t * SR))
        v = v[:max(0, len(mix) - i)]
        mix[i:i + len(v)] += v
    return A.master(mix)[0]
