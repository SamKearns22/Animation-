"""Kit tests of the clipping job (24 Dec 2026; Sam: "make sure our clipping comprehension, identification and fixing is as strong as it can possibly be"): notes/clipping-job.md."""
import os
import subprocess
import sys

import numpy as np
from PIL import Image

from kittests import test

HERE = os.path.dirname(os.path.abspath(__file__))
STAGED = os.path.join(HERE, '..', 'notes', 'learn', 'clipping')


@test
def clipping_seen_every_way():
    """Sam, 24 Dec (his most common problem; every new way of drawing arrived unseen by the checks): clipping staged on purpose in every way we draw people, props and places (notes/learn/clipping/clip_probe.py)
    is found, the two clean pictures are not called, and somebody drawn with no distance is named. A NEW WAY OF DRAWING JOINS THIS TEST BEFORE A FILM USES IT."""
    r = subprocess.run([sys.executable, os.path.join(STAGED, 'run.py')], capture_output=True, text=True, timeout=300)
    L = [l for l in r.stdout.splitlines() if l.startswith(('RIGHT', 'WRONG'))]
    bad = [l[:160] for l in L if l.startswith('WRONG')]
    return len(L) == 9 and not bad, f'{len(L)} staged seconds, {len(L) - len(bad)} right {bad or r.stderr[-200:] if len(L) != 9 or bad else ""}'


@test
def nearest_shows_whatever_the_order():
    """Two people and a table painted in all six orders inside cover.nearest(img): the same picture every time (a few soft edge dots apart); without it, not."""
    import blocks_people as P
    import body as B
    import cover
    import itertools
    from PIL import ImageDraw
    P.cast('satire-template')
    fa, fb = P.Actor('A', seed=1).at(.5), P.Actor('B', seed=2).at(.5)

    def page(order, on):
        img = B.canvas((226, 214, 190))

        def table():
            with cover.thing(img, 'table', 2.4, 2.8):
                ImageDraw.Draw(img).rectangle([v * B.SS for v in (360, 1050, 760, 1420)], fill=(120, 80, 50))

        def someone(w, f, x, d):
            with cover.person(img, w, d):
                P.draw(img, B.Cam(), w, f, x, 1500, .0021, shadow=False)
        do = dict(a=lambda: someone('A', fa, 480, 4.2), b=lambda: someone('B', fb, 600, 3.3), t=table)
        if on:
            with cover.nearest(img):
                [do[k]() for k in order]
        else:
            [do[k]() for k in order]
        return np.asarray(img.convert('RGB').resize((540, 960))).astype(int)
    first = page('abt', True)
    off = [int((np.abs(page(o, True) - first).max(-1) > 60).sum()) for o in ('bat', 'tba', 'tab')]
    was = int((np.abs(page('tba', False) - first).max(-1) > 60).sum())
    return max(off) < 400 and was > 4000, f'dots that differ from far-to-near order: {off} laid by distance, {was} painted the old way'


@test
def passed_moves_are_not_called_clipping():
    """The own-arm check (flatsolid.sunk, switch) on moves Sam has passed: gestures, dances and falls give no line, on several builds."""
    r = subprocess.run([sys.executable, os.path.join(STAGED, 'passed.py'), 'pose', 'dance'], capture_output=True, text=True, timeout=300)
    last = (r.stdout.strip().splitlines() or ['nothing printed'])[-1]
    return last.endswith(' 0 moves with a line') and 'COULD NOT' not in r.stdout, last + r.stderr[-160:]


@test
def hand_on_the_back_never_vanishes():
    """Found by the own-arm check (24 Dec): seen from behind, a hand resting on his back was gone in the next picture (the recorded laugh, picture 8), in 45 moves. The change now waits for where the arm lies least over him."""
    import blocks_flat as FL
    import blocks_moves as M
    import flatsolid as FS

    def worst(settle):
        real, FL._sides = FL._sides, (FL._sides if settle else lambda out: None)
        try:
            n = 0
            for name in ('joy', 'shy', 'fear', 'sad'):
                G = FL.track('burnham', [M.turned(q, 180) for q in M.fit('burnham', M.move(name))], view='back')
                S = [FS.switch(g) for g in G]
                n += sum(a[sd] != b[sd] for a, b in zip(S, S[1:]) for sd in b if sd in a)
        finally:
            FL._sides = real
        return n
    now, was = worst(True), worst(False)
    return now == 0 and was > 3, f'an arm changes side while it lies over his back: {now} times now, {was} before'


