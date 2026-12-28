#!/usr/bin/env python3
"""MAP  body: the people engine (one-route-kit Change 2, 20 Nov). One file owns each drawing step of a person: the
camera and pen, the body and its outfits, arm poses, the plain head (tools' test people only: a film's people come
from the people kit, people.py, which hangs each look's head and torso on HEADS and TORSOS), the head's tilt, the
house limbs (limbs.py) and circle hands (satire_style.py). Lifted out of Hope Again's film file (burnham.py) and the
hooks that six later films' files laid over it (The Traitors' head and torso hooks, Mossad's tilt, MidTerminal's
short sleeves in views.py), so no kit file loads a finished film and no step is overwritten by another file. Hope
Again's knights (armour, swords, crowns, its hall) stay with that film at its bookmark.

Map: constants | Cam, Local, Pen | canvas, gradient, shade, text, dk, lt, wrap, title_lines | the plain head
(head_outline, hair, beard, mouth, face) | head (HEADS, tilt: Rot) | torso (TORSOS) | arms, finger, pose_arms |
person | the house limbs and circle hands (_house)
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import houseline
import rustic
from ink import INK, curve, oval, soft



HERE = os.path.dirname(os.path.abspath(__file__))
W, H, SS = 1080, 1920, 2
HEM = 0.85    # the torso's hem width over the shoulders' (Sam, 20 Oct: hips about 15% narrower, less blocky)
SANS = os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf')
ANTON = os.path.join(HERE, 'fonts', 'Anton-Regular.ttf')
CRANBERRY = (178, 24, 52)
OFFWHITE = (238, 234, 238)

# skin tones and colours
PALE = (246, 208, 188)
PINK = (240, 196, 178)
OLIVE = (226, 184, 150)
BROWN = (176, 120, 86)
DEEP = (120, 78, 56)
NAVY = (34, 40, 62)
CHARCOAL = (46, 46, 54)


GOLD = (222, 176, 60)


class Cam:
    """World units are output pixels (1080 x 1920) at zoom 1; (cx, cy) is the world point at frame centre."""
    def __init__(self, z=1.0, cx=W / 2, cy=H / 2):
        self.z, self.cx, self.cy, self.s = z, cx, cy, z

    def P(self, x, y):
        return ((x - self.cx) * self.z + W / 2) * SS, ((y - self.cy) * self.z + H / 2) * SS

    def S(self, v):
        return v * self.z * SS


class Local:
    """A person's own coordinates (neck base at 0, 0; head width about 150) placed into the world."""
    def __init__(self, cam, ox, oy, s, flip=1):
        self.cam, self.ox, self.oy, self.k, self.flip = cam, ox, oy, s, flip
        self.s = cam.s * s

    def P(self, x, y):
        return self.cam.P(self.ox + self.k * x * self.flip, self.oy + self.k * y)

    def S(self, v):
        return self.cam.S(v * self.k)


# Lines that keep still (Patriot Christmas note 32, Sam, 23 Dec: "a strange effect where shading or lines pop in and out ... this happens a
# lot in the films"): lines were whole dots wide with hard edges, so a faint wrinkle one dot wide broke into dashes that changed with
# every small move, and came and went when the picture was made smaller. SMOOTH[0] = True: true width and soft edges. On for
# The Patriot Christmas Special (patriot_christmas_cast.cast) and, since 24 Dec (Sam's Y), for every new film: satire_template turns it
# on, for this pen and for burnham.Pen (3D sets) alike. Finished films stay as they were drawn.
SMOOTH = [False]


