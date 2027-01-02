"""The lap kit's test rig: anybody, sat on any seat, from any angle, drawn by the kit as a film would (nothing here draws a person).
  one(who, seat, view, turned, **k) -> picture;  many([(label, dict)], out, cols) -> a sheet, drawn by several workers at once.
Seats are plain stand-ins seen from the same height as the lap (blocks_flat.LAP), so that the person sits ON something."""
import math
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'source'))
import numpy as np                                                             # noqa: E402
from PIL import Image, ImageDraw, ImageFont                                    # noqa: E402

import blocks_people as P                                                      # noqa: E402
import blocks_body as B                                                        # noqa: E402
import blocks_face as BF                                                       # noqa: E402
import blocks_flat as FL                                                       # noqa: E402
import blocks_poses as PO                                                      # noqa: E402
import blocks_shapes as SH                                                     # noqa: E402
import blocks_skirts                                                           # noqa: E402,F401
import rustic                                                                  # noqa: E402
import blocks_uniforms as U                                                    # noqa: E402

BG = (214, 208, 196)
WOOD, WOOD2, CLOTH, CLOTH2, GOLD, RED, STEEL = (150, 104, 66), (172, 124, 82), (150, 158, 140), (168, 176, 158), (196, 158, 78), (140, 48, 50), (120, 124, 130)


def cast():
    P.cast('this_again')
    C = B.CAST
    suit = lambda b, sx, c=(58, 62, 74), **k: dict({q: v for q, v in C[f'{sx}_{b}'].items() if q not in ('short', 'seam')}, wear='two_piece', top=c, legs=c, shirt=(238, 238, 234), tie=(120, 40, 44), shoe=(40, 34, 32), **k)      # noqa: E731
    C.setdefault('s_slim', suit('slim', 'm')); C.setdefault('s_heavy', suit('heavy', 'm', (50, 54, 62))); C.setdefault('s_black', suit('average', 'm', (34, 34, 38))); C.setdefault('s_woman', suit('slim', 'w', (70, 62, 84)))
    C.setdefault('j_man', dict(C['m_average'], wear='plain_jumper', top=(96, 116, 100), legs=(64, 66, 78)))
    for b in ('s_slim', 's_heavy', 's_black', 's_woman'):                       # the suit worn open
        C.setdefault('o' + b[1:], __import__('blocks_open').wear(C[b]))
    C.setdefault('o_bare', __import__('blocks_open').wear(dict(C['s_slim'], tie=None)))
    for n, line, b in (('u_coat', 'overcoat 70 66 62', 'm_average'), ('u_lab', 'labcoat', 'm_slim'), ('u_para', 'paramedic', 'm_average')):
        s = {q: v for q, v in C[b].items() if q not in ('short', 'seam')}; U.dress_as(s, line) if U.dress_as(dict(s), line) is None else s.update(U.dress_as(s, line)); C.setdefault(n, s)
    P.CAST.update({k: v for k, v in C.items() if k not in P.CAST}) if hasattr(P, 'CAST') and P.CAST is not C else None


H = dict({k: v['h'] for k, v in __import__('blocks_seats').SEATS.items()}, desk=.81, chair=.46, bench=.44, stool=.76, none=.46)