@test
def set_lines_keep_still():
    """Sam, 23 Dec ("shading or lines pop in and out ... this happens a lot in the films"): the 3D sets' own pen (burnham.Pen) had been left out of the cure. Measured as faint_lines_hold_still measures it: how much a
    slowly moving faint line changes beyond its own move. And the template turns the cure on, so every new film has it."""
    import body
    import burnham as BU
    from scipy.ndimage import shift

    def restless(on, size, lw):
        was, ss, body.SMOOTH[0], BU.SS = body.SMOOTH[0], BU.SS, on, 1
        try:
            got, k = [], size / 300
            for i in range(12):
                img = Image.new('RGBA', (300, 90), (238, 186, 164, 255))
                BU.Pen(img, BU.Cam(1.0, 540, 960)).line([(20, 30 + .3 * i), (150, 26 + .3 * i), (280, 31 + .3 * i)], (150, 110, 95), lw)
                a = np.asarray(img.resize((size, size * 3 // 10), Image.LANCZOS).convert('L'), float)
                got.append(a[0, 0] - a)
            return sum(np.abs(shift(a, (.3 * k, 0), order=1) - b).sum() for a, b in zip(got, got[1:])) / sum(b.sum() for b in got[1:])
        finally:
            body.SMOOTH[0], BU.SS = was, ss
    rows = {(z, lw): (restless(True, z, lw), restless(False, z, lw)) for z in (300, 200) for lw in (1.2, 2.4)}
    on = 'B.SMOOTH[0] = True' in open(os.path.join(HERE, 'satire_template.py')).read()
    return on and all(n < .67 * o for n, o in rows.values()), 'change beyond its own move, now / before: ' + ', '.join(f'{k}: {n:.2f} / {o:.2f}' for k, (n, o) in rows.items())


@test
def own_route_people_are_seen():
    """Found on trying the new checks on a real film (24 Dec): Dumbsday's flat version draws its people by its own route, and both clipping checks placed NOBODY. Now each part is followed and found again in the
    picture (cover._found). At 6 s Steve stands in front of Gambit, rightly drawn: nobody is called; the staged wrong order (clip_probe, .5 s) is."""
    sys.path.insert(0, STAGED)
    import clip_probe
    import dumbsday_v2_flat as F
    import world
    r, fr, items = world.measure(F, 6.0)
    flat = [w for w, P in r.people.items() if P.get('flat')]
    calm = world.layered(r, fr, items)
    r, fr, items = world.measure(clip_probe, .5)
    wrong = world.layered(r, fr, items)
    return len(flat) >= 8 and not calm and len(wrong) >= 3, f'{len(flat)} flat people placed in a real film (0 before), {len(calm)} false calls; the staged wrong order: {len(wrong)} parts named'


@test
def project_map_is_true():
    """Sam, 24 Dec ("making it easier to search, understand and execute for yourself"): the one-page map (guides/project-map.md) matches the code, every file it names is there, and
    a door that is gone is caught."""
    import projectmap as PM
    F = PM.faults()
    was, PM.DOORS = PM.DOORS, PM.DOORS + [('x', [('a file that is gone', 'no_such_file')])]
    try:
        caught = PM.faults()
    finally:
        PM.DOORS = was
    return not F and bool(caught), '; '.join(F) or f'{sum(len(D) for _, D in PM.DOORS)} doors, all there; a missing one is caught: {bool(caught)}'


@test
def animatic_draws_only_what_changed():
    """24 Dec (Sam: "a firm encoded solution to cutting animatic rendering time"): a made-up film of two shots. New code that changes nothing: a few pictures compared, the
    rest kept. Shot b drawn differently: all of b drawn, a kept. A short moment changed inside shot a that the story names: drawn. A clean check answer is kept for the
    same picture, one with a line never. The paper look laid small is the look laid large, and no picture check runs unasked."""
    import tempfile
    import film_engine as E
    import quickrender as Q
    from PIL import Image, ImageDraw
    from audiokit import write_wav
    d, me = tempfile.mkdtemp(), sys.modules['__main__']
    calls, film = os.path.join(d, 'calls'), {'b': 40, 'blink': None}
    os.makedirs(calls)
    blink = lambda t: film['blink'] is not None and abs(t - film['blink']) < .01

    def pic(t):
        i = int(round(t * 12))
        open(os.path.join(calls, f'{i}'), 'a').close()
        im = Image.new('RGB', (432, 768), (150, 190, 225))
        g = ImageDraw.Draw(im)
        g.rectangle((60 + i, 200, 220 + i, 600), fill=(200, film['b'] if t >= 2 else 90, 60), outline=(20, 20, 20), width=4)
        if blink(t):
            g.rectangle((300, 100, 380, 160), fill=(30, 120, 60))
        return im

    def go(code):
        for f in os.listdir(calls):
            os.remove(os.path.join(calls, f))
        old, E._code_print = E._code_print, lambda: code
        try:
            E.render('kittest-quick', os.path.join(d, 'k.mp4'), size=(216, 384), ss=1, fps=12, dur=4.0, picture=pic, overlay=lambda im, t: im, shot_of=lambda t: 'ab'[t >= 2],
                     sound=lambda: np.zeros(4 * 48000, np.float32), write_wav=write_wav, set_ss=lambda v: None, crf=1, preset='ultrafast', stamp=False, lock=False)
        finally:
            E._code_print = old
        return sorted(int(f) for f in os.listdir(calls))
    env, had = os.environ.get('FILM_CACHE'), getattr(me, 'told', None)
    os.environ['FILM_CACHE'], me.told = d, lambda t: [round(t, 3), blink(t)]
    try:
        whole = go('one')
        nothing = go('two')
        film['b'] = 200
        shot_b = go('three')
        film['blink'] = 5 / 12
        moment = go('four')
        full = pic(1.)
        small = np.asarray(Q.look(full, (216, 384)).resize((216, 384), Image.BOX)).astype(int)
        import house_look
        large = np.asarray(house_look.apply(full).resize((216, 384), Image.LANCZOS)).astype(int)
        cache, n = os.path.join(d, 'kittest-quick-216x384-ss1'), []
        me_film = type(sys)('kittest_quick')
        me_film.told = me.told
        Q.begin_checks(me_film, cache, 12, [k / 12 for k in range(9)], lambda t: 'a')
        ask = lambda t, ok: Q.kept_check('clip', ('kittest_quick', t), lambda a: n.append(a[1]) or 'x', lambda r: ok)
        for t, ok in ((0., True), (0., True), (1 / 12, False), (1 / 12, False), (4 / 12, True), (4 / 12, True)):
            ask(t, ok)
    finally:
        Q.end_checks()
        if had is None:
            del me.told
        else:
            me.told = had
        if env is None:
            os.environ.pop('FILM_CACHE', None)
        else:
            os.environ['FILM_CACHE'] = env
    off = np.abs(small - large).mean()
    checks = [round(t * 12) for t in n]                        # 0 once; 1 (a line) twice; 4 (the middle one, always afresh) twice
    ok = len(whole) == 48 and len(nothing) <= 14 and set(range(24, 48)) <= set(shot_b) and len(shot_b) <= 33 and 5 in moment and len(moment) <= 18 \
        and checks == [0, 1, 1, 4, 4] and off < 2.5 and not E._JOB.get('check')
    return ok, f'drawn: first {len(whole)}, nothing changed {len(nothing)}, shot b {len(shot_b)}, one moment {moment if len(moment) < 20 else len(moment)}; checks worked out {checks}; the look off by {off:.2f} of 255'
