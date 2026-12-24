"""MAP  beard_trial (Sam, 24 Dec: "The beard still look strange as it's one thick coloured block"): beards and facial hair as flat HAIR, a TRIAL. Nothing imports it; it goes into
blocks_face and blocks_side only after Sam's Y (notes/beards-job.md).

One beard, two views. Every piece is worked out once as (angle round the face, height): 0 under the nose, about 90 the sideburn, the way a trace's `beard` edge is written. The front view and
the side view each only place those pieces.

  what makes it hair ... the moustache is a piece of its own; no pen line on the cheek: the beard ends there in short
                         curved hairs of its own colour; a few points along the bottom outline; a few long strands that follow how it grows. All flat colours, one even line round the outside.
  on() ................. a context: inside it the kit's heads are drawn with these beards      sheet: python3 source/beard_trial.py OUT.jpg
"""
import contextlib
import os
import sys

import cv2
import numpy as np
from scipy.interpolate import PchipInterpolator

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blocks_face as BF
import blocks_side as SD

mix = lambda a, b, t: tuple(int(round(p + (q - p) * t)) for p, q in zip(a, b))
K = dict(hair=8, gap=3.1, tuft=3.5)      # hair: how long the short hairs of the cheek's edge are; gap: from one to the next; tuft: the points along the bottom


def bend(q, u=np.linspace(0, 1, 24)[:, None]):
    """One plain bow through three points."""
    a, m, b = q; k = 2 * m - (a + b) / 2
    return (1 - u) ** 2 * a + 2 * u * (1 - u) * k + u * u * b


def seeded(P, side):
    return np.random.RandomState(int(abs(P['mouth_y']) * 7 + len(P['beard']['edge']) * 13 + side * 101))


def hairs(q, size, gap, rs, back=1):
    """Short hairs along the curve q (n, 2): each a thin curved sliver rooted under the edge, lying up and back towards the ear, over the one before. No two the same."""
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; out, s = [], gap * .3; u = np.linspace(0, 1, 9)
    while s < d[-1]:
        p = np.array([np.interp(s, d, q[:, 0]), np.interp(s, d, q[:, 1])]); fade = min(1., .45 + s / 30)
        l = size * rs.uniform(.65, 1.25) * fade; w = gap * rs.uniform(.75, 1.05); a = rs.uniform(-.16, .16) + .30
        root = p + [0, size * .55]; tip = p + np.array([back * np.sin(a) * .8, -np.cos(a)]) * l; bow = (root + tip) / 2 + [-back * l * .16, 0]
        c = np.outer((1 - u) ** 2, root) + np.outer(2 * u * (1 - u), bow) + np.outer(u * u, tip); h = w * (1 - u ** 1.5)[:, None] * [[1, 0]]
        out.append(np.vstack([c - h, (c + h)[::-1]])); s += gap * rs.uniform(.7, 1.3)
    return out


