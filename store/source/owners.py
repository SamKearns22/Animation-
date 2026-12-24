#!/usr/bin/env python3
"""MAP  owners (Right first time, step 1, limit 1, the backup check; 4 Dec). Every dot knows what painted it.

While `with owners.record(picture) as rec:` is open, every drawing call on any picture (PIL's ImageDraw: polygon,
line, ellipse, rectangle...) is played again on an OWNER MAP the same size, one number per dot: the shape that last
painted it (a positive number: a filled shape; negative: a line), and every picture laid on another (paste,
alpha_composite) carries its own owner map with it. A dot a picture paints that was never drawn by a recorded call
(a solid haircut, a masked arm, a print laid from its own layer) gets ONE owner for that whole laying-on: a PIECE,
named after the code that laid it (hair3d.draw, limbs.arm, ...). So afterwards the map says, for every dot, which
shape or piece it belongs to, the same idea as bench_draw.ink (the 3D seated body: ink only where parts meet).
Used by castsheet.part_faults (the one backup check); nothing in a film imports it.

    rec.owner        the owner map (numpy int array) of the picture given to record(), after the block closes
    rec.ops          one entry per owner number: dict(kind='fill'|'stroke'|'piece', col=(r, g, b) or None,
                     lined=True when a filled shape was drawn with its own outline, by=the code that drew it (module.function,
                     innermost first, a pen's own poly/line skipped, then its callers),
                     fill=the filled shape a line outlines (strokes that are a shape's outline))
Body pens (body.Pen.poly draws its fill, then its outline as a separate line) are tied up here too: the outline line
of a poly records which fill it outlines, so a check can tell "this shape's own outline" from a detail stroke.
"""
import contextlib
import os
import sys
import traceback
import weakref

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

_D = ImageDraw.ImageDraw
_DRAWS = ('polygon', 'line', 'ellipse', 'rectangle', 'chord', 'pieslice', 'arc', 'rounded_rectangle')
_ON = [None]


def _by(skip=3):
    """The code that drew: 'module.function' of the first frame outside this file, PIL and the pens' own helpers
    (HELPERS: a pen's poly, ell and line), and the chain of callers above it (the `chain` of an op)."""
    out = []
    for f in reversed(traceback.extract_stack()[:-skip]):
        base = os.path.basename(f.filename)
        if base in ('owners.py', 'contextlib.py') or 'PIL' in f.filename:
            continue
        n = f"{base[:-3]}.{f.name}"
        if not out and f.name in HELPERS:
            continue
        out.append(n)
        if len(out) == 14:
            break
    return tuple(out) or ('?',)


def _closes(line, poly):
    try:
        L, P = list(line), list(poly)
        return len(L) == len(P) + 1 and all(tuple(a) == tuple(b) for a, b in zip(L, P + P[:1]))
    except TypeError:
        return False


HELPERS = ('poly', 'ell', 'line', 'pline', 'ink_edge', 'polygon', 'tube_line')   # a pen's own methods (any pen)


def _rgb(c):
    if c is None or isinstance(c, str):
        return None
    if isinstance(c, (int, float)):
        return (int(c),) * 3
    return tuple(int(v) for v in c[:3])


class Rec:
    def __init__(self):
        self.maps = {}
        self.ops = [None]
        self.owner = None
        self.pending_outline = None       # body.Pen.poly: the fill its next line outlines

    def find(self, im):
        t = self.maps.get(id(im))
        return t if t is not None and t[0]() is im else None

    def get(self, im):
        t = self.find(im)
        if t is None:
            o = Image.new('I', im.size, 0)
            d = _D.__new__(_D)
            _ORIG['__init__'](d, o)
            k = id(im)
            t = self.maps[k] = (weakref.ref(im, lambda _w, k=k, m=self.maps: m.pop(k, None)), o, d)
        return t

    def add(self, **op):
        self.ops.append(op)
        return len(self.ops) - 1


_ORIG = {}


def _init(self, im, mode=None):
    _ORIG['__init__'](self, im, mode)
    self._owner_of = weakref.ref(im)


def _wrap(name):
    f = _ORIG[name]
    import inspect
    params = list(inspect.signature(f).parameters)[2:]

    def g(self, xy, *a, **k):
        r = _ON[0]
        ref = getattr(self, '_owner_of', None)
        tgt = ref() if ref is not None else None
        if r is not None and tgt is not None:
            kk = dict(zip(params, a))
            kk.update(k)
            _, o, d = r.get(tgt)
            fill, outline = _rgb(kk.get('fill')), _rgb(kk.get('outline'))
            width = kk.get('width', 1) or 1
            by = _by()
            if name in ('line', 'arc'):
                if fill is not None:
                    pend = r.pending_outline       # body.Pen.poly's outline: the same points closed, right after
                    of = pend[0] if pend and _closes(xy, pend[1]) else None
                    i = r.add(kind='stroke', col=fill, by=by, fill=of)
                    kw = {x: v for x, v in kk.items() if x in ('joint', 'start', 'end')}
                    f(d, xy, fill=-i, width=width, **kw)
                r.pending_outline = None
            else:
                kw = {x: v for x, v in kk.items() if x in ('start', 'end', 'radius')}
                i = None
                if fill is not None:
                    i = r.add(kind='fill', col=fill, by=by, lined=outline is not None)
                    f(d, xy, fill=i, **kw)
                if outline is not None:
                    j = r.add(kind='stroke', col=outline, by=by, fill=i)
                    f(d, xy, outline=-j, width=width, **kw)
                r.pending_outline = (i, xy) if name == 'polygon' and outline is None and i else None
        return f(self, xy, *a, **k)
    return g


