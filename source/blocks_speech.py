#!/usr/bin/env python3
"""MAP  blocks_speech: lips that flow (Sam, 23 Dec, on Dumbsday's rough version: "make their mouth movements a bit more natural"), for the traced heads (blocks_face).
Before: one of ten fixed mouths at a time, picked from the SPELLING, every letter as long as the next, so the mouth jumped between unlike shapes about ten times a second.
Now, as animators do it: how the word SOUNDS, vowels held longer than consonants, each sound leaning into its neighbours, m / b / p always shut for a drawing, and the
jaw as wide as the voice is loud.
  sounds(word) ......... its sounds (CMU's dictionary; the ones used are kept in source/data/sounds.json, so no install is needed; a word not there falls back to spelling)
  SHAPE, HOLD .......... what each sound does to the jaw and lips; how long it lasts beside the others
  Lips(words, voice) ... one speaker's line: words [(start, end, word)], voice (samples, rate, start). lips.at(t) -> (the face's values, how much they are talking 0 to 1)
  loud(voice) .......... how loud the voice is through the line, 0 to 1
    python3 source/blocks_speech.py learn WORD ...     keep new words' sounds (needs: pip install cmudict)
"""
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
KEPT = os.path.join(HERE, 'data', 'sounds.json')
_K = {}
CH = ('jaw', 'wide', 'pucker', 'lip_up', 'lip_down')
#            jaw  wide pucker up  down
SHAPE = dict(AA=(.95, .10, .00, 0, 0), AE=(.82, .45, .00, 0, 0), AH=(.55, .10, .00, 0, 0), AO=(.72, .00, .50, 0, 0), EH=(.55, .45, .00, 0, 0), IH=(.32, .45, .00, 0, 0),
             IY=(.24, .90, .00, 0, 0), UH=(.30, .00, .55, 0, 0), UW=(.22, .00, .95, 0, 0), ER=(.32, .00, .45, 0, 0),
             M=(.0, .05, .05, 0, 0), F=(.10, .15, .00, .45, 0), L=(.34, .20, .00, 0, 0), S=(.14, .40, .00, .1, .1), T=(.20, .25, .00, 0, 0), K=(.28, .20, .00, 0, 0),
             SH=(.18, .00, .55, .1, .1), W=(.14, .00, 1.0, 0, 0), R=(.24, .00, .45, 0, 0), HH=(.35, .15, .00, 0, 0), rest=(0, 0, 0, 0, 0))
AS = dict(B='M', P='M', V='F', TH='L', DH='L', Z='S', D='T', N='T', G='K', NG='K', CH='SH', JH='SH', ZH='SH', Y='IY')
TWO = dict(AY=('AA', 'IY'), AW=('AA', 'UW'), EY=('EH', 'IY'), OW=('AO', 'UW'), OY=('AO', 'IY'))      # two mouths in one vowel, the first held longer
VOWELS = {'AA', 'AE', 'AH', 'AO', 'EH', 'IH', 'IY', 'UH', 'UW', 'ER'}
PULL = dict(M=1.0, F=1.0, W=1.1, SH=.8, R=.6, L=.5, S=.45, T=.35, K=.3, HH=.2)     # how much a consonant bends the mouth; a vowel's is 1 (stressed 1.3)


def kept():
    if not _K:
        _K.update(json.load(open(KEPT)) if os.path.exists(KEPT) else {})
    return _K


def sounds(word):
    w = re.sub(r"[^a-z']", '', word.lower()).strip("'")
    if w in kept():
        return kept()[w].split()
    import mouths
    as_ = dict(MBP='M', etc='T', E='EH1', AI='AE1', O='AO1', U='UW1', WQ='W', FV='F', L='L')
    out = []
    for s in mouths._letters_to_shapes(w):
        out += [as_.get(s, 'T')] if not out or out[-1] != as_.get(s, 'T') else []
    return out