def pieces(P, F, side=1, ex={}):
    """One half of the beard, all as (angle, height): thin, full (polygons that run on below the jaw), tache, strands."""
    b = P['beard']; e = np.array(b['edge'], float); f = PchipInterpolator(e[:, 0], e[:, 1]); my = P['mouth_y']; rs = seeded(P, side)
    M = P['mouth']; w = max(abs(M['ot'][0][0]), abs(M['ot'][-1][0])); wa = float(np.degrees(np.arctan2(w, F.Z(np.array([w * 1.]), np.array([my * 1.]))[0] + 60)))      # the mouth's corner, as an angle
    lo = max(y for _, y in M['ob']); hi = min(y for _, y in M['ot'])
    T = {'wa': wa}
    foot = [y for x, y in b['edge'] if x > 95 and y < 45]
    end = 118. if foot else e[-1, 0]
    a = np.linspace(wa * .9, end, 90); y = f(a)
    if foot:                                                          # up the cheek in one hollow sweep to the hair before the ear
        y0, a0 = f(wa * .9), wa * .9
        u = (a - a0) / (92 - a0); y = np.where(a < 92, np.minimum(y0 + 6 + (min(foot[0], 0) - y0) * np.clip(u, 0, 1) ** 1.75, 999), min(foot[0], 0) - (a - 92) * 1.2)
        y = np.maximum(y, -12 - np.clip(a - 92, 0, 40) * .3)              # a sideburn starts beside the ear, not beside the brow
    top = np.stack([a, y], 1)
    down = [(end, 330), (0, 330)]
    T['full'] = np.vstack([[(0, f(0) + 7)], [(wa * .35, f(5) + 6)], [(wa * .8, (f(16) + my) / 2 - 3)], top, down]); T['top'] = top      # (it lies on under the moustache: a smile opens no gap above the lip)
    T['edge'] = hairs(top, K['hair'], K['gap'], rs)
    # the moustache: from under the nose out over the corner of the mouth, its lower edge in points
    up = BF.smooth([(0, f(0) + 4), (5, f(5) + 1), (wa * .40, f(min(wa * .40, 16)) + 1), (wa * .80, (f(16) + my) / 2 - 7), (wa * 1.12, my - 1), (wa * 1.30, my + 13), (wa * 1.33, my + 24)], 50)
    dn = BF.smooth([(wa * 1.33, my + 24), (wa * 1.18, my + 13), (wa * 1.02, my + 2), (wa * .80, my - 3), (wa * .45, hi + 1), (4, hi + 1.5), (0, hi + .5)], 50)
    k = dn[::-1]                                                       # one plain curve: points along it came out as stairs
    T['tache'] = np.vstack([up, k[::-1]]); T['tache_line'] = k
    r = lambda q: np.array(q, float) + [rs.uniform(-3, 3), rs.uniform(-4, 4)]
    T['strands'] = [r(q) for q in ([(85, 52), (82, 78), (74, 104)], [(70, 88), (65, 110), (55, 131)], [(58, 126), (52, 142), (43, 157)], [(29, 146), (25, 160), (18, 172)], [(9, 150), (8, 163), (5, 175)])]
    T['tache_strands'] = [np.array(q, float) for q in ([(wa * .42, f(16) + 6), (wa * .72, my - 12), (wa * .92, my - 1)],)]
    sm, wd, pk, jw = (ex.get(k, 0) for k in ('smile', 'wide', 'pucker', 'jaw'))
    for k in ('tache', 'tache_line', 'tache_strands'):                 # the moustache goes where the mouth's corners go
        w_ = lambda q: np.stack([q[:, 0] * (1 + .16 * wd + .10 * max(sm, 0) - .34 * pk - .10 * jw), q[:, 1] - sm * 13 * np.clip(q[:, 0] / wa, 0, 1.1) ** 2], 1)
        T[k] = [w_(q) for q in T[k]] if k == 'tache_strands' else w_(T[k])
    return T


def alike(P):
    """Hair and beard near enough one colour, and the hair short: a sideburn then runs on into the hair with no line across it."""
    c = P['col']; return np.abs(np.subtract(c.get('beard', c['hair']), c['hair'])).max() < 32


def colours(c):
    b = c.get('beard', c['hair']); light = sum(b) > 330
    return dict(full=b, tache=mix(b, (18, 14, 14), .19), strand=mix(b, (18, 14, 14), .34) if light or sum(b) > 190 else mix(b, (255, 236, 214), .22), ink=mix(b, BF.INK, .62))


def hairy(P):
    return 'beard' in P and 'foot' not in P['beard'] and not P.get('knit') and P['beard']['edge'][-1][1] < 200


