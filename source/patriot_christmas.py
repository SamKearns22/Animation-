#!/usr/bin/env python3
"""MAP  patriot_christmas: The Patriot Christmas Special (chat 2, 23 Dec). Flat 2D house people (patriot_christmas_cast)
in one grotto (story/patriot-christmas-places.txt, places_grotto). Shots, order and framings locked (the beat sheet).

  frame(view, actors, at) .... one picture: the place and its people painted far to near
  stand(name, x, d, ...) ..... someone standing (z: the floor under them; `raise_`: metres off it)
  santa_sits, on_lap ......... Santa in his chair; The Patriot sideways across his lap (legs over, feet off the floor)
  arm, both .................. a hand to a place in the body's own frame
  gift, fabric ............... the wrapped present; the black fabric (folded, its plain back, its front with the word)
  PANELS, board .............. the shot board: fifteen pictures of the twelve shots

    python3 source/patriot_christmas.py panels OUT_DIR [N,N]    |    clip (nobody through anybody)    |    board OUT.jpg
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import patriot_christmas_cast as C      # noqa: E402
import places as PL                     # noqa: E402
import sitting as ST                    # noqa: E402
from ink import INK, curve, open_curve  # noqa: E402

B, V = C.B, C.V
FILM = 'patriot-christmas'
STAGE = 0.18                            # the platform's top, metres
SEAT = 0.44                             # the chair's cushion above it
SANTA_X, SANTA_D = -0.18, 5.28
LAP_X, LAP_D, LAP = 0.27, 4.99, 0.585   # where The Patriot's hips rest: Santa's left thigh, its top above the platform
_D = {}


def desc():
    if not _D:
        _D['d'] = PL.load(FILM)
    return _D['d']


MEASURE = [False]
STOOD = []                              # everyone the last picture placed: clip() measures them as solids


def lens(view):
    return PL.LevelCam.of(desc(), view)


def across(view, x):
    return x - desc()['views'][view]['camera'].get('at', (0.0, 0.0))[0]


# ================================================================================================ people
ROCK = [0.0]                            # the chair's tip in the picture being drawn, degrees (+ to our right)


class Rocked:
    """The picture's frame tipped with the chair about its feet (places_grotto.throne's own tip): whoever sits in it rides it."""
    def __init__(self, cam, at, deg):
        self.cam, self.at, self.c, self.sn = cam, at, math.cos(math.radians(deg)), math.sin(math.radians(deg))

    def __getattr__(self, k):
        return getattr(self.cam, k)

    def P(self, x, y):
        x, y = x - self.at[0], y - self.at[1]
        return self.cam.P(self.at[0] + x * self.c - y * self.sn, self.at[1] + y * self.c + x * self.sn)

    def S(self, v):
        return self.cam.S(v)


def rocked(view, d, cam):
    """cam, or cam riding the rocking chair, for somebody seated at depth d."""
    if not ROCK[0]:
        return cam
    cx = .62 * (1 if ROCK[0] > 0 else -1) * .5 / .62
    return Rocked(cam, lens(view).p(across(view, cx), d, STAGE), ROCK[0])


def floor_shadow(im, view, x, d, z, up, wide=.34):
    """The soft shadow on the floor (z) under somebody in the air, `up` metres off it: the higher, the wider and paler."""
    from PIL import Image, ImageDraw, ImageFilter
    L = lens(view)
    (cx, cy), q = L.p(across(view, x), d, z), L.ppm(d)
    w = q * (wide + .10 * up)
    h = w * .17
    lay = Image.new('L', im.size, 0)
    ImageDraw.Draw(lay).ellipse([cx - w, cy - h, cx + w, cy + h], fill=int(105 / (1 + 1.1 * up)))
    lay = lay.filter(ImageFilter.GaussianBlur(q * (.02 + .02 * up)))
    out = Image.new('RGBA', im.size, V.SHADOW_C + (0,))
    out.putalpha(lay)
    im.alpha_composite(out)


def stand(name, x, d, yaw=0.0, z=0.0, j=None, raise_=0.0, head_yaw=None, front=None, over=(), shadow=0.0, **face):
    """An actor: {view -> (depth, draw, plan box)}. front: the depth it is painted at (a sitter, before his chair).
    shadow: how high he is in the air, metres (> 0): his shadow is then on the floor under him (z), not at his feet."""
    sp, j0 = C.who(name, **face)
    j = j or j0
    if shadow:
        j['ground'] = False

    def make(view):
        STOOD.append((name, sp, j, x, d, yaw, z + raise_))
        L = lens(view)
        k = L.ppm(d) * 0.00152 * sp.get('height', 1.75) / 1.75
        sx, sole = L.p(across(view, x), d, z + raise_)
        sp['_plan_at'] = (across(view, x), d)              # his true place, for the checks (they take everyone's feet for the shop's floor)

        def draw(im, cam):
            import cover
            cover.at(name, d if front is None else front)
            if shadow:
                floor_shadow(im, view, x, d, z, shadow)
            if j.get('seated'):
                cam = rocked(view, d, cam)
            V.person(im, cam, sx, sole - 928 * k, k, sp, 0.0, yaw, j, head_yaw=head_yaw)
            lc = B.Local(cam, sx, sole - (928 - j.get('bob', 0.0)) * k, k)
            for fn in over:
                fn(B.Pen(im, lc), im, lc, j, yaw)
        dd = d if front is None else front
        return dd, draw, (x - .28, x + .28, z, z + sp.get('height', 1.75), dd - .03, dd + .03)
    return make


def arm(j, side, at, pole='down', shape='fist'):
    V.arm_to(j, side, at, pole, shape)
    return j


def seat_units(h, name):
    return h / (0.00152 * C.who(name)[0].get('height', 1.75) / 1.75)


class Unseen(ST.Seat):
    """A seat of the sitting kit that is not drawn: the throne (a piece of the place) or somebody's lap is what shows."""

    def draw(self, p, view, j, layer):
        return None


