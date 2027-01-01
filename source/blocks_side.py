"""MAP  blocks_side: a head seen from the SIDE as a true flat 2D drawing (Sam, 24 Dec, House of Commons: "I swear he's also a 3D model ... The neck and collar and face shape don't
seem to match our usual kits"). Until then a side view was the traced head wrapped round a solid and turned: a wedge of a jaw, a slab of a neck, glasses hanging off the face.

The pattern is the side-on aide of Vetoed, which Sam passed: a plain face, a level jaw, the neck straight down under the ear. Everything is drawn from the same traced shapes as the front
(references/faces/NAME/trace.py; blocks_folk for invented people): the profile line, the hair's own side outline, ear height, brow, lips, glasses, beard, colours. Nothing is turned.

  can(F) ........ '' when this head can be drawn here, else what stops it in plain words (wool over the face, pieces worn on a film's own head): blocks_flat then keeps the old way and says so
  Draw(F, g, roll, ex, scale, line, snap, lean, foot) .... run() -> RGBA picture; N (which piece each dot is, blocks_face's numbers) and box, as blocks_flat._head reads them
                 g: +1 faces right, -1 left; roll: the head's tilt, lean: the shoulders' (degrees, clockwise); foot: where the neck ends, head units; ex: blocks_face's face words
  FLAT .......... a trace may set P['side'] = dict(...) over these numbers for one person's own profile

Head units: 100 between the eyes, z ahead (towards the nose), y down, 0,0 between the eyes; the head hangs on the pivot (z -90, y 130).
"""
import math

import cv2
import numpy as np

import blocks_face as BF
import rustic

FLAT = dict(deep=.86,          # how far the back of the head stands out, beside the old solid's
            chin=44,           # the chin's front
            under=-26,         # how far back the level underside of the jaw runs
            corner=(-80, 58),  # the jaw's corner: z, and its height above the chin
            neck=.84,          # how thick the neck is from the side beside this person's own neck from the front (Sam, 24 Dec: "100% happy with our head/neck proportions?": one width for all was a third too thin on men)
            ear=.80)           # the ear's size beside the front view's
SUPER = 3
_said = set()


def can(F):
    P = F.P
    if any(not getattr(f, 'flat', 0) for f in P.get('worn', ())):        # (one marked flat needs nothing here: the side drawing has it already, as Kim's shaved sides, a piece of hair with its own colour `c`)
        return 'a piece worn on this head by its film'
    return ''


def ss(x, a, b):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