def tufts(m, per, at, size, wide, down=1, slant=0.):
    """Points along the bottom of a mask: polygons in its own dots. per: dots a head unit; at: where, in dots."""
    out = []
    for i, x in enumerate(at):
        x = int(round(x)); w = int(wide * per * (.85 + .3 * (i * 37 % 10) / 10) / 2)
        if x - w < 1 or x + w >= m.shape[1] - 1:
            continue
        y = [np.flatnonzero(m[:, q]).max() if m[:, q].any() else -1 for q in (x - w, x, x + w)]
        if min(y) < 0:
            continue
        L = size * per * (.8 + .4 * (i * 53 % 10) / 10); t = np.array([2. * w, y[2] - y[0]]); n = np.array([-t[1], t[0]]) / np.hypot(*t)
        tip = np.array([x, y[1]]) + n * L + np.array([slant * per * np.sign(m.shape[1] / 2 - x) if slant < 0 else slant * per, 0])
        a, b = np.array([x - w, y[0] - 3 * per]), np.array([x + w, y[2] - 3 * per])
        bow = lambda p, u=np.linspace(0, 1, 7)[:, None]: (1 - u) ** 2 * p + 2 * u * (1 - u) * (p * .45 + tip * .55 + n * -.0 * L) + u * u * tip
        out.append(np.vstack([bow(a), bow(b)[::-1]]))
    return out


def lips(P):
    """An invented man's mouth was the skin's own tan, a shade darker: inside a beard it read as a bare grey patch. A mouth is redder than the skin."""
    c = P['col']; a, b = c['skin'], c['lip']
    if not hairy(P) or b[0] - b[1] > (a[0] - a[1]) * 1.25:
        return P
    q = mix(c.get('shade', a), (188, 84, 80), .52); return {**P, 'col': {**c, 'lip': q, 'lip_low': q}}


class Front(BF.Draw):
    def run(self):
        self.P = lips(self.P)
        return super().run()

    def solids(self):
        super().solids()
        self.on = hairy(self.P)
        if not self.on:
            return
        N, r = self.N, BF.RES; me = N == BF.BEARD
        face = ((N == BF.SKIN) | me).astype(np.uint8); mid = -self.box[0] * r + (0 if not self.solo else 0)
        q = np.zeros_like(face)
        for p in tufts(face, r, [mid + v * r for v in (-66, -31, 6, 43, 74)], K['tuft'], 38):
            cv2.fillPoly(q, [np.round(p * 16).astype(np.int32)], 1, 8, 4)
        q = (q > 0) & ((N == 0) | (N == BF.NECK) | (N == BF.HAIRIN) | (N == BF.CLOTH))
        self.D[q] = self.D[me].max() if me.any() else 0
        self.me = me; N[q | me] = BF.SKIN; self.tuft = q                             # the face and its beard are one outline: no pen line across the cheek
        self.under = self.P.get('lines', []); self.P = {**self.P, 'lines': [], 'beard_strokes': []}

    def ang(self, x, y):
        return np.degrees(np.arctan2(x, self.F.Z(np.asarray(x, float), np.asarray(y, float)) + 60))

    def out(self, q, sg):
        """(angle, height) -> a point on the face, on the side sg."""
        q = np.asarray(q, float); F = self.F; y = np.clip(q[:, 1], F.y0, F.y1); xs = np.linspace(0, 1, 90)[None] * np.maximum(F.hw(y), 1)[:, None]
        a = np.maximum.accumulate(self.ang(xs.ravel(), np.repeat(y, 90)).reshape(xs.shape), 1)
        x = np.array([np.interp(v, a[i], xs[i]) if v < a[i, -1] else xs[i, -1] + (v - a[i, -1]) * 3 for i, v in enumerate(q[:, 0])])
        X = F.on_skin(np.stack([sg * np.minimum(x, xs[:, -1]), y], 1), 1.); X[:, 0] += sg * np.maximum(x - xs[:, -1], 0); X[:, 1] += q[:, 1] - y
        return X

    def features(self, skin, face):
        if getattr(self, 'on', False):
            c = colours(self.P['col']); line = self.P['col'].get('line', BF.INK)
            for ln in self.under:                                     # the skin's own creases first: the beard lies over them
                q = BF.smooth(ln['p'], 40); q = q + [0, -self.ex.get('brow', 0) * 8 if ln.get('brow') else 0]
                if ln.get('smile'):
                    q = q + np.c_[np.sign(q[:, 0]) * self.ex.get('smile', 0) * 5, -self.ex.get('smile', 0) * 3 * np.ones(len(q))]
                if q[:, 1].max() < self.P['mouth_y'] - 4:
                    self.stroke(self.lay(q), ln.get('w', 1.8), ln.get('c', line), ln.get('ends', (.2, .2)), clip=face, a=ln.get('a', 1), belly=ln.get('belly', 0))
            TT = {sg: pieces(self.P, self.F, sg, self.ex) for sg in (1, -1)}
            q = np.vstack([self.out(TT[1]['full'], 1), self.out(TT[-1]['full'], -1)[::-1]]); self.poly(q, c['full'], face, seen=False)      # both halves in one piece: no seam down the chin
            for sg in (1, -1):
                for h in TT[sg]['edge']:
                    self.poly(self.out(h, sg), c['full'], face, seen=False)
            t = cv2.resize(self.tuft.astype(np.float32), (self.W, self.H), interpolation=cv2.INTER_LINEAR); self.paint(np.minimum(np.clip(cv2.GaussianBlur(t, (0, 0), 1.5) * 4, 0, 1), face), c['full'])
            for sg in (1, -1):
                T = TT[sg]
                for q in T['strands']:
                    self.stroke(bend(self.out(q, sg)), 1.8, c['strand'], clip=face, seen=False)
            for sg in (1, -1):
                T = TT[sg]
                self.poly(self.out(T['tache'], sg), c['tache'], face, seen=False)
                self.stroke(self.out(T['tache_line'], sg), 1.7, c['ink'], clip=face, seen=False)
                for q in T['tache_strands']:
                    self.stroke(bend(self.out(q, sg)), 1.6, mix(c['tache'], c['strand'], .75) if c['strand'] > c['tache'] else mix(c['tache'], BF.INK, .4), clip=face, seen=False)
        super().features(skin, face)


    def nose_edge(self, skin, lw):
        super().nose_edge(skin, lw)
        if getattr(self, 'on', False) and alike(self.P) and not BF.hang_long(self.F):
            n = max(3, int(round(2.2 * lw * self.ink * self.scale * BF.RES / self.scale)) | 1); e = np.ones((n, n), np.uint8); h = (self.N == BF.HAIR).astype(np.uint8); b = self.me.astype(np.uint8)
            j = cv2.dilate(h, e) & cv2.dilate(b, e) & cv2.erode(cv2.morphologyEx(h | b, cv2.MORPH_CLOSE, e), np.ones((3, 3), np.uint8))
            self.paint(np.clip(self.field(j > 0, .8) * 1.6 - .3, 0, 1), self.P['col']['hair'])