def _boots(p, img, cam, j, yaw):
    """Santa's boots over the seated legs (the sitting kit's solid legs end in its own plain shoe)."""
    import people_christmas as PX
    sp = C.who('santa')[0]
    for s in 'LR':
        PX.santa_boot(p, j, s, yaw, sp)


def santa_sits(yaw=0.0, x=SANTA_X, lean=-4.0, sink=0.0, arms=None, nod=0.0, tilt=0.0, kick=0.0, head_yaw=None, **face):
    """Santa back in his chair, boots flat on the platform, hands on his thighs unless `arms` says {side: (at, pole)}.
    sink: the cushion pressed down, metres; nod, tilt: his head (nod units, degrees); kick: his boots off the floor, metres."""
    sp, _ = C.who('santa')
    seat = Unseen('stool', h=seat_units(SEAT - sink, 'santa'), front=130, rear=-125, width=150)
    spec = ST.spec_upright(sp, seat, apart=True)
    spec['lean'], spec['nod'] = lean, nod
    if kick:
        up = seat_units(kick, 'santa')
        spec['ankle'] = {s: (a[0], a[1] + up * k, a[2] + up * .9 * k) for (s, a), k in zip(spec['ankle'].items(), (1.0, .8))}
    j = ST.realize(sp, seat, spec)
    j['head_roll'] = tilt
    arms = dict({'R': ((96, 405, 150), (.05, .5, -1.0))}, **(arms or {}))     # his arm on the lap side tucked back, clear of the sitter
    for s, (at, pole) in arms.items():
        arm(j, s, at, pole)
    return stand('santa', x, SANTA_D, yaw, STAGE, j, head_yaw=head_yaw, front=4.9, over=(_boots,), **face)


