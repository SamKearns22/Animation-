#!/usr/bin/env python3
"""MAP  blocks_speech: lips that flow (Sam, 23 Dec, on Dumbsday's rough version: "make their mouth movements a bit more natural"), for the traced heads (blocks_face).
Before: one of ten fixed mouths at a time, picked from the SPELLING, every letter as long as the next, so the mouth jumped between unlike shapes about ten times a second.
Now, as animators do it: how the word SOUNDS, vowels held longer than consonants, each sound leaning into its neighbours, m / b / p always shut for a drawing, and the
jaw as wide as the voice is loud.
  sounds(word) ......... its sounds (CMU's dictionary; the ones used are kept in source/data/sounds.json, so no install is needed; a word not there falls back to spelling)
  SHAPE, HOLD .......... what each sound does to the jaw and lips; how long it lasts beside the others
  Lips(words, voice) ... one speaker's line: words [(start, end, word)], voice (samples, rate, start). lips.at(t) -> (the face's values, how much they are talking 0 to 1)
  loud(voice) .......... how loud the voice is through the line, 0 to 1
  WAY .................. how mouths are drawn (Sam's choice pending, 25 Dec, notes/mouth-job.md): 'slide' = as above, today's; 'cut' = fixed flat drawings, each held, swapped one for another;
                         'lips' = the person's own traced lips put in the same fixed poses and held. Env MOUTHS=cut (+act: ACT, the face acts on the stressed words)
  CUT, Cuts(...) ....... the eleven fixed mouths, and one speaker's line in them: at(t) -> ({'say': number of the drawing, 'jaw': how big}, talking 0 or 1)
  Beats(...) ........... which words are stressed, and what brows, lids and head do on each; face(mood, t) -> the feeling with that laid on it; dip(t), blinks
    python3 source/blocks_speech.py learn WORD ...     keep new words' sounds (needs: pip install cmudict)
"""
import gzip
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
KEPT = os.path.join(HERE, 'data', 'sounds.json')
_K = {}
WAY, _, ACT = os.environ.get('MOUTHS', 'slide').partition('+')
FEW = WAY == 'four'                                                    # only the four mouths of the first films (ed.mouth_shape): shut, a little open, wide open, round
OLD = WAY == 'before'
FIT = WAY == 'fitted'                                                  # the cut-outs made again for the traced heads
WAY = 'cut' if FEW or OLD or FIT else WAY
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


def whole():
    """The whole pronouncing dictionary (CMU's, 126,000 American words, free to use): no word of any film is guessed from its spelling unless it is truly new."""
    if '*' not in _K:
        with gzip.open(os.path.join(HERE, 'data', 'cmudict.gz'), 'rt', encoding='utf-8') as f:
            _K['*'] = dict(q.rstrip('\n').split(' ', 1) for q in f)
    return _K['*']


def _known(w):
    """A word's sounds from the dictionary, or from the word it is made of (scalpers: scalper + s); None if neither is there."""
    D = whole()
    if w in D:
        return D[w].split()
    for end, more in (("'s", ['Z']), ('s', ['Z']), ('ers', ['ER0', 'Z']), ('er', ['ER0']), ('ing', ['IH0', 'NG']), ('ed', ['D'])):
        for root in (w[:-len(end)], w[:-len(end)] + 'e'):
            if w.endswith(end) and len(root) > 2 and root in D:
                return D[root].split() + more
    return None


def sounds(word):
    if WAY != 'slide' and '-' in word.strip('-'):                         # smash-and-grab: three words
        return [p for q in word.split('-') if q for p in sounds(q)]
    w = re.sub(r"[^a-z']", '', word.lower().replace('é', 'e')).strip("'")
    if w in kept():
        return kept()[w].split()
    if WAY != 'slide' and _known(w):                                      # today's way ('slide') knew only the words somebody had typed in by hand, and guessed the rest from their spelling: every word of Christmas Preach but a few (25 Dec)
        return _known(w)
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


