#!/usr/bin/env python3
"""MAP  blocks_fabric: a cloth thing held up in two hands: folded, let fall open, turned round (The Patriot Christmas Special, Dec 2026).

  Fabric .......... a real little cloth in two layers, held along its top edge; rows folded up into the hands until let go, then it
                    drops under its own weight, swings and hangs; turned about its middle it lags and settles
  balaclava ....... its two painted sides: the front (eye hole, the word in Union Jack capitals) and the plain back, knitted
  Holding ......... a person holding it up: where the hands go for each stage (hold, let fall, one hand to the middle, turn, take the
                    other corner), so the hands and the cloth always agree

    python3 source/blocks_fabric.py side OUT.png                  the front as painted
    python3 source/blocks_fabric.py strip OUT.jpg [T0 T1 n]
    python3 source/blocks_fabric.py clip OUT.mp4
"""
import math
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_body as BB                          # noqa: E402
import blocks_moves as M                          # noqa: E402
import blocks_reel as RR                          # noqa: E402
from blocks_moves import FPS, pose, posed         # noqa: E402

W, H = .31, .40                                           # laid flat, for his own head (metres)
KNIT, RIB, DARK, SEAM = (50, 50, 57), (66, 66, 75), (24, 24, 28), (104, 104, 116)     # a shade lighter than his jacket, with pale seams, so it stands off it
RED, WHITE, BLUE = (200, 16, 46), (250, 250, 248), (1, 33, 105)
DOT = 2600                                                # paint dots a metre


def union_jack(w, h):
    """The flag as it really is (3:5 bands, the red diagonals offset), any width."""
    im = np.zeros((h, w, 3), np.uint8)
    im[:] = BLUE
    u = h / 30.0
    a, b, c, d = np.array([0, 0.]), np.array([w, 0.]), np.array([w, h * 1.]), np.array([0, h * 1.])
    m = np.array([w / 2, h / 2])

    def band(p, q, lo, hi, col):
        t = (q - p) / np.linalg.norm(q - p)
        n = np.array([-t[1], t[0]])
        cv2.fillPoly(im, [np.round(np.array([p - t * h + n * lo, q + n * lo, q + n * hi, p - t * h + n * hi])).astype(np.int32)], col, cv2.LINE_AA)
    for p in (a, b, c, d):
        band(p, m, -3 * u, 3 * u, WHITE)
    for p in (a, b, c, d):
        band(p, m, 0, 2 * u, RED)
    for g, col in ((5, WHITE), (3, RED)):
        cv2.rectangle(im, (0, int(h / 2 - g * u)), (w, int(h / 2 + g * u)), col, -1)
        cv2.rectangle(im, (int(w / 2 - g * u), 0), (int(w / 2 + g * u), h), col, -1)
    return im


