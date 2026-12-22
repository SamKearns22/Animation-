#!/usr/bin/env python3
"""headtest: a head is seen MOVING before Sam picks it (Dumbsday V2 point 6, Sam's Y, 22 Dec).

Why: head sheets only ever showed a head still, front on and one turn (dumbsday_heads.tile has no nod), so Thor's bald
crown, Rogers' chin and the beard notes were first seen in the finished film, where the heads nod, turn and talk.

Every head is drawn as the film draws it (views.person from the people file's own lines) through nod x turn x talk x
blink, and measured on every tile by fixcheck's detectors, never by eye alone:
    beard_edge   skin showing inside a beard's edge (fixcheck.beard_edge)
    eye_open     an eye that is not blinking shows its white or its iris (fixcheck.eye_open)
    lashes       a head drawn with lashes from the front has them on every tile its eyes are open
    crown        skin above the hairline: the top of the head bare where the front view has hair
    stray        a patch of colour inside the head that is none of the person's own colours (a smudge)

    python3 source/headtest.py FILM OUT.jpg [WHO ...] [--full]     WHO: people-file names (default all); --full: every
                                                                   talk/blink on every turn and nod (72 tiles a head)
    python3 source/headtest.py compare FILM OUT.jpg WHO=FACE@SRC@VARIANT@CUT ...    today's head over a new pick's
Exit 1 when a detector finds a fault. Kit test: head_tested_moving.
MAP
  tiles() ......... [(label, settings)] of the poses drawn
  draw() .......... one tile: (picture 1080 x 1920, its trace, the head's box)
  faults() ........ what the detectors find on one tile
  test() .......... every tile of one head: [(label, crop, [faults])]
  sheet(), compare()
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import numpy as np                                        # noqa: E402
from PIL import Image, ImageDraw, ImageFont               # noqa: E402

TURNS = (0, 35, -35, 80)
NODS = (-1.5, 0.0, 1.7, 3.0)       # nod units (views_c.NOD_DEG each, down +): the range the moves kit's nods and looks use
SAYS = (('rest', dict(mouth='set', blink=False)), ('talks', dict(mouth='v:AI', blink=False)),
        ('blinks', dict(mouth='set', blink=True)))
S = 1.6                            # the head's size here: a close-up's (a fault small on a phone is found large)


def tiles(full=False):
    out = []
    for yaw in TURNS:
        for i, nod in enumerate(NODS):
            for k, (say, set_) in enumerate(SAYS):
                if full or k == (i + TURNS.index(yaw)) % 3 or (k == 0 and nod in (0.0, 3.0)):
                    out.append((f'turn {yaw} nod {nod:g} {say}', dict(yaw=yaw, nod=nod, **set_)))
    return out


def draw(sp, yaw=0, nod=0.0, lean=0.0, **face):
    import fixtrace
    import people_parts as PP
    B, V = PP.B, PP.V
    B.SS = 1
    im = Image.new('RGBA', (1080, 1920), (214, 216, 210, 255))
    q = dict(sp, name=sp.get('name') or sp.get('who'), **face)
    j = V.standing(q)
    j['nod'], j['lean'] = nod, lean
    fixtrace.ON[0] = True
    fixtrace.start()
    pts = V.person(im, B.Cam(1.0, 540, 960), 540, 900, S, q, 0.0, 0, j, head_yaw=yaw)
    tr = fixtrace.take()
    fixtrace.ON[0] = False
    return im.convert('RGB'), tr, pts


def _font(n):
    return ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), n)


def cast(film):
    import people
    import people_parts as PP
    from satire_style import install_circle_hands
    install_circle_hands(PP.B)
    return people.install(people.load(film))


def entry(film, who):
    """The people file's own entry for `who` (before it is made into a person), to try another face on it."""
    import people
    return dict(people.parse(open(os.path.join(ROOT, 'story', f'{film}-people.txt')).read())[who])


def with_face(film, who, face, src=None, variant=None, **lines):
    """`who` with another face tool pick (its folder src while Sam has not picked), every other line their own."""
    import people
    e = entry(film, who)
    e['house'] = dict(e['house'], name=face)
    e['house_kw'] = dict(e.get('house_kw', {}), src=src, **({'variant': variant} if variant else {}), **lines)
    sp = people.person(e)
    people.install({who: sp})
    return sp


SHOWN = (('front', dict()), ('turned', dict(yaw=35)), ('nodding', dict(nod=3.0)), ('nodding, turned', dict(yaw=-35, nod=2.2)),
         ('talking', dict(mouth='v:AI')))


def head_crop(img, tr=None, T=400):
    return img.crop((250, 300, 830, 880)).resize((T, T), Image.LANCZOS)


def compare(rows, out, title, T=330):
    """rows: [(label, sp)]: each a row of the SHOWN poses, then the head at phone size in a full-length figure."""
    W = 24 + len(SHOWN) * (T + 10) + 210
    img = Image.new('RGB', (W, 84 + 46 + len(rows) * (T + 58)), (238, 236, 232))
    d = ImageDraw.Draw(img)
    d.text((24, 20), title, font=_font(38), fill=(20, 20, 20))
    for i, (lab, _) in enumerate(SHOWN):
        d.text((24 + i * (T + 10) + 6, 88), lab, font=_font(24), fill=(90, 90, 90))
    d.text((24 + len(SHOWN) * (T + 10) + 6, 88), 'phone size', font=_font(24), fill=(90, 90, 90))
    import house_look
    for r, (lab, sp) in enumerate(rows):
        y = 130 + r * (T + 58)
        d.text((24, y), lab, font=_font(30), fill=(150, 40, 20) if 'gentler' in lab else (30, 30, 30))
        for i, (_, k) in enumerate(SHOWN):
            a, _, _ = draw(sp, **dict(dict(mouth='set', blink=False), **k))
            a = head_crop(house_look.for_sam(a).convert('RGB'), T=T)
            img.paste(a, (24 + i * (T + 10), y + 42))
            if i == 0:
                p = a.resize((int(T * 0.30),) * 2, Image.LANCZOS)
                img.paste(p, (24 + len(SHOWN) * (T + 10) + 30, y + 42 + 100))
    img.save(out, quality=90)
    return out