def on_lap(yaw=-45.0, head_yaw=None, x=LAP_X, up=0.0, lean=0.0, sag=0.0, arms=None, over=(), hand='rest', d=LAP_D, shin=0.0,
           part=0.0, nod=0.0, tilt=0.0, front=4.8, shadow=0.0, **face):
    """The Patriot sitting sideways across Santa's lap like a small child: hips on the left thigh, knees over the right one, shins
    hanging clear of the floor. up: his hips off the lap, metres (a bounce; the last of the leap, with d, front, shadow); shin: how
    far his shins are swung out from hanging, degrees; part: the knees apart (0 to 1)."""
    sp, _ = C.who('patriot')
    seat = Unseen('stool', h=seat_units(LAP + up, 'patriot'), front=130, rear=-125, width=150)
    spec = ST.spec_upright(sp, seat)
    spec['lean'] = lean + 10 * sag
    spec['head_dy'] = 10 * sag
    spec['nod'] = nod
    j0 = C.who('patriot')[1]
    j = ST.realize(sp, seat, spec)
    j['body_props'] = j0.get('body_props', [])
    j['_dressed'] = True
    for s, sg, tip in (('L', -1, 0.0), ('R', 1, 6.0)):       # thighs across the lap, shins hanging, the feet a little apart
        q = math.radians(shin * (1.0 if s == 'L' else .8))
        K, A, pole = ST._leg_by_knee(j['hip' + s], (sg * (.10 + .3 * part), .05, 1.0),
                                     (sg * .02, math.cos(q) - .10 * math.sin(q), .10 + tip / 60 + math.sin(q)))
        j['foot' + s], j['knee_pole' + s] = A, pole
        j['toe' + s] = -16.0
    for s, (at, pole) in (arms or {}).items():
        arm(j, s, at, pole)
    j['head_roll'] = tilt
    return stand('patriot', x, d, yaw, STAGE, j, head_yaw=head_yaw, front=front, over=over, shadow=shadow, raise_=0.0, **face)


def both(at, pole='out'):
    """The two hands together at one place."""
    x, y, z = at
    return {'L': ((x - 15, y, z), pole), 'R': ((x + 15, y, z), pole)}


def hold(y, half=132):
    """Both hands holding something up by its two top corners, elbows hanging down under them."""
    return {'L': ((-half, y, 150), 'down'), 'R': ((half, y, 150), 'down')}


# ================================================================================================ things in hands
def _hand(j, side, yaw):
    el, wr = j['el' + side], j['wr' + side]
    n = math.dist(el, wr) or 1.0
    q = tuple(w + (w - e) / n * 14 for e, w in zip(el, wr))
    return V.project(V.leaned(q, j.get('lean', 0.0)), yaw)[0]


def gift(side='R', size=88, paper=(34, 104, 66), rib=(226, 60, 56), torn=0.0):
    """A small wrapped present held on one hand (or, with side 'both', between two)."""
    def draw(p, img, cam, j, yaw):
        if side == 'both':
            a, b = _hand(j, 'L', yaw), _hand(j, 'R', yaw)
            cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 8
        else:
            cx, cy = _hand(j, side, yaw)
            cy -= size * .46
        s = size / 2
        p.poly([(cx - s, cy - s * .62), (cx + s, cy - s * .62), (cx + s, cy + s * .72), (cx - s, cy + s * .72)], paper, INK, 2.2)
        p.poly([(cx - s, cy - s * .62), (cx - s * .8, cy - s * .92), (cx + s * 1.12, cy - s * .92), (cx + s, cy - s * .62)], tuple(min(255, c + 26) for c in paper), INK, 2.0)
        p.poly([(cx - s * .14, cy - s * .62), (cx + s * .14, cy - s * .62), (cx + s * .14, cy + s * .72), (cx - s * .14, cy + s * .72)], rib, INK, 1.6)
        for sg in (-1, 1):
            p.poly(curve([(cx, cy - s * .8), (cx + sg * s * .3, cy - s * 1.42), (cx + sg * s * .72, cy - s * 1.2), (cx + sg * s * .5, cy - s * .8)], 5), rib, INK, 1.8)
        p.ell(cx, cy - s * .86, s * .13, s * .13, rib, INK, 1.6)
    return draw