# ------------------------------------------------------------------------------------------------ held mouths
# the eleven drawings (blocks_face.Draw.said draws them): name, how far open they count as, and the pose the traced lips take for the same sound (jaw, wide, pucker, lip_up, lip_down)
CUT = ('rest', 'M', 'etc', 'E', 'a', 'A', 'O', 'U', 'W', 'F', 'L')
OPEN = dict(rest=0, M=0, etc=.22, E=.34, a=.45, A=.8, O=.7, U=.3, W=.2, F=.15, L=.5)
POSE = dict(rest=(0, 0, 0, 0, 0), M=(0, 0, .1, 0, 0), etc=(.16, .1, 0, 0, 0), E=(.30, .75, 0, 0, 0), a=(.45, .05, 0, 0, 0), A=(.80, .1, 0, 0, 0), O=(.62, 0, .75, 0, 0), U=(.26, 0, .95, 0, 0), W=(.12, 0, 1.1, 0, 0), F=(.08, .15, 0, .45, 0), L=(.42, .15, 0, 0, 0))
FITS = dict(AA=dict(A=1, a=.6), AE=dict(A=1, E=.6, a=.6), AH=dict(a=1, A=.45, etc=.4), AO=dict(O=1, A=.4), EH=dict(E=1, a=.75), IH=dict(E=.7, etc=.8, a=.3), IY=dict(E=1, etc=.5), UH=dict(U=1, O=.5), UW=dict(U=1, W=.7), ER=dict(U=.8, etc=.5),
            M=dict(M=1), F=dict(F=1), L=dict(L=1, etc=.5, E=.4, a=.3), S=dict(etc=1, E=.6), T=dict(etc=1, E=.6, a=.5, L=.4), K=dict(etc=.9, a=.6, E=.5), SH=dict(U=.7, etc=.8), W=dict(W=1, U=.8), R=dict(U=.7, etc=.6, a=.3), HH=dict(a=.6, etc=.5, E=.5, A=.5, O=.4, U=.4), rest=dict(rest=1, M=.4))
FEWER = {k: dict(rest=1) if k in 'MF' else dict(etc=1) if k in ('S', 'T', 'K', 'SH', 'IH', 'IY', 'HH', 'L') else dict(O=1, etc=.5) if k in ('AO', 'UH', 'UW', 'W', 'R', 'ER') else dict(rest=1) if k == 'rest' else dict(A=1, etc=.5) for k in FITS}
SEE = dict(M=3.2, F=2.2, W=1.5, L=.7, S=.55, T=.45, K=.45, SH=.8, R=.5, HH=.2, rest=1.3)      # how much a watcher misses the sound if its mouth is left out
TICK = 1 / 12.                                                         # one drawing


class Before(Lips):
    """The mouths and their timing exactly as they were until 23 December: mouths.track, from the spelling, every letter as long as the next (MOUTHS=before)."""

    def __init__(self, words, voice=None):
        import mouths
        super().__init__(words, voice)
        self.tr = []
        for a, b, w in words:
            q = mouths._letters_to_shapes(w)
            self.tr += [(a + (b - a) * i / len(q) - .06, a + (b - a) * (i + 1) / len(q) - .06, x) for i, x in enumerate(q)]

    def at(self, t):
        import mouths
        c = dict(MBP='M', AI='A', WQ='W', FV='F').get(mouths.at(self.tr, t + .02), None) or mouths.at(self.tr, t + .02)
        return ({'say': 1.}, 0.) if c == 'rest' else (dict(zip(CH, POSE[c]), say=float(CUT.index(c) + 1)), 1.)


