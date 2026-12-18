"""filmcow: the shared Satire-style drawing kit (flat colour, one thick black outline, lumpy shapes, circle hands).
Use it from the first frame of any new film so the look never needs a rescue (The Park's first version had no style
and had to be redrawn). Pure Pillow, no other files.
Rules of the look (guides/filmcow-style.md): flat colour (no gradients, glows or highlight blobs); ONE outline weight
round every shape; lumpy, lopsided shapes (blob), never perfect ovals; every copy different (palettes, sizes, facing);
circle hands with props laid over them; deadpan faces (heavy lids, one brow up, flat mouth); hard cuts; a close-up
for every reaction that matters.
"""
import math
import random

from PIL import ImageDraw

W, H = 1080, 1920
OUT = (20, 16, 16)


class Cam:
    def __init__(self, cx, cy, z, ss):
        self.cx, self.cy, self.z, self.ss = cx, cy, z, ss
    def p(self, x, y):
        return ((x - self.cx) * self.z + W / 2) * self.ss, ((y - self.cy) * self.z + H / 2) * self.ss
    def w(self, v):
        return max(1, v * self.z * self.ss)

class Ctx:
    def __init__(self, d, cam, ol=5):
        self.d, self.c, self.ol = d, cam, ol
    def ell(self, x, y, rx, ry, fill, line=True):
        a, b = self.c.p(x - rx, y - ry); c, e = self.c.p(x + rx, y + ry)
        self.d.ellipse([a, b, c, e], fill=fill, outline=OUT if line else None,
                       width=int(self.c.w(self.ol)) if line else 0)
    def poly(self, pts, fill, line=True):
        P = [self.c.p(*q) for q in pts]
        self.d.polygon(P, fill=fill)
        if line:
            self.d.line(P + [P[0]], fill=OUT, width=int(self.c.w(self.ol)), joint="curve")
    def rell(self, x, y, rx, ry, ang, fill, line=True, n=28):
        ca, sa = math.cos(ang), math.sin(ang)
        pts = []
        for i in range(n):
            t = 2 * math.pi * i / n
            ex, ey = rx * math.cos(t), ry * math.sin(t)
            pts.append((x + ex * ca - ey * sa, y + ex * sa + ey * ca))
        self.poly(pts, fill, line)
    def seg(self, a, b, wd, col=OUT):
        self.d.line([self.c.p(*a), self.c.p(*b)], fill=col, width=int(self.c.w(wd)))
    def rect(self, x0, y0, x1, y1, fill, r=0, line=True):
        a, b = self.c.p(x0, y0); c, e = self.c.p(x1, y1)
        self.d.rounded_rectangle([a, b, c, e], radius=self.c.w(r), fill=fill,
                                 outline=OUT if line else None, width=int(self.c.w(self.ol)) if line else 0)

def blob(X, lumps, fill, ol=5):
    """Overlapping lumps drawn as one shape with a single outline round the outside (no seams inside)."""
    X.ol = ol * 2
    for x, y, rx, ry, a in lumps:
        X.rell(x, y, rx, ry, a, OUT, line=True)
    X.ol = ol
    for x, y, rx, ry, a in lumps:
        X.rell(x, y, rx, ry, a, fill, line=False)


def limb(X, a, b, w, col):
    """A sleeve from a to b with round ends and an outline all the way round."""
    r = w / 2
    for p in (a, b):
        X.ell(p[0], p[1], r + 6, r + 6, OUT, line=False)
    X.seg(a, b, w + 12, OUT)
    for p in (a, b):
        X.ell(p[0], p[1], r, r, col, line=False)
    X.seg(a, b, w, col)


def rough(pts, amount=6, seed=0):
    """Hand-cut corners: every point nudged a little (the same each frame), so boxes never look like clip-art."""
    r = random.Random(seed)
    return [(x + r.uniform(-amount, amount), y + r.uniform(-amount, amount)) for x, y in pts]