KNIT, RIB, SEAM = (50, 50, 57), (66, 66, 75), (112, 112, 124)        # the practice clip's colours: a shade off his jacket
_ART = {}


def _flag_word(w, h, word='DICKHEAD'):
    """The word in bold capitals, one Union Jack running across all the letters: each letter ringed in white with clear
    dark cloth between them, their counters open, so it reads at phone size (drawn four times up, then brought down)."""
    if (w, h) not in _ART:
        import blocks_fabric as BF
        from PIL import Image, ImageDraw, ImageFilter, ImageFont
        q = 4
        W, H = w * q, h * q
        f = ImageFont.truetype(os.path.join(HERE, 'fonts', 'Anton-Regular.ttf'), 400)
        bx = [f.getbbox(c) for c in word]
        top, bot, gap = min(v[1] for v in bx), max(v[3] for v in bx), 52
        wid = sum(v[2] - v[0] for v in bx) + gap * (len(word) - 1)
        m = Image.new('L', (wid + 44, bot - top + 44), 0)
        d, x = ImageDraw.Draw(m), 22
        for c, v in zip(word, bx):
            d.text((x - v[0], 22 - top), c, fill=255, font=f)
            x += v[2] - v[0] + gap
        m = m.resize((W, H), Image.LANCZOS)
        ring = m.filter(ImageFilter.MaxFilter(2 * max(1, round(H * .026)) + 1))
        im = Image.new('RGB', (W, H), KNIT)
        im.paste((252, 252, 250), (0, 0), ring)
        im.paste(Image.fromarray(BF.union_jack(W, H)), (0, 0), m)
        _ART[(w, h)] = im.resize((w, h), Image.LANCZOS)
    return _ART[(w, h)]


def fabric(state='open', word=False, wide=262, tall=276):   # a real one laid flat is 0.31 x 0.40 m; the knit pulled taut between two hands: 0.40 x 0.42
    """Held by its two top corners. state: 'folded' (a flat folded pack) or 'open' (hanging). word: its front, turned to us."""
    def draw(p, img, cam, j, yaw):
        from PIL import Image
        a, b = _hand(j, 'L', yaw), _hand(j, 'R', yaw)
        if a[0] > b[0]:
            a, b = b, a
        h = tall if state == 'open' else 84
        cx, top = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 8
        w = wide / 2
        side = [(cx - w, top), (cx - w * .4, top + 7), (cx + w * .4, top + 7), (cx + w, top)]
        low = [(cx + w * .97, top + h), (cx + w * .5, top + h + 8), (cx, top + h + 3), (cx - w * .5, top + h + 9), (cx - w * .97, top + h)]
        p.poly(open_curve(side, 4) + open_curve(low, 4), KNIT, INK, 2.6)
        for i in range(1, 14):
            x = cx - w + 2 * w * i / 14
            p.line([(x, top + 14), (cx + (x - cx) * .97, top + h - 8)], RIB, 1.6)
        p.line(open_curve([(cx - w + 8, top + h - 16), (cx, top + h - 11), (cx + w - 8, top + h - 16)], 4), SEAM, 2.0)
        if state == 'folded':
            for k in (1, 2):
                p.line([(cx - w + 3, top + 28 * k), (cx + w - 3, top + 28 * k + 2)], SEAM, 2.2)
        if word:
            hole = [(cx + w * .6 * math.copysign(abs(math.cos(q)) ** .5, math.cos(q)), top + h * .20 + h * .07 * math.copysign(abs(math.sin(q)) ** .6, math.sin(q))) for q in [i * math.pi / 20 for i in range(40)]]
            p.poly(hole, (14, 14, 17), SEAM, 4.0)
            x0, y0 = cam.P(cx - w * .955, top + h * .37)
            x1, y1 = cam.P(cx + w * .955, top + h * .86)
            art = _flag_word(max(4, int(x1 - x0)), max(4, int(y1 - y0)))
            img.paste(art.convert(img.mode), (int(x0), int(y0)))
        for s in 'LR':                                    # the hands close over its top corners
            q = _hand(j, s, yaw)
            p.ell(q[0], q[1], 21, 21, (236, 198, 178), INK, 2.4)
    return draw


