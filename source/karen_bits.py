#!/usr/bin/env python3
"""MAP  Keyboard Karen's own pieces, hung on the plan's words (29 Dec): the dead cat in her fist and its flies, the live cat on the road, the BLAM.
  extra(F, when, t) .... what source/keyboard_karen.py lays in at t
  flies(S, t, at) ...... five flies round a point: small bodies, pale wings, each on its own loops, never two alike (any film)
  burst(img, u, seed) .. a comic-book burst with the word BLAM! drawn by hand (our own letters, not a font and nobody's artwork); u 0 to 1 as it bursts out, 1 whole, 1 to 2 as it goes
"""
import math
import random

import cv2
import numpy as np

import blocks_flat as FL
import blocks_people as P
import cat


def _onto(img, S):
    from PIL import Image
    img.paste(Image.fromarray(S.done()))


def _page(img, px, at):
    """A sheet over the whole picture, in metres: at = the point in its middle."""
    return FL.Sheet(img.size, at, px, bg=np.asarray(img.convert('RGB')), ss=2)


# ------------------------------------------------------------------------------------------------ the dead cat
def _hand(F, t):
    """Karen's fist at t, in metres from between her feet, and how she is placed in the picture."""
    p = next(p for p in F.state(t)['people'] if p['who'] == 'K')
    return np.array(P.laid('K', p['f'], p['view'])['handR'], float), p


CARRIED = (('5',), ('9', '10', '11', '13', '14'))              # the shots she has it in, by run: over a cut inside a run it goes on swinging


def _path(F, name):
    """(her fist's way through this run of shots, the shot). A shot of the run without her: the fist waits where it was."""
    if not hasattr(F, '_fist'):
        F._fist = {}
        for run in CARRIED:
            S = [q for q in F.D['shots'] if q['name'] in run]
            T = np.concatenate([np.arange(s['t0'], s['t1'] - .01, 1 / 24.) for s in S])
            F._fist.update({s['name']: (T, np.array([_hand(F, t)[0] for t in T]), S[0]['t0']) for s in S})
    return F._fist[name]


def _dead(F, when, t):
    s = F.shot(t)
    T, H, t0 = _path(F, s['name'])
    hand, p = _hand(F, t)
    at = lambda q: (float(np.interp(t0 + q, T, H[:, 0])), float(np.interp(t0 + q, T, H[:, 1])))      # noqa: E731
    z, cx, cy = F.camera(s, t)
    r = FL.B.hand_r(F.cast['K'])

    def draw(img):
        k = img.size[0] / 1080.
        S = _page(img, z / p['m'] * k, ((cx - p['X']) * p['m'], (p['Y'] - cy) * p['m']))
        q = t - t0
        cat.dead(S, q, at, arm=None)
        S.shape(S.disc(hand, r), FL.B.face_of(F.cast['K']).P['col']['skin'])
        flies(S, t, np.array(at(q)) + (0, -.20))
        _onto(img, S)
    return [(p['d'] - .05, draw, 'dead', round(t, 3))]


def flies(S, t, at, n=5, seed=4):
    for i in range(n):
        r = random.Random(seed * 31 + i)
        w = [r.uniform(2.1, 4.6) for _ in range(4)]
        f = [r.uniform(0, 6.28) for _ in range(4)]
        a, b = r.uniform(.15, .27), r.uniform(.12, .26)
        pos = lambda t: np.array(at) + (a * (.7 * math.sin(w[0] * t + f[0]) + .4 * math.sin(2.3 * w[1] * t + f[1])), b * (.8 * math.sin(w[2] * t + f[2]) + .35 * math.sin(2.7 * w[3] * t + f[3])) + .03)      # noqa: E731
        c, d = pos(t), pos(t + .04) - pos(t)
        g = math.atan2(d[1], d[0])
        u, v = np.array([math.cos(g), math.sin(g)]), np.array([-math.sin(g), math.cos(g)])
        up = v if v[1] > 0 else -v
        el = lambda o, l, h, a_: [o + l * math.cos(q) * a_ + h * math.sin(q) * np.array([-a_[1], a_[0]]) for q in np.linspace(0, 6.283, 14, endpoint=False)]      # noqa: E731
        flap = 1 if int(t * 12) % 2 else -.35
        for sg in (-.4, .5):
            q = up * flap + u * sg
            q = q / np.linalg.norm(q)
            S.shape(S.poly(np.array(el(c + q * .011, .011, .005, q))), (226, 230, 232), .45)
        S.shape(S.poly(np.array(el(c, .0095, .0062, u))), (40, 40, 46), .45)


