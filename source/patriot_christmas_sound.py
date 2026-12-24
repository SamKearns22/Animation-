#!/usr/bin/env python3
"""MAP  patriot_christmas_sound: the film's sound (The Patriot Christmas Special). Voices only (rule 26).

  voices() ......... {line n: (his take cleaned the shared way (takes.clean), cut to that line, the second on the film's clock it
                     starts)}; one take can hold two lines (Santa_6: "Ho ho ho..." and "Now, get the f***...")
  cleaned(names) ... each speaker's takes cleaned together, the gasp and the "aww" on their own; GAIN_DB: quieter by so much
  gasp_at() ........ when his gasp sounds
  oof() ............ Santa's "oof" cut out of its outdoor recording, on the landing
  LEAD, TAIL ....... how much is kept before a line's first word and after its last
  BEEP ............. {line n: [(start, end) in the take]}: the 1 kHz beep over the middle of a swear, set by the sound itself
  give(lines) ...... every line with a take gets `_voice`, `start` and `bleep`, so the voice check reads exactly what the film plays
  soundtrack() ..... the whole film's sound, mastered (audiokit.master); the gasp and the "oof" laid in
"""
import os

import numpy as np

import audiokit as A
import takes as TK

HERE = os.path.dirname(os.path.abspath(__file__))
SOUNDS = os.path.join('..', '..', 'sounds', 'patriot-christmas', '')      # from source/audio, where takes.clean looks
SR = A.SR
LEAD, TAIL = .07, .22
ALONE = ('Patriot_Aww', 'Patriot_Gasp', 'Santa_Oof')
GAIN_DB = {'Patriot_Aww': -2.0, 'Patriot_Gasp': -6.0, 'Santa_Oof': -2.0}      # a small gasp (the script), an "aww" under his talking
OOF = (.985, 1.515)                       # Santa_Oof was recorded outdoors: from just after a tap (.84) to the end of its f, before the rustle
BEEP = {'Now,': [(6.69, 6.94)]}                # "fuck" in Santa_6: its f and its k are heard, the middle is not


def cleaned(names):
    """{take: (its sound, seconds cut from its start)}: each speaker's takes matched to each other (two people are never pulled to one
    tone), the sounds without words on their own."""
    out = {}
    for group in ([n for n in names if n.startswith('Santa') and n not in ALONE], [n for n in names if n.startswith('Patriot') and n not in ALONE],
                  *[[n] for n in names if n in ALONE]):
        if group:
            clean, cut = TK.clean(SOUNDS, {i: [n] for i, n in enumerate(group)})
            for i, n in enumerate(group):
                out[n] = (clean[i] * 10 ** (GAIN_DB.get(n, 0.0) / 20), cut[(i, n)])
    return out


def voices(lines):
    have = cleaned(sorted({ln['take'] for ln in lines if ln.get('take')}))
    out = {}
    for ln in lines:
        if not ln.get('take'):
            continue
        x, off = have[ln['take']]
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


def gasp_at():
    """When he gasps, on the film's clock: as patriot_christmas_talk.s7 draws it (the present is in his hands .35 s after Santa's line)."""
    import patriot_christmas_lines as LN
    return next(a for s, a, _ in LN.SHOTS if s == '7') + LN.ends(LN.line('7', 'santa', 1)) + .35 + .12


def oof():
    """(Santa's "oof", when it starts on the film's clock): the frame The Patriot lands on him (patriot_christmas_leap.HIT)."""
    import patriot_christmas_leap as L
    import patriot_christmas_lines as LN
    x, off = cleaned(['Santa_Oof'])['Santa_Oof']
    x = x[max(0, int((OOF[0] - off) * SR)):int((OOF[1] - off) * SR)].copy()
    n, m = int(.004 * SR), int(.07 * SR)
    x[:n] *= np.linspace(0, 1, n)
    x[-m:] *= np.cos(np.linspace(0, np.pi / 2, m)) ** 2
    return x, next(a for s, a, _ in LN.SHOTS if s == '2') + L.HIT - LN.LATE['2']


def soundtrack(lines, dur):
    mix = np.zeros(int(round(dur * SR)))
    for v, t, _ in voices(lines).values():
        i = int(round(t * SR))
        v = v[:max(0, len(mix) - i)]
        mix[i:i + len(v)] += v
    x = cleaned(['Patriot_Gasp'])['Patriot_Gasp'][0]        # his gasp, on the frame his eyes go wide (shot 7)
    i = int(round((gasp_at() - .05) * SR))
    mix[i:i + len(x)] += x[:len(mix) - i]
    x, t = oof()
    i = int(round(t * SR))
    mix[i:i + len(x)] += x
    return A.master(mix)[0]
