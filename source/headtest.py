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
    beard_high   beard climbing the bare cheeks (fixcheck.beard_high)
    smudge       hair lines piled into a grey patch
    steady       the smallest turn redraws the head almost the same (hair scattered afresh every drawing flickers)

    python3 source/headtest.py FILM [WHO ...] [--full]     WHO: people-file names (default all); --full: every talk and
                                                           blink on every turn and nod
Exit 1 when a detector finds a fault. Kit test: head_tested_moving.
MAP
  tiles() ......... [(label, settings)] of the poses drawn
  draw() .......... one tile: (picture 1080 x 1920, its trace, the head's box)
  faults() ........ what the detectors find on one tile
  test() .......... every tile of every head
  compare() ....... two heads side by side for Sam (the pick sheet)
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


# ---------------------------------------------------------------- what the detectors find
def _near(a, c, d):
    return np.linalg.norm(a - np.array(c[:3], np.float32), axis=-1) < d


def _shape(img):
    """Where the person is: everything that is not the sheet's plain ground."""
    return np.linalg.norm(img - np.array((214, 216, 210), np.float32), axis=-1) > 14


def lash_ink(img, tr):
    """Ink standing over each open eye, per dot of its width: the most of the two (0: no lashes)."""
    best = 0.0
    for h in tr:
        if h.get('kind') != 'eye' or h['closed']:
            continue
        q = np.array(h['poly'])
        x0, x1, y0 = int(q[:, 0].min()) - 4, int(q[:, 0].max()) + 5, int(q[:, 1].min())
        band = img[max(0, y0 - 11):max(1, y0 - 3), max(0, x0):x1]
        if band.size:
            best = max(best, float((band.max(-1) < 90).sum()) / max(1, x1 - x0))
    return best


def smudge(img, sp, tr=()):
    """The most of any small window of the hair that is strand lines: 0..1."""
    import cv2
    hc = sp.get('hair_c')
    if hc is None:
        return 0.0
    hc = np.array(hc[:3], np.float32)
    if hc.sum() < 150:
        return 0.0                                       # (dark hair: its lines never show as a patch)
    import hair3d
    if (hair3d.CUTS.get(str((sp.get('kit_house') or {}).get('cut'))) or {}).get('curls'):
        return 0.0                                       # (curls are meant to be close)
    k = 26
    eyes = [q[1] for h in tr if h.get('kind') == 'eye' for q in h['poly']]
    top = img[:int(min(eyes)) if eyes else 640]          # above the eyes: a beard is often the lines' own colour
    line, hair = _near(top, hc * 0.74, 14), _near(top, hc, 16)
    own = cv2.blur((line | hair).astype(np.float32), (k, k))
    d = cv2.blur(line.astype(np.float32), (k, k))
    return float(np.where(own > 0.75, d, 0).max())


def crown(img, sp):
    """The share of skin in the top twentieth of the head (hair should be there)."""
    m = _shape(img[:900])
    ys = np.nonzero(m.sum(1) > 6)[0]
    if not len(ys):
        return 0.0
    y0 = ys[0]
    row = slice(y0, y0 + 14)
    return float((_near(img[row], sp['skin'], 26) & m[row]).sum()) / max(1, m[row].sum())


def faults(img, tr, sp, front):
    """What the detectors find on one tile; front: {'lash', 'crown'} of the same head, front on and level."""
    import fixcheck as FX
    out = []
    a = np.asarray(img)
    f = a.astype(np.float32)
    ears = [h['poly'] for h in tr if h.get('kind') == 'ear']
    for h in tr:
        if h.get('kind') == 'short':
            h = dict(h, _ears=ears)
            m = FX.beard_edge(a, h, {})
            if 'err' not in m and FX.beard_edge_hit(m, dict(min_blob=16)):
                out.append(f"skin inside the beard's edge ({m['n']} dots)")
            m = FX.beard_high(a, h, {})
            if m.get('share', 0) >= 0.12:
                out.append(f"beard up the cheeks ({100 * m['share']:.0f}%)")
    eyes = [FX.eye_open(a, h, {}) for h in tr if h.get('kind') == 'eye' and not h['closed']]
    eyes = [m['tall'] for m in eyes if 'tall' in m]
    if eyes and max(eyes) < 1.6:
        out.append(f'eyes too shut to read ({max(eyes):.1f} dots)')
    if eyes and front['lash'] > 0.5 and lash_ink(f, tr) < 0.35 * front['lash']:
        out.append('lashes gone')
    if front['crown'] < 0.1 and crown(f, sp) > 0.25:
        out.append('bare skin on the crown')
    if smudge(f, sp, tr) > SMUDGE:
        out.append(f'a smudge of hair lines ({100 * smudge(f, sp, tr):.0f}% of a patch)')
    return out


SMUDGE = 0.45
STEADY = 0.018                     # the most of the head that may jump between two drawings a hair's nod apart


def unsteady(sp):
    """The share of the head that jumps when it nods by half a degree (a scatter drawn afresh jumps all over)."""
    a, b = (np.asarray(draw(sp, nod=n, mouth='set', blink=False)[0]).astype(np.float32) for n in (0.4, 0.42))
    m = _shape(a[:900])
    return float(((np.abs(a - b).max(-1)[:900] > 45) & m).sum()) / max(1, m.sum())


def _one(args):
    film, who, k = args
    sp = cast(film)[who]
    if k == 'steady':
        u = unsteady(sp)
        return who, 'a small turn', [f'hair or skin marks jump about ({100 * u:.1f}% of the head)'] if u > STEADY else []
    label, set_ = k
    img, tr, _ = draw(sp, **set_)
    i0, t0, _ = draw(sp, mouth='set', blink=False)
    f0 = np.asarray(i0).astype(np.float32)
    return who, label, faults(img, tr, sp, dict(lash=lash_ink(f0, t0), crown=crown(f0, sp)))


def test(film, whos=None, full=False, workers=4):
    """{who: [(tile, [faults])]} for every head, every tile."""
    from multiprocessing import Pool
    whos = whos or [w for w in cast(film) if w != 'doom']
    todo = [(film, w, k) for w in whos for k in ['steady'] + tiles(full)]
    out = {w: [] for w in whos}
    with Pool(workers) as pool:
        for who, label, f in pool.imap(_one, todo, chunksize=3):
            out[who].append((label, f))
    return out


def main(a):
    if not a or a[0].startswith('-'):
        print(__doc__)
        return 0
    got = test(a[0], [w for w in a[1:] if not w.startswith('-')] or None, '--full' in a)
    bad = 0
    for who, rows in got.items():
        hit = [(lab, f) for lab, f in rows if f]
        bad += len(hit)
        print(f'{who}: {len(rows)} moving poses, ' + ('nothing found' if not hit else f'{len(hit)} with a fault'))
        for lab, f in hit:
            print(f'   {lab}: ' + '; '.join(f))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