class Cuts(Lips):
    """The line in fixed mouths. For all its drawings at once, the row of mouths that fits the sounds best while changing least: a change costs, a jump between unlike mouths costs more, so small sounds that would only flutter are left out
    and a stressed vowel is held; m, b, p, f and v are never left out. Which mouth, and how big, stays exactly the same while it is held."""
    CHANGE, JUMP = .26, .24

    def __init__(self, words, voice=None):
        super().__init__(words, voice)
        self.n0 = int(np.floor((self.span[0] - .3) / TICK))
        N = int(np.ceil((self.span[1] + .3) / TICK)) - self.n0 + 1
        T = (np.arange(N) + self.n0) * TICK + .045                     # a frame early: it reads as in time
        E, on = np.zeros((N, len(CUT))), np.zeros(N)
        names = [n for n in SHAPE]
        for c, d, pull, S in zip(self.c, self.d, self.pull, self.S):
            k = names[int(np.argmin(np.abs(np.array(list(SHAPE.values())) - S).sum(1)))]
            over = np.clip(np.minimum(T + TICK, c + d / 2) - np.maximum(T, c - d / 2), 0, None) / TICK
            on += over
            if k == 'M' or k == 'F':                                   # too short to fill a drawing: it gets the one it falls in all the same
                i = int(np.clip((c - T[0]) / TICK, 0, N - 1))
                over[i] = max(over[i], .8)
            for m, v in (FEWER[k] if FEW else FITS[k]).items():
                E[:, CUT.index(m)] += over * v * (SEE[k] if k in SEE else 1.0 * pull)
        gap = np.clip(1 - on, 0, 1)
        if self.e:
            q = np.array([float(np.mean(self.level([t, t + TICK / 2, t + TICK]))) for t in T])
            E[:, CUT.index('A')] *= np.clip(.55 + .7 * q, 0, 1)        # a quiet 'ah' is the smaller opening
            gap = np.maximum(gap, q < .07)
            self.big = np.clip(.72 + .42 * q, .7, 1.12)
        else:
            self.big = np.full(N, .92)
        for m, v in FITS['rest'].items():
            E[:, CUT.index(m)] += gap * v * SEE['rest']
        P = np.array([POSE[c][:3] for c in CUT], float)
        far = np.abs(P[:, None] - P[None]).sum(2)
        if FEW:
            E[:, [i for i, m in enumerate(CUT) if m not in ('rest', 'etc', 'A', 'O')]] = -9.
        C = (self.CHANGE + self.JUMP * far) * (1 - np.eye(len(CUT)))
        V, back = E[0] - C[0], np.zeros((N, len(CUT)), int)
        for i in range(1, N):
            Q = V[:, None] - C
            back[i] = Q.argmax(0)
            V = Q.max(0) + E[i]
        k = [0]
        for i in range(N - 1, 0, -1):
            k.append(int(back[i][k[-1]]))
        self.k = np.array(k[::-1])
        a = 0
        for i in range(1, N + 1):                                      # one size for as long as it is held
            if i == N or self.k[i] != self.k[a]:
                self.big[a:i] = self.big[a:i].max()
                a = i

    def at(self, t):
        i = int(np.floor(t / TICK + 1e-4)) - self.n0
        c = CUT[self.k[i]] if 0 <= i < len(self.k) else 'rest'
        if c == 'rest':
            return {'say': 1.}, 0.
        ex = dict(zip(CH, POSE[c]))
        ex['jaw'] *= float(self.big[i])
        if c == 'M':
            ex['close'] = 1.
        return dict(ex, say=float(CUT.index(c) + 1)), 1.


# ------------------------------------------------------------------------------------------------ the face acts
SMALL = set("a an and are as at be been but by can could do for from had has have he her his i if in into is it its make made me my no not of on or our she so than that the their them they this to us was we were will with would you your".split())
#             what the face does on a stressed word, by the kind of feeling it is in; laid ON the feeling, never instead of it
POPS = dict(warm=(dict(brow=1.25, lids=.08), dict(brow=.55, squint=.35, smile=.22), dict(browR=1.5, browL=.5, lids=.05)),
            grave=(dict(brow=1.15, worry=.35, lids=.07), dict(brow=-.75, frown=.9, worry=-.5, lids=-.06), dict(brow=.5, worry=.7, lids=-.10, smile=-.18)),
            angry=(dict(brow=-.45, frown=.55, squint=.35, lids=-.05), dict(brow=1.0, lids=.16), dict(browR=1.2, browL=-.4, frown=.3)),
            flat=(dict(brow=.9, lids=.05), dict(browR=1.4, browL=-.1), dict(brow=-.55, lids=-.10, frown=.4)))


