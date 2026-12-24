"""Staged clipping, one second each, with the flat people (Sam, 24 Dec). Every way we draw people, props and places is here; kittest clipping_seen_every_way reads WANT.
order    the further man painted over the nearer woman
nearest  the same, inside cover.nearest: the picture must come out right, so nothing is found
arm      his fists inside her chest
table    a man standing in a hand-drawn table
own      his own fist inside his own chest
swap     his arm across himself jumps from in front to behind
set3d    a man standing in a desk drawn by a 3D set (sets.draw_parts)
clean    two people apart, one with folded arms
blind    a man drawn with no distance given: must be named, never passed"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'source'))
import body as B, cover, blocks_people as P, sets as S
from PIL import ImageDraw
FPS = 12
NAMES = ['order', 'nearest', 'arm', 'table', 'own', 'swap', 'set3d', 'clean', 'blind']
SHOTS = [(n, i, i + 1) for i, n in enumerate(NAMES)]
DUR = BLACK_AT = float(len(NAMES))
P.cast('satire-template'); a, b = 'A', 'B'
m = .0021
WANT = dict(order='cover', nearest=None, arm='THROUGH', table='THROUGH', own='OWN', swap='OWN', set3d='THROUGH', clean=None, blind='blind')
CAM3 = S.Cam((0., 1.5, -4.), (0., 1.0, 0.), 1500.)
DESK = [S.obox((0., 0., 0.), (1.4, .80, .7), 0., {'all': (120, 84, 60)})]


def actor(w, _c={}):
    return _c.setdefault(w, P.Actor(w, seed=ord(w[0])))


def picture(t):
    img = B.canvas(); ImageDraw.Draw(img).rectangle((0, 0) + img.size, fill=(226, 214, 190))
    cam = B.Cam()
    s = next(x[0] for x in SHOTS if x[1] <= t < x[2]); u = t % 1
    fa, fb = actor(a), actor(b)

    def put(w, f, x, d):
        with cover.person(img, w, d):
            P.draw(img, cam, w, f, x, 1500, m)
    if s in ('order', 'nearest'):
        def both():
            put(b, fb.at(t), 600, 3.0); put(a, fa.at(t), 480, 4.2)
        if s == 'nearest':
            with cover.nearest(img):
                both()
        else:
            both()
    elif s == 'arm':
        put(b, fb.at(t), 640, 3.5); put(a, fa.at(t, reach={'L': (.36, 1.25, .05, 1.), 'R': (.36, 1.15, .05, 1.)}), 420, 3.5)
    elif s == 'table':
        put(a, fa.at(t), 540, 3.5)
        with cover.thing(img, 'table', 3.3, 3.7):
            ImageDraw.Draw(img).rectangle([v * B.SS for v in (300, 1130, 800, 1180)], fill=(120, 80, 50))
    elif s == 'own':
        put(a, fa.at(t, reach={'R': (.02, 1.18, -.02, 1.)}), 540, 3.5)
    elif s == 'swap':
        put(a, fa.at(t, reach={'R': (.02, 1.10, .22 if u < .5 else -.26, 1.)}), 540, 3.5)
    elif s == 'set3d':
        S.draw_parts(img, CAM3, DESK, cover_name='desk')
        (x, y), z = CAM3.project((0., 0., 0.))[:2]
        P.draw(img, cam, a, fa.at(t), x, y, CAM3.depth((0., 1.3, 0.)) / CAM3.focal)
    elif s == 'clean':
        with cover.nearest(img):
            put(a, fa.at(t, arms='folded'), 260, 3.5); put(b, fb.at(t), 840, 3.5)
    else:
        P.draw(img, cam, a, fa.at(t), 540, 1500, m)
    return img