def sides(word='DICKHEAD'):
    """(front, back), top edge first, as pictures DOT dots a metre."""
    from PIL import Image, ImageDraw, ImageFont
    w, h = int(W * DOT), int(H * DOT)
    base = np.zeros((h, w, 3), np.uint8)
    base[:] = KNIT
    for x in range(0, w, 26):                             # ribs, as on the one he wears
        cv2.line(base, (x, 0), (x, h), RIB, 3, cv2.LINE_AA)
    for y in (int(.018 * DOT), int((H - .020) * DOT)):
        cv2.line(base, (0, y), (w, y), DARK, 6, cv2.LINE_AA)
    cv2.rectangle(base, (9, 9), (w - 10, h - 10), SEAM, 7, cv2.LINE_AA)
    back = base.copy()
    front = base.copy()
    cx, cy, a, b = w // 2, int(.120 * DOT), int(.094 * DOT), int(.034 * DOT)     # the eye hole
    t = np.linspace(0, 2 * np.pi, 80)
    hole = np.column_stack([cx + a * np.sign(np.cos(t)) * abs(np.cos(t)) ** .45, cy + b * np.sign(np.sin(t)) * abs(np.sin(t)) ** .6]).astype(np.int32)
    cv2.fillPoly(front, [hole], (13, 13, 16), cv2.LINE_AA)
    cv2.polylines(front, [hole], True, RIB, 14, cv2.LINE_AA)
    cv2.polylines(front, [hole], True, DARK, 4, cv2.LINE_AA)
    # the word: one flag running across all the letters
    ww, hh = int(W * .90 * DOT), int(.128 * DOT)
    f = ImageFont.truetype(os.path.join(HERE, 'fonts', 'Anton-Regular.ttf'), 400)
    gap = 50
    boxes = [f.getbbox(c) for c in word]
    wid = sum(b[2] - b[0] for b in boxes) + gap * (len(word) - 1)
    top, bot = min(b[1] for b in boxes), max(b[3] for b in boxes)
    mask = Image.new('L', (wid + 80, bot - top + 80), 0)
    d = ImageDraw.Draw(mask)
    x = 40
    for c, bx in zip(word, boxes):
        d.text((x - bx[0], 40 - top), c, fill=255, font=f)
        x += bx[2] - bx[0] + gap
    k = np.array(mask.resize((ww, hh), Image.LANCZOS))
    flag = union_jack(ww, hh)
    big = cv2.dilate(k, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (27, 27)))
    mid = cv2.dilate(k, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
    y0, x0 = int(.203 * DOT), (w - ww) // 2
    box = front[y0:y0 + hh, x0:x0 + ww].astype(float)
    for m, col in ((big, np.full_like(flag, 252)), (mid, np.full_like(flag, 18)), (k, flag)):
        q = m[..., None] / 255.0
        box = box * (1 - q) + col * q
    front[y0:y0 + hh, x0:x0 + ww] = box.astype(np.uint8)
    return front, back


class Fabric:
    """Held along its top edge. folds: how many layers it is folded into before it is let go."""
    NR, NC = 25, 15

    def __init__(self, folds=4):
        nr, nc = self.NR, self.NC
        self.folds, self.x = folds, None
        idx = np.arange(nr * nc).reshape(nr, nc)
        dy, dx = H / (nr - 1), W / (nc - 1)
        lk, rest, soft = [], [], []
        for a, b, L, s in ((idx[:-1], idx[1:], dy, 1.0), (idx[:, :-1], idx[:, 1:], dx, .9), (idx[:-1, :-1], idx[1:, 1:], math.hypot(dx, dy), .35), (idx[:-1, 1:], idx[1:, :-1], math.hypot(dx, dy), .35),
                           (idx[:-2], idx[2:], 2 * dy, .10), (idx[:, :-2], idx[:, 2:], 2 * dx, .22)):
            for p, q in zip(np.ravel(a), np.ravel(b)):
                lk.append((p, q))
                rest.append(L)
                soft.append(s)
        self.lk, self.rest, self.soft = np.array(lk, np.int32), np.array(rest, float), np.array(soft, float)
        self.n = nr * nc

    def layout(self, cL, cR, out, folded):
        """Every point's place while held: hung straight, or folded up on itself in the hands. out: the way its own front faces."""
        nr, nc = self.NR, self.NC
        u, v = np.arange(nc) / (nc - 1), np.arange(nr) * H / (nr - 1)
        top = cL * (1 - u)[:, None] + cR * u[:, None]
        top = top - np.array([0, 1, 0]) * (.010 * np.sin(np.pi * u))[:, None]
        q = np.zeros((nr, nc, 3))
        fl = H / self.folds
        for i in range(nr):
            if folded:
                n = min(int(v[i] / fl), self.folds - 1)
                r = v[i] - n * fl
                y, z = (r if n % 2 == 0 else fl - r), -.011 * n
            else:
                y, z = v[i], 0.0
            q[i] = top - np.array([0, y, 0]) + out * z
        return q.reshape(-1, 3)

    def step(self, cL, cR, out, folded, T=1 / FPS):
        """The top edge goes from the last place to cL-cR. folded: still gathered in the hands."""
        p1 = self.layout(np.asarray(cL, float), np.asarray(cR, float), np.asarray(out, float), folded)
        if self.x is None:
            self.x, self.o, self.p0 = p1.copy(), p1.copy(), p1.copy()
        pin = np.zeros(self.n, np.int32)
        pin[:self.NC] = 1
        if folded:
            pin[:] = 1
        n = max(1, int(round(T * 480)))
        z = np.zeros(6)
        c = np.array([[0, -9, 0, 0, -9.1, 0, .01]], float)
        BB._L.cloth(self.n, BB._c(self.x), BB._c(self.o), BB._c(pin), BB._c(self.p0), BB._c(p1), len(self.lk), BB._c(self.lk), BB._c(self.rest), BB._c(self.soft), 1, BB._c(c), BB._c(c), n,
                    BB._d(T / n), BB._d(3.2), BB._d(9.81), BB._d(-8.0), BB._d(.004), 14, BB._c(np.zeros(self.n, np.int32)), BB._c(np.zeros(self.n)), BB._c(z), BB._c(z))
        self.p0 = p1
        return self.x.reshape(self.NR, self.NC, 3).copy()


_SIDES = {}


def mesh(V, word='DICKHEAD', thick=.007):
    """The cloth's points -> a solid with its two painted sides. The front is the side its rows (top down) and columns (cL to cR) wind towards."""
    if word not in _SIDES:
        _SIDES[word] = sides(word)
    fr, bk = _SIDES[word]
    nr, nc = V.shape[:2]
    n = np.cross(np.gradient(V, axis=0), np.gradient(V, axis=1))
    n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9
    m = BB.Mesh()
    a, b = np.arange(nr - 1), np.arange(nc - 1)
    for side, pic in ((1, fr), (-1, bk)):
        P = V + n * thick / 2 * side
        uu = np.linspace(0, pic.shape[1] - 1, nc)
        vv = np.linspace(0, pic.shape[0] - 1, nr)
        uv = np.zeros((nr - 1, nc - 1, 4, 2))
        for k, (di, dj) in enumerate(((0, 0), (0, 1), (1, 1), (1, 0))):
            uv[:, :, k, 0] = uu[b + dj][None]
            uv[:, :, k, 1] = vv[a + di][:, None]
        t = m.paint(pic)
        m.grid(P, KNIT, 'prop', closed=False, uv=uv, tex=t)
    return m


# ------------------------------------------------------------------------------------------------ a person holding it
class Holding:
    """times: up (it is held up folded), drop (the folds are let go), turn (it starts to turn round), and the end. The word faces them until the turn."""
    def __init__(self, who, F, drop, turn, at=(0, -.185, .36), turned=.46, frame=None):
        self.who, self.F, self.drop, self.turn, self.dur = who, F, drop, turn, turned
        self.fab, self.V = Fabric(), []
        for i, f in enumerate(F):
            t = i / FPS
            J = BB.joints(who, f)
            C = J['R'][BB.B['chest']]
            fwd = C[:, 2] * [1, 0, 1]
            fwd /= np.linalg.norm(fwd)
            side = np.cross([0, 1.0, 0], fwd)              # towards their own left hand
            mid = J['H'] + fwd * at[2] + [0, at[1], 0] + side * at[0]
            if callable(frame):
                mid = mid + frame(t)
            u = M.smooth((t - turn) / turned)
            sp = 1 - .30 * math.sin(math.pi * u) ** 2       # gathered a little as it goes round
            a = math.pi * u
            d = side * math.cos(a) + fwd * math.sin(a)
            hw = W / 2 * sp
            # columns run from cL to cR so that its front faces the holder until it is turned
            cL, cR = mid + d * hw, mid - d * hw
            out = np.cross(cL - cR, [0, 1.0, 0])
            out /= np.linalg.norm(out)
            self.V.append(self.fab.step(cL, cR, out, t < drop))
            # the hands: a corner each; for the turn the right one takes the middle and the left one lets go, then takes the other corner
            g = M.smooth((t - turn + .16) / .16) * (1 - M.smooth((t - turn - turned) / .14))
            low = np.array([0, -.012, 0])
            hL, hR = mid + side * (hw + .010), mid - side * (hw + .010)
            hR = hR * (1 - g) + (mid + [0, .012, 0]) * g
            hL = hL + (side * .10 + fwd * -.04 + np.array([0, -.03, 0])) * g
            for sd, h in (('L', hL), ('R', hR)):
                wr = h + low - (h - J['sh' + sd]) / np.linalg.norm(h - J['sh' + sd]) * .055
                BB.reach(f, who, 'arm' + sd, wr, pole=side * BB.SG[sd] * .9 + np.array([0, -1.0, 0]) - fwd * .2)

    def props(self, i):
        return [mesh(self.V[min(i, len(self.V) - 1)])]


def scene(who='patriot'):
    up, drop, turn, end = .45, 1.35, 3.0, 5.0
    st = lambda **k: pose(root=(0, .94, 0), armL=(50, 110), armR=(50, 110), out=(16, 16), **k)
    F0 = posed([(0, st(spine=(2, 4, 8), head=(16,))), (up, st(spine=(-2, -4, -6), head=(-2,))), (drop, st(spine=(-2, -3, -5), head=(2,))), (drop + .3, st(spine=(0, 0, 0), head=(12,))),
                (drop + .9, st(spine=(2, 4, 6), head=(17,))), (turn - .1, st(spine=(2, 4, 6), head=(17,))), (turn + .4, st(spine=(0, 0, 0), head=(2,))), (end, st(spine=(0, 0, 0), head=(1,)))])
    narrow = dict(open=.66, squint=.42, brow=-.55, brow_in=-.8, looky=-.7)
    F0 = F0.mood([(0, RR.JOY), (drop, dict(RR.JOY, looky=-.5)), (drop + .3, dict(open=1.15, brow=.4, looky=-.7)), (drop + .9, dict(open=.9, looky=-.7)), (drop + 1.35, narrow), (turn, narrow), (turn + .4, dict(narrow, looky=0.)), (end, dict(narrow, looky=0.))])
    F = M.fit(who, F0, hands=False)
    lift = lambda t: np.array([0, -.26 * (1 - M.smooth(t / up)), 0])
    h = Holding(who, F, drop, turn, frame=lift)
    return dict(cast=[(who, F)], hold=h, n=len(F))


def cam(size=(540, 960), tall=1.15, y=1.42, ss=2):
    return BB.Cam((0, y + .05, 5.0), (0, y, 0), tall, size, ss)


def main(a):
    if a[0] == 'side':
        from PIL import Image
        return Image.fromarray(np.hstack(sides())).save(a[1])
    d = scene()
    if a[0] == 'strip':
        from PIL import Image
        t0, t1, k = (float(v) for v in a[2:5]) if len(a) > 4 else (.4, 4.2, 12)
        idx = [min(d['n'] - 1, int(round(t * FPS))) for t in np.linspace(t0, t1, int(k))]
        J = M.loosen(*d['cast'][0])
        C = cam((420, 560), 1.05, 1.44)
        im = Image.new('RGB', (1680, 560 * -(-len(idx) // 4)))
        for q, i in enumerate(idx):
            im.paste(BB.small(M._pic(C, [J[i]], d['hold'].props(i), None), C.ss), (q % 4 * 420, q // 4 * 560))
        im.save(a[1], quality=88)
    else:
        print(M.play(a[1], d['cast'], cam(), props=d['hold'].props), 'seconds')


if __name__ == '__main__':
    main(sys.argv[1:]) if len(sys.argv) > 2 else print(__doc__)