def kind(mood):
    if mood.get('frown', 0) > .6:
        return 'angry'
    if mood.get('worry', 0) > .5 or mood.get('smile', 0) < -.3:
        return 'grave'
    return 'warm' if mood.get('smile', 0) > .2 else 'flat'


class Beats:
    """Pose to pose, as drawn cartoons act: on the word that matters in each phrase the brows and lids go to a new place in two drawings, the head dips with it, and they HOLD, sinking a little, until the next one."""

    def __init__(self, words, voice=None, seed=1, text=''):
        self.span = (words[0][0], words[-1][1])
        L = Lips(words, voice)
        ends = {i for i, w in enumerate(text.split()) if w[-1:] in ',.?!;:'} if len(text.split()) == len(words) else set()
        P, a = [], 0                                                   # phrases: to a comma, a stop, a silence, or a small word after five others
        for i in range(len(words)):
            last = i == len(words) - 1
            gap = 9. if last else words[i + 1][0] - words[i][1]
            low = re.sub(r"[^a-z']", '', words[i + 1][2].lower()) if not last else ''
            if last or i in ends or gap > .2 or i - a >= 5 and low in SMALL:
                P.append((a, i, last or i in ends or gap > .2))
                a = i + 1
        self.at, self.blinks = [], []
        Q = []                                                         # a long phrase has two words that matter, one in each half
        for a, b, stop in P:
            half = next((i for i in range(a + 1, b) if words[i][0] > (words[a][0] + words[b][1]) / 2), None) if words[b][1] - words[a][0] > 1.9 else None
            Q += [(a, half - 1, False), (half, b, stop)] if half else [(a, b, stop)]
        for n, (a, b, stop) in enumerate(Q):
            best, was = None, -1.
            for i in range(a, b + 1):
                w = re.sub(r"[^a-z']", '', words[i][2].lower())
                if w in SMALL and b > a:
                    continue
                v = (words[i][1] - words[i][0]) * (1.25 if i == b else 1.) * (.6 + .8 * float(L.level(np.linspace(words[i][0], words[i][1], 9)).max()) if L.e else 1.)
                if v > was:
                    best, was = i, v
            if best is None and not stop:
                continue
            best = b if best is None else best
            t = words[best][0]
            if not self.at or t - self.at[-1][0] > .55:
                self.at.append((t, words[best][1], (n + seed) % 3, words[best][2]))
            if stop and b < len(words) - 1:
                self.blinks.append(words[b][1] + .02)

    def laid(self, t):
        """[(how far into it 0 to 1, which)]: the last beat, and the one before while it is being left"""
        out = []
        for j, (a, b, n, _) in enumerate(self.at):
            z = self.at[j + 1][0] if j + 1 < len(self.at) else self.span[1] + .45
            i = np.floor((t - (a - .09)) / TICK + 1e-4)
            if i < 0:
                break
            up = (.55, 1.12)[int(i)] if i < 2 else 1.
            hold = 1. if t < b + .12 else .55                          # after the word it sinks a little, and stays
            gone = 1. if t < z - .09 else max(0., 1 - (np.floor((t - z + .09) / TICK + 1e-4) + 1) * .5)
            if up * hold * gone > 0:
                out.append((up * hold * gone, n))
        return out[-2:]

    def face(self, mood, t):
        mood = dict(mood)
        pops = POPS[kind(mood)]
        for v, n in self.laid(t):
            for q, x in pops[n].items():
                mood[q] = mood.get(q, 1. if q == 'lids' else 0.) + v * x
        return mood

    def dip(self, t):
        """Degrees the head goes down into the stressed word: up a touch first, down on it, back."""
        for a, b, _, _ in self.at:
            u = t - (a - .12)
            if 0 <= u < .75:
                return float(np.interp(u, (0, .08, .22, .36, .75), (0, -1.1, 4.2, 3.4, 0)))
        return 0.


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