# ================================================================================================ the picture
def frame(view, actors=(), at=None, rock=0.0, sink=0.0, over=()):
    D = desc()
    v = D['views'][view]
    if at is not None:
        v['camera']['at'] = (at, 0.0)
        PL._SORTED.clear()
    ROCK[0] = rock
    for it in v['items']:
        if it['kind'] == 'throne':
            it['raw'].update(rock=str(rock), sink=str(sink))
    if MEASURE[0]:                                  # clip(): where everyone is, nothing drawn
        return [a(view) for a in actors]
    img = B.canvas((255, 255, 255))
    cam = B.Cam(1.0, 540, 960)
    got = []
    for a in actors:
        d, draw, box = a(view)
        got.append((d, lambda im, draw=draw: draw(im, cam), box))
    PL.paint_with(img, D, view, cam, 0.0, got, layers=('back', 'mid', 'front'))
    for fn in over:
        fn(B.Pen(img, cam), img, cam)
    return img.convert('RGB')


# ================================================================================================ the board
def elf(x=0.98, yaw=-20.0, hands='clasp', **face):
    sp, j = C.who('elf')
    if hands == 'clasp':
        arm(j, 'L', (-14, 330, 74), 'out'), arm(j, 'R', (14, 330, 74), 'out')
    elif hands == 'mouth':
        arm(j, 'L', (-25, -80, 104), (1.0, .55, .1)), arm(j, 'R', (25, -80, 104), (1.0, .55, .1))
        j['on_face'] = ('L', 'R')                         # over her mouth, in front of her chin
    return stand('elf', x, 5.95, yaw, STAGE, j, **dict(dict(brow_up=.03, wide=.35, corners=-.3), **face))


def stride(name, x, d, yaw, step=130.0, lean=8.0, arms=None, head_yaw=None, **face):
    sp, j = C.who(name)
    j['footL'], j['footR'] = (-34, 888, step), (34, 868, -step)
    j['toeR'] = 22.0
    j['lean'], j['bob'] = lean, 14.0
    for s, (at, pole) in (arms or {}).items():
        arm(j, s, at, pole)
    return stand(name, x, d, yaw, 0.0, j, head_yaw=head_yaw, **face)


def reel(name, x, d, yaw, back=-14.0, head_yaw=None, **face):
    """Knocked off balance: tipped back, a foot thrown out, arms up."""
    sp, j = C.who(name)
    j['footL'], j['footR'] = (-40, 888, 70), (44, 878, -96)
    j['lean'], j['bob'] = back, 12.0
    arm(j, 'L', (-150, 120, 170), 'out'), arm(j, 'R', (160, 90, 150), 'out')
    return stand(name, x, d, yaw, 0.0, j, head_yaw=head_yaw, **face)


CROSS = dict(frown=.05, brow_up=-.015, corners=-.6)
OUTRAGED = dict(frown=.05, brow_up=.02, wide=.5, mouth='v:O')
IRRITATED = dict(frown=.03, lid4=.3, corners=-.8)
SHOCK = dict(wide=.9, brow_up=.05, mouth='v:O')
CONFUSED = dict(brow_up=(.05, .0), wide=.3, corners=-.3)
UPSET = dict(corners=-1.0, brow_up=.02, tears=.8)