def seat(S, G, kind, h, front, tip, x=0., over=False):
    """A plain seat seen from a little above: its top, then its front. front: 1 facing us, -1 from behind, 0 from the side."""
    k = G['k']
    hip = (G['hipL'] + G['hipR']) / 2 if front else G['hip' + G['near']]
    y0 = hip[1] - (FL._under(G['s']) - .012) * k                                # the height he sits at, at the depth of his hips
    X = lambda a: hip[0] + a                                                    # noqa: E731
    pt = lambda a, up, z: (X(a), y0 + up - tip * z * (front or 1))              # noqa: E731
    box = lambda a, b, u0, u1, z, c: S.shape(S.poly([pt(a, u0, z), pt(b, u0, z), pt(b, u1, z), pt(a, u1, z)]), c)      # noqa: E731
    top = lambda a, b, u, z0, z1, c, n=0.: S.shape(S.poly([pt(a + n, u, z0), pt(b - n, u, z0), pt(b, u, z1), pt(a, u, z1)]), c)      # noqa: E731
    if not front:                                                               # side on: plain blocks
        g = G['face']
        q = lambda a, b, u0, u1, c: S.shape(S.poly([(X(a * g), y0 + u0), (X(b * g), y0 + u0), (X(b * g), y0 + u1), (X(a * g), y0 + u1)]), c)      # noqa: E731
        if kind == 'desk':
            q(-.75, .24, -h, -.05, WOOD); q(-.78, .27, -.05, 0, WOOD2)
        elif kind == 'stool':
            [q(a, a + .03, -h, -.03, WOOD) for a in (-.16, .13)]; q(-.16, .16, -.48, -.45, WOOD); q(-.19, .19, -.05, 0, WOOD2)
        elif kind == 'sofa':
            q(-.34, .34, -h + .05, -.14, CLOTH); q(-.34, .36, -.14, 0, CLOTH2); q(-.50, -.24, -h + .05, .42, CLOTH)
        elif kind == 'throne':
            q(-.26, .30, -h, -.10, RED); q(-.26, .32, -.10, 0, GOLD); q(-.34, -.24, -h, .95, GOLD)
        else:
            [q(a, a + .04, -h, -.04, WOOD) for a in (-.22, .22)]; q(-.24, .28, -.05, 0, WOOD2); kind == 'chair' and q(-.26, -.22, 0, .48, WOOD)
        return
    if front < 0:                                                               # from behind: the seat is between us and his legs
        if not over:
            return
        if kind == 'stool':
            [box(a, a + .03, -h, -.04, .15, WOOD) for a in (-.15, .12)]; top(-.19, .19, 0, .16, -.10, WOOD2); box(-.19, .19, -.05, 0, .16, WOOD)
        else:
            w = .8 if kind == 'bench' else .30
            [box(a, a + .05, -h, -.04, .18, WOOD) for a in (-w + .05, w - .10)]; top(-w, w, 0, .20, -.10, WOOD2); box(-w, w, -.06, 0, .20, WOOD)
        return
    if kind == 'desk':
        box(-.85, .85, -h, -.06, .24, WOOD); [box(a, a + .44, -h + .12, -.12, .24, WOOD2) for a in (-.76, -.22, .32)]; box(-.90, .90, -.06, 0, .26, WOOD); top(-.90, .90, 0, -.45, .26, WOOD2, .05)
    elif kind == 'chair':                                                       # an office chair
        box(-.27, .27, .10, .62, -.24, STEEL); box(-.03, .03, -h + .08, -.08, .05, STEEL); box(-.24, .24, -h + .03, -h + .07, .05, STEEL)
        top(-.27, .27, 0, -.22, .24, (84, 88, 94), .02); box(-.27, .27, -.07, 0, .24, STEEL); [box(a, a + .05, 0, .20, .02, STEEL) for a in (-.32, .27)]
    elif kind == 'sofa':
        box(-.95, .95, .02, .46, -.26, CLOTH); top(-.78, .78, 0, -.26, .34, CLOTH2, .02); box(-.78, .78, -.15, 0, .34, CLOTH); box(-.78, .78, -h + .05, -.15, .32, CLOTH2); [box(a, a + .18, -h + .05, .20, .30, CLOTH) for a in (-.96, .78)]
    elif kind == 'stool':
        [box(a, a + .03, -h, -.04, .15, WOOD) for a in (-.15, .12)]; box(-.15, .15, -.50, -.47, .15, WOOD); top(-.19, .19, 0, -.18, .16, WOOD2, .03); box(-.19, .19, -.05, 0, .16, WOOD)
    elif kind == 'throne':
        box(-.36, .36, -.1, 1.02, -.24, GOLD); box(-.28, .28, 0, .92, -.24, RED); top(-.33, .33, 0, -.24, .27, RED, .02); box(-.33, .33, -h, -.09, .27, GOLD); box(-.33, .33, -.09, 0, .27, RED); [box(a, a + .07, 0, .24, .10, GOLD) for a in (-.40, .33)]
    elif kind == 'bench':
        box(-.9, .9, .22, .50, -.18, WOOD); [box(a, a + .06, -h, -.05, .20, WOOD) for a in (-.75, .69)]; top(-.9, .9, 0, -.18, .22, WOOD2, .02); box(-.9, .9, -.06, 0, .22, WOOD)