class Side(SD.Draw):
    def run(self):
        self.P = lips(self.P)
        return super().run()

    def _beard(self, sk, N):
        P, c = self.P, self.P['col']
        if not hairy(P):
            return super()._beard(sk, N)
        T, c = pieces(P, self.F, 1, self.ex), colours(c)
        wa = T['wa']; L = abs(P['mouth']['it'][-1][0]) * .66 + 2                  # the side view's mouth runs this far back: the moustache goes round its corner
        z = lambda q: self.low(np.stack([self.fl(q[:, 1]) - np.interp(q[:, 0], [-9, 0, wa * .5, wa, wa * 1.35, 52, 84, 103, 118, 128], [-30, 0, L * .42, L, L * 1.34, max(L * 1.34 + 8, 50), 92, 138, 146, 152]), q[:, 1]], 1))
        per = self.scale * SD.SUPER; t = P['beard'].get('thick', 6)
        fat = cv2.dilate(sk, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(round(t * per)) + 1,) * 2))
        open_ = lambda q: np.vstack([[(150, q[0, 1])], q, [(150, 400)]])                       # a piece reaches past the profile and is cut to it
        fq = z(T['full'])
        if self._ear_h() < 45:                                         # long hair hides the ear: the beard runs back under it, or a slice of bare cheek shows between them (Sam, 24 Dec)
            n = len(fq) - 2; fq = np.vstack([fq[:n], [fq[n - 1] - [90, 0], (fq[n, 0] - 90, 400)], fq[n:]])
        full = self.mask(open_(fq))
        for h in hairs(z(T['top']), K['hair'], K['gap'] * 1.3, seeded(P, 1), -1):
            cv2.fillPoly(full, [np.round(self.dots(h) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
        body = np.minimum(full, np.where(self.mask([(self.o['corner'][0] + 16, P['mouth_y'] + 18), (200, P['mouth_y'] + 18), (200, 500), (self.o['corner'][0] + 16, 500)]) > 0, fat, sk))
        if self._ear_h() < 45:                                         # (the kit leaves the jaw out under long hair: here it is wanted, down to the jaw's own line)
            body = np.maximum(body, np.minimum(full, self.mask(np.vstack([self.low(self.under), [(self.under[-1, 0] - 40, self.under[-1, 1] - 30), (self.under[-1, 0] - 40, -60), (self.o['corner'][0] + 30, -60), (self.o['corner'][0] + 30, self.y1 - 50)]]))))
        if self._ear_h() >= 45:
            body = np.minimum(body, 255 - self.mask([(-400, 20), (self.o['corner'][0] - 15, 20), (self.o['corner'][0] - 15, 400), (-400, 400)]))      # it ends in front of the ear
        g_ = cv2.GaussianBlur(body, (0, 0), 3.2 * per); body = np.where(self.mask([(-400, P['mouth_y'] + 8), (200, P['mouth_y'] + 8), (200, 500), (-400, 500)]) > 0, np.clip((g_.astype(np.float32) - 127) * 6 + 127, 0, 255), body).astype(np.uint8)      # no steps where it leaves the skin
        q = np.zeros_like(body); x0 = self.dots(np.array([(self.o['chin'] - 6., self.y1)]))[0, 0]
        for p in tufts(body, per, [x0 - self.g * v * per for v in (8, 40, 72)], K['tuft'], 38, slant=0):
            cv2.fillPoly(q, [np.round(p * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
        body = np.maximum(body, q); whole = np.maximum(sk, body)
        self.paint(np.maximum(np.minimum(full, body), q), c['full'])
        for s in T['strands']:
            self.ink(bend(z(s)), .7, c['strand'], cv2.erode(body, np.ones((3, 3), np.uint8)))
        tm = np.minimum(self.mask(np.vstack([[(150, T['tache'][0, 1])], z(T['tache']), [(150, T['tache'][-1, 1])]])), cv2.dilate(sk, np.ones((int(1.2 * per) | 1,) * 2, np.uint8)))
        self.paint(tm, c['tache']); self.ink(z(T['tache_line']), .7, c['ink'], tm)
        for s in T['tache_strands']:
            self.ink(bend(z(s)), .6, mix(c['tache'], BF.INK, .4) if c['strand'] < c['tache'] else c['strand'], tm)
        whole = np.maximum(whole, tm); near = cv2.dilate(np.maximum(body, tm), np.ones((3, 3), np.uint8)); line = np.zeros_like(whole)
        cs, _ = cv2.findContours((whole > 127).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        cv2.drawContours(line, cs, -1, 255, max(1, int(round(self.lw * SD.SUPER))), cv2.LINE_AA)
        near = cv2.dilate(near, np.ones((int(self.lw * SD.SUPER) | 1,) * 2, np.uint8)); self.paint(np.minimum(line, near), BF.INK)
        N[(body > 127) | (tm > 127) | (np.minimum(line, near) > 127)] = BF.BEARD
        self.skin = np.maximum(self.skin, cv2.erode(np.maximum(body, tm), np.ones((3, 3), np.uint8)))
        self.bm, self.bc = body, c['full']

    def _ear(self, N):
        h = [q for _, q, _ in self.hair if q[:, 1].max() < 125]
        if hairy(self.P) and h and alike(self.P):                                        # a sideburn runs on up into short hair: no line across it
            e = np.ones((int(self.lw * SD.SUPER * 1.6) | 1,) * 2, np.uint8); m = np.zeros_like(self.bm)
            for q in h:
                m = np.maximum(m, self.mask(q, True))
            join = np.minimum(cv2.dilate(m, e), cv2.dilate(self.bm, e)); join = cv2.erode(np.minimum(join, cv2.morphologyEx(np.maximum(m, self.bm), cv2.MORPH_CLOSE, e)), np.ones((3, 3), np.uint8))
            inner = cv2.erode(cv2.morphologyEx(np.maximum(m, self.bm), cv2.MORPH_CLOSE, e), np.ones((int(self.lw * SD.SUPER * .9) | 1,) * 2, np.uint8))
            self.paint(np.minimum(join, inner), self.bc)
        super()._ear(N)

    def _marks(self):
        if hairy(self.P):
            P = self.P; e = np.array(P['beard']['edge'], float)
            self.P = {**P, 'lines': [q for q in P.get('lines', []) if not q.get('smile')]}
            super()._marks(); self.P = P
        else:
            super()._marks()


@contextlib.contextmanager
def on():
    """The kit's own heads, with these beards."""
    a, b = BF.Draw, SD.Draw
    BF.Draw, SD.Draw = Front, Side
    try:
        yield
    finally:
        BF.Draw, SD.Draw = a, b


def sheet(out, text, who, names):
    """Today's beard beside the new one: a phone-shaped picture, a row a view."""
    import subprocess
    from PIL import Image, ImageDraw, ImageFont
    import blocks_body as B
    f = out + '.%d.png'; ps = [subprocess.Popen([sys.executable, __file__, 'cell', f % i, text, w, v, n]) for i, (w, v, n) in enumerate((w, v, n) for w in who for v in ('front', 'right') for n in '01')]
    if any([p.wait() for p in ps]):
        raise SystemExit('a cell was not drawn')
    ims = [np.array(Image.open(f % i)) for i in range(len(ps))]
    for i in range(len(ps)):
        os.remove(f % i)
    im = B.paper(Image.fromarray(np.vstack([np.hstack(ims[k:k + 2]) for k in range(0, len(ims), 2)]))).convert('RGB'); W, H = im.size; h = H // (len(ims) // 2)
    o = Image.new('RGB', (W, H + 70), (250, 248, 244)); o.paste(im, (0, 70)); d = ImageDraw.Draw(o); ft = lambda n: ImageFont.truetype(os.path.join(BF.HERE, 'fonts', 'DejaVuSans-Bold.ttf'), n)
    for x, t in ((W // 4, 'TODAY'), (3 * W // 4, 'NEW')):
        d.text((x, 35), t, font=ft(38), fill=(50, 44, 42), anchor='mm')
    d.line([(W // 2, 0), (W // 2, H + 70)], fill=(150, 144, 138), width=3)
    for i, n in enumerate(names):
        d.text((14, 70 + 2 * i * h + 12), n, font=ft(24), fill=(90, 82, 78))
        if i:
            d.line([(0, 70 + 2 * i * h), (W, 70 + 2 * i * h)], fill=(150, 144, 138), width=3)
    o.save(out, quality=93)


if __name__ == '__main__' and sys.argv[1:2] == ['cell']:
    import blocks_people as BP
    import blocks_flat as FL
    import blocks_poses as PO
    from PIL import Image
    _, _, f, text, w, v, new = sys.argv
    BP.cast('beard-trial', text)
    with on() if new == '1' else contextlib.nullcontext():
        px = 1300; top = BP.tall(w) + .035
        S = FL.Sheet((int(px * .46), int(px * .43)), (0, top - .43 / 2), px, bg=(230, 226, 220)); FL.person(S, FL.track(w, [PO.turn(PO.stand(w), v)], view=v)[0]); Image.fromarray(np.array(S.done())[..., :3]).save(f)
elif __name__ == '__main__':
    sheet(sys.argv[1], """
# steve: Steve
head: house evans, hair back
body: 1.83 m, man, build athletic
outfit: jumper 26 26 30, sleeves short, trousers 74 56 42, shoes 36 28 24

# ned: Ned
hair: short, 172 92 48
skin: 236 190 160
beard: short 172 92 48
face: jaw_wide +, nose_long +, nose_wide +
body: 1.80 m, man, build average
outfit: jumper 92 126 86, trousers 58 62 78, shoes 36 28 24
""", ('steve', 'ned'), ('Steve Rogers', 'Invented man'))