# ------------------------------------------------------------------------------------------------ the live cat
def _alive(F, when, t):
    s = next(q for q in F.D['shots'] if q['name'] == '6')
    z, cx, cy = F.camera(s, t)
    lens, c = F.level(s['view'])
    d = 2.0
    turned = F.shot(t).get('view', s['view'])
    c = F.level(turned)[1]
    g = math.radians(c.get('facing', 0.))
    x, dd = -d * math.sin(g), d * math.cos(g)                                                 # it stays where it stands while the lens turns away
    if dd < .35:
        return []
    X, Y = lens.foot(x, dd, 0.)
    px = lens.ppm(dd)
    look, alarm = when('"hit"', '6') - s['t0'], when('"by"', '6') + .05 - s['t0']

    def draw(img):
        k = img.size[0] / 1080.
        S = _page(img, px * z * k, ((cx - X) / px, (Y - cy) / px))
        cat.draw(S, cat.arrive(t - s['t0'], stop=.0, come=1.02, t_look=look, t_alarm=alarm))
        _onto(img, S)
    return [(dd, draw, 'cat', round(t, 3))]


# ------------------------------------------------------------------------------------------------ BLAM
LETTERS = {                                                                                    # each on its own block, 0 to 1 across and up: heavy, uneven, cut by hand
    'B': ([(.02, .02), (.00, .98), (.60, 1.0), (.88, .90), (.95, .72), (.86, .55), (.74, .50), (.95, .38), (.99, .20), (.86, .05), (.60, -.02)], [[(.36, .62), (.35, .78), (.54, .78), (.60, .70), (.54, .62)], [(.36, .20), (.36, .40), (.56, .40), (.63, .30), (.56, .20)]]),
    'L': ([(.03, .00), (.00, 1.0), (.40, .98), (.40, .30), (.94, .33), (.97, -.03)], []),
    'A': ([(-.04, .00), (.30, 1.0), (.72, 1.02), (1.05, -.02), (.68, .00), (.62, .20), (.38, .20), (.33, .01)], [[(.42, .40), (.51, .74), (.60, .40)]]),
    'M': ([(.00, .00), (.05, 1.0), (.36, 1.0), (.53, .58), (.71, 1.02), (1.04, .99), (1.08, -.02), (.75, .00), (.76, .52), (.61, .16), (.45, .16), (.33, .52), (.33, .00)], []),
    '!': ([(.10, .30), (.00, 1.04), (.46, 1.02), (.34, .30)], []),
}
WORD = (('B', 0., .00, 1.00, -7), ('L', 1.02, -.05, .96, 3), ('A', 1.92, .06, 1.05, -4), ('M', 3.02, -.03, 1.06, 5), ('!', 4.30, .10, 1.16, 9))      # letter, along, up, size, lean


def _spikes(n, r0, r1, seed, stretch=1.):
    r = random.Random(seed)
    out = []
    for i in range(2 * n):
        g = math.pi * i / n + r.uniform(-.05, .05)
        q = (r1 * r.uniform(.86, 1.10)) if i % 2 == 0 else r0 * r.uniform(.94, 1.05)
        out.append((q * math.cos(g), q * math.sin(g) * stretch))
    return np.array(out)