def one(who='hegseth', kind='chair', view='front', turned=0., h=None, w=420, tall=760, px=430, at=None, tip=None, arms='hang', f=None, seated=True, bare=False, off=0., on_lap=None, **k):
    cast() if 'hegseth' not in B.CAST or 's_slim' not in B.CAST else None
    h = H[kind] if h is None else h
    f = PO.sit(who, h=h, faces=turned, **k) if f is None else f
    if seated == 'kit' and kind not in ('chair', 'none'):
        f['seat_kind'] = kind
        f['seat_off'] = off
    if on_lap:
        import blocks_laps
        f['on_lap'] = dict(kind=on_lap) if isinstance(on_lap, str) else dict(on_lap)
        if f['on_lap']['kind'] == 'person' and 'f' not in f['on_lap']:
            f['on_lap']['f'] = blocks_laps.child(f['on_lap']['who'])
            f['on_lap']['f'] = PO.turn(f['on_lap']['f'], view) if view != 'front' else f['on_lap']['f']
    if arms:
        f['arms'] = dict(L=arms, R=arms) if isinstance(arms, str) else arms
    if view in ('front', 'back'):
        f['tip'] = tip or (FL.LAP if seated != 'kit' or view == 'front' else FL.TIP)
    f = PO.turn(f, view) if view != 'front' else f
    was = FL.INWARD, FL.SHOULDERS, FL.HIPS, BF.TURNED
    if turned:
        v = abs(turned); c = math.cos(math.radians(27 * v)); FL.INWARD, FL.SHOULDERS, FL.HIPS, BF.TURNED = 27. * v, (c, c), c, 27. * v; f['turned'] = turned
    try:
        S = FL.Sheet((w, tall), at or (0, {'desk': .68, 'stool': .66}.get(kind, .50)), px, bg=BG)
        G = FL.track(who, [f], view=view)[0]
        side = view in ('left', 'right')
        kd = {'front': 1, 'back': -1}.get(view, 0)
        if seated == 'kit' and kind != 'none':                                                         # the kit's own seat (blocks_seats), as a film draws it
            q = FL.seat_of(G); q.update(dict(kind=kind) if kind != 'chair' else {})
            FL.seat_under(S, G, q)
        elif seated and kind != 'none':
            if kd < 0:
                G['on_seat'] = lambda S_, G_: rustic.straight(S_, lambda: seat(S_, G_, kind, h, kd, G_['tip'], over=True))
            else:
                seat(S, G, kind, h, kd, G['tip'] if not side else 0.)
        FL.person(S, G)
    finally:
        FL.INWARD, FL.SHOULDERS, FL.HIPS, BF.TURNED = was
    im = S.done()
    return im if isinstance(im, Image.Image) else Image.fromarray(np.asarray(im)[..., :3])


def _go(a):
    try:
        return one(**a)
    except Exception as e:                                                       # said on the sheet, never passed over
        import traceback; traceback.print_exc()
        im = Image.new('RGB', (a.get('w', 420), a.get('tall', 760)), (230, 180, 180)); ImageDraw.Draw(im).text((8, 60), str(e)[:60], fill=(0, 0, 0)); return im


def many(L, out, cols=6, scale=1.):
    from multiprocessing import Pool
    with Pool(min(len(L), os.cpu_count() or 4)) as p:
        ims = p.map(_go, [a for _, a in L], chunksize=1)
    w, h = ims[0].size
    w, h = int(w * scale), int(h * scale)
    S = Image.new('RGB', (cols * (w + 4), ((len(L) + cols - 1) // cols) * (h + 30)), (245, 242, 235)); d = ImageDraw.Draw(S)
    ft = ImageFont.truetype(os.path.join(ROOT, 'source/fonts/DejaVuSans-Bold.ttf'), 16)
    for i, ((n, _), im) in enumerate(zip(L, ims)):
        x, y = (i % cols) * (w + 4), (i // cols) * (h + 30)
        S.paste(im.resize((w, h), Image.LANCZOS), (x, y + 28)); d.text((x + 6, y + 6), n, font=ft, fill=(40, 36, 34))
    S.save(out, quality=90); print(out, S.size)


ANGLES = [('facing us', dict()), ('a little in (13)', dict(turned=-.5)), ('turned in (27) left', dict(turned=-1.)), ('turned in right', dict(turned=1.)), ('side, right', dict(view='right')), ('side, left', dict(view='left')), ('from behind', dict(view='back'))]
if __name__ == '__main__':
    out = sys.argv[1]
    L = [(f'{n}', dict(kind='chair', **a)) for n, a in ANGLES] + [(f'desk {n}', dict(kind='desk', **a)) for n, a in ANGLES[:6]] + [(f'{n}', dict(kind=n)) for n in ('sofa', 'bench', 'stool', 'throne')]
    L += [(w, dict(who=w, kind='chair')) for w in ('s_heavy', 's_woman', 'j_man', 'm_heavy', 'd_slim', 'k_slim', 'u_coat', 'harry', 'boy_8', 'u_para', 'patriot')]
    many(L, out, 7, .75)