def shelter(name, x, d, yaw, child_dx, head_yaw=None, **face):
    """A parent drawing their child in close: one arm down round the child's shoulders, the other hand up in protest."""
    sp, j = C.who(name)
    near, far = ('L', 'R') if child_dx < 0 else ('R', 'L')
    arm(j, near, ((-1 if near == 'L' else 1) * 170, 330, 90), 'out')
    arm(j, far, ((-1 if far == 'L' else 1) * 120, 200, 210), 'down')
    return stand(name, x, d, yaw, 0.0, j, head_yaw=head_yaw, **face)


def _p1a():
    """The queue mid-shove: those he has passed glare after him, the dad he is on reels, those ahead see him coming."""
    return frame('side', [
        stand('dad2', -8.60, 3.68, 45, head_yaw=90, **OUTRAGED),
        stand('kid5', -8.10, 4.02, 45, head_yaw=45, **CONFUSED),
        shelter('mum1', -7.90, 3.76, 45, -.3, head_yaw=90, **CROSS), stand('kid2', -8.24, 3.24, 45, **UPSET),
        stride('patriot', -7.22, 3.5, 90, 150, 12, {'L': ((-120, 150, 250), 'out'), 'R': ((90, 330, -90), 'back')}, frown=.05, brow_up=-.02, mouth='v:AI'),
        reel('dad1', -6.62, 3.62, -45, -13, brow_up=.03, frown=.04, mouth='v:E'), stand('kid1', -6.10, 3.18, -45, **SHOCK),
        shelter('mum2', -5.62, 3.82, -45, -.3, **OUTRAGED), stand('kid4', -5.70, 3.30, -45, **CONFUSED)], at=-7.05)


def _p1b():
    return frame('side', [
        stand('dad3', -3.12, 3.94, 45, head_yaw=90, **OUTRAGED), stand('mum3', -2.70, 3.80, 45, head_yaw=90, **IRRITATED), stand('kid3', -2.98, 3.36, 45, **SHOCK),
        stride('patriot', -1.98, 3.5, 90, 150, 12, {'L': ((-40, 330, 120), 'back'), 'R': ((90, 330, -90), 'back')}, frown=.04, brow_up=-.02),
        santa_sits(-0.0, smile=.6, corners=.5, brow_up=.04, wide=.3, look=-1.0), elf(look=-1.0)], at=-1.74)


def _p2a():
    sp, j = C.who('patriot')
    j['footL'], j['footR'] = (-30, 560, 372), (36, 610, -350)
    j['lean'] = 10.0
    j['toeR'] = 40.0
    arm(j, 'L', (-120, 60, 230), 'out'), arm(j, 'R', (150, 70, -190), 'out')
    return frame('wide', [santa_sits(wide=.9, brow_up=.05, mouth='v:O', look=-.8, arms={'L': ((-215, 70, 90), 'down'), 'R': ((215, 70, 90), 'down')}),
                          stand('patriot', -1.02, 4.7, 90, STAGE, j, raise_=.62, shadow=.62, wide=.5, brow_up=.03), elf(hands='mouth', wide=.9, brow_up=.05)])


def _p2b():
    return frame('wide', [santa_sits(lean=9, blink=True, frown=.06, mouth='v:O', brow_up=.0, arms={'L': ((-160, 330, 120), 'out')}), on_lap(brow_up=.02, arms=both((0, 400, 150))),
                          elf(hands='mouth', wide=.8, brow_up=.05)], rock=2.2, sink=.03)


def _p3():
    return frame('two', [santa_sits(brow_up=.03, frown=.02, corners=-.3, look=.7, arms={'L': ((-190, 330, 110), 'out')}), on_lap(wide=.9, brow_up=.05, mouth='v:AI', look=-.6, arms=both((6, 34, 140))), elf()])


def _p4():
    return frame('close', [santa_sits(brow_up=.03, frown=.03, corners=-.5, look=.8), on_lap(head_yaw=-45, lid4=.32, brow_up=.02, look=-.5, mouth='v:E', arms={'L': ((-70, 210, 190), 'out')}), elf()])