def burst(img, u, shake=0.):
    """u: 0 nothing, 1 it fills the picture, 2 gone again."""
    from PIL import Image
    ss = 2
    W, H = img.size
    k = W / 1080.
    v = u if u <= 1 else 2 - u
    if v <= .01:
        return
    im = cv2.resize(np.asarray(img.convert('RGB')), (W * ss, H * ss), interpolation=cv2.INTER_CUBIC)
    ink, lw = (34, 28, 32), max(2, int(round(4.2 * k * ss)))
    mid = np.array([540., 900.])
    rot = math.radians(-7 + 2.2 * shake)
    R = np.array([[math.cos(rot), -math.sin(rot)], [math.sin(rot), math.cos(rot)]])
    px = lambda q, s=1.: np.round(((np.asarray(q, float) * s @ R.T) * (1, -1) + mid) * k * ss * 16).astype(np.int32)      # noqa: E731

    def poly(q, col, line=lw, s=1.):
        a = px(q, s)
        cv2.fillPoly(im, [a], col, cv2.LINE_AA, 4)
        if line:
            cv2.polylines(im, [a], True, ink, line, cv2.LINE_AA, 4)
    page = _spikes(17, 1500, 1980, 3, 1.25)
    poly(page, (232, 92, 58), lw, v)                                                           # the page, its rays
    for i in range(17):
        g0, g1 = 2 * math.pi * i / 17, 2 * math.pi * (i + .5) / 17
        q = np.array([(0, 0), (1420 * math.cos(g0), 1770 * math.sin(g0)), (1420 * math.cos(g1), 1770 * math.sin(g1))])
        poly(q, (244, 150, 66), 0, v)
    pop = min(1., v ** .6)
    poly(_spikes(15, 420, 660, 8, 1.12), (70, 118, 190), lw, pop)
    poly(_spikes(14, 385, 590, 11, 1.10), (250, 246, 232), lw, pop)
    poly(_spikes(13, 345, 510, 5, 1.05), (252, 214, 72), lw, pop)
    size = 200. * pop * (1.12 if u < 1 else 1.)
    wide = 4.86
    for off, face in ((True, None), (False, (214, 44, 46))):
        for ch, x, y, s, lean in WORD:
            out, holes = LETTERS[ch]
            g = math.radians(lean)
            rr = np.array([[math.cos(g), -math.sin(g)], [math.sin(g), math.cos(g)]])
            put = lambda q: ((np.array(q) - (.5, .5)) * (s, s * 1.55)) @ rr.T * size + ((x + .5 - wide / 2) * size, y * size)      # noqa: E731
            parts = [(out, holes)] + ([([(.02, .00), (.05, .22), (.36, .23), (.36, .00)], [])] if ch == '!' else [])
            for ring, hs in parts:
                a = put(ring)
                if off:                                                                       # its block shadow: the letter dragged down to the right, one flat dark shape
                    for j in range(0, 27, 2):
                        poly(a + (j * .9, -j * 1.1), ink, lw + 4)
                    continue
                poly(a, face, lw + 3)
                for h in hs:
                    poly(put(h), (252, 214, 72), lw + 1)
    out = Image.fromarray(cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA))
    img.paste(out)


def _blam(F, when, t):
    t0 = when('"stop"', '7')
    q = t - t0
    if q < -1e-6 or q > .95:
        return []
    u = .42 if q < .07 else .86 if q < .15 else 1. if q < .74 else {0: 1.35, 1: 1.7}.get(int((q - .74) * 12 + .01), 2.)
    shake = {2: 1., 3: -1., 4: .6, 5: -.4, 6: .2}.get(int(q * 12 + .01), 0.)
    return [(.02, lambda img: burst(img, u, shake), 'blam', u, shake)] if u < 2 else []


def _foreleg(when, t):
    """Shot 8 (Sam, 29 Dec): "an outstretched paw flopping to the ground when we look towards the back of the Range Rover". Up as the BLAM clears, down on "it and you", then still. Under the words and beside the car."""
    q = t - (when('"stop"', '7') + .95)
    if q < -.05:
        return []

    def draw(img):
        k = img.size[0] / 1080.
        S = _page(img, 1000 * k, (.54, -.96))
        cat.foreleg(S, max(0., q))
        _onto(img, S)
    return [(.3, draw, 'paw', round(min(q, 1.3), 3))]


def extra(F, when, t):
    n = F.shot(t)['name']
    if any(n in run for run in CARRIED):
        return _dead(F, when, t)
    if n == '6':
        return _alive(F, when, t)
    if n in ('7', '8'):
        return _blam(F, when, t) + (_foreleg(when, t) if n == '8' else [])
    return []