def own_mouth(sp):
    """Call before drawing a mouth of your own over a face (gritted teeth, a grimace): the library's mouth must be off
    (sp['mouth'] = 'hidden'), or the face shows two mouths at once (Cry Minister, note 35)."""
    if sp.get('mouth') != 'hidden':
        raise ValueError(f"{sp.get('name', 'someone')}: a drawn mouth over the library's '{sp.get('mouth')}' mouth: "
                         "set sp['mouth'] = 'hidden' first (one mouth at a time)")


def install_circle_hands(B, r=26):
    """Make every arm drawn by burnham.py end in a plain circle hand; a 'phone' hand gets a phone laid over it; a
    'point' hand gets one round-ended finger out along the forearm (rule 41: whenever anyone points, a finger shows)."""
    if getattr(getattr(B, 'gesture_hand', None), 'point_finger', False):
        return                                   # already circle hands (the people engine, body.py, has them built in)
    def gesture_hand(p, el, wr, shape, skin, extra=None, t=0.0):
        d = (wr[0] - el[0], wr[1] - el[1])
        n = math.hypot(*d) or 1.0
        cx, cy = wr[0] + d[0] / n * 12, wr[1] + d[1] / n * 12
        # A forearm aimed at the lens (Dumbsday chat 2, 18 Dec: Thor's and Reed's points at Doom, who stands behind
        # the camera, read as a thumbs-up: a full-length finger drawn up the screen) is short on the picture; the
        # finger shortens with it (k: the forearm's drawn length over its true length, figure.FORE), and once it is
        # mostly towards the viewer the fingertip is drawn over the fist (pointing AT us), not beside it.
        k = min(1.0, n / 168.0)
        if shape == 'point':                     # one finger, its tip's join painted over (Sam, Ad-Vanced Notice 39b:
            ux, uy, w = d[0] / n, d[1] / n, 8.5    # the tip outlined as a separate ring read as a rude finger; Power
            tip = (cx + ux * 50 * k, cy + uy * 50 * k)   # Crime Action's shorter, slimmer finger: the house finger)
            p.poly([(cx - uy * w, cy + ux * w), (tip[0] - uy * w, tip[1] + ux * w), (tip[0] + uy * w, tip[1] - ux * w),
                    (cx + uy * w, cy - ux * w)], skin, OUT, 2.2)
            p.ell(tip[0], tip[1], w, w, skin, OUT, 2.2)
            p.poly([(tip[0] - ux * 6 - uy * (w - 1.5), tip[1] - uy * 6 + ux * (w - 1.5)),
                    (tip[0] - ux * 6 + uy * (w - 1.5), tip[1] - uy * 6 - ux * (w - 1.5)),
                    (cx + uy * (w - 1.5), cy - ux * (w - 1.5)), (cx - uy * (w - 1.5), cy + ux * (w - 1.5))], skin, None)
        if shape == 'phone':
            p.poly([(cx - 26, cy - 90), (cx + 26, cy - 90), (cx + 26, cy + 10), (cx - 26, cy + 10)], (52, 58, 72), OUT, 2.2)
        p.ell(cx, cy, r, r, skin, OUT, 2.4)
        if shape == 'point' and k < 0.6:         # at us: the fingertip in front of the fist, its knuckle line
            fx, fy = cx + ux * (r * 0.2 + 30 * k), cy + uy * (r * 0.2 + 30 * k)
            fr = w * 1.55                          # nearer than the fist: drawn a little bigger
            p.line([(cx - uy * r * 0.7 - ux * r * 0.25, cy + ux * r * 0.7 - uy * r * 0.25),
                    (cx + uy * r * 0.7 - ux * r * 0.25, cy - ux * r * 0.7 - uy * r * 0.25)], OUT, 1.8)   # knuckles
            p.ell(fx, fy, fr, fr, skin, OUT, 2.4)
            nail = tuple(min(255, int(c_ * 0.55 + 255 * 0.45)) for c_ in skin[:3])
            p.ell(fx, fy - fr * 0.1, fr * 0.55, fr * 0.45, nail, OUT, 1.4)
    gesture_hand.point_finger = True
    B.gesture_hand = gesture_hand

