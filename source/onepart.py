#!/usr/bin/env python3
"""MAP  onepart (Right first time, step 1, limit 1: the ONE backup check on the cast sheet; 4 Dec).
The tools now draw a part as one (body.Pen.part, the solid haircut hair3d, the arm joined by limbs.hand_body, prints
kept off the collar by people_parts.on_layer). This is their backup, run on every new film's cast (castsheet build
and the handover): each person drawn in five turns (front, three-quarter, side, back three-quarter, back) with
owners.record, so every dot knows the shape or piece that painted it, and two faults are measured:

    LINE INSIDE   a shape's own outline with that same colour on BOTH sides of it, inside the hair (any shape in
                  the head of the hair's colour, or drawn by a hair tool): Sam's "two competing drawing areas" in
                  Huw's side hair, the hair top over its fall. A thin shape (a strand, Lucia's loose curls by the
                  face: under STRAND dots across) is detail drawn on purpose and not counted. Only the hair: a same-colour line elsewhere is nearly
                  always a real edge (one leg over the other, a shoe over a shoe, a jacket's two fronts, an ear on the
                  face, the chin over the neck; measured over every cast, 4 Dec: one maker draws several real parts),
                  and the parts that are one elsewhere are drawn as one by their tools (body.Pen.part: no inner line
                  can be drawn; the arm, limbs.hand_body).
    NO LINE       two filled shapes (or pieces) with their own outlines, from different parts, whose own colours
                  touch dot to dot with no line between them; or a body's shape drawn without an outline lying on
                  skin or hair: a colour outside its outline (the collar bleed, a sliver of shirt white beside the
                  flap). An unlined shape on cloth is a print or pattern (camouflage, knitted flowers), and a darker
                  shade of the skin it lies on is a tone (a crease at the nape): neither is counted. Tones inside one part (the hair's
                  light and strands, the face's brows and lips) are one maker's and never counted; prints laid on
                  cloth (people_parts.on_layer) are kept off the collar by their own tool and not counted here; nor is
                  a meeting where a line could not be seen (cloth as dark as the ink: Huang's black T-shirt).

A fault is a run at least RUN dots long (about three line widths at the cast sheet's size); one line each, with where
it is and the two makers. NOT SEEN (honest gap): a piece that is the wrong shape but cleanly drawn (the grey box at
the neck was a piece made for an older body: inked all round, so neither fault): that stays the cast sheet's look.

    python3 source/onepart.py check FILM [WHO ...]      the faults, one line each (exit 1 on any)
    python3 source/onepart.py show FILM WHO YAW OUT.png  the drawing and the fault dots marked (magenta)
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
YAWS = ((0, 'front'), (45, 'three-quarter'), (90, 'side'), (135, 'back three-quarter'), (180, 'back'))
RUN = 15            # dots in a run before it counts (cast sheet size: lines about 4-5 dots wide)
SAME = 6            # one colour: within this (sum of the three channels)
SEEN = 40           # a line is seen on its fill when they differ by this much
MEET = 60           # two colours that touch differ by more than this
HAIR = 40           # a fill within this of the hair colour is hair
STRAND = 18         # a hair shape thinner than this (dots) is a strand or loose curl, drawn on purpose


def drawn(sp, yaw, PP):
    """One person at `yaw` on the cast sheet's tile (castsheet.draw's placing), recorded: (RGB array, owner, ops)."""
    from PIL import Image
    import castsheet
    import owners
    B, V = PP.B, PP.V
    tile = Image.new('RGBA', (1080, 1920), castsheet.BG + (255,))
    s = 0.5 * sp['height'] / 1.75
    with owners.record(tile) as rec:
        V.person(tile, B.Cam(2.0, 540, 470), 540, 840 - 928 * s, s, dict(sp), 0.0, yaw)
    return np.asarray(tile.convert('RGB')).astype(int), rec.owner, rec.ops


INK = (24, 20, 22)     # body.INK, the house ink
HEAD = ('kit_head', 'head_view', 'house_head', 'turned_head')


def _in_head(op):
    return any(f.split('.')[-1] in HEAD or f.startswith('turnhead.') or f.startswith('faces.') for f in op['by'])


def _maker(op):
    return op['by'][0] if op else ''


def _is_hair(op, hair_c):
    if not op or any('wig' in f for f in op['by']):   # a barrister's wig: separate rolls, each inked (a choice)
        return False
    if any('hair' in f.split('.')[-1] or '_cut' in f.split('.')[-1] or f.startswith('hair3d.') for f in op['by']):
        return True
    return (op['kind'] == 'fill' and hair_c is not None and _in_head(op)
            and np.abs(np.array(op['col']) - hair_c).sum() <= HAIR)


def _family(op, hair_c, i=0):
    """Which part an op belongs to, for NO LINE: the hair; the face (its details are tones on one part); on the
    body every shape is its own (one maker draws several parts: the skin of a neck opening and the shirt round it)."""
    if _is_hair(op, hair_c):
        return 'hair'
    if _in_head(op):
        return 'face'
    return f'{_maker(op)}#{i}'


def _own_colours(a, o, ops):
    """Each op's own colour (a filled shape: its fill; a piece: the most common colour of its inside, never its own
    line), and which dots show it."""
    from scipy import ndimage as nd
    main = np.full((len(ops), 3), -999)
    for i, op in enumerate(ops):
        if op and op['kind'] == 'fill':
            main[i] = op['col']
        elif op and op['kind'] == 'piece':
            px = a[nd.binary_erosion(o == i, iterations=5)]
            if len(px):
                u, c = np.unique(px, axis=0, return_counts=True)
                main[i] = u[c.argmax()]
    own = np.zeros(o.shape, bool)
    v = o > 0
    own[v] = np.abs(a[v] - main[o[v]]).sum(-1) <= 24
    return main, own


def _runs(bad, o, ops, describe):
    from scipy import ndimage as nd
    lab, n = nd.label(nd.binary_dilation(bad, iterations=2))
    out = []
    for i in range(1, n + 1):
        f = (lab == i) & bad
        if f.sum() >= RUN:
            ys, xs = np.nonzero(f)
            out.append((int(f.sum()), int(xs.mean()), int(ys.mean()), describe(f)))
    return out


def _shade(c, under):
    """c is a darker shade of `under` (every channel the same share of it, 0.5-0.97): a tone drawn on purpose (the
    crease at Blair's nape), not a colour showing where it should not."""
    k = (c + 1.0) / (under + 1.0)
    return (k.max(-1) - k.min(-1) < 0.06) & (k.max(-1) < 0.97) & (k.min(-1) > 0.5)


def no_line(a, o, ops, hair_c=None, skin=None):
    """Own colours of two parts touching with no line: [(dots, x, y, what)]. Counted: two shapes (or pieces) that
    each have their own outline; or a body's unlined shape on skin or hair (white showing on the neck). Not counted:
    an unlined shape on cloth (a print or pattern: camouflage, knitted flowers, a badge)."""
    outlined = np.zeros(len(ops), bool)
    loose = np.zeros(len(ops), bool)            # a body's shape drawn without its own outline
    for i, op in enumerate(ops):
        if not op:
            continue
        if op['kind'] == 'piece' and not any(f.endswith('.on_layer') or f == 'ink.soft' for f in op['by']):
            outlined[i] = True
        if op['kind'] == 'fill' and op.get('lined'):
            outlined[i] = True
        if op['kind'] == 'stroke' and op.get('fill'):
            outlined[op['fill']] = True
    for i, op in enumerate(ops):
        if op and op['kind'] == 'fill' and not outlined[i] and not _in_head(op):   # the face's details are
            loose[i] = True                                                         # unlined on purpose
    bare = np.array([bool(op) and (_is_hair(op, hair_c) or (op['kind'] == 'fill' and skin is not None
                     and np.abs(np.array(op['col']) - skin).sum() <= SAME * 2)) for op in ops])
    seen = np.abs(a - np.array(INK)).sum(-1) > SEEN     # a line would show here (not on cloth as dark as the ink)
    fam = np.array([''] + [_family(op, hair_c, i) for i, op in enumerate(ops[1:], 1)], object)
    main, own = _own_colours(a, o, ops)
    bad = np.zeros(o.shape, bool)
    for ax in (0, 1):
        sl0 = (slice(None, -1), slice(None)) if ax == 0 else (slice(None), slice(None, -1))
        sl1 = (slice(1, None), slice(None)) if ax == 0 else (slice(None), slice(1, None))
        p, q = o[sl0], o[sl1]
        P, Q = np.maximum(p, 0), np.maximum(q, 0)
        pair = (outlined[P] & outlined[Q]) | (loose[P] & bare[Q] & ~_shade(main[P], main[Q]))
        pair |= loose[Q] & bare[P] & ~_shade(main[Q], main[P])
        m = ((p > 0) & (q > 0) & (p != q) & pair & (fam[P] != fam[Q]) & own[sl0] & own[sl1]
             & (np.abs(a[sl0] - a[sl1]).sum(-1) > MEET) & seen[sl0] & seen[sl1])
        bad[sl0] |= m

    def what(f):
        ids = set(o[f].tolist())
        return ' and '.join(sorted({fam[i].split('#')[0] for i in ids if i > 0})) or '?'
    return _runs(bad, o, ops, what), bad


def line_inside(a, o, ops, hair_c=None):
    """A shape's own outline with its own colour on both sides, inside one part: [(dots, x, y, what)]."""
    from scipy import ndimage as nd
    H, W = o.shape
    bad = np.zeros(o.shape, bool)
    hair = np.array([_is_hair(op, hair_c) for op in ops])
    maker = np.array([_maker(op) for op in ops], object)
    d = 5                                   # past the line (lines about 4-5 dots wide here)
    for s, op in enumerate(ops):
        if not op or op['kind'] != 'stroke' or not op.get('fill'):
            continue
        F = op['fill']
        if not hair[F]:
            continue
        C = np.array(ops[F]['col'])
        if np.abs(C - np.array(op['col'])).sum() < SEEN:       # a line the colour of its fill is not seen
            continue
        ys, xs = np.nonzero(o == -s)
        if not len(ys):
            continue
        whole = (o == F) | (o == -s)                       # the shape as drawn: fill and its own line
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        if 2 * nd.distance_transform_edt(whole[y0:y1, x0:x1]).max() < STRAND:
            continue                                       # a strand or loose curl: detail drawn on purpose
        hit = np.zeros(len(ys), bool)
        for dy, dx in ((0, d), (d, 0), (d, d), (d, -d)):
            y1, x1, y2, x2 = ys + dy, xs + dx, ys - dy, xs - dx
            ok = (y1 < H) & (y2 >= 0) & (x1 >= 0) & (x1 < W) & (x2 >= 0) & (x2 < W)
            y1, y2 = np.clip(y1, 0, H - 1), np.clip(y2, 0, H - 1)
            x1, x2 = np.clip(x1, 0, W - 1), np.clip(x2, 0, W - 1)
            u, v = o[y1, x1], o[y2, x2]
            same = (u > 0) & (v > 0) & (np.abs(a[y1, x1] - C).sum(-1) <= SAME) & (np.abs(a[y2, x2] - C).sum(-1) <= SAME)
            U, V = np.maximum(u, 0), np.maximum(v, 0)
            one = hair[F] & hair[U] & hair[V]
            hit |= ok & same & one
        bad[ys[hit], xs[hit]] = True

    def what(f):
        ids = sorted(set((-o[f]).tolist()))
        return ' and '.join(sorted({maker[i] for i in ids if i > 0}))
    return _runs(bad, o, ops, what), bad


def faults_of(a, o, ops, sp, where=''):
    hc = np.array(sp['hair_c']) if sp.get('hair_c') is not None else None
    sk = np.array(sp['skin'][:3]) if sp.get('skin') is not None else None
    out = []
    for n, x, y, what in line_inside(a, o, ops, hc)[0]:
        out.append(f'ONE PART {where}: a line inside one part ({what}), {n} dots at ({x}, {y})')
    for n, x, y, what in no_line(a, o, ops, hc, sk)[0]:
        out.append(f'ONE PART {where}: two colours touch with no line between ({what}), {n} dots at ({x}, {y})')
    return out


def part_faults(film, who=None, cast=None):
    """Every person of a new film's cast in five turns: the two faults above, one line each. Films made before the
    one-part tools (people.BEFORE_ONE_LINE) keep their drawing and are not asked."""
    import people
    import castsheet
    if film in people.BEFORE_ONE_LINE:
        return []
    PP = None
    if cast is None:
        cast, PP = castsheet._setup(film, who)
    if PP is None:
        import people_parts as PP
    out = []
    for w, sp in cast.items():
        for yaw, name in YAWS:
            a, o, ops = drawn(sp, yaw, PP)
            out += faults_of(a, o, ops, sp, f'{w} {name}')
    return out


def show(film, who, yaw, out):
    from PIL import Image
    import castsheet
    cast, PP = castsheet._setup(film, [who])
    sp = cast[who]
    a, o, ops = drawn(sp, int(yaw), PP)
    hc = np.array(sp['hair_c']) if sp.get('hair_c') is not None else None
    v = a.copy()
    v[line_inside(a, o, ops, hc)[1]] = (255, 0, 255)
    v[no_line(a, o, ops, hc, np.array(sp['skin'][:3]) if sp.get('skin') is not None else None)[1]] = (255, 0, 255)
    x0, y0, x1, y1 = castsheet.box(a.astype(np.uint8))
    Image.fromarray(np.concatenate([a, v], 1)[y0:y1].astype(np.uint8)).save(out)
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['check']:
        fs = part_faults(a[1], a[2:] or None)
        print('\n'.join(fs) or 'one part: no line inside a part, no colour touching another without its line')
        sys.exit(1 if fs else 0)
    elif a[:1] == ['show']:
        print(show(*a[1:5]))
    else:
        print(__doc__)