class Draw:
    def __init__(self, F, g, roll, ex, scale, line, snap=(0., 0.), lean=0., foot=(-90., 250.)):
        self.F, self.P, self.g, self.roll, self.lean, self.scale = F, F.P, g, roll, lean, scale
        self.o = {**FLAT, **F.P.get('side', {})}
        if not isinstance(self.o['neck'], tuple):
            n = F.P['neck']; hw = self.o['neck'] * n['w'] * (1 + n.get('flare', .12)); self.o['neck'] = (-108 + hw, -108 - hw)
        self.ex = dict(ex)
        k = 1 - min(1, sum(abs(v) for n, v in ex.items() if n in ('brow', 'frown', 'worry', 'browL', 'browR', 'smile') and not isinstance(v, tuple)))
        for n, v in F.P.get('rest', {}).items():                     # their own resting look, as from the front
            if n not in ex and n != 'look':
                self.ex[n] = v * k if n != 'lids' else 1 + (v - 1) * k
        self.say, self.big, self.damp = BF.said_as(self.ex)           # a flat cut-out mouth, as from the front; the jaw stays where it is
        self.y1, self.my = F.y1, F.P['mouth_y']
        self.j = self.ex.get('jaw', 0) * F.P.get('jaw_drop', 30) * 1.1
        self.sup = SUPER if scale <= 2.75 else 2 if scale <= 4.5 else 1      # a big head is on a fine page already: three times finer again took 5 GB and a quarter of a minute (25 Dec)
        self.lw = line
        self._profile()
        self.foot = foot
        self._shapes()
        q = np.vstack([self.to(p, h) for p, h in self.outline]); m = 8 + 3 * line / scale + (52 if F.knit else 0)
        lo, hi = q.min(0) - m, q.max(0) + m
        a = [-(np.ceil(-lo[0] * scale) + snap[0] % 1) / scale, 130 - (np.ceil((130 - lo[1]) * scale) + snap[1] % 1) / scale]
        self.box = (a[0], a[1], a[0] + np.ceil((hi[0] - a[0]) * scale) / scale, a[1] + np.ceil((hi[1] - a[1]) * scale) / scale)
        self.w, self.h = int(round((self.box[2] - self.box[0]) * scale)), int(round((self.box[3] - self.box[1]) * scale))

    # ------------------------------------------------------------------------------------------ from head units to the picture
    def to(self, p, hang=False):
        """z, y of the side view -> x, y about the pivot, tilted. hang: hair below the chin lies along the shoulders, not the head."""
        p = np.asarray(p, float)
        X, Y = self.g * (p[:, 0] + 90), p[:, 1] - 130

        def rot(a):
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
            return np.stack([X * c - Y * s, X * s + Y * c + 130], 1)
        T = rot(self.roll)
        if hang:
            w = ss(p[:, 1], 40, self.y1 + 110)[:, None]
            T = T * (1 - w) + rot(self.lean) * w
        return T

    def dots(self, p, hang=False):
        return (self.to(p, hang) - [self.box[0], self.box[1]]) * self.scale * self.sup

    def mask(self, p, hang=False):
        m = np.zeros((self.h * self.sup, self.w * self.sup), np.uint8)
        cv2.fillPoly(m, [np.round(self.dots(p, hang) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
        return m

    def paint(self, m, c, a=1.):
        x, y, w_, h_ = cv2.boundingRect(m)                             # only where the piece is
        if not w_:
            return
        at = np.s_[y:y + h_, x:x + w_]; r = self.im[at]
        w = (m[at].astype(np.float32) / 255 * a)[..., None]
        r[..., :3] += (np.array(c, np.float32) - r[..., :3]) * w
        np.maximum(r[..., 3:], w * 255, out=r[..., 3:])

    def ink(self, p, w=1., c=BF.INK, clip=None, hang=False, closed=False):
        """One even pen line; w beside the outline's own weight."""
        m = np.zeros((self.h * self.sup, self.w * self.sup), np.uint8)
        cv2.polylines(m, [np.round(self.dots(p, hang) * 16).astype(np.int32)], closed, 255, max(1, int(round(self.lw * self.sup * w))), cv2.LINE_AA, 4)
        self.paint(m if clip is None else np.minimum(m, clip), c)

    def round(self, m, w=1.):
        """The ink round a piece."""
        cs, _ = cv2.findContours((m > 127).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        q = np.zeros_like(m)
        cv2.drawContours(q, [c for c in cs if len(c) > 12], -1, 255, max(1, int(round(self.lw * self.sup * w))), cv2.LINE_AA)
        self.paint(q, BF.INK)

    # ------------------------------------------------------------------------------------------ the shapes
    def back(self, z, y=None):
        """The back of the head, drawn in a little: the solid's was too deep."""
        z = np.asarray(z, float)
        q = np.where(z < -100, -100 + (z + 100) * self.o['deep'], z)
        if y is not None:                                             # and it runs down into the nape: short hair ends on the neck, never beyond it
            w = .80 * ss(y, -20, 88); n = self.o['neck'][1] - 3
            q = np.where(q < n, n + (q - n) * (1 - w), q) + 32 * ss(y, 5, 50) * ss(z, -215, -172) * (1 - ss(z, -140, -122))      # its foot runs level from the nape to the ear, not to a point
        return q

    def _profile(self):
        """The face's front line from crown to chin, and the plain level jaw under it."""
        P, y1, my = self.P, self.y1, self.my
        pf = [(y, z) for y, z in P['profile'] if y < y1 - 32 and not my + 14 < y < y1 - 32]
        b = [z for y, z in pf if -70 < y < -10]                        # one plain line from the forehead to the nose: no ridge of a brow
        pf = [(y, z - .5 * (z - min(b)) if -70 < y < -20 else z + 3 if -20 <= y < 0 else z) for y, z in pf] if b else pf
        c = self.o['chin']
        self.fz = lambda y, a=np.array(pf + [(my + 22, c - 2), (y1 - 24, c), (y1 - 12, c - 2), (y1, c - 16)]): np.interp(y, a[:, 0], a[:, 1])
        self.crown = pf[0]
        lipz = float(self.fz(my - 6)); eyez = float(self.fz(-14.))     # the face without its nose: a beard's edge and the lines of a cheek are placed from this, or they jump in and out with the nose
        self.fl = lambda y: np.where((np.asarray(y, float) > -14) & (np.asarray(y, float) < my - 6), np.interp(y, [-14, my - 6], [eyez, lipz]), self.fz(y))
        long_ = any(max(q[1] for q in h['side']) > 125 and not h.get('behind') for h in P.get('hair', [])) and self._ear_h() < 45
        up = [(z, y) for y, z in pf]
        cz, ch = self.o['corner']; nb = self.o['neck'][1]
        w = lambda y: .80 * ss(y, -20, 88)
        bk = [(float(self.back(z)), y) for y, z in P['back'] if pf[0][0] + 10 < y < 95]
        bk = [(z + (nb - 2 - z) * float(w(y)) if z < nb else z, y) for z, y in bk]
        # nape, skull, crown, face and chin in one stroke, so nothing meets at a corner
        self.over = BF.smooth([(nb, 150), (nb - 1, 112)] + bk[::-1] + up + [(c - 2, my + 22), (c, y1 - 24), (c - 5, y1 - 9), (c - 20, y1)], 320)
        self.under = BF.smooth([(c - 20, y1), (self.o['under'], y1 - 5), (cz + 26, y1 - ch * .52), (cz, y1 - ch)] + ([(cz - 26, y1 - ch - 30), (cz - 46, 40)] if long_ else [(cz - 12, y1 - ch - 34), (cz - 16, 40)]), 60)      # (under long hair the jaw runs on up to the hidden ear: no slit of neck between beard and hair)
        self.face = np.vstack([self.over[np.argmin(np.abs(self.over[:, 0] + 85) + 1e3 * (self.over[:, 1] > 0)):], self.under])

    def _ear_h(self):
        """How tall the ear is from the side; 0 when none was traced."""
        ys = [y for _, y in self.P['ear']['shape']] if 'ear' in self.P else [0]
        return (max(ys) - min(ys)) * self.o['ear']

    def low(self, p):
        """The jaw drops: what is under the mouth goes down and a little back, the jaw's corner stays."""
        p = np.array(p, float)
        if self.j:
            w = ss(p[:, 1], self.my - 1, self.my + 3) * ss(p[:, 0], self.o['corner'][0] + 4, 6)
            p = p + np.stack([-.22 * self.j * w, self.j * w], 1)
        return p

    def at(self, x, y):
        """Where a mark of the front view lies from the side: x out from the middle of the face -> z."""
        return self.fl(np.asarray(y, float)) - np.interp(np.abs(x), [0, 14, 50, 100, 128], [0, 3, 27, 92, 146])

    def _shapes(self):
        P, F, o = self.P, self.F, self.o
        self.skull = np.vstack([self.low(self.over), self.low(self.under), [(-96, 40), (-104, 90), (-124, 146)]])
        self.hair, self.tail = [], []
        for h in P.get('hair', []):
            a = np.asarray(BF.smooth(h.get('outer', h['front']), 200, True)); q = BF.smooth(h['side'], 200, True)
            y0, y1 = q[:, 1].min(), q[:, 1].max()
            long_ = y1 > 125 or h.get('behind')
            fit = lambda p, l=long_, u=[y0, -100, 50, y1], v=[a[:, 1].min(), -100, 50, a[:, 1].max()]: np.stack([self.back(np.asarray(p, float)[:, 0], None if l else np.asarray(p, float)[:, 1]), np.interp(np.asarray(p, float)[:, 1], u, v)], 1)
            (self.tail if h.get('behind') else self.hair).append((h, fit(q), fit))
        nf, nb = o['neck']
        f = np.asarray(self.foot, float)                              # its foot is given about the pivot, in the picture: taken back into the head's own frame
        c, s = math.cos(math.radians(self.roll)), math.sin(math.radians(self.roll))
        x, y = f[0], f[1] - 130
        fz, fy = self.g * (x * c + y * s) - 90, -x * s + y * c + 130
        d = math.radians(self.lean - self.roll) * self.g; hw = (nf - nb) / 2 * 1.02
        u = np.array([math.cos(d), math.sin(d)]) * hw
        ff, fb = np.array([fz, fy]) + u, np.array([fz, fy]) - u
        dn = np.array([-math.sin(d), math.cos(d)])
        bez = lambda a, m, n, b, t=np.linspace(0, 1, 24)[:, None]: (1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * m + 3 * (1 - t) * t * t * n + t ** 3 * b
        top, nape = np.array([nf, self.y1 - 34.]), np.array([nb, 112.])
        self.neck = np.vstack([bez(top, top + [0, 40], ff - dn * 40, ff), bez(nape, nape + [0, 40], fb - dn * 40, fb)[::-1], [(nb + 8, 60), (nb + 30, 40), (self.o['corner'][0] + 8, 40), (nf - 10, 90)]])
        if rustic.ON[0]:                                               # scissor snips, as on the head from the front
            self.skull, self.face = rustic.cut(self.skull), rustic.cut(self.face)
            self.hair, self.tail = ([(h, rustic.cut(q), fit) for h, q, fit in H] for H in (self.hair, self.tail))
        self.outline = [(self.skull, False), (self.neck, False)] + [(q, True) for _, q, _ in self.hair + self.tail]
        if 'glasses' in P:
            self.outline.append((np.array([(66., 0.)]), False))
        if 'beard' in P:
            self.outline.append((self.low(np.array([(self.o['chin'] + 2 * P['beard'].get('thick', 6), self.y1 + (40. if P['beard'].get('kind') != 'long' else 100.))])), False))

    # ------------------------------------------------------------------------------------------ the drawing, back to front
    def run(self):
        self.P = __import__('blocks_beard').lips(self.P); self.bm = None      # bm: a beard drawn as hair, once there is one
        P, c, ex = self.P, self.P['col'], self.ex
        self.im = np.zeros((self.h * self.sup, self.w * self.sup, 4), np.float32); self.im[..., :3] = BF.INK
        N = np.zeros(self.im.shape[:2], np.uint8)
        if self.F.knit:
            return self._knit(N)
        bald = not self.hair

        def piece(m, col, k, w=1.):
            self.paint(m, col); self.round(m, w); N[cv2.dilate(m, np.ones((int(self.lw * self.sup * w) | 1,) * 2, np.uint8)) > 90] = k
        for h, q, _ in self.tail:
            piece(self.mask(q, True), h.get('c', c['hair']), BF.HAIR)
        nk, sk = self.mask(self.neck), self.mask(self.skull)
        nk = np.where(np.arange(nk.shape[0])[:, None] < nk.shape[0] - 3, nk, 0).astype(np.uint8)
        self.paint(nk, c['skin'] if bald else c['shade']); N[nk > 127] = BF.NECK
        self.ink(self.neck[:24], 1.); self.ink(self.neck[24:49], 1.)      # (up under short hair: it stopped short of it, and left the nape open; Sam's Y, 24 Dec)
        if not bald:                                                  # under the hair the back of the head is not drawn: the neck there is one colour
            sk = np.minimum(sk, 255 - self.mask([(-400, 58), (self.o['corner'][0] - 13, 58), (self.o['corner'][0] - 13, 400), (-400, 400)]))
        if bald:
            sk = np.minimum(sk, np.maximum(255 - self.mask([(-400, 112), (self.o['corner'][0] - 26, 112), (self.o['corner'][0] - 26, 400), (-400, 400)]), nk))      # a tipped head: the nape bends with the neck, no step where the skull's own edge ran straight on
        self.paint(sk, c['skin'])
        N[sk > 127] = BF.SKIN
        if bald:                                                      # skull and neck are one skin: only the jaw's own line lies between them
            both = np.maximum(nk, sk)
            back = self.mask([(-400, -400), (self.o['neck'][0] - 26, -400), (self.o['neck'][0] - 26, 60), (self.o['corner'][0] - 12, 60), (self.o['corner'][0] - 12, 130), (-140, 190), (-400, 190)])
            self.paint(cv2.erode(np.minimum(both, back), np.ones((3, 3), np.uint8)), c['skin'])
            cs, _ = cv2.findContours((both > 127).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            q = np.zeros_like(both); cv2.drawContours(q, cs, -1, 255, max(1, int(round(self.lw * self.sup))), cv2.LINE_AA)
            self.paint(np.minimum(q, back), BF.INK)
        jaw = self.low(self.face)
        self.ink(jaw, 1.)
        z = np.zeros_like(sk); cv2.polylines(z, [np.round(self.dots(jaw) * 16).astype(np.int32)], False, 255, max(1, int(round(self.lw * self.sup))), cv2.LINE_AA, 4)
        N[z > 60] = BF.SKIN                                           # the jaw's own line goes with the face, over a collar
        self.skin = cv2.erode(sk, np.ones((3, 3), np.uint8))
        self._patches()
        self._beard(sk, N)
        self._marks()
        self._mouth()
        if __import__('blocks_beard').kind(self.P) == 'tache':                                                # a moustache on its own lies over the lip
            __import__('blocks_beard').side_over(self, sk, N)
        self._nose()
        self._eye()
        self._glasses(arm=False)
        for h, q, fit in self.hair:
            m = self.mask(q, True)
            piece(m, h.get('c', c['hair']), BF.HAIR)
            m = cv2.erode(m, np.ones((3, 3), np.uint8))
            by = {}                                                    # hair lines of one colour go down together
            for st in P.get('strands', []):
                if st.get('side'):
                    by.setdefault(tuple(st.get('c', c['strand'])), []).append(np.round(self.dots(fit(BF.smooth(st['p'], 40)), True) * 16).astype(np.int32))
            for col, ps in by.items():
                z = np.zeros_like(m); cv2.polylines(z, ps, False, 255, max(1, int(round(self.lw * self.sup * .62))), cv2.LINE_AA, 4)
                self.paint(np.minimum(z, m), col)
            for st in rustic.pencil(self.F, True) if rustic.ON[0] else []:
                if P['hair'][st['n']] is h:
                    z = np.zeros_like(m); cv2.polylines(z, [np.round(self.dots(fit(BF.smooth(st['p'], 20)), True) * 16).astype(np.int32)], False, 255, max(1, int(round(self.lw * self.sup * .36 * st['w']))), cv2.LINE_AA, 4)
                    self.paint(np.minimum(z, m), st['c'], st['a'])
        self._glasses(arm=True)
        if self.bm is not None:
            __import__('blocks_beard').side_join(self)
        self._ear(N)
        return self._out(N)

    def _out(self, N):
        out = np.clip(self.im, 0, 255)
        a = out[..., 3:] / 255
        rgb = cv2.resize(out[..., :3] * a, (self.w, self.h), interpolation=cv2.INTER_AREA); al = cv2.resize(out[..., 3], (self.w, self.h), interpolation=cv2.INTER_AREA)
        self.N = cv2.resize(N, (self.w, self.h), interpolation=cv2.INTER_NEAREST)
        self.D = np.zeros((self.h, self.w), np.float32)
        return np.dstack([rgb / np.maximum(al[..., None] / 255, 1e-3), al]).clip(0, 255).astype(np.uint8)

    def _knit(self, N):
        """A balaclava: wool over the whole head and neck, one soft line round it, the eyes looking out of the slot."""
        P, c, k = self.P, self.P['col'], self.F.knit
        el = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * max(1, int(round(r * self.scale * self.sup))) + 1,) * 2)
        sk, nk = self.mask(self.skull), self.mask(self.neck)
        nk[-2 * self.sup:] = 0
        px = lambda r: max(1, int(round(r * self.scale * self.sup)))                     # noqa: E731
        grow = lambda q, r: np.clip((r + .5 - cv2.distanceTransform(np.where(q > 127, 0, 255).astype(np.uint8), cv2.DIST_L2, 5)) * 255, 0, 255).astype(np.uint8)       # noqa: E731  by distance: the same round brush, but its size costs nothing (a close shot took over a minute a drawing; Patriots 2, 24 Dec)
        thin = lambda q, r: 255 - grow(255 - q, r)                                          # noqa: E731
        e = px(34) + 2
        w = cv2.copyMakeBorder(grow(np.maximum(sk, nk), px(k['thick'] + 1)), e, e, e, e, cv2.BORDER_REPLICATE)
        w = grow(thin(thin(grow(w, px(34)), px(34)), px(13)), px(13))[e:-e, e:-e]      # it bridges the hollows of the face, and the nose is a soft bump
        a = np.array(k['slot'], float); top, bot = a[:, 1].min() + 3, a[:, 1].max() - 3; b = float(self.at(a[:, 0].max(), 0.)) + 8
        slot = self.mask(np.vstack([[(140, top)], BF.smooth([(20, top), (b + 8, top), (b, top + 12), (b, bot - 12), (b + 8, bot), (20, bot)], 60), [(140, bot)]]))
        self.skin = np.minimum(sk, slot)
        self.paint(self.skin, c['skin']); self.ink(self.face, 1., BF.INK, slot)
        self._eye()
        w = np.where(slot > 127, 0, w).astype(np.uint8)
        self.paint(w, k['c'])
        yy = np.linspace(self.F.y0, self.y1 + 90, 40)
        inner, m = cv2.erode(w, el(2)), np.zeros_like(w)
        for z in np.linspace(-205, 40, 15):                            # its ribs run from the crown down
            u = np.interp(yy, [self.F.y0, self.F.y0 + 50, -20, self.y1 - 20, self.y1 + 40], [.35, .8, 1, .72, .5])
            cv2.polylines(m, [np.round(self.dots(np.stack([-95 + (z + 95) * u, yy], 1)) * 16).astype(np.int32)], False, 255, max(1, int(round(self.lw * self.sup * .55))), cv2.LINE_AA, 4)
        self.paint(np.minimum(m, inner), k['rib'])
        j = self.damp
        if j > .05:
            t = np.linspace(0, 2 * np.pi, 30)
            self.paint(np.minimum(self.mask(np.stack([self.fz(self.my) - 2 + 13 * np.cos(t), self.my + 4 + (3 + 9 * min(1.2, j)) * np.sin(t)], 1)), inner), k.get('damp', (14, 13, 16)))
        self.round(w)
        N[(w > 127) | (self.skin > 127)] = BF.HAIR
        return self._out(N)

    def iris(self, look=(0., 0.)):
        """The middle of the iris, head units (z, y): the eye line starts here."""
        return float(self.fz(-4.)) - 24 - abs(look[0]) * 3, float(self.P['eyes']['L']['iris'][1]) + look[1] * 7

    def _eye(self):
        P, c, ex = self.P, self.P['col'], self.ex
        e = P['eyes']['L']; up, lo = np.asarray(e['up'], float), np.asarray(e['lo'], float)
        ye = float(e['iris'][1]); H = float(lo[:, 1].max() - up[:, 1].min()); W = .55 * abs(up[-1, 0] - up[0, 0])
        zf = float(self.fz(-4.)) - 19; op = max(0., ex.get('lids', 1.) * (1 - ex.get('blink', 0)))
        small = 1.
        if rustic.ON[0]:
            op, small = rustic.calm(op, e['iris'][2], H)
        bot = float(lo[:, 1].max()) - 1; top = bot - H * op; back = (zf - W, float(up[-1, 1]) + 1)
        U = BF.smooth([(zf + 1.5, top + 1.5), (zf - W * .35, top + .5 + .5 * (1 - op)), back], 24); L = BF.smooth([(zf - 1.5, bot), (zf - W * .5, bot + .5), back], 20)
        if op > .1:
            m = np.minimum(self.mask(np.vstack([U, L[::-1]])), self.skin)
            self.paint(m, rustic.WHITE if rustic.ON[0] else c.get('white', (246, 244, 240)))
            gx, gy = ex.get('look', (0, 0)); r = e['iris'][2] * small; t = np.linspace(0, 2 * np.pi, 30)
            ix, iy = self.iris((gx, gy))
            for k, col in ((1., c['iris']), (.52, (22, 17, 18))):
                self.paint(np.minimum(self.mask(np.stack([ix + .62 * k * r * np.cos(t), iy + k * r * np.sin(t)], 1)), m), col)
            self.ink(L, .6, c.get('line', BF.INK), self.skin)
        self.ink(U, 1.35, BF.INK, self.skin)
        cr = e.get('crease', [])
        if cr:
            self.ink(BF.smooth([(zf + 1, top - 6), (zf - W * .5, top - 7), (back[0] - 4, back[1] - 6)], 20), .6, c.get('line', BF.INK), self.skin)
        if len(cr) > 1:
            self.ink(BF.smooth([(zf - 3, bot + 9), (zf - W * .55, bot + 12), (back[0], bot + 7)], 20), .6, c.get('line', BF.INK), self.skin)
        q = BF.smooth(P['brows']['L']['p'], 60, True).copy(); x0 = np.abs(q[:, 0]).min(); d = np.abs(q[:, 0]) - x0
        inn = np.exp(-.5 * (d / 26) ** 2)
        y = q[:, 1] - (ex.get('brow', 0) + ex.get('browL' if self.g < 0 else 'browR', 0)) * 11 + inn * (ex.get('frown', 0) * 9 - ex.get('worry', 0) * 11)
        self.paint(np.minimum(self.mask(np.stack([self.fz(q[:, 1]) - 4 - .58 * d, y], 1)), self.skin), P['brows']['L'].get('c', c['brow']))

    def _nose(self):
        P, c = self.P, self.P['col']
        yb = max(y for ln in P['nose']['lines'] for _, y in ln['p']) - 4
        zt = max(z for y, z in P['profile'])
        self.ink(BF.smooth([(zt - 25, yb - 26), (zt - 36, yb - 17), (zt - 37, yb - 5), (zt - 28, yb - 1)], 24), .85, BF.INK, self.skin)
        t = np.linspace(0, 2 * np.pi, 24)
        self.paint(np.minimum(self.mask(np.stack([zt - 19 + 7 * np.cos(t), yb - 1 + 2.6 * np.sin(t) - 1.2 * np.cos(t)], 1)), self.skin), c.get('nostril', c.get('line', BF.INK)))

    def _cutout(self, name):
        """The front's cut-out seen from the side: its near half, flat, at the front of the lips (as views_d drew it for the older people)."""
        P, c, ex, my, M = self.P, self.P['col'], self.ex, self.my, self.P['mouth']; k = .86 * float(self.F.hw(np.array([0.]))[0]) / 68.; zl = float(self.fz(my)); sm = ex.get('smile', 0)
        sm = 1. if sm > .25 else -1. if sm < -.15 or ex.get('frown', 0) > .8 else 0.
        if name == 'M':
            L = .42 * abs(M['it'][-1][0]); self.ink(BF.smooth([(zl - L, my + 2 - 4 * k * sm), (zl - L * .4, my + 1), (zl + 5, my + 1)], 20), 1.4, BF.INK, self.skin)
            return
        w, up, dn, sq, teeth, tongue = BF.Draw.FITTED[name]; w *= k * (.92 if name not in 'OUW' else 1.15); up *= k; dn *= k * (self.big if dn > 9 else 1.); f = zl + 9
        back = my + (1.5 - (2.4 if sm > 0 else 1.) * sm * (name not in 'OUW')) * k
        X = np.array([(f, my - up), (zl - w * .55, my - up * .8), (zl - w, back), (zl - w * (.55 + .2 * sq), my + dn * .86), (f, my + dn)], float); X = np.vstack([BF.smooth(X, 40), X[-1:]])
        if BF.Draw.full_lips(self):                                   # full lips stay round the opening, one flat shape
            hu, hl = (abs(v) * .7 for v in (my - min(y for _, y in M['ot']), max(y for _, y in M['ob']) - my)); mid = my + (dn - up) / 2
            self.paint(np.minimum(self.mask(X + np.stack([np.where(X[:, 0] < f - 2, -3., 0.), np.where(X[:, 1] < mid, -hu, hl) * np.clip((X[:, 0] - (zl - w)) / w, 0, 1)], 1)), self.skin), c['lip'])
        m = np.minimum(self.mask(X), self.skin); self.paint(m, c.get('gob', (74, 22, 28)))
        if tongue:
            t = np.linspace(0, 2 * np.pi, 30); self.paint(np.minimum(self.mask(np.stack([zl - .35 * w + .5 * w * np.cos(t), my + dn * (.95 if tongue == 1 else .42) + .3 * dn * np.sin(t)], 1)), m), c.get('tongue', (158, 66, 72)))
        if teeth or ex.get('clench'):
            b = my - up + (up + dn) * (1.2 if ex.get('clench') else teeth); self.paint(np.minimum(self.mask(np.array([(f, my - up - 40), (zl - w - 4, my - up - 40), (zl - w - 4, b), (f, b)], float)), m), c.get('teeth', (244, 240, 230)))
            if ex.get('clench'):
                self.ink(np.array([(f, my + (dn - up) * .45), (zl - w * .8, my + (dn - up) * .45)], float), .9, BF.INK, m)
        self.ink(X, 1.2, BF.INK, self.skin)

    def _mouth(self):
        name = __import__('blocks_speech').CUT[self.say - 1] if self.say else 'rest'
        if self.say > 1 and not (name == 'M' and BF.Draw.full_lips(self)):
            return self._cutout(name)
        P, c, ex, my = self.P, self.P['col'], self.ex, self.my
        M = P['mouth']; sm, wd, pk = ex.get('smile', 0), ex.get('wide', 0), ex.get('pucker', 0)
        hu, hl = my - min(y for _, y in M['ot']), max(y for _, y in M['ob']) - my
        zl = float(self.fz(my)) + 4 * pk; half = abs(M['it'][-1][0]); L = half * .66 * (1 + .16 * wd + .10 * max(sm, 0) - .34 * pk)
        co = np.array([zl - L, my + (M['it'][-1][1] - my) * .6 - 11 * sm + .30 * self.j])
        gap = self.j * (1 - min(1, ex.get('close', 0)))
        lip = lambda y: np.array([zl + 6, y])
        T = BF.smooth([co, (zl - L * .45, my - .5), lip(my)], 24); n = len(T)
        B_ = T + np.stack([-.22 * gap * np.linspace(0, 1, n), gap * np.linspace(0, 1, n) ** .7], 1) if gap > 1.5 else T
        if gap > 1.5:                                                 # an open mouth: dark inside, a row of teeth, and open air in front of it
            m = np.minimum(self.mask(np.vstack([T, B_[::-1]])), self.skin)
            self.paint(m, c.get('gob', (74, 22, 28)))
            th = min(M.get('teeth', 8) * .8, gap * .55)
            self.paint(np.minimum(self.mask(np.vstack([T, (T + np.stack([0 * T[:, 0], th * np.linspace(.2, 1, n)], 1))[::-1]])), m), c.get('teeth', (244, 240, 230)))
        w = np.linspace(.12, 1, n)
        for q, h, col in ((T, -hu, c['lip']), (B_, hl, c.get('lip_low', c['lip']))):
            self.paint(np.minimum(self.mask(np.vstack([q, (q + np.stack([0 * w, h * w], 1))[::-1]])), self.skin), col)
        self.ink(T, 1.15, BF.INK, self.skin)
        if gap > 1.5:
            self.ink(B_, .9, BF.INK, self.skin)
        for ln in M.get('corner', [])[:1]:
            d = ln[-1][1] - ln[0][1]
            self.ink([co, co + [-5, d]], .7, c.get('line', BF.INK), self.skin)

    def _patches(self):
        """Burns, birthmarks, paint: a trace's flat patches with `mark=1` stay on the skin from the side too, those of the cheek we see (1 Jan: a scorched face came clean the moment it turned)."""
        for sh in self.P.get('shades', []):
            q = BF.smooth(sh['p'], 60, True) if sh.get('mark') else np.zeros((0, 2))
            q = q[q[:, 0] * self.g < 0] if len(q) else q                # facing the right of the picture, the cheek we see is the one on the picture's left from the front
            if len(q) > 5:
                self.paint(np.minimum(self.mask(self.low(np.stack([self.at(q[:, 0], q[:, 1]), q[:, 1]], 1))), self.skin), sh.get('c', self.P['col']['shade']))

    def _marks(self):
        """The lines beside the mouth, and those on the forehead; the rest of the front view's lines would crowd a side view."""
        c, done = self.P['col'], False
        for ln in self.P.get('lines', []):
            q = BF.smooth(ln['p'], 30)
            if ln.get('smile') and self.bm is not None:                # it would run into the beard
                continue
            if ln.get('smile') and (done or abs(q[0, 0]) > 62 or q[:, 1].mean() < 40):    # one line beside the mouth is plenty
                continue
            if q[:, 0].mean() < -4 or not (ln.get('smile') or q[:, 1].mean() < -50):
                continue
            q = q[q[:, 0] >= 0]
            if len(q) > 5:
                done = done or bool(ln.get('smile'))
                a = np.stack([self.at(q[:, 0], q[:, 1]) - (6 if ln.get('smile') else 5), q[:, 1]], 1)
                a = BF.smooth([a[0], a[len(a) // 2] * .5 + (a[0] + a[-1]) * .25, a[-1]], 24)
                self.ink(self.low(a), .72, ln.get('c', c.get('line', BF.INK)), self.skin)

    def _beard(self, sk, N):
        P, c = self.P, self.P['col']
        if 'beard' not in P:
            return
        __import__('blocks_beard').side(self, sk, N)                   # every kind of beard is hair, front and side alike (Sam's Y, 25 Dec)

    def _ear(self, N):
        P, c = self.P, self.P['col']
        if 'ear' not in P:
            return
        e = P['ear']; ys = [y for _, y in e['shape']]; h = (max(ys) - min(ys)) * self.o['ear']
        if h < 45 and any(q[:, 1].max() > 125 for _, q, _ in self.hair):      # only its tip was drawn, peeping out of long hair: from the side the hair covers it
            return
        z0, y0 = float(self.back(e['z'])) + 8, e['y'] + (max(ys) + min(ys)) / 2
        a = math.radians(-8); R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
        f = lambda p: (np.array(p, float) * h) @ R.T + [z0, y0]
        m = self.mask(f(BF.smooth([(.27, -.24), (.14, -.47), (-.12, -.51), (-.33, -.32), (-.32, 0), (-.16, .26), (-.02, .48), (.16, .48), (.24, .22)], 80, True)))
        self.paint(m, c.get('ear', c['skin'])); self.round(m, .95)
        N[m > 127] = BF.EARR
        self.ink(f(BF.smooth([(.13, -.22), (-.03, -.34), (-.19, -.20), (-.16, .02), (-.03, .18)], 30)), .72, c.get('line', BF.INK))

    def _glasses(self, arm):
        P = self.P
        if 'glasses' not in P:
            return
        g = P['glasses']; ys = [y for _, y in g['rim']]; t, b = min(ys), max(ys)
        w = g['w'] * self.scale / self.lw; z = float(self.fz(-4.)) + 10
        if not arm:                                                   # a lens seen edge on: narrow, close to the eye, never past the nose
            if g.get('lens'):                                         # sunglasses: the lens is a colour
                self.paint(self.mask(BF.smooth([(z, t + 2), (z + 2, (t + b) / 2), (z - 4, b - 1), (z - 16, b), (z - 22, (t + b) / 2 + 2), (z - 20, t + 3), (z - 10, t)], 60, True)), g['lens'])
            self.ink(BF.smooth([(z, t + 2), (z + 2, (t + b) / 2), (z - 4, b - 1), (z - 16, b), (z - 22, (t + b) / 2 + 2), (z - 20, t + 3), (z - 10, t)], 60, True), w * .72, g['c'], None, closed=True)
            return
        e = P.get('ear', dict(y=30, z=-118))
        q = [(z - 21, g['arm'][1]), (float(self.back(e['z'])) + 22, g['arm'][2] - 2)]
        clip = None
        if any(q_[:, 1].max() > self.y1 for _, q_, _ in self.hair):    # long hair lies over the arm
            clip = 255 - np.maximum.reduce([self.mask(q_, True) for _, q_, _ in self.hair])
        self.ink(q, g.get('arm_w', g['w']) * self.scale / self.lw * .85, g['c'], clip)


def say(who, why):
    """Out loud, once: a head this tool could not draw, and what was done instead."""
    if (who, why) not in _said:
        _said.add((who, why))
        print(f'SIDE VIEW: {who} from the side is still the old turned head, not a flat drawing: {why}')