def _p5():
    return frame('two', [santa_sits(smile=.3, brow_up=.04, corners=.1, look=.7, mouth='v:E', arms={'L': ((-190, 330, 110), 'out')}), on_lap(head_yaw=0, brow_up=.03, gaze_dy=-.8, look=.8), elf()])


def _p6():
    return frame('close', [santa_sits(wide=.7, brow_up=.05, frown=.02, corners=-.8, look=.6), on_lap(head_yaw=0, brow_up=.02, mouth='v:AI', arms={'L': ((-60, 170, 200), 'out'), 'R': ((40, 210, 190), 'out')}), elf()])


def _p7():
    return frame('two', [santa_sits(smile=.5, corners=.4, brow_up=.04, look=.6, mouth='v:E', arms={'L': ((30, 196, 200), 'out')}), on_lap(wide=.9, brow_up=.05, look=-.4, arms=both((-40, 268, 215)), over=(gift('both'),)),
                         elf(hands='clasp', wide=.9, brow_up=.05)])


def _p8():
    return frame('waist', [santa_sits(squint=.9, frown=.05, corners=-.7, brow_up=.0), on_lap(yaw=0, wide=1.0, brow_up=.05, mouth='v:AI', arms=hold(20), over=(fabric('folded'),), up=.05), elf()], over=(_paper,))


def _paper(p, img, cam):
    import random
    r = random.Random(4)
    for i in range(60):
        x, y, a, s = r.uniform(30, 1050), r.uniform(60, 1500), r.uniform(0, 6.3), r.uniform(20, 46)
        if 300 < x < 860 or (x < 300 and 180 < y < 1000):    # clear of both faces and of what he holds up
            continue
        pts = [(x + s * math.cos(a + q) * k, y + s * math.sin(a + q) * k) for q, k in ((0, 1), (.9, .6), (1.8, 1.05), (3.0, .7), (4.1, 1.0), (5.2, .6))]
        p.poly(pts, (34, 104, 66) if i % 3 else (226, 60, 56), INK, 2.0)


def _p9a():
    return frame('waist', [santa_sits(brow_up=.05, wide=.4, corners=-.7, look=.7), on_lap(yaw=0, lid4=.3, squint=.5, frown=.05, gaze_dy=.35, arms=hold(10), over=(fabric('open'),)), elf(wide=.8)])


def _p9b():
    return frame('waist', [santa_sits(brow_up=.05, wide=.7, corners=-.8, look=.7), on_lap(yaw=0, lid4=.5, squint=.6, frown=.05, mouth='v:E', arms=hold(10), over=(fabric('open', True),)), elf(wide=.9)])


def reading():
    """The Patriot bent low over his present, still reading it, so the glance passes over his head."""
    return on_lap(yaw=0, lean=30, sag=1.6, lid4=.3, gaze_dy=.6, frown=.03, arms=hold(130), over=(fabric('open', True),))


def _p10():
    return frame('glance', [santa_sits(brow_up=.05, wide=.6, corners=-.7, look=1.0), reading(), elf(x=.86, wide=.9, brow_up=.05, look=-1.0, yaw=0, corners=-.7)])


def _p11():
    return frame('close', [santa_sits(brow_up=.04, wide=.3, corners=.1, look=.7), on_lap(head_yaw=0, brow_up=.06, corners=.4, wide=.5, tears=1.0, arms=both((0, 130, 118)), over=(fabric('folded', wide=190),)), elf()])


def _p12():
    return frame('wide', [santa_sits(frown=.07, brow_up=-.02, lid4=.2, mouth='v:E', corners=-.6, arms={'L': ((-170, 330, 120), 'out')}), on_lap(wide=.6, brow_up=.04, look=-.6, arms=both((0, 230, 120)), over=(fabric('folded', wide=150),)), elf(wide=.9, brow_up=.05)])


