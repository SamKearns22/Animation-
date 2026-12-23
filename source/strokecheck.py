#!/usr/bin/env python3
"""MAP  strokecheck: lines and shading that pop in and out inside a shot (Patriot Christmas note 32, Sam, 23 Dec: "there is a strange
effect where shading or lines pop in and out during scenes ... a lot with Santa's face"). For every film.

A drawing is made of strokes (Pen.poly, line, ell). Each is known by the code that asked for it (its call chain) and by its number among
those; two neighbouring drawings of one person in one shot must be made of the same strokes. One that is there in this drawing and not
in the next, or that jumps while its owner's head does not, is a pop.

  strokes(draw) ............. {(call chain, nth): (kind, middle, size)} of everything `draw()` draws
  pops(a, b) ................ what is in one and not in the other
  film(mod, shots, who) ..... every pop of a film's people, by shot; mod gives SHOTS, drawn_at, picture and a `PEOPLE_AT` tap

    python3 source/strokecheck.py FILM_MODULE [SHOT,SHOT] [EVERY]     each pop: shot, time, who, what part of the code draws it
"""
import collections
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
DEPTH = 5                               # how much of the call chain names a stroke
OWN = [None]                            # whose drawing is being recorded
GOT = [None]


def tap():
    """Every stroke drawn through the pens from now on is noted while GOT is set."""
    import body as B
    import views as V
    if getattr(B, '_strokecheck', False):
        return
    B._strokecheck = True
    pens = {B.Pen}
    for m in list(sys.modules.values()):
        for v in list(vars(m).values()) if getattr(m, '__file__', None) and HERE in str(m.__file__) else ():
            if isinstance(v, type) and 'poly' in vars(v) and 'line' in vars(v):
                pens.add(v)
    for pen in pens:
        for name in ('poly', 'line', 'ell'):
            if name not in vars(pen):
                continue
            old = vars(pen)[name]

            def new(self, *a, _old=old, _name=name, **k):
                if GOT[0] is not None and OWN[0]:
                    f, chain, inner = sys._getframe(1), [], False
                    while f and len(chain) < DEPTH:
                        c = f.f_code
                        if c.co_name in ('poly', 'line', 'ell', 'new'):
                            inner = inner or c.co_name == 'new'
                        else:
                            chain.append(f'{os.path.basename(c.co_filename)[:-3]}.{c.co_name}:{f.f_lineno}')
                        f = f.f_back
                    if not inner:                       # a pen that draws through another is one stroke
                        GOT[0][(OWN[0], _name, tuple(chain))] += 1
                return _old(self, *a, **k)
            setattr(pen, name, new)
    import places as PL

    def alone(img, desc, view, cam, t, actors, **k):     # the people alone, far to near: the place stands still, and it is half the time
        for q in sorted(actors, key=lambda q: -q[0]):
            q[1](img)
    PL.paint_with = alone
    import solid_seat
    solid_seat.draw = lambda *a, **k: None              # seated legs are one solid picture (three quarters of the time), not strokes: not checked here
    box = V.face_box

    def unseen(*a, **k):                                # a face drawn only to be measured is not in the picture
        was, OWN[0] = OWN[0], None
        try:
            return box(*a, **k)
        finally:
            OWN[0] = was
    for m in list(sys.modules.values()):
        if getattr(m, 'face_box', None) is box:
            m.face_box = unseen
    person = V.person

    def one(img, cam, x, y, s, sp, *a, **k):
        was, OWN[0] = OWN[0], sp.get('name', '?')
        try:
            return person(img, cam, x, y, s, sp, *a, **k)
        finally:
            OWN[0] = was
    V.person = one


def strokes(draw):
    GOT[0] = collections.Counter()
    try:
        draw()
        return GOT[0]
    finally:
        GOT[0] = None


MEANT = ('mouths.', 'faces.rest', 'faces.talk', 'faces.eye:', 'turnhead.mouth', 'faces.readable')      # what is meant to change: mouths, blinks
TILES = 100                             # a solid laid in more pieces than this is one shape: their number may change


def pops(a, b):
    turned = {k[0] for k in set(a) ^ set(b) if k[2][0].startswith('turnhead.outline')}      # his head went round: another drawing of it
    who = {k[0] for k in a} & {k[0] for k in b}         # somebody coming into the picture is not a pop
    return [(k, a[k], b[k]) for k in set(a) | set(b) if k[0] in who - turned and a[k] != b[k] and max(a[k], b[k]) < TILES and not any(c.startswith(MEANT) for c in k[2])]


def _shot(q):
    name, s, every, i0, i1 = q
    import cv2
    cv2.setNumThreads(1)
    mod = importlib.import_module(name)
    tap()
    _, t0, t1 = next(x for x in mod.SHOTS if x[0] == s)
    was, out = None, []
    for i in range(i0, i1, every):
        t = t0 + i / 12 + 1e-3
        now = strokes(lambda: mod.picture(t))
        if was is not None:
            out += [(s, round(t - t0, 2), *p) for p in pops(was, now)]
        was = now
    assert was, f'strokecheck: shot {s}: no stroke was seen, so nothing was checked'
    return out


def film(name, shots=None, every=1):
    from multiprocessing import Pool
    mod = importlib.import_module(name)
    ids = shots or [s for s, _, _ in mod.SHOTS]
    todo = []
    for s, a, b in mod.SHOTS:
        n = int(round((b - a) * 12))
        if s in ids:                                    # in short runs, each beginning on the last drawing of the one before
            todo += [(name, s, every, i, min(n, i + 10 * every + 1)) for i in range(0, max(1, n - every), 10 * every)]
    with Pool(4) as p:
        got = []
        for i, rs in enumerate(p.imap(_shot, todo, 1)):
            got += rs
            print(f"PROGRESS {100 * (i + 1) // len(todo)}%", file=sys.stderr, flush=True)
        return got


def told(rows):
    """The pops by the place that draws them, worst first."""
    by = collections.defaultdict(list)
    for s, t, (who, kind, chain), a, b in rows:
        by[(who, kind, chain[:3])].append((s, t, a, b))
    return [f'{who}: {kind} {" < ".join(c)}: {len(v)} pops, e.g. ' + ', '.join(f'shot {s} {t} s ({a}>{b})' for s, t, a, b in v[:4]) for (who, kind, c), v in sorted(by.items(), key=lambda q: -len(q[1]))]


if __name__ == '__main__':
    print('\n'.join(told(film(sys.argv[1], sys.argv[2].split(',') if len(sys.argv) > 2 else None, int(sys.argv[3]) if len(sys.argv) > 3 else 1))) or 'PASS: nothing pops in or out')