def _parts(word):
    """[(shape, how long, pull)]"""
    out = []
    for p in sounds(word):
        b, st = re.sub(r'\d', '', p), p[-1]
        if b in TWO:
            k = 1. if st in '12' else .7
            out += [(TWO[b][0], 1.5 * k, 1.3 * k), (TWO[b][1], .9 * k, .8)]
            continue
        b = AS.get(b, b)
        out.append((b, 1.9 if st == '1' else 1.6 if st == '2' else 1.0, 1.3 if st in '12' else .8) if p[:2] in VOWELS or b in VOWELS else (b, .75, PULL.get(b, .5)))
    return out


def loud(voice, rate, step=.01, win=.05):
    n, h = int(win * rate), int(step * rate)
    c = np.r_[0, np.cumsum(np.asarray(voice, float) ** 2)]
    i = np.arange(0, max(1, len(voice)), h)
    e = np.sqrt((c[np.minimum(i + n // 2, len(voice))] - c[np.maximum(i - n // 2, 0)]) / n)
    return np.clip(e / max(np.percentile(e, 92), 1e-6), 0, 1.15)


class Lips:
    LEAD = .06                                                           # the mouth is there just before the sound; also the middle of a drawing held for two frames

    def __init__(self, words, voice=None):
        self.e = None if voice is None else (loud(voice[0], voice[1]), float(voice[2]))
        K = []
        for a, b, w in words:
            ps = _parts(w)
            b = max(b, a + .08)
            if self.e:                                                   # a word's time often runs on into the silence after it: it ends where the voice does
                q = np.arange(a, b, .01)
                on = q[self.level(q) > .10]
                b = max(a + min(.12, b - a), min(b, on[-1] + .03)) if len(on) else b
            tot, t = sum(p[1] for p in ps) or 1, a
            for s, d, pull in ps:
                d *= (b - a) / tot
                K.append((t + d / 2, d, s, pull))
                t += d
        self.c, self.d = (np.array([k[i] for k in K]) for i in (0, 1))
        self.pull = np.array([k[3] for k in K])
        self.S = np.array([SHAPE[k[2]] for k in K], float)
        self.shut = np.array([k[2] == 'M' for k in K])
        self.span = (words[0][0], words[-1][1])

    def level(self, t):
        e, t0 = self.e
        return np.interp(np.asarray(t, float) - t0, np.arange(len(e)) * .01, e, 0, 0)

    def at(self, t):
        t = t + self.LEAD
        w = self.pull * np.exp(-((t - self.c) / (.035 + .42 * self.d)) ** 2)
        tot = w.sum() + .06                                             # .06: the resting mouth, which has it when nobody speaks
        v = (w[:, None] * self.S).sum(0) / tot
        talk = float(np.clip(1.15 * w.sum() / tot, 0, 1))
        if self.e:
            v[0] *= .55 + .55 * float(np.mean(self.level([t - .02, t + .02])))
        ex = dict(zip(CH, map(float, v)))
        if self.shut.any():                                             # m, b, p: shut for one drawing at least, the jaw coming up with it
            m = float(np.clip((.075 - np.abs(t - self.c[self.shut]).min()) / .033, 0, 1))
            ex['close'] = m
            ex['jaw'] *= 1 - m
        return ex, talk


def main():
    a = sys.argv[1:]
    if a[:1] == ['learn']:
        import cmudict
        d, k = cmudict.dict(), dict(kept())
        for w in a[1:]:
            w = re.sub(r"[^a-z']", '', w.lower()).strip("'")
            if w in d and w not in k:
                k[w] = ' '.join(d[w][0])
            elif w not in k:
                print('not in the dictionary, write it by hand:', w)
        json.dump(dict(sorted(k.items())), open(KEPT, 'w'), indent=0)
        print(len(k), 'words kept')
    else:
        print(__doc__)


if __name__ == '__main__':
    main()