PANELS = [('1', 'He barges along the queue', _p1a), ('1', '... until we arrive at Santa', _p1b), ('2', 'The leap', _p2a),
          ('2', 'The landing: oof', _p2b), ('3', '"I want you to stop the boats"', _p3), ('4', '"... look it up"', _p4),
          ('5', '"Naughty or nice?"', _p5), ('6', '"I sparked out a few police officers"', _p6), ('7', 'The present', _p7),
          ('8', '"Oh my god, traitor!"', _p8), ('9', 'He reads it. Silence', _p9a), ('9', '"It says dickhead on it"', _p9b),
          ('10', 'The worried glance', _p10), ('11', '"I love it"', _p11), ('12', '"Get the f*** off my lap"', _p12)]


def panels(out, only=None):
    from multiprocessing import Pool
    os.makedirs(out, exist_ok=True)
    ids = only or range(len(PANELS))
    with Pool(4) as p:
        p.starmap(_one, [(out, i) for i in ids])


def clip(only=None):
    """Every pair of people in every picture as solids in metres: who passes into whom, and how deep (clipcheck.overlap). The Patriot
    rests on Santa's lap, so that pair is reported by its parts."""
    import clipcheck as K
    bad = []
    MEASURE[0] = True
    for i in (only or range(len(PANELS))):
        STOOD.clear()
        PANELS[i][2]()
        sol = {}
        for name, sp, j, x, d, yaw, up in STOOD:
            ss = K.person_solids(name, j, x, d, yaw, sp)
            for q in ss:
                for at in ('a', 'b', 'c', 'u', 'v'):
                    v = getattr(q, at, None)
                    if at in 'abc' and v is not None and hasattr(v, '__len__'):
                        v = v.copy()
                        v[1] += up
                        setattr(q, at, v)
            sol[name] = ss
        names = list(sol)
        for m, a in enumerate(names):
            for b in names[m + 1:]:
                worst = max(((K.overlap(p, q), p.part, q.part) for p in sol[a] for q in sol[b]), key=lambda r: r[0])
                if worst[0] > K.TOUCH:
                    bad.append(f'shot {PANELS[i][0]} (picture {i}): {a} {worst[1]} into {b} {worst[2]} by {worst[0] * 100:.0f} cm')
    MEASURE[0] = False
    return bad


def _one(out, i):
    PANELS[i][2]().save(f'{out}/p{i:02d}.png')


def board(out, src='/tmp/pcs-board', cols=3, w=560):
    """The board for Sam: every panel in the paper look, its shot number and a few words under it."""
    from PIL import Image, ImageDraw, ImageFont
    import house_look
    h = w * 16 // 9
    f1, f2 = (ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), s) for s in (30, 25))
    rows = (len(PANELS) + cols - 1) // cols
    S = Image.new('RGB', (cols * (w + 20) + 20, rows * (h + 96) + 20), (246, 243, 236))
    d = ImageDraw.Draw(S)
    for i, (n, words, _) in enumerate(PANELS):
        im = house_look.for_sam(Image.open(f'{src}/p{i:02d}.png').convert('RGB'))
        x, y = 20 + i % cols * (w + 20), 20 + i // cols * (h + 96)
        S.paste(im.resize((w, h), Image.LANCZOS), (x, y))
        d.text((x + 2, y + h + 8), f'Shot {n}', font=f1, fill=(170, 30, 36))
        d.text((x + 2, y + h + 46), words, font=f2, fill=(30, 28, 30))
    S.save(out, quality=88)


if __name__ == '__main__':
    if sys.argv[1:2] == ['panels']:
        panels(sys.argv[2], [int(v) for v in sys.argv[3].split(',')] if len(sys.argv) > 3 else None)
    elif sys.argv[1:2] == ['clip']:
        print('\n'.join(clip()) or 'clip: nobody passes through anybody')
    elif sys.argv[1:2] == ['board']:
        board(sys.argv[2])
