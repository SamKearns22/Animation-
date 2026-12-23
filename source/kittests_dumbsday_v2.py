"""kittests_dumbsday_v2: Dumbsday V2's seven points (Sam's Y to all, 22 Dec), each held in a shared tool. Each test shows the
tool right AND shows the old fault being found when it is put back.

MAP
  eyes_read_on_a_phone() ....... point 1: a half-shut, a squinting and a deadpan eye still show 1.6 dots at line-up size
  everyone_drawn_is_alive() .... point 2: people with no block breathe and glance, never two together; own keys win
  shoulder_joins_only_its_own_body()  a body's outline is kept by its own picture, never by a memory address
  shadow_under_everyone() ...... point 3: standing and kneeling people darken the ground; a floating one does not
  one_soft_light() ............. point 4: the shared glow has no rim; a flat disc is found
  newcomers_named() ............ point 5: someone new in a shot is named, with the edge they come in at
  head_tested_moving() ......... point 6: hair and skin marks stay put as a head turns; lashes stay when turned
  hero_or_satire_asked() ....... point 7: the face tool will not start without being told
  beard_clear_of_cheeks() ...... Sam, 22 Dec: "Thor's sideburns go up to his eyes which can't be right"
  short_cuts_reach_the_ear() ... the same message ("double check all faces against references"): no bald band over the ear
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

from kittests import HERE, test

FILM = 'dumbsday-v2'


def _heads(whos, **k):
    import headtest as HT
    c = HT.cast(FILM)
    return {w: HT.draw(c[w], **dict(dict(mouth='set', blink=False), **k)) for w in whos}


@test
def eyes_read_on_a_phone():
    """Point 1: a half-shut, a squinting and a deadpan eye still show 1.6 dots at line-up size."""
    import faces as FA
    import fixcheck as FX
    import fixtrace
    import headtest as HT
    import people_parts as PP
    B, V = PP.B, PP.V
    cast = HT.cast(FILM)
    B.SS = 2                                                 # as the film draws, then the phone's own size

    def tall(who, face, yaw):
        im = Image.new('RGBA', (2160, 3840), (120, 116, 108, 255))
        fixtrace.ON[0] = True
        fixtrace.start()
        V.person(im, B.Cam(1.0, 540, 960), 540, 900, 0.38, dict(cast[who], mouth='set', blink=False, **face), 0.0, 0,
                 V.standing(cast[who]), head_yaw=yaw)
        tr = fixtrace.take()
        fixtrace.ON[0] = False
        a = np.asarray(im.convert('RGB').resize((1080, 1920), Image.LANCZOS))
        return max([FX.eye_open(a, h, {}).get('tall', 9) for h in tr if h['kind'] == 'eye'] or [0])
    faces = [dict(), dict(lid4=0.4), dict(squint=0.5), dict(lid4=0.3, squint=0.3)]
    now = {(w, i, y): tall(w, f, y) for w in ('thor', 'steve', 'yelena') for i, f in enumerate(faces) for y in (0, 30)}
    keep, FA.EYE_READS = FA.EYE_READS, 0.0
    try:
        old = [tall(w, faces[3], 0) for w in ('thor', 'steve', 'yelena')]
    finally:
        FA.EYE_READS = keep
        B.SS = 1
    bad = {k: round(v, 2) for k, v in now.items() if v < 1.6}
    return not bad and min(old) < 1.6, f'least now {min(now.values()):.2f} dots; without the floor {min(old):.2f}; too shut: {bad or "none"}'


@test
def everyone_drawn_is_alive():
    """Point 2: people with no block breathe and glance, never two together; own keys win."""
    import alive
    import unison
    keep = list(alive.ORDER)
    who = 'steve thor cyclops reed samw gambit nightcrawler mystique yelena shangchi doom'.split()
    alive.ORDER[:] = who
    try:
        ts = [i / 12 for i in range(0, 60 * 12)]
        H = {w: [alive.glance(w, t)[0] + 3 * alive.drift(w, t)[1] for t in ts] for w in who}
        clash = n = 0
        for i0 in range(0, 50 * 12, 9):
            for L in (2.5, 4.0, 6.0):
                n += 1
                clash += bool(unison.named_faults(lambda w, t: H[w][min(len(ts) - 1, int(round(t * 12)))], who, ts[i0], ts[i0] + L))
        dead = [w for w in who if max(H[w]) - min(H[w]) < 8]
        together = unison.named_faults(lambda w, t: H['thor'][min(len(ts) - 1, int(round(t * 12)))], who[:3], 1.0, 7.0)
        j = dict(shL=(-1.0, 60.0, 0.0), shR=(1.0, 60.0, 0.0))
        still = all(alive.live(dict(alive=False), j, None, 0.0, t, 'thor')[1] is j for t in (0.0, 1.0))
        own = [alive.live(dict(alive_head=False, blink=False), j, 12.0, 0.0, t, 'thor') for t in ts[:80]]
        keys = all(o[2] == 12.0 and 'look' not in o[0] and 'head_dx' not in o[0] for o in own) and len({o[1]['shL'][1] for o in own}) > 20
    finally:
        alive.ORDER[:] = keep
    return clash <= 0.05 * n and not dead and bool(together) and still and keys, (
        f'{clash} of {n} stretches with two heads alike; no glance: {dead or "none"}; three on one schedule found: {bool(together)}; '
        f'a statue left alone: {still}; own head keys kept: {keys}')


@test
def shadow_under_everyone():
    """Point 3: standing and kneeling people darken the ground; a floating one does not."""
    import fixcheck as FX
    import fixtrace
    import headtest as HT
    import people_parts as PP
    B, V = PP.B, PP.V
    B.SS = 1
    sp = HT.cast(FILM)['reed']
    kneel = V.standing(sp)
    kneel['bob'] = 250.0
    for sd, z in (('L', 180.0), ('R', -160.0)):
        x, y, _ = kneel['foot' + sd]
        kneel['foot' + sd] = (x, y - 250.0, z)

    def dark(j, s, on=True):
        im = Image.new('RGBA', (1080, 1920), (120, 116, 108, 255))
        fixtrace.ON[0] = True
        fixtrace.start()
        keep = V.ground_shadow.__globals__['SHADOW_POOL'], V.ground_shadow.__globals__['SHADOW_FOOT']
        ns = V.ground_shadow.__globals__
        if not on:
            ns['SHADOW_POOL'], ns['SHADOW_FOOT'] = 0, 0
        try:
            V.person(im, B.Cam(1.0, 540, 960), 540, 900, s, dict(sp), 0.0, 0, j)
        finally:
            ns['SHADOW_POOL'], ns['SHADOW_FOOT'] = keep
            fixtrace.ON[0] = False
        g = [h for h in fixtrace.take() if h['kind'] == 'ground']
        return FX.grounded(np.asarray(im.convert('RGB')), g[0], {}) if g else None
    out = {(n, s): dark(j, s) for n, j in (('stands', V.standing(sp)), ('kneels', kneel)) for s in (0.3, 0.9)}
    none = dark(V.standing(sp), 0.6, on=False)
    fl = dark(dict(V.standing(sp), ground=False), 0.6)
    ok = all(m and m['n'] == 0 for m in out.values()) and none['n'] > 0 and fl is None
    return ok, f"{ {k: m and m.get('dark') for k, m in out.items()} }; with none drawn found: {none['n'] > 0}; floating: {fl}"


@test
def one_soft_light():
    """Point 4: the shared glow has no rim; a flat disc is found."""
    import fixcheck as FX
    import fixtrace
    import kit
    rng = np.random.default_rng(3)
    base = Image.fromarray(np.clip(rng.normal(95, 2.5, (700, 700, 1)) + np.array([[[4, 0, -8]]]), 0, 255).astype(np.uint8)).convert('RGBA')
    res = {}
    for level in (0.35, 1.0):
        im = base.copy().resize((1080, 1080))
        fixtrace.start()
        kit.glow(im, [((540, 540), (540, 540))], 200, (120, 190, 255), level)
        h = [q for q in fixtrace.take() if q['kind'] == 'light'][0]
        a = np.asarray(im.convert('RGB'))
        res[level] = FX.soft_light(a, h, {})['rim']
        lit = float(a[530:550, 530:550].mean() - a[:60, :60].mean())
    disc = base.copy().resize((1080, 1080))
    lay = Image.new('RGBA', disc.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse([490, 490, 590, 590], fill=(120, 190, 255, 60))
    disc.alpha_composite(lay)
    old = FX.soft_light(np.asarray(disc.convert('RGB')), h, {})['rim']
    return max(res.values()) < 0.4 <= old and lit > 30, f'rim share {res}; a flat disc reads {old}; what is beside it lit by {lit:.0f}'


@test
def newcomers_named():
    """Point 5: someone new in a shot is named, with the edge they come in at."""
    import inshot
    b = lambda who, x0, y0, x1, y1: dict(kind='body', who=who, box=[x0, y0, x1, y1])      # noqa: E731
    was = inshot.seen([b('cyclops', 200, 300, 880, 1900), b('nightcrawler', 400, 1960, 700, 2700)])
    now = inshot.seen([b('cyclops', 280, 500, 800, 1700), b('nightcrawler', 440, 1700, 660, 2300)])
    got = inshot.compare({'4': was}, {'4': now})
    same = inshot.compare({'4': now}, {'4': now})
    ok = len(got) == 1 and 'nightcrawler' in got[0] and 'bottom edge' in got[0] and not same
    return ok, f'{got}; unchanged shot: {same}'


@test
def head_tested_moving():
    """Point 6: hair and skin marks stay put as a head turns; lashes stay when turned."""
    import hair3d
    import headtest as HT
    c = HT.cast(FILM)
    u = {w: HT.unsteady(c[w]) for w in ('nightcrawler', 'thor')}
    keep = hair3d._curls

    def afresh(img, base, f, S, hz, x0, y0, fill, hc, curls):       # the old way: scattered over the picture by its size
        import random
        ys, xs = np.nonzero(np.asarray(fill))
        r = random.Random(int(xs.sum()) % 9973)
        d = ImageDraw.Draw(img)
        for _ in range(int(curls[0])):
            i = r.randrange(len(xs))
            d.arc((xs[i] - 12, ys[i] - 12, xs[i] + 12, ys[i] + 12), 0, 260, fill=tuple(int(q * 0.6) for q in hc), width=3)
    hair3d._curls = afresh
    try:
        old = HT.unsteady(c['nightcrawler'])
    finally:
        hair3d._curls = keep
    img, tr, _ = HT.draw(c['yelena'], yaw=35, mouth='set', blink=False)
    i0, t0, _ = HT.draw(c['yelena'], mouth='set', blink=False)
    a, b = np.asarray(img).astype(np.float32), np.asarray(i0).astype(np.float32)
    f = HT.faults(img, tr, c['yelena'], dict(lash=HT.lash_ink(b, t0), crown=HT.crown(b, c['yelena'])))
    ok = max(u.values()) <= HT.STEADY < old and not f and HT.lash_ink(a, tr) > 0
    return ok, f"jumping {({k: round(v, 3) for k, v in u.items()})}, scattered afresh {old:.3f}; Yelena turned: {f or 'nothing found'}"


@test
def hero_or_satire_asked():
    """Point 7: the face tool will not start without being told."""
    run = lambda *a: subprocess.run([sys.executable, os.path.join(HERE, 'facepick.py'), 'nobody', '/tmp/nobody', 'none.jpg', *a],   # noqa: E731
                                    capture_output=True, text=True)
    r, both = run(), run('--hero', '--satire')
    asked = all(q.returncode and 'Hero or satire?' in q.stderr + q.stdout for q in (r, both))
    packs = open(os.path.join(os.path.dirname(HERE), 'guides', 'job-packs.md'), encoding='utf-8').read()
    return asked and '--hero' in packs and '--satire' in packs, f'asks: {asked}; the job packs say both: {"--hero" in packs and "--satire" in packs}'


@test
def beard_clear_of_cheeks():
    """Sam, 22 Dec: 'Thor's sideburns go up to his eyes which can't be right'."""
    import facehouse as FH
    import fixcheck as FX

    def share():
        out = {}
        for who in ('thor', 'steve'):
            for yaw, nod in ((0, 0.0), (35, 0.0), (-35, 2.0), (0, 2.5)):
                img, tr, _ = _heads([who], yaw=yaw, nod=nod)[who]
                h = [q for q in tr if q['kind'] == 'short'][0]
                out[who, yaw, nod] = FX.beard_high(np.asarray(img), h, {}).get('share', 0.0)
        return out
    now = share()
    ns = FH.short_beard.__globals__
    keep = ns['BEARD_SIDE']
    true = ns['beard_line']
    ns['solid_beard'].__globals__['beard_line'] = lambda f, L: (lambda d: np.minimum(true(f, L)(d), np.where(np.abs(d) > 40, 0.30, 9)))
    try:                                                                    # the old way: up the side of the face
        img, tr, _ = _heads(['thor'])['thor']
    finally:
        ns['solid_beard'].__globals__['beard_line'] = true
    h = [q for q in _heads(['thor'])['thor'][1] if q['kind'] == 'short'][0]  # judged by the right cheeks
    old = FX.beard_high(np.asarray(img), h, {}).get('share', 0.0)
    return max(now.values()) < 0.12 <= old and keep, f'most of a cheek under beard {max(now.values()):.2f}; the old way {old:.2f}'


@test
def short_cuts_reach_the_ear():
    """The same message ('double check all faces against references'): no bald band over the ear."""
    import hair3d
    out = {}
    for cut in ('dd_thor_d', 'dd_reed_b', 'dd_shangchi_b', 'dd_mystique_b', 'dd_nightcrawler_b', 'dd_yelena_d'):
        e = hair3d.CUTS[cut]['edge']
        out[cut] = round(float(np.interp(88, [q[0] for q in e], [q[1] for q in e])), 2)
    return min(out.values()) >= 0.25, f'the hair over the ear ends at (0 the hairline, 1 the chin): {out}'


@test
def shoulder_joins_only_its_own_body():
    """23 Dec: a body's outline was kept by its picture's address in memory, so the next picture at that address found
    it and the same shoulder came out two ways. Each picture has its own number, and its outline goes when it goes."""
    import gc
    import limbs
    from PIL import Image
    seen = set()
    for _ in range(30):
        img = Image.new('RGBA', (8, 8))
        no = limbs._pic(img)
        if no in seen or limbs.BODY.get(('t', no)) is not None:
            return False, 'a new picture found an old one\'s body'
        seen.add(no)
        limbs.BODY[('t', no)] = [(0, 0)]
        del img
    gc.collect()
    left = [k for k in limbs.BODY if k[0] == 't']
    return not left, f'30 pictures, {len(seen)} numbers, {len(left)} outlines left behind'