def _alpha(src, mask):
    m = mask if mask is not None else (src if src.mode in ('RGBA', 'LA') else None)
    if m is None:
        return np.ones(src.size[::-1], bool)
    if m.mode in ('RGBA', 'LA'):
        return np.asarray(m.getchannel('A')) > 127
    return np.asarray(m.convert('L')) > 127


def _transfer(dst, src, box, mask):
    r = _ON[0]
    if r is None or not isinstance(src, Image.Image):
        return
    so = r.find(src)
    if so is None and r.find(dst) is None:
        return
    _, od, _ = r.get(dst)
    x, y = (box or (0, 0))[:2]
    w, h = src.size
    A = np.asarray(od).copy()
    H, W = A.shape
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    sl = (slice(y0 - y, y1 - y), slice(x0 - x, x1 - x))
    m = _alpha(src, mask)[sl]
    S = np.asarray(src.convert('RGB'))[sl].astype(int)
    Dd = np.asarray(dst.convert('RGB'))[y0:y1, x0:x1].astype(int)
    changed = np.abs(S - Dd).sum(-1) > 3
    sub = A[y0:y1, x0:x1]
    sv = np.asarray(so[1])[sl] if so is not None else np.zeros(m.shape, np.int32)
    take = m & (sv != 0)
    sub[take] = sv[take]
    piece = m & (sv == 0) & changed            # dots this laying-on painted that no recorded call drew
    if piece.any():
        i = r.add(kind='piece', col=None, by=_by(4), lined=True)
        sub[piece] = i
    od.paste(Image.fromarray(A))


def _paste(self, im, box=None, mask=None):
    if isinstance(im, Image.Image) and _ON[0] is not None:
        _transfer(self, im, box if box is not None and len(box) >= 2 else None, mask)
    return _ORIG['paste'](self, im, box, mask)


def _composite(self, im, dest=(0, 0), source=(0, 0)):
    if _ON[0] is not None:
        _transfer(self, im, dest, None)
    return _ORIG['alpha_composite'](self, im, dest, source)


def _edge(self, m, width, line=None):
    import body as B
    _ORIG['ink_edge'](self, m, width, line if line is not None else B.INK)
    r = _ON[0]
    if r is not None:
        from scipy import ndimage
        r_out, r_in = max(1, width // 2), max(0, (width - 1) // 2)
        band = ndimage.binary_dilation(m, iterations=r_out) & ~(ndimage.binary_erosion(m, iterations=r_in) if r_in
                                                                  else m)
        _, o, _ = r.get(self.img)
        i = r.add(kind='stroke', col=_rgb(line) or (0, 0, 0), by='body.Pen.part', fill=None)
        A = np.asarray(o).copy()
        A[band] = -i
        o.paste(Image.fromarray(A))


@contextlib.contextmanager
def record(picture):
    """Every dot of `picture` (and of every picture laid on it) remembers what painted it; see the MAP."""
    import body as B
    if _ON[0] is not None:
        raise RuntimeError('owners.record is already open')
    if not _ORIG:
        _ORIG.update({n: getattr(_D, n) for n in _DRAWS}, __init__=_D.__init__, paste=Image.Image.paste,
                     alpha_composite=Image.Image.alpha_composite, ink_edge=B.Pen.ink_edge)
    r = Rec()
    r.get(picture)
    old_d = {n: getattr(_D, n) for n in _DRAWS}
    old = (_D.__init__, Image.Image.paste, Image.Image.alpha_composite, B.Pen.ink_edge)
    for n in _DRAWS:
        setattr(_D, n, _wrap(n))
    _D.__init__ = _init
    Image.Image.paste, Image.Image.alpha_composite, B.Pen.ink_edge = _paste, _composite, _edge
    _ON[0] = r
    try:
        yield r
    finally:
        _ON[0] = None
        r.owner = np.asarray(r.find(picture)[1]).astype(np.int64)
        for n, f in old_d.items():
            setattr(_D, n, f)
        _D.__init__, Image.Image.paste, Image.Image.alpha_composite, B.Pen.ink_edge = old
        r.maps = {}