def soft_stroke(img, q, colr, w):
    """A line w dots wide (not a whole number) with a soft edge, through dots q of img: shared by both pens (body.Pen, burnham.Pen)."""
    import cv2
    a, m = np.asarray(q, float), w / 2 + 2
    x0, y0 = (max(0, int(v)) for v in np.floor(a.min(0) - m))
    x1, y1 = (min(int(e), int(v)) for v, e in zip(np.ceil(a.max(0) + m), img.size))
    if x1 <= x0 or y1 <= y0:
        return
    n = max(1.0, 2 * w - 1.0)                          # drawn at twice the size, then brought down (its soft edge is half a dot more each side)
    t = math.ceil(n - 1e-6)
    mask = np.zeros(((y1 - y0) * 2, (x1 - x0) * 2), np.uint8)
    cv2.polylines(mask, [np.round(((a - (x0, y0)) * 2 + .5) * 16).astype(np.int32)], False, 255, t, cv2.LINE_AA, 4)
    mask = cv2.resize(mask, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    if t > n:
        mask = cv2.convertScaleAbs(mask, alpha=n / t)
    c = tuple(int(v) for v in colr) + ((255,) if len(colr) == 3 and img.mode == 'RGBA' else ())
    img.paste(c, (x0, y0, x1, y1), Image.fromarray(mask, 'L'))


class Pen:
    """Flat fills with clean black outlines. Line widths grow more slowly than the drawing, so small
    people in a crowd keep readable outlines and close-ups do not get cartoon-heavy ones."""
    def __init__(self, img, cam):
        self.img, self.cam = img, cam
        self.d = ImageDraw.Draw(img)

    full = 1.6                           # what the module drawing calls an outline (its own LW; places.Piece.draw sets it). It says which line is meant; how thick that is: houseline.py

    def wide(self, lw, thing=False):
        if not rustic.fine():
            return lw * SS * 0.75 * max(0.25, self.cam.s) ** 0.6
        s = max(0.25, self.cam.s) ** 0.6
        return houseline.line(lw * 0.75 * s, self.full * 0.75 * s, SS, thing, min(1.0, s))

    def w(self, lw, thing=False):
        return max(1, int(round(self.wide(lw, thing))))

    def true_w(self, lw, thing=False):
        return max(1.0, self.wide(lw, thing)) if SMOOTH[0] else self.w(lw, thing)

    _part = None                         # the open part's mask drawer (see part()), else None
    _cover = None                        # [mask drawer, the body's points, body drawn yet] while cover() is open
    covered = None                       # where pieces lie on the body's cloth (bool array; cover()), else None

    def poly(self, pts, fill, line=INK, lw=4):
        q = [self.cam.P(*p) for p in pts]
        if fill is not None:
            self.d.polygon(q, fill=fill)
            if self._cover is not None and self._cover[1] is not None:
                if pts is self._cover[1]:          # the body's own cloth: from here on, what is drawn lies on it
                    self._cover[2] = True
                elif self._cover[2]:
                    self._cover[0].polygon(q, fill=255)
            if self._part is not None:     # inside a part: its own outline is not drawn; the part's edge is
                self._part[0].polygon(q, fill=255)
                self._part[1] = max(self._part[1], self.true_w(lw))
                return
        if line:
            self._stroke(q + [q[0]], line, lw, fill is None and tuple(line[:3]) != tuple(INK[:3]))
        elif fill is not None and SMOOTH[0]:              # a soft shape with no outline: its own edge smoothed (shading crawled too)
            self._stroke(q + [q[0]], fill, None)

    def _stroke(self, q, colr, lw, thing=False):
        """One line as it should look: its true width, soft at the edge (SMOOTH). lw None: only a shape's hard edge softened."""
        if not SMOOTH[0] or self.img.mode not in ('RGB', 'RGBA') or len(q) < 2:
            if lw is not None:
                self.d.line(q, fill=colr, width=self.w(lw, thing), joint='curve')
            return
        soft_stroke(self.img, q, colr, 1.0 if lw is None else self.true_w(lw, thing))

    def cover(self, started=False):
        """Right first time, limit 1 (Open Wounds cast v2, Sam's n6: "Kemi's orange detailing travels over her white
        collar"): while `with pen.cover():` is open, every shape filled AFTER the body's own cloth (the outline the
        torso hands its arms, limbs.hand_body) is recorded: the shirt, collar, lapels, neckline, buttons lie on the
        cloth. On closing, `pen.covered` holds where they are. A print drawn after (people.PRINTS) is kept off it, by
        the drawing order itself, whatever the colours (Kemi's shirt is exactly her jacket's navy: no colour test can
        tell them apart). No body handed (an outfit that hands none): nothing recorded, the print draws as before.
        started=True: the body is already drawn, everything filled is recorded (a collar piece drawn after it)."""
        import contextlib

        @contextlib.contextmanager
        def _open():
            mask = Image.new('L', self.img.size, 0)
            self._cover = [ImageDraw.Draw(mask), (None if not started else ()), started]
            try:
                yield self
            finally:
                self._cover = None
                self.covered = np.asarray(mask) > 0
        return _open()

    def part(self, line=INK):
        """Right first time, limit 1 (Sam's Y, 3 Dec): shapes drawn inside `with pen.part():` are ONE part of a person
        (a haircut's top, fall and side pieces; a collar and its flap; a sleeve and a body of the same cloth). Their
        fills are painted, their own outlines are not, and on closing ONE ink line is drawn round the part's outside
        edge, centred on it like the pen's own lines. So no line can sit inside a part (the stray-line notes) and the
        outline cannot miss a piece. The proven method it copies: bench_draw.ink (ink only where parts meet). Detail
        strokes (pen.line, an outline-only poly) inside a part are drawn as asked."""
        import contextlib

        @contextlib.contextmanager
        def _open():
            outer = self._part
            mask = Image.new('L', self.img.size, 0)
            self._part = [ImageDraw.Draw(mask), 1, mask]
            try:
                yield self
            finally:
                _, width, mask = self._part
                self._part = outer
                if outer is not None:              # a part inside a part joins the outer one
                    outer[0].bitmap((0, 0), mask, fill=255)
                    outer[1] = max(outer[1], width)
                elif line:
                    self.ink_edge(np.asarray(mask) > 0, width, line)
        return _open()

    def ink_edge(self, m, width, line=INK):
        """One ink line round a filled mask's outside edge, `width` dots wide and centred on the edge."""
        if SMOOTH[0]:
            import cv2
            ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0))
            if not len(ys):
                return
            r = int(width) + 4
            y0, y1, x0, x1 = max(0, ys[0] - r), min(m.shape[0], ys[-1] + r + 1), max(0, xs[0] - r), min(m.shape[1], xs[-1] + r + 1)
            k = np.pad(m[y0:y1, x0:x1].astype(np.uint8), 1, mode='edge')        # (the picture's own border is no edge)
            far = cv2.distanceTransform(k, cv2.DIST_L2, 5) - cv2.distanceTransform(1 - k, cv2.DIST_L2, 5)
            far = cv2.GaussianBlur(far.clip(-r, r), (0, 0), 1.1)[1:-1, 1:-1]       # the mask's stairs evened out
            soft = Image.fromarray(((width / 2 + .5 - np.abs(far)).clip(0, 1) * 255).astype(np.uint8), 'L')
            self.img.paste(tuple(line[:3]) + ((255,) if self.img.mode == 'RGBA' else ()), (int(x0), int(y0), int(x1), int(y1)), soft)
            return
        from scipy import ndimage
        r_out, r_in = max(1, width // 2), max(0, (width - 1) // 2)
        band = ndimage.binary_dilation(m, iterations=r_out) & ~(ndimage.binary_erosion(m, iterations=r_in) if r_in else m)
        if band.any():
            a = np.asarray(self.img).copy()
            a[band, :3] = line[:3]
            if a.shape[2] == 4:
                a[band, 3] = 255
            self.img.paste(Image.fromarray(a, self.img.mode))

    def ell(self, cx, cy, rx, ry, fill, line=INK, lw=4, rot=0, n=40):
        pts = [(cx + rx * math.cos(a) * math.cos(rot) - ry * math.sin(a) * math.sin(rot),
                cy + rx * math.cos(a) * math.sin(rot) + ry * math.sin(a) * math.cos(rot))
               for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
        self.poly(pts, fill, line, lw)

    def line(self, pts, colr=INK, lw=4):
        self._stroke([self.cam.P(*p) for p in pts], colr, lw, True)


def canvas(colr=(0, 0, 0)):
    return Image.new('RGBA', (W * SS, H * SS), colr + (255,))


def gradient(img, cam, box, c_mid, c_edge, centre, radius, squash=1.0, dim=1.0):
    """A radial wash (the conference backdrop's magenta glow into deep red), filling a world box."""
    x0, y0 = cam.P(box[0], box[1])
    x1, y1 = cam.P(box[2], box[3])
    x0, y0, x1, y1 = [int(round(v)) for v in (x0, y0, x1, y1)]
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(img.width, x1), min(img.height, y1)
    if x1 <= x0 or y1 <= y0:
        return
    X, Y = np.meshgrid(np.arange(x0, x1), np.arange(y0, y1))
    CX, CY = cam.P(*centre)
    R = cam.S(radius)
    d = np.sqrt(((X - CX) / R) ** 2 + ((Y - CY) / (R * squash)) ** 2)
    k = np.clip(d, 0, 1)[..., None] ** 1.3
    a = (np.array(c_mid) * (1 - k) + np.array(c_edge) * k) * dim
    tile = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')
    img.alpha_composite(tile, (x0, y0))


def shade(img, alpha, colr=(0, 0, 0)):
    img.alpha_composite(Image.new('RGBA', img.size, colr + (int(255 * alpha),)))


def text(img, cam, x, y, s, size, fill, font=ANTON, anchor='la', widen=1.0, stroke=0, stroke_fill=INK):
    """Lettering in world units (backdrop slogans, banners)."""
    f = ImageFont.truetype(font, max(4, int(cam.S(size))))
    sw = int(cam.S(stroke))
    l, t, r, b = f.getbbox(s, stroke_width=sw)
    lay = Image.new('RGBA', (r - l + 4, b - t + 4), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((2 - l, 2 - t), s, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke_fill)
    if widen != 1.0:
        lay = lay.resize((int(lay.width * widen), lay.height), Image.LANCZOS)
    X, Y = cam.P(x, y)
    if anchor == 'ma':
        X -= lay.width / 2
    img.alpha_composite(lay, (int(X), int(Y)))
    return lay.width / (cam.z * SS), lay.height / (cam.z * SS)


def dk(c, k=0.66):
    return tuple(int(v * k) for v in c)


def lt(c, k=1.25):
    return tuple(min(255, int(v * k)) for v in c)


def wrap(s, font, maxw):
    if '\n' in s:                     # a caption of two speakers' lines (Disgraced N9): each on its own row(s)
        return [r for part in s.split('\n') for r in wrap(part, font, maxw)]
    rows, cur = [], ''
    for w in s.split():
        trial = (cur + ' ' + w).strip()
        if cur and font.getbbox(trial)[2] > maxw:
            rows.append(cur)
            cur = w
        else:
            cur = trial
    rows.append(cur)
    return rows


def title_lines(img, lines=('HOPE', 'AGAIN'), cap=148, top=330, alpha=1.0):
    """The title at the account's standard size: each line's capitals `cap` px tall (Listening & Learning's
    size), Anton widened 20%, cranberry red, thick black outline, centred on the frame, top edge at `top`."""
    probe = ImageFont.truetype(ANTON, 1000)
    l, t, r, b = probe.getbbox('H')
    size = int(round(cap * 1000 / (b - t)))
    f = ImageFont.truetype(ANTON, size * SS)
    out = max(3, int(size * 0.075)) * SS
    y = top * SS
    for s in lines:
        l, t, r, b = f.getbbox(s, stroke_width=out)
        lay = Image.new('RGBA', (r - l + 2 * out, b - t + 2 * out), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        d.text((out - l, out - t), s, font=f, fill=(0, 0, 0), stroke_width=out, stroke_fill=(0, 0, 0))
        d.text((out - l, out - t), s, font=f, fill=CRANBERRY, stroke_width=max(1, int(f.size * 0.012)),
               stroke_fill=CRANBERRY)
        lay = lay.resize((int(lay.width * 1.2), lay.height), Image.LANCZOS)
        if alpha < 1:
            lay.putalpha(lay.getchannel('A').point(lambda v: int(v * alpha)))
        img.alpha_composite(lay, (int(540 * SS - lay.width / 2), int(y)))
        y += lay.height - 2 * out + out * 0.6


def head_outline(hx, hy, hw, hh, jaw):
    top = oval(hx, hy - 6, hw, hh, 40, math.pi, 2 * math.pi)
    j = {'square': (0.95, 0.62, 1.02), 'round': (0.98, 0.72, 0.96), 'long': (0.9, 0.5, 1.12),
         'soft': (0.9, 0.56, 1.0)}[jaw]
    return top + [(hx + hw, hy + 10), (hx + hw * j[0], hy + hh * 0.66), (hx + hw * j[1], hy + hh * 1.02 * j[2]),
                  (hx, hy + hh * 1.14 * j[2]), (hx - hw * j[1], hy + hh * 1.02 * j[2]),
                  (hx - hw * j[0], hy + hh * 0.66), (hx - hw, hy + 10)]


def plain_hair_back(p, sp, hx, hy, hw, hh):
    st, c = sp.get('hair'), sp.get('hair_c', (60, 44, 34))
    if st == 'long':  # straight, past the shoulders, behind the head
        p.poly(curve([(hx - hw - 14, hy - 40), (hx - hw - 20, hy + 100), (hx - hw - 18, hy + 160),
                      (hx + hw + 18, hy + 160), (hx + hw + 20, hy + 100), (hx + hw + 14, hy - 40),
                      (hx, hy - hh - 10)], 5), c, INK, 2.6)
    elif st == 'bob':  # to the jaw, flicking out
        p.poly(curve([(hx - hw - 18, hy - 30), (hx - hw - 26, hy + 70), (hx - hw - 10, hy + 118),
                      (hx + hw + 10, hy + 118), (hx + hw + 26, hy + 70), (hx + hw + 18, hy - 30),
                      (hx, hy - hh - 14)], 5), c, INK, 2.6)
    elif st == 'blonde':  # long, loose, over one shoulder
        p.poly(curve([(hx - hw - 12, hy - 40), (hx - hw - 20, hy + 150), (hx - hw - 6, hy + 270),
                      (hx + hw + 36, hy + 270), (hx + hw + 26, hy + 120), (hx + hw + 14, hy - 40),
                      (hx, hy - hh - 10)], 5), c, INK, 2.6)


def hair_front(p, sp, hx, hy, hw, hh, fx):
    st = sp.get('hair')
    c = sp.get('hair_c', (60, 44, 34))
    cd = tuple(int(v * 0.72) for v in c)
    if st in ('side', 'swept'):
        vol = 1.0 if st == 'side' else 1.12
        hair = [(hx - hw, hy - 12), (hx - hw - 2, hy - 54), (hx - hw * 0.76, hy - hh * 0.98 * vol),
                (hx - 10, hy - hh * 1.16 * vol), (hx + hw * 0.55, hy - hh * 1.12 * vol),
                (hx + hw, hy - hh * 0.8), (hx + hw + 2, hy - 16), (hx + hw * 0.86, hy - 44),
                (hx + hw * 0.5, hy - hh * 0.72), (fx - hw * 0.35, hy - hh * 0.8), (hx - hw * 0.72, hy - hh * 0.52),
                (hx - hw * 0.9, hy - 30)]
        p.poly(curve(hair), c, INK, 2.6)
        # the side parting and a few combed strands
        p.line([(fx - hw * 0.34, hy - hh * 0.82), (fx - hw * 0.22, hy - hh * 1.1 * vol)], cd, 2.2)
        for k in range(4):
            a = fx - hw * 0.1 + 22 * k
            p.line([(a, hy - hh * 1.06 * vol + 4 * k), (a + 20, hy - hh * 0.84 + 3 * k)], cd, 1.8)
        if sp.get('grey'):  # grey at the temples
            for sgn in (-1, 1):
                p.line([(hx + sgn * (hw - 3), hy - 14), (hx + sgn * (hw - 2), hy - 48)], sp['grey'], 3.0)
    elif st == 'crop':  # very short, close to the head
        hair = [(hx - hw, hy - 18), (hx - hw * 0.94, hy - hh * 0.7), (hx - hw * 0.5, hy - hh * 1.0),
                (hx + hw * 0.5, hy - hh * 1.0), (hx + hw * 0.94, hy - hh * 0.7), (hx + hw, hy - 18),
                (hx + hw * 0.9, hy - 36), (hx + hw * 0.6, hy - hh * 0.72), (hx, hy - hh * 0.8),
                (hx - hw * 0.6, hy - hh * 0.72), (hx - hw * 0.9, hy - 36)]
        p.poly(curve(hair), c, INK, 2.4)
    elif st == 'bald':  # a band round the back and sides, a shiny crown
        for sgn in (-1, 1):
            p.poly(curve([(hx + sgn * hw, hy + 14), (hx + sgn * (hw + 4), hy - 40), (hx + sgn * hw * 0.8, hy - hh * 0.7),
                          (hx + sgn * hw * 0.7, hy - hh * 0.6), (hx + sgn * (hw - 12), hy - 30),
                          (hx + sgn * (hw - 10), hy + 10)], 4), c, INK, 2.2)
        if not sp.get('no_shine'):                    # none lying (it read as a balloon, Sam 10 Nov)
            p.ell(hx + hw * 0.25, hy - hh * 0.72, hw * 0.22, hh * 0.08, (255, 240, 230), None, rot=0.2)
    elif st == 'wisps':  # an old man's thin white hair round a bald crown
        for sgn in (-1, 1):
            p.poly(curve([(hx + sgn * (hw + 2), hy + 10), (hx + sgn * (hw + 16), hy - 36),
                          (hx + sgn * (hw + 4), hy - hh * 0.72), (hx + sgn * (hw - 10), hy - 40),
                          (hx + sgn * (hw - 6), hy + 4)], 4), c, INK, 2.0)
        p.line([(hx - 20, hy - hh * 1.02), (hx - 6, hy - hh * 1.2), (hx + 8, hy - hh * 1.04)], INK, 1.6)
        p.ell(hx + hw * 0.2, hy - hh * 0.74, hw * 0.24, hh * 0.08, (255, 238, 228), None, rot=0.2)
    elif st in ('long', 'bob', 'blonde'):  # the fringe and top of longer hair
        part = fx - hw * 0.1 if st != 'blonde' else fx + hw * 0.25
        hair = [(hx - hw - 6, hy + 30), (hx - hw - 8, hy - 50), (hx - hw * 0.7, hy - hh * 1.02),
                (part, hy - hh * 1.16), (hx + hw * 0.7, hy - hh * 1.02), (hx + hw + 8, hy - 50),
                (hx + hw + 6, hy + 30), (hx + hw * 0.86, hy - 20), (part + hw * 0.5, hy - hh * 0.66),
                (part, hy - hh * 0.86), (part - hw * 0.62, hy - hh * 0.5), (hx - hw * 0.86, hy - 20)]
        if st == 'bob':  # a swept fringe
            hair[9] = (part - hw * 0.1, hy - hh * 0.62)
            hair[10] = (part - hw * 0.62, hy - hh * 0.36)
        p.poly(curve(hair), c, INK, 2.6)
        p.line([(part, hy - hh * 1.14), (part + 4, hy - hh * 0.9)], cd, 2.0)
        for k in range(3):
            p.line([(hx - hw * 0.6 + 18 * k, hy - hh * 0.8), (hx - hw * 0.8 + 10 * k, hy - 10)], cd, 1.6)
            p.line([(hx + hw * 0.6 - 18 * k, hy - hh * 0.8), (hx + hw * 0.8 - 10 * k, hy - 10)], cd, 1.6)
    elif st == 'turban':
        tc = sp.get('turban_c', (38, 48, 92))
        td = tuple(int(v * 0.7) for v in tc)
        tb = [(hx - hw - 10, hy - 22), (hx - hw - 14, hy - 80), (hx - hw * 0.72, hy - hh * 1.28),
              (hx, hy - hh * 1.5), (hx + hw * 0.72, hy - hh * 1.3), (hx + hw + 14, hy - 80), (hx + hw + 10, hy - 22),
              (hx + hw * 0.5, hy - 44), (hx, hy - 60), (hx - hw * 0.5, hy - 44)]
        p.poly(curve(tb, 5), tc, INK, 2.6)
        for k in range(3):  # the folds crossing in a V at the front
            p.line([(hx - hw - 6 + 8 * k, hy - 40 - 30 * k), (fx, hy - 70 - 26 * k),
                    (hx + hw + 6 - 8 * k, hy - 40 - 30 * k)], td, 2.2)


def beard(p, sp, hx, hy, hw, hh, fx):
    st = sp.get('beard')
    if not st:
        return
    c = sp.get('beard_c', sp.get('hair_c', (60, 44, 34)))
    if st in ('full', 'white'):
        long = 1.5 if st == 'white' else 1.3
        pts = [(hx - hw - 1, hy - 4), (hx - hw * 0.96, hy + hh * 0.7), (hx - hw * 0.6, hy + hh * 1.2 * long),
               (fx, hy + hh * 1.38 * long), (hx + hw * 0.6, hy + hh * 1.2 * long), (hx + hw * 0.96, hy + hh * 0.7),
               (hx + hw + 1, hy - 4), (hx + hw * 0.7, hy + 30), (fx + 30, hy + 36), (fx, hy + 30),
               (fx - 30, hy + 36), (hx - hw * 0.7, hy + 30)]
        p.poly(curve(pts, 5), c, INK, 2.6)
        cd = tuple(int(v * 0.8) for v in c)
        for k in range(5):
            x = fx - 40 + 20 * k
            p.line([(x, hy + hh * 0.9), (x + 3, hy + hh * 1.15 * long)], cd, 1.6)
        if sp.get('beard_grey'):
            for k in range(4):
                x = fx - 34 + 22 * k
                p.line([(x, hy + hh * 0.95), (x - 2, hy + hh * 1.2 * long)], sp['beard_grey'], 2.0)
    elif st == 'stubble':
        if sp.get('heavy_stubble'):  # tough stubble: a flat shadow over the jaw, cheeks and lip, then the dots
            tone = tuple(int(a + (b - a) * 0.3) for a, b in zip(sp['skin'], sp.get('beard_c', (90, 70, 60))))
            p.poly(curve([(hx - hw * 0.96, hy + 20), (hx - hw * 0.9, hy + hh * 0.66), (hx - hw * 0.5, hy + hh * 1.0),
                          (fx, hy + hh * 1.08), (hx + hw * 0.5, hy + hh * 1.0), (hx + hw * 0.9, hy + hh * 0.66),
                          (hx + hw * 0.96, hy + 20), (fx + 34, hy + 44), (fx + 14, hy + 40), (fx - 14, hy + 40),
                          (fx - 34, hy + 44)], 4), tone, None)
        rng = np.random.default_rng(5)
        for _ in range(140 if sp.get('heavy_stubble') else 70):
            a = rng.uniform(0.3, math.pi - 0.3)
            r = rng.uniform(0.6, 0.95)
            sx, sy = fx + hw * 0.86 * r * math.cos(a), hy + 30 + hh * 0.72 * r * math.sin(a)
            p.ell(sx, sy, 0.9, 0.9, sp.get('beard_c', (90, 70, 60)), None)


def mouth_by_level(base, lv, i=0):
    """Pick a mouth shape from how loud the voice is right now: shut, then opening, then the full shout."""
    if lv < 0.1:
        return 'line'
    if lv < 0.3:
        return 'small'
    if lv < 0.6:
        return ['mid', 'open'][i % 2]
    return base


def mouth(p, sp, t, fx, my):
    m = sp.get('mouth', 'line')
    if isinstance(m, str) and m.startswith('v:'):         # a spoken shape (mouths.py: sp['mouth'] = 'v:AI')
        import mouths
        shape = m[2:]
        if sp.get('smile', 0.0) <= -0.6 and shape in ('etc', 'E', 'AI'):   # an angry face talks angrily (Milburn
            shape += '!'                                                      # critique r2: rage read as a laugh)
        return mouths.draw(p, sp, fx, my, shape)
    m = sp.get('mouth', 'line')
    if m == 'talk':
        m = ['mid', 'small', 'open', 'small', 'mid', 'line'][int(t * 11) % 6]
    if m == 'line':
        p.line([(fx - 16, my + 2), (fx, my), (fx + 16, my + 3)], INK, 2.4)
    elif m == 'set':  # stoic: flat, the corners down a touch
        p.line([(fx - 20, my + 5), (fx - 8, my), (fx + 8, my), (fx + 20, my + 5)], INK, 2.6)
    elif m == 'smile':
        p.line([(fx - 20, my - 4), (fx - 8, my + 5), (fx + 8, my + 5), (fx + 20, my - 4)], INK, 2.4)
    elif m == 'grin':
        p.poly([(fx - 24, my - 4), (fx + 24, my - 4), (fx + 14, my + 12), (fx - 14, my + 12)], (250, 250, 246), INK, 2.2)
    elif m in ('small', 'mid', 'open'):
        h = {'small': 7, 'mid': 13, 'open': 18}[m]
        w = {'small': 15, 'mid': 17, 'open': 14}[m]
        p.poly([(fx - w, my - 2), (fx + w, my - 3), (fx + w * 0.7, my + h), (fx - w * 0.7, my + h)], (70, 26, 30), INK, 2.2)
        if m != 'small':
            p.poly([(fx - w * 0.8, my - 1), (fx + w * 0.8, my - 2), (fx + w * 0.7, my + 3), (fx - w * 0.7, my + 3)],
                   (245, 245, 240), None)
    elif m == 'cheer':  # a delighted roar: wide, corners up
        pts = curve([(fx - 36, my - 12), (fx, my - 6), (fx + 36, my - 12), (fx + 26, my + 22), (fx, my + 36),
                     (fx - 26, my + 22)], 4)
        p.poly(pts, (80, 24, 30), INK, 2.6)
        p.poly([(fx - 28, my - 9), (fx + 28, my - 9), (fx + 22, my), (fx - 22, my)], (248, 248, 242), None)
        p.ell(fx, my + 26, 14, 7, (196, 90, 96), None)
    elif m == 'shout':  # a bellow: wide open, top teeth, tongue
        pts = curve([(fx - 30, my - 8), (fx, my - 12), (fx + 30, my - 8), (fx + 24, my + 26), (fx, my + 40),
                     (fx - 24, my + 26)], 4)
        p.poly(pts, (80, 24, 30), INK, 2.6)
        p.poly([(fx - 24, my - 6), (fx + 24, my - 6), (fx + 20, my + 2), (fx - 20, my + 2)], (248, 248, 242), None)
        p.ell(fx, my + 30, 14, 7, (196, 90, 96), None)


def face(img, p, sp, t, hx, hy, hw, hh):
    turn = sp.get('turn', 0.0)  # -1 turned to our left, +1 to our right
    fx = hx + turn * hw * 0.22
    look = sp.get('look', turn)
    skin = sp['skin']
    skin_d = tuple(int(v * 0.88) for v in skin)
    if sp.get('age'):  # lines under the eyes and round the mouth
        for sgn in (-1, 1):
            ex = fx - 8 + sgn * 30
            p.line([(ex - 12, hy + 8), (ex, hy + 12), (ex + 12, hy + 8)], skin_d, 1.8)
            p.line([(fx + sgn * 26, hy + 34), (fx + sgn * 36, hy + 62)], skin_d, 1.8)
    for k in range(sp.get('creases', 0)):
        p.line([(fx - 30, hy - 44 + 9 * k), (fx - 6, hy - 48 + 9 * k), (fx + 24, hy - 45 + 9 * k)], skin_d, 1.8)
    blink = sp.get('blink', False)
    lid = sp.get('lid', 0) + 3 * sp.get('harrow', 0.0)
    bc = sp.get('brow_c', tuple(int(v * 0.8) for v in sp.get('hair_c', (60, 44, 34))))
    for sgn in (-1, 1):
        ex, ey = fx - 4 + sgn * 30, hy - 8
        if blink:
            p.line([(ex - 16, ey), (ex, ey + 3), (ex + 16, ey)], INK, 2.4)
        else:
            almond = [(ex - 17, ey), (ex - 8, ey - 8), (ex + 8, ey - 8), (ex + 17, ey), (ex + 8, ey + 7), (ex - 8, ey + 7)]
            p.poly(almond, (250, 250, 248), INK, 2.0)
            lv = sp.get('look_v', 0.0)                                   # +1 down, -1 up
            px_, py_ = ex + look * 7, ey + 1 + lv * 5
            # the pupil stays inside the eye: any part past the eye's edge is under the lid (Sam, 19 Oct), so it is
            # drawn already cut to the eye's outline (each point held between its top and bottom edges)
            def _edge(x, pts):
                for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                    if x0 <= x <= x1:
                        return y0 + (y1 - y0) * (x - x0) / max(1e-6, x1 - x0)
                return ey
            bot = [(ex - 17, ey), (ex - 8, ey + 7), (ex + 8, ey + 7), (ex + 17, ey)]
            top = [(ex - 17, ey), (ex - 8, ey - 8), (ex + 8, ey - 8), (ex + 17, ey)]
            circ = [(px_ + 4.5 * math.cos(a_), py_ + 4.5 * math.sin(a_)) for a_ in np.linspace(0, 2 * math.pi, 24, endpoint=False)]
            circ = [(x, min(max(y, _edge(x, top) + 1), _edge(x, bot) - 1)) for x, y in circ]
            p.poly(circ, INK, None)
            if lid > 0:  # a heavy lid drooping over the top of the eye
                p.poly([(ex - 18, ey - 2), (ex - 8, ey - 10), (ex + 8, ey - 10), (ex + 18, ey - 2), (ex + 17, ey - 1 + lid),
                        (ex + 8, ey - 9 + lid), (ex - 8, ey - 9 + lid), (ex - 17, ey - 1 + lid)], dk(skin, 0.84), None)
            p.line([(ex - 17, ey - 1 + lid), (ex - 8, ey - 9 + lid), (ex + 8, ey - 9 + lid), (ex + 17, ey - 1 + lid)],
                   INK, 2.6)
        raise_ = sp.get('brow_raise', 0)
        bw = sp.get('brow_w', 3.2)
        br = sp.get('brows')
        if br == 'fierce':  # inner ends pulled down: a serious, fierce bellow
            p.line([(ex - sgn * 6, ey - 12), (ex + sgn * 8, ey - 20), (ex + sgn * 22, ey - 26)], bc, bw * 1.2)
        elif br == 'joy':  # high and arched, the eyes creased with delight
            p.line([(ex - sgn * 8, ey - 26), (ex + sgn * 6, ey - 34), (ex + sgn * 20, ey - 28)], bc, bw)
            if not blink:
                p.line([(ex - 15, ey + 7), (ex, ey + 3), (ex + 15, ey + 7)], INK, 2.0)
        else:
            p.line([(ex - sgn * 4 - sgn * 2, ey - 22 - raise_), (ex + sgn * 20, ey - 20 - raise_ * 0.3)], bc, bw)
    h = sp.get('harrow', 0.0)
    if h > 0:  # the weight of the world: dark rings under the eyes, bags, heavier lids
        for sgn in (-1, 1):
            ex, ey = fx - 4 + sgn * 30, hy - 8
            soft(img, p.cam, [(ex - 20, ey + 5), (ex - 8, ey + 16), (ex + 8, ey + 16), (ex + 20, ey + 5), (ex + 8, ey + 10),
                              (ex - 8, ey + 10)], (96, 52, 84), 0.5 * h, 3)
            if h > 0.2:
                p.line([(ex - 16, ey + 9), (ex - 6, ey + 14), (ex + 6, ey + 14), (ex + 16, ey + 9)], dk(skin, 0.72), 2.0)
            if h > 0.55:
                p.line([(ex - 12, ey + 20), (ex, ey + 24), (ex + 12, ey + 20)], dk(skin, 0.78), 1.8)
    if sp.get('glasses'):  # dark rectangular frames
        gc = sp.get('glasses_c', (30, 28, 34))
        for sgn in (-1, 1):
            ex = fx - 4 + sgn * 30
            p.poly([(ex - 25, hy - 24), (ex + 25, hy - 24), (ex + 23, hy + 8), (ex - 23, hy + 8)], None, gc, 4.2)
        p.line([(fx - 9, hy - 18), (fx - 4, hy - 21), (fx + 1, hy - 18)], gc, 3.6)
        for sgn in (-1, 1):
            p.line([(fx - 4 + sgn * 55, hy - 20), (hx + sgn * (hw + 2), hy - 16)], gc, 3.0)
    nose = sp.get('nose', 'line')
    if nose == 'long':
        p.line([(fx - 2, hy - 8), (fx - 14, hy + 34), (fx - 6, hy + 42), (fx + 8, hy + 38)], INK, 2.0)
        p.line([(fx - 18, hy + 38), (fx - 13, hy + 42)], INK, 1.6)
    else:
        p.line([(fx - 2, hy - 4), (fx - 10, hy + 26), (fx - 4, hy + 32), (fx + 7, hy + 30)], INK, 2.0)
        p.line([(fx - 14, hy + 30), (fx - 10, hy + 33)], INK, 1.6)
    if sp.get('blush'):
        for sgn in (-1, 1):
            p.ell(fx + sgn * 40, hy + 30, 14, 8, (236, 150, 140), None)
    return fx


def plain_head(img, p, sp, t, hx, hy):
    """The engine's plain head: tools' test people (a film's people come from the people kit: HEADS)."""
    hw, hh = sp.get('hw', 72), sp.get('hh', 88)
    skin = sp['skin']
    turn = sp.get('turn', 0.0)
    for sgn in (-1, 1):  # ears, pushed round by a turn
        p.poly(oval(hx + sgn * (hw + 2) - turn * 6, hy + 6, 12, 22), skin, INK, 2.4)
    p.poly(head_outline(hx, hy, hw, hh, sp.get('jaw', 'square')), skin, INK, 2.6)
    # no darker shadow side on the face or clothes (Sam, 14 Nov): the house look gives the depth
    fx = face(img, p, sp, t, hx, hy, hw, hh)
    beard(p, sp, hx, hy, hw, hh, fx)
    mouth(p, sp, t, fx, hy + sp.get('mouth_y', 60))
    hair_front(p, sp, hx, hy, hw, hh, fx)
    if sp.get('earring'):
        p.ell(hx - hw - 2, hy + 30, 4, 4, GOLD, INK, 1.2)


class Rot:
    """A person's local frame, turned about a pivot (to tilt the head)."""
    def __init__(self, L, a, pivot=(0, -60)):
        self.L, self.c, self.s_, self.pv = L, math.cos(a), math.sin(a), pivot
        self.s, self.cam = L.s, L.cam

    def P(self, x, y):
        dx, dy = x - self.pv[0], y - self.pv[1]
        return self.L.P(self.pv[0] + dx * self.c - dy * self.s_, self.pv[1] + dx * self.s_ + dy * self.c)

    def S(self, v):
        return self.L.S(v)


def tilted(fn):
    """Draw a head part turned about the neck by sp['tilt'] (radians), so heads can tilt and sway (from Mossad)."""
    def draw(*args):
        sp = next(a for a in args if isinstance(a, dict))
        if not sp.get('tilt'):
            return fn(*args)
        args = list(args)
        k = next(i for i, a in enumerate(args) if isinstance(a, Pen))
        args[k] = Pen(args[k].img, Rot(args[k].cam, sp['tilt'], pivot=(0, -60)))
        return fn(*args)
    return draw


HEADS, TORSOS = {}, {}      # each look's own head and torso, by who (the people kit fills them: people.install)
HAIR_BEHIND = {}            # a look's own hair behind the head, by who (people.install: a famous look's curls)


def head(img, p, sp, t, hx, hy):
    """A look's own head (HEADS), else the plain head, turned by sp['tilt']."""
    f = HEADS.get(sp.get('who'))
    if f is None:
        borrowed_head_refused(sp)
        stand_in_refused(sp)
    return f(img, p, sp, t, hx, hy) if f else tilted(plain_head)(img, p, sp, t, hx, hy)


def stand_in_refused(sp, view='front'):
    """Huang-derful note 40 (Sam, 5 Dec: "we don't create any characters with that old plain stand-in code anymore
    ... I was hoping that the ability for you to even access that type of character creation had been removed and
    archived"): the plain stand-in head (plain_head, views' plain_head_view) draws only a tool's own grey test
    figure that says so (sp['stand_in'] = True). Any other person reaching it is refused: hang their own head (the
    people kit: people.install; an older film's cast: traitors_cast.hang). Finished films draw from their saved
    copies (freeze.py), so none needs it. Kittest stand_in_fenced."""
    if not sp.get('stand_in'):
        raise RuntimeError(f"{sp.get('name') or sp.get('who') or 'someone'} ({view}): would be drawn with the old "
                           f"plain stand-in head (retired, Sam 5 Dec): give them their own head (people.install, or "
                           f"traitors_cast.hang for an older film's cast)")


def borrowed_head_refused(sp):
    """Note 39 (Huang-derful, 5 Dec; Sam: "we have a perfectly good Trump model from Mid-Terminal"): a person with
    their own head in an older film's cast (traitors_cast.HEADS: Trump, Satan, Vance...) but not hung on this engine
    would draw as the plain stand-in head. Refused: hang them first (traitors_cast.hang). Kittest borrowed_head_hung."""
    TC = sys.modules.get('traitors_cast')
    who = sp.get('who')
    if TC is not None and who in getattr(TC, 'HEADS', {}):
        raise RuntimeError(f"{sp.get('name') or who}: their own head (from their own film's cast) is not hung on the "
                           f"engine, so the plain stand-in head would draw: call traitors_cast.hang('{who}') first")


def hair_back(p, sp, hx, hy, hw, hh):
    """The plain head's hair behind the head; a look with its own head draws its own (HEADS)."""
    if sp.get('who') in HEADS:
        f = HAIR_BEHIND.get(sp.get('who'))
        return f(p, sp, hx, hy, hw, hh) if f else None
    return tilted(plain_hair_back)(p, sp, hx, hy, hw, hh)


def hand(p, x, y, skin, r=19, rot=0.0):
    p.ell(x, y, r, r * 0.86, skin, INK, 2.4, rot=rot)


ARM_TOP = 34.5     # the house arm's half width at the shoulder (limbs: 1.15 x 30): the shoulder rounds over it


def ink_units(p):
    """The body's outline thickness in the person's own units (Pen.w grows slower than the drawing)."""
    return Pen(p.img, p.cam).w(2.6) / (p.cam.S(1) or 1.0)


# Builds (GTA cast chat, 20 Nov: Sam, "the correct body shapes"; measured from the game's own art in
# references/grand-theft-autism/, notes "Body shapes measured"): the body's half width at each height as a share of
# the shoulders. None is the house body (the sides out to sw + 6 at 200, then in to the hem): every film before keeps it.
# 'man': a broad chest tapering to the waist (the game's Jason: waist 0.78 of the shoulders); 'woman': a chest
# narrower than the shoulders, a real waist (Lucia: 0.63) and hips back out to the hem (0.85, rule: hips 15% under).
import bodyshape as _BS                         # R1 step 2 (18 Dec): every build is ONE description in bodyshape.py
# (the comments that stood here, on how each build was measured, are kept word for word in notes/archive/body-figs.md)
FIGS = _BS.figs()
FIG_HEM = _BS.fig_hems()                        # the hem's width over the shoulders (else HEM)
WOMEN_FIGS = ('woman',) + _BS.women_legs()      # the builds a woman is drawn on (castsheet's build check)


def fig_half(fig, y, sw, bottom, hem=None):
    """The build's half width at height y (None: the house body's, as front_outline draws it). `hem`: the width at
    the bottom over the shoulders when it is not the build's own (seat_hem: a short jacket, the trousers' seat)."""
    if not fig:
        return float(np.interp(y, [60, 200, bottom], [sw, sw + 6, sw * HEM]))
    ys, ks = zip(*FIGS[fig])
    return sw * float(np.interp(y, ys + (bottom,), ks + (hem or FIG_HEM.get(fig, HEM),)))


# A short jacket (Open Wounds chat 7; Kemi's photos, notes/learn/kemi-build/measures.json: "her blazer ends here,
# above the hip", 1.35 of the shoulders below the collar = 433 in body units; the blind judge: "straight body, no
# waist" on the long box jacket): `jacket NNN` in the cast file ends the jacket there; below it the body is her
# trousers' seat, which curves in from the hip (the build's own widest point, unchanged) to the thighs, so the hip
# reads as a hip and not a box hem. Its width at the hem over the shoulders: the thigh's outer edge there
# (views.WOMAN_LEG), so the seat and the thigh are one line.
SEAT_HEM = 0.85
SEAT_BACK_CORNER = False   # True: chat 14's seat back line round the flat bottom's corner (Sam's note 6; kittest stray_ink)


def seat_hem(sp):
    """The hem width a person's outline ends on (None: the build's own)."""
    return SEAT_HEM if sp.get('jacket_hem') and (_BS.of(sp) or {}).get('seat_hem') else None


def trouser_seat(p, sp, body, view_bottom, thighs=None, r7=False, rear=False):
    """A short jacket: the body's outline below the jacket's hem painted in the trousers (the seat), its top edge the
    jacket's hem line. `body`: the outline just drawn, in the same pen; `thighs`: the legs' outer edges (left, right)
    at the body's bottom (views.person works them out): no line across the bottom between them (the seat runs on
    into the thighs, drawn before, their tops under it); where the seat is wider than the thighs (turned, the seat
    over the back of the thigh), its underside is drawn. r7: seated on R7's lower body (views.seated_lower, new
    films), which already draws the bottom and the hips' outside edge: only the hem line, no sides or bottom line (they
    stood inside R7's bottom as a box under a short top: R7 chat 2, Kemi's hi-vis)."""
    hem = sp.get('jacket_hem')
    if not hem or hem >= view_bottom - 4:
        return
    pts = [tuple(map(float, q)) for q in body]
    out = []
    for a, b in zip(pts, pts[1:] + pts[:1]):            # the outline cut to y >= hem (one half-plane)
        ia, ib = a[1] >= hem, b[1] >= hem
        if ia:
            out.append(a)
        if ia != ib:
            u = (hem - a[1]) / (b[1] - a[1])
            out.append((a[0] + (b[0] - a[0]) * u, hem))
    if len(out) < 3:
        return
    col = sp.get('trousers', (40, 40, 46))
    xs = [x for x, _ in out]
    p.poly(out, col, None)
    if r7:                                               # the body's own bottom line painted out too (it lies
        p.poly([(x, y + 5.0 if y > view_bottom - 8.0 else y) for x, y in out], col, None)   # inside R7's lap)
        p.line([(min(xs) + 1.5, hem), (max(xs) - 1.5, hem)], INK, 2.6)
        if rear:                                         # turned, on the full body (R7 chat 14, Sam's note 5: "needs
            x0 = min(xs)                                 # stronger lining as with the rest of the model"): the seat's
            drawn = [(x, y + 5.0 if y > view_bottom - 8.0 else y) for x, y in out]   # back line is the person's
            on = [q[0] < x0 + 0.3 * (max(xs) - x0) for q in drawn]                    # outline, down to the seat:
            if any(on) and not all(on):                                               # the outline's one run of
                k = on.index(False)                                                   # points on the back side,
                drawn, on = drawn[k:] + drawn[:k], on[k:] + on[:k]                    # in its own order
                back = [q for q, o in zip(drawn, on) if o and (SEAT_BACK_CORNER or q[1] <= view_bottom - 8.0)]   # never round the
                #                                 flat outline's bottom corner: the solid draws the bottom (R7 chat 15,
                #                                 Sam's note 6: it ran on into the trousers as a stray line, kittest stray_ink)
                if len(back) > 1:
                    p.line(back, INK, 2.6)
        return
    lo = [q for q in out if q[1] > view_bottom - 1.0]
    x0, x1 = min(x for x, _ in lo), max(x for x, _ in lo)
    tl, tr, gap = thighs or (x0, x1, None)
    a, b = max(x0, tl) + 1.0, min(x1, tr) - 1.0
    yb = view_bottom
    if b > a:                                            # the body's own bottom line painted out over the thighs,
        floor = [(b, yb + 6), (a, yb + 6)]               # down to where the legs part: the crotch a small round
        if gap:                                          # point, never a line up into the seat (Sam's note 8,
            g0, g1 = gap                                 # "camel toe")
            m, h = 0.5 * (g0 + g1), 0.5 * (g1 - g0) + 3.0
            arch = [(m + h * math.cos(t), yb + 6 - 6 * math.sin(t)) for t in np.linspace(0, math.pi, 9)]
            floor = [(b, yb + 6)] + arch + [(a, yb + 6)]
            p.poly([(a, yb - 4), (b, yb - 4)] + floor, col, None)
            p.line(arch, INK, 2.6)
        else:
            p.poly([(a, yb - 4), (b, yb - 4)] + floor, col, None)
    p.line([(min(xs) + 1.5, hem), (max(xs) - 1.5, hem)], INK, 2.6)   # the jacket's hem (its ends inside the sides)
    mid = (x0 + x1) / 2
    for sg in (-1, 1):                                   # each side, from the hem down the body's own edge
        side = sorted((q for q in out if (q[0] - mid) * sg > 0), key=lambda q: q[1])
        p.line(side, INK, 2.6)


def _chaikin(pts, n=2):
    """Corners cut (n times), the ends kept: a smooth side from a few measured heights."""
    for _ in range(n):
        out = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            out += [(0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]),
                    (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1])]
        pts = out + [pts[-1]]
    return pts


def front_outline(sw, bottom, o=2.0, fig=None, arm_w=30.0, hem=None):
    """The body's outline seen from the front (or the back): the collar, each shoulder sloping down and rounding over
    the top of the arm on the arm's own circle (its joint sits at sw - 14, 60: views.standing), the sides, the hem.
    Was a flat slope to a corner at (0.8 sw, 12): the arm's round top sat lower, so the outline stepped down, then
    up over the arm, a small chip at every shoulder (one-route-kit chat 5, Sam 20 Nov, the Blessed jury). `o`: the
    outline's thickness (ink_units): the body's line runs just outside the arm's fill, on the arm's own outline, so
    the arm (which hides its line over the body) and the body (whose line is painted out under the arm) leave no gap."""
    cx, cy, R = sw - 14.0, 60.0, ARM_TOP * arm_w / 30.0 + 0.5 * o + 0.8
    ax, ay = 40.0, -4.0
    dx, dy = cx - ax, cy - ay
    L = math.hypot(dx, dy)
    off = math.asin(min(0.99, R / L))
    th = math.atan2(dy, dx) - off                       # the slope that just touches the arm's top
    tx, ty = ax + L * math.cos(off) * math.cos(th), ay + L * math.cos(off) * math.sin(th)
    a0 = math.atan2(ty - cy, tx - cx)
    a1 = math.atan2(-math.sqrt(max(1.0, R * R - (sw - cx) ** 2)), sw - cx)   # where the circle meets the side
    arc = [(cx + R * math.cos(a), cy + R * math.sin(a)) for a in np.linspace(a0, a1, 8)]
    if fig:                                             # the build's side, smooth, from the arm down to the hem
        side = [(fig_half(fig, y, sw, bottom, hem), y) for y, _ in FIGS[fig] if arc[-1][1] + 20 < y < bottom - 10]
        right = arc + _chaikin([arc[-1]] + side + [(sw * (hem or FIG_HEM.get(fig, HEM)), bottom)])[1:]
    else:
        right = arc + [(sw + 6, 200), (sw * HEM, bottom)]
    left = [(-x, y) for x, y in right]
    return [(-ax, ay)] + left + right[::-1] + [(ax, ay)]


# A woman's neckline (Open Wounds chat 6, Change 2; notes/learn/womans-build/learn.md, ranked first by the blind
# judge: "a strip down the middle of an open jacket reads as a man's shirt and tie"): a wider, shallower opening,
# the blouse spread across it, its collar laid out over the lapels, smaller lapels set higher, the jacket closing at
# 160 (a man's at 250). Only a person marked `woman` (new films: finished films carry no such word, so draw as
# before). WOMAN_V: (half width at the top, depth, half width at the lapels' notch, notch height).
WOMAN_V = (58, 150, 40, 70)


def _top_y(body, x):
    """The body outline's top edge (the collar and the shoulder's slope) at x: the highest crossing above y 60."""
    ys = []
    for (x0, y0), (x1, y1) in zip(body, body[1:] + body[:1]):
        if (x0 - x) * (x1 - x) <= 0 and x0 != x1 and min(y0, y1) < 60:
            ys.append(y0 + (y1 - y0) * (x - x0) / (x1 - x0))
    return min(ys) if ys else -4.0


def _shell_neckline(p, sp, jc, sc, skin, bottom, body, o=0.0, k=(1.0, 1.0)):
    """tailoring 'shell' (Huang-derful, 5 Dec; the cast critique, hunt 1: Senator Whitcombe's shirt collar under a
    strip of jacket across the throat "reads as a bow tie ... a tuxedo"). Measured from the hearing-room photo
    (references/huangderful/hearing/05: the older woman senator): a plain white top with a round neck under an open
    black jacket with no lapels to speak of; the top shows as a V from the neck to the waist, half the shoulders wide
    at the chest; the round neck dips about half a neck's width below the throat; a fine silver chain. o: the front's
    centre (turned views); k: (near, far) side widths."""
    top = (lambda x: _top_y(body, x) + 1.5) if body else (lambda x: -4.0)
    a, dpt, b, ny = 62, 150 * sp.get('v_deep', 1.0), 46 * sp.get('v_wide', 1.0), 90
    xs = [o - a * k[0] + i * (a * (k[0] + k[1])) / 12 for i in range(13)]
    p.poly([(x, top(x)) for x in xs] + [(o + b * k[1], ny), (o, dpt), (o - b * k[0], ny)], sc, INK, 2.2)
    sx = [o - 38 * k[0] + i * (38 * (k[0] + k[1])) / 10 for i in range(11)]
    # hunt 2 (5 Dec): the round neck read as part of the V and the silver chain was lost on the white: the scoop
    # wider and deeper (still about half a neck's width down, the photo's), the chain darker and on the skin
    scoop = [(x, top(x)) for x in sx] + [(o + 36 * k[1], 22), (o + 22 * k[1], 42), (o, 48), (o - 22 * k[0], 42),
                                         (o - 36 * k[0], 22)]
    p.poly(scoop, skin, None)
    p.line([(o + 38 * k[1], top(o + 38 * k[1])), (o + 36 * k[1], 22), (o + 22 * k[1], 42), (o, 48),
            (o - 22 * k[0], 42), (o - 36 * k[0], 22), (o - 38 * k[0], top(o - 38 * k[0]))], INK, 2.2)
    silver = (128, 132, 142)
    p.line([(o - 28 * k[0], top(o - 28 * k[0]) + 4), (o - 20 * k[0], 20), (o, 32), (o + 20 * k[1], 20),
            (o + 28 * k[1], top(o + 28 * k[1]) + 4)], silver, 2.2)
    p.ell(o, 35, 3.6, 4.2, silver, INK, 0.8)
    jd = tuple(int(v * 0.72) for v in jc)
    lw = sp.get('lapel_w', 1.0)
    for sg, kk in ((-1, k[0]), (1, k[1])):                  # the jacket's open fronts: a narrow facing, no notch
        p.poly([(o + sg * a * kk, top(o + sg * a * kk)), (o + sg * (a + 14 * lw) * kk, top(o + sg * (a + 14 * lw) * kk) + 4),
                (o + sg * (b + 14 * lw) * kk, ny + 6), (o + sg * 4, dpt + 10), (o + sg * (b - 2) * kk, ny)], jc, INK, 2.2)
    p.line([(o, dpt + 10), (o, bottom)], jd, 2.2)


def real_tie(sp):
    """The shared kit's real shirt, tie and suit (Vetoed note 2, Sam 17 Dec: "Phenomenal work"; kit since 17 Dec):
    every man in a suit with a tie (one kit route, 20 Dec: no film keeps an older tie)."""
    return bool(sp.get('tie')) and sp.get('sex') != 'woman'


def tie_sizes(sp):
    """(tie width x, the shirt's V width x): a real tie is 2.0 (an 8.5 cm blade) in a V 1.6 wide unless the person's
    tailoring says otherwise; the old kit's tie and V are 1.0. A woman's V never widens."""
    if real_tie(sp):
        return sp.get('tie_w', 2.0), sp.get('v_wide', 1.6)
    return sp.get('tie_w', 1.0), (sp.get('v_wide', 1.0) if sp.get('sex') != 'woman' else 1.0)


def _real_tie_front(p, sp, jc, sc, vw, tw, body):
    """Vetoed note 2 (Sam, 17 Dec: "If the tie isn't good, why did you deliver it?"): a shirt, tie and suit as a real
    one is, measured against photos (a four-in-hand under a point collar, a buttoned two-piece): the shirt collar
    wraps the neck (its band showing at each side, above the jacket's own collar) and its two points fold down over
    the knot's top corners; the knot a small tapering wedge, the blade widening out of it with the fold's dimple; the
    blade runs on behind the jacket where the lapels meet (no shirt below its tip). Only a person whose tailoring sets
    tie_w (a man's suit with a tie). In the torso's units (about 7.5 to a centimetre at the neck)."""
    k = tw / 2.0                                         # the tie's own widths (tie_w 2.0 is a real 8.5 cm blade)
    tie = sp['tie']
    tdk = dk(tie, 0.72)
    ein = lambda y: (44 * vw - 22 * vw * (y + 2) / 152) if y < 150 else (22 * vw - (22 * vw - 4) * (y - 150) / 100)
    # the shirt's opening, down to where the lapels meet (250)
    e20 = ein(20.0) + 2                                  # its top tucked under the jacket's collar (not over the shoulders)
    p.poly([(-42, -8), (42, -8), (e20, 20), (22 * vw, 150), (4, 250), (-4, 250), (-22 * vw, 150), (-e20, 20)], sc, INK, 2.2)
    # the blade: narrow out of the knot, widening fast then slowly (a real blade is near full width a hand below
    # the knot), kept inside the lapels' inner edges so it runs on behind the jacket
    y0, y1, h0, h1 = 26.0, 249.0, 7.5 * k, 31.0 * k
    ys = [y0 + (y1 - y0) * i / 24 for i in range(25)]
    half = lambda y: min(h0 + (h1 - h0) * (1 - (1 - (y - y0) / (y1 - y0)) ** 3), ein(y) + 2.5 * min(1.0, (250 - y) / 25))
    right = [(half(y) + 0.6 * k, y) for y in ys]          # the blade hangs a touch to one side of the knot's middle
    left = [(-half(y) + 0.6 * k, y) for y in ys]
    p.poly(left + right[::-1], tie, INK, 2.0)
    p.line([(0.2, 30), (0.8, 42), (1.6, 56)], tdk, 1.8)   # the dimple's fold under the knot
    # the knot: a small wedge, widest at the collar, tapering to the blade
    knot = [(-17 * k, -9), (17 * k, -9), (15.5 * k, 7), (11.5 * k, 20), (8 * k, 29), (0, 32), (-8 * k, 29),
            (-11.5 * k, 20), (-15.5 * k, 7)]
    p.poly(knot, tie, INK, 2.0)
    p.line([(-14 * k, 2), (2 * k, 13), (9.5 * k, 24)], tdk, 1.4)   # the wrap's diagonal edge across its face
    # the shirt collar: its band close round the neck's sides, its two points folding down over the knot's top corners
    for sg in (-1, 1):
        leaf = [(sg * 37, -26), (sg * 27, -23.5), (sg * 16, -18.5), (sg * 7, -12.5), (sg * 1.0, -8),
                (sg * (11 * k + 1), -6), (sg * 37, 46), (sg * 58, 10), (sg * 43, -5)]   # top edge a soft U
        p.poly(leaf, sc, INK, 2.0)
    # the jacket's collar round the neck, lower than the shirt's band, its top curving on into the shoulder, its
    # inner edge hugging the shirt collar down into the lapel's
    sh = (lambda x: _top_y(body, x)) if body else (lambda x: -4 + 0.275 * max(0.0, x - 40))
    P0, P1, P2 = (39.0, -15.0), (46.0, sh(46.0)), (64.0, sh(64.0))
    crv = [((1 - u) ** 2 * P0[0] + 2 * u * (1 - u) * P1[0] + u * u * P2[0],
            (1 - u) ** 2 * P0[1] + 2 * u * (1 - u) * P1[1] + u * u * P2[1]) for u in [i / 10 for i in range(11)]]
    inner = [(39.0, -15.0), (42.0, -5.0), (49.0, 5.0), (ein(16.0), 16.0)]
    for sg in (-1, 1):
        lap = (sg * 44 * vw, sh(44 * vw) + 0.5)
        p.poly([(sg * x, y) for x, y in crv] + [lap] + [(sg * x, y) for x, y in inner[::-1]], jc, None)
        p.line([(sg * x, y) for x, y in crv], INK, 2.2)
        p.line([(sg * x, y) for x, y in inner], INK, 2.2)
    # the breast pocket's welt on the wearer's left (every real suit jacket has one)
    p.poly([(96, 178), (146, 170), (146, 176), (96, 184)], dk(jc, 0.8), None)
    p.line([(96, 184), (146, 176)], dk(jc, 0.6), 1.6)
    return sh


def _womans_neckline(p, sp, jc, sc, skin, bottom, body=None):
    if sp.get('shell'):
        return _shell_neckline(p, sp, jc, sc, skin, bottom, body)
    a, dpt, b, ny = WOMAN_V
    # chat 7: every point kept on or under the body's top edge (the corners at (58, -4) stood above the shoulder's
    # slope, two square nubs on the shoulders at phone size: the blind judge's "square shoulders" on Kemi's front)
    inside = (lambda q: [(x, max(y, _top_y(body, x) + 1.5)) for x, y in q]) if body else (lambda q: q)
    p.poly(inside([(-a, -4), (a, -4), (b, ny), (0, dpt), (-b, ny)]), sc, INK, 2.2)
    for sg in (-1, 1):                                  # the blouse's collar, open and laid flat over the lapels
        p.poly(inside([(sg * a, -4), (sg * 22, 30), (sg * 30, 46), (sg * (a + 8), 10)]), sc, INK, 2.0)
    p.poly([(-22, 30), (22, 30), (0, 54)], skin, None)
    jd = tuple(int(v * 0.72) for v in jc)
    for sg in (-1, 1):                                  # small lapels, the notch high
        p.poly(inside([(sg * (a - 2), -2), (sg * (a + 22), 22), (sg * (b + 18), 74), (sg * (b + 30), 98),
                       (sg * 4, dpt + 10), (sg * (b - 10), 98)]), jc, INK, 2.2)
    p.line([(0, dpt + 10), (0, bottom)], jd, 2.2)
    p.ell(6, dpt + 50, 5, 5, jd, None)


def skin_foot(sp):
    """The neck runs on into bare skin below it (a dress's open neckline, a bare top): neck and chest are then ONE
    part, so no line may cross the neck's foot (Sam, 6 Dec: "a neck that flows into the torso like our arms flow into
    the shoulders and torso. No bifurcated segments, from any angle"; GTA chat 9 fixed it for bare tops only)."""
    return not sp.get('neck_off') and ('vest_c' in sp or sp.get('outfit') == 'dress')


def neck_flow(p, sp, q, front_flare=True, opening=None):
    """One neck and chest (skin_foot): the body's top edge and the neckline's top edge across the neck's foot are
    covered in skin, and each side of the neck that runs into the opening carries on as ONE line, curving out into
    the opening's top corner, where the neckline's own edge and the shoulder's line carry on (the arm's way into the
    shoulder: limbs._one_line). A side of the neck that goes behind cloth (the far side, turned) keeps the cloth's
    edge over it. Drawn AFTER the clothes, so no neckline drawn later can put the line back.
    q: the neck's quad from y -40 down to the body's top edge (TL, TR, BR, BL), in the torso's units; opening: the
    neckline's top corners (x left, x right) at the body's top edge, None for a bare top (all skin)."""
    if not skin_foot(sp):
        return
    from ink import open_curve
    (x0, y0), (x1, _), (x2, y2), (x3, _) = q
    xl, xr = opening if opening else (x3 - 9, x2 + 9)
    flows = {-1: xl <= x3 + 1, 1: x2 - 1 <= xr}
    left, right = (xl if flows[-1] else max(x3, xl)), (xr if flows[1] else min(x2, xr))
    edge = {}
    for (xa, xb, sg, xc) in ((x0, x3, -1, xl), (x1, x2, 1, xr)):
        if not flows[sg]:
            continue
        if sg > 0 and not front_flare:            # from the side the throat curves on into the chest's line (it
            if opening:                           # left a notch of background under the jaw); a dress's chest
                edge[sg] = [(xa - 2, y0), (xb - 2, y2), (xb - 1.5, y2 + 9)]   # outline carries the neck's on
                continue                          # (a second curve there read as a crease: drawn only bare)
            edge[sg] = open_curve([(xa, y0), (xb + 4, y2 - 12), (xb + 10, y2 - 1), (xb + 16, y2 + 6)], 3)
            continue
        ys = [y0 + (y2 - 14 - y0) * k / 6 for k in range(7)]            # straight on the neck's own edge, then
        st = [(xa + (xb - xa) * (y - y0) / (y2 - y0), y) for y in ys]   # one curve out into the opening's corner
        (sx, sy), cx = st[-1], xb + sg * 1.5
        end = (xc + sg * 0.5, y2 + 0.5)
        tail = [((1 - u) ** 2 * sx + 2 * u * (1 - u) * cx + u * u * end[0],
                 (1 - u) ** 2 * sy + 2 * u * (1 - u) * (y2 - 1) + u * u * end[1]) for u in [k / 8 for k in range(1, 9)]]
        edge[sg] = st + tail
    # a side going behind cloth keeps the cloth's top edge over it (the fill stops just above it); the fill's foot
    # steps in under the opening's corners (its sides close in going down), so no skin shows past the neckline
    lft = edge.get(-1, [(left, y0 + 20), (left, y2 - 5)])
    rgt = edge.get(1, [(right, y0 + 20), (right, y2 - 5)])
    ins = 4.0 if opening else 0.0
    p.poly(lft + [(lft[-1][0] + ins, y2 + 9), (rgt[-1][0] - ins, y2 + 9)] + rgt[::-1], sp['skin'], None)
    for sg, e in edge.items():
        if front_flare or sg < 0 or not opening:
            p.line(e, INK, 2.6)


def plain_torso(img, p, sp, t):
    out = sp.get('outfit', 'suit')
    skin = sp['skin']
    bottom = sp.get('bottom', 560)
    sw = sp.get('shoulders', 150)
    # neck
    nx, ny = (sp.get('head_dx', 0.0), sp.get('head_dy', 0.0)) if sp.get('neck_lean') else (0.0, 0.0)
    if not sp.get('neck_off'):                   # lying_flat draws the neck with the head (Job I)
        p.poly([(-32 + nx, -80 + ny), (32 + nx, -80 + ny), (36, 10), (-36, 10)], sp.get('neck_c', skin), INK, 2.6)   # neck_lean: its top
        if 'neck_c' not in sp:                   # a covered neck (Patriots 5: the balaclava's) has no skin shadow
            soft(img, p.cam, [(-32 + nx, -76 + ny), (32 + nx, -76 + ny), (30 + nx * 0.5, -40), (-30 + nx * 0.5, -40)],
             (150, 90, 80), 0.35, 4)                # follows a shifted head, one neck (Ad-Vanced Notice, 8 Nov)
    body = front_outline(sw, bottom, ink_units(p), sp.get('figure'), sp.get('arm_w', 30.0), seat_hem(sp))
    if out in ('suit', 'dress', 'blouse', 'jumper'):   # the body hands its arms its own outline (limbs.hand_body)
        import limbs
        limbs.hand_body(p, body)
    if out == 'suit':
        jc = sp.get('jacket', NAVY)
        sc = sp.get('shirt', (236, 238, 244))
        p.poly(body, jc, INK, 2.6)
        if sp.get('sex') == 'woman' and not sp.get('tie'):   # Open Wounds chat 6, Change 2 (the learn step's first
            _womans_neckline(p, sp, jc, sc, skin, bottom, body)   # finding: May's blouse in the narrow V read as a tie)
            out = '_done'
    if out == 'suit':
        # Real tie (Vetoed, 17 Dec; Sam: "is the tie appropriately proportional to the character?" - it was about half a
        # real tie against the shoulders, and the shirt's V half a real one): a person's tailoring may set 'tie_w' (the
        # knot and blade widths, x) and 'v_wide' (the shirt's V and the lapels' inner edge, x; the lapels move out with
        # it). Both default 1.0, so every earlier person draws exactly as before.
        real = real_tie(sp)                              # the shared kit's real tie (new films, and tie_w people)
        tw, vw = tie_sizes(sp)
        if real:                                         # Vetoed note 2: knot, collar, tip behind the button
            lap_y = _real_tie_front(p, sp, jc, sc, vw, tw, body)(44 * vw) + 0.5
        else:
            p.poly([(-40 * vw, -4), (40 * vw, -4), (22 * vw, 150), (0, 230), (-22 * vw, 150)], sc, INK, 2.2)
        if real:
            pass
        elif sp.get('tie'):
            kw = 1.0 + (tw - 1.0) * 0.7                  # the knot widens less than the blade (a real knot is half it)
            p.poly([(-11 * kw, 16), (11 * kw, 16), (15 * tw, 180), (0, 210), (-15 * tw, 180)], sp['tie'], INK, 2.0)   # narrows into the knot
            p.poly([(-12 * kw, -2), (12 * kw, -2), (9 * kw, 18), (-9 * kw, 18)], sp['tie'], INK, 2.0)
        else:  # open collar
            p.poly([(-40, -4), (-8, 40), (-20, 54), (-46, 6)], sc, INK, 2.0)
            p.poly([(40, -4), (8, 40), (20, 54), (46, 6)], sc, INK, 2.0)
            p.poly([(-8, 40), (8, 40), (0, 64)], skin, None)
        jd = tuple(int(v * 0.72) for v in jc)
        dv = 44 * (vw - 1.0) if out == 'suit' else 0.0   # the lapels move out as the V widens (v_wide)
        for sgn in (-1, 1):  # lapels
            p.poly([(sgn * 44 * vw, lap_y if real else -2), (sgn * (70 + dv), 30), (sgn * (46 + dv), 110), (sgn * (62 + dv), 150),
                    (sgn * 4, 250), (sgn * 22 * vw, 150)], jc, INK, 2.2)
        p.line([(0, 250), (0, bottom)], jd, 2.2)
        p.ell(6, 268 if real else 300, 5, 5, jd, None)   # a real jacket's button sits where its lapels meet
    elif out == 'dress':
        dc = sp.get('dress', (190, 30, 44))
        p.poly(body, dc, INK, 2.6)
        p.poly([(-46, -4), (46, -4), (30, 50), (0, 70), (-30, 50)], skin, INK, 2.2)
    elif out == 'blouse':  # a dark jacket over a pale top
        jc = sp.get('jacket', CHARCOAL)
        p.poly(body, jc, INK, 2.6)
        p.poly([(-50, -4), (50, -4), (34, 180), (-34, 180)], sp.get('shirt', (236, 232, 228)), INK, 2.0)
    elif out == 'jumper':
        jc = sp.get('jacket', (90, 110, 140))
        p.poly(body, jc, INK, 2.6)
        if 'vest_c' not in sp:                   # bare tops (vest, tank): no neckline at all (Sam, GTA chat 9)
            p.line(oval(0, -2, 46, 22, 24, 0.2, math.pi - 0.2), INK, 2.4)
    if out != 'vest':                            # (people_parts.vest_torso joins its own)
        neck_flow(p, sp, [(-33.8, -40), (33.8, -40), (35.5, -4), (-35.5, -4)], opening=(-46, 46))   # the dress's V
    if sp.get('lanyard'):  # the conference pass, still round the neck
        lc = sp.get('lanyard_c', (196, 26, 52))
        p.line([(-34, 0), (-16, 200)], lc, 6)
        p.line([(34, 0), (16, 200)], lc, 6)
        p.poly([(-34, 196), (34, 196), (34, 280), (-34, 280)], (248, 248, 248), INK, 2.0)
        p.poly([(-34, 196), (34, 196), (34, 214), (-34, 214)], lc, None)
        for k in range(2):
            p.line([(-24, 236 + 16 * k), (24 - 16 * k, 236 + 16 * k)], (160, 160, 170), 2.4)


LAP_OPEN = (78.0, 46.0)   # (height above the hem, half-width at the hem): a seated jacket's front opening below the
#                           button when the knees part (R7 chat 11, Sam, 26 Nov: "her purple jacket dips inward in a
#                           triangle, rather than having an appropriate trouser section in that area")


def lap_open(p, sp, bottom):
    """Seated, knees apart, front view: the jacket's two front panels part below the button and curve away to the hem,
    so the trousers' lap shows between them (an upside-down V) and the jacket never hangs into the gap between the
    thighs. Drawn over the front torso, under the solid legs."""
    h, w = LAP_OPEN
    tc = sp.get('trousers', (40, 40, 46))
    jd = tuple(int(v * 0.72) for v in sp.get('jacket', NAVY))
    n = 10
    left = [(-w * (k / n) ** 1.6, bottom - h + h * (k / n)) for k in range(n + 1)]   # each edge curves away (bowed)
    right = [(-x, y) for x, y in left]
    p.poly(left[::-1] + right[1:] + [(w, bottom + 14), (-w, bottom + 14)], tc, None)   # past the hem's ink
    for edge in (left, right):
        p.line(edge, INK, 2.2)
    p.line([(0, bottom - h - 30), (0, bottom - h)], jd, 2.2)


def torso(img, p, sp, t):
    """The body in its outfit, then the look's own torso pieces (TORSOS). New films: what lies on the body's cloth
    (shirt, collar, lapels) is recorded (pen.cover) so a print cannot cover it."""
    with p.cover():
        plain_torso(img, p, sp, t)
    f = TORSOS.get(sp.get('who'))
    if f:
        f(img, p, sp, t)


def arms(img, p, sp, t, front):
    """Arm poses. front=False draws what sits behind the body, front=True what sits in front."""
    pose = sp.get('pose', 'side')
    out = sp.get('outfit', 'suit')
    skin = sp['skin']

    def arm(p_, sh, el, wr, sleeve_):  # the house limb (installed by _house)
        globals()['arm'](p_, sh, el, wr, sleeve_)
    sleeve = {'suit': sp.get('jacket', NAVY), 'dress': sp.get('dress', (190, 30, 44)), 'blouse': sp.get('jacket', CHARCOAL),
              'jumper': sp.get('jacket', (90, 110, 140))}[out]
    sw = sp.get('shoulders', 150)
    if pose == 'none':
        return
    if front:
        pose_arms(img, p, sp, t, pose, skin, sleeve, sw, arm)
        return
    if pose == 'side':
        for sgn in (-1, 1):
            arm(p, (sgn * (sw - 14), 60), (sgn * (sw + 4), 290), (sgn * (sw - 2), 500), sleeve)
            hand(p, sgn * (sw - 4), 526, skin)


def finger(p, a, d, length, skin, w=9):
    """One finger from point a in direction d."""
    nx, ny = -d[1], d[0]
    b = (a[0] + d[0] * length, a[1] + d[1] * length)
    p.poly([(a[0] + nx * w, a[1] + ny * w), (b[0] + nx * w, b[1] + ny * w), (b[0] - nx * w, b[1] - ny * w),
            (a[0] - nx * w, a[1] - ny * w)], skin, INK, 2.2)
    p.ell(b[0], b[1], w, w, skin, None)
    p.line(oval(b[0], b[1], w, w, 12, math.atan2(d[1], d[0]) - 1.6, math.atan2(d[1], d[0]) + 1.6), INK, 2.2)


def pose_arms(img, p, sp, t, pose, skin, sleeve, sw, arm):
    if pose == 'custom':  # arm positions given by the film, frame by frame
        for side, sgn in (('L', -1), ('R', 1)):
            g = sp['arms'].get(side)
            if g:
                el, wr, shape = g[0], g[1], g[2]
                arm(p, (sgn * (sw - 14), 60), el, wr, sleeve)
                gesture_hand(p, el, wr, shape, skin, g[3] if len(g) > 3 else None, t)
        return
    if pose == 'side':  # drawn behind the body, in arms()
        return
    elif pose == 'out':  # both arms open, palms up (the conference-stage gesture)
        for sgn in (-1, 1):
            arm(p, (sgn * (sw - 14), 60), (sgn * (sw + 70), 250), (sgn * (sw + 190), 300), sleeve)
            p.poly(curve([(sgn * (sw + 190), 280), (sgn * (sw + 262), 262), (sgn * (sw + 280), 284), (sgn * (sw + 248), 312),
                          (sgn * (sw + 192), 322)], 4), skin, INK, 2.4)
            p.line([(sgn * (sw + 214), 296), (sgn * (sw + 252), 288)], tuple(int(v * 0.85) for v in skin), 1.6)
    elif pose == 'clap':
        ph = sp.get('clap', 0.0)
        gap = 18 + 22 * (0.5 + 0.5 * math.cos(ph))
        hy = sp.get('clap_y', 220)
        for sgn in (-1, 1):
            arm(p, (sgn * (sw - 14), 60), (sgn * (sw - 10), 300), (sgn * (gap + 22), hy + 10), sleeve)
        for sgn in (-1, 1):
            p.ell(sgn * gap, hy - 6, 17, 30, skin, INK, 2.4, rot=sgn * 0.25)
    elif pose == 'fist':
        # left arm at the side, right arm raised high
        arm(p, (-(sw - 14), 60), (-(sw + 4), 290), (-(sw - 2), 500), sleeve)
        hand(p, -(sw - 4), 526, skin)
        hx, hy = sw + sp.get('reach', 50), -300
        arm(p, (sw - 14, 50), (hx + 20, -110), (hx, hy + 20), sleeve)
        p.ell(hx, hy, 26, 24, skin, INK, 2.6)
        for k in range(3):
            p.line([(hx - 16, hy - 8 + 9 * k), (hx + 8, hy - 10 + 9 * k)], dk(skin, 0.7), 1.8)


def person(img, cam, x, y, s, sp, t=0.0, flip=1):
    """Draw one person with the neck base at world (x, y) and scale s."""
    import limbs
    with limbs.one_line(sp):                      # a new film's shoulder join as one part (limbs.ONE_LINE)
        _person_flat(img, cam, x, y, s, sp, t, flip)


def _person_flat(img, cam, x, y, s, sp, t=0.0, flip=1):
    L = Local(cam, x, y + sp.get('sit', 0.0) * 230 * s, s, flip)
    p = Pen(img, L)
    import limbs
    limbs.fresh(p)                                # a new drawing: no body handed to the arms yet
    hair_back(p, sp, sp.get('head_dx', 0) * 1.0, -150 + sp.get('head_dy', 0), sp.get('hw', 72), sp.get('hh', 88))
    if sp.get('full'):
        legs(img, p, sp)
    arms(img, p, sp, t, front=False)
    torso(img, p, sp, t)
    arms(img, p, sp, t, front=True)
    head(img, p, sp, t, sp.get('head_dx', 0) * 1.0, -150 + sp.get('head_dy', 0))


arm = legs = gesture_hand = None   # each filled once by _house() below: the house limbs and circle hands


def _house():
    """The house limbs (limbs.py: one tube from shoulder to wrist, joined to the body's outline; legs curved through
    the knee) and circle hands (satire_style.py), each the one definition of its step; every arm is measured by the
    arm check (figure.py)."""
    import figure
    import limbs
    import satire_style
    me = sys.modules[__name__]
    figure._GUARDED.setdefault('arm', None)     # limbs' arm runs figure.audit_arm on every arm
    limbs.install(me)
    satire_style.install_circle_hands(me)


_house()
