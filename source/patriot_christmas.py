#!/usr/bin/env python3
"""MAP  patriot_christmas: The Patriot Christmas Special, the whole film. Flat 2D house people (patriot_christmas_cast)
in one grotto (story/patriot-christmas-places.txt, places_grotto). Shots, order and framings locked (the beat sheet).

  picture(t) ................. the film's frame at t: shot 1 patriot_christmas_shove, 2 _leap (its line: _talk), 3 to 7 and 10 to 12
                              _talk, 8 and 9 _fabric; every line's timing and every shot's length: patriot_christmas_lines
  SHOTS, LINES, cam_for ...... the shots on the film's clock; the words on screen; which camera and where it stands
  animatic, checked .......... the rough film for Sam (small, words on, time in the corner; --redo SHOTS keeps the rest as drawn);
                              its clipping and solid-room checks, four at a time, written beside it

  frame(view, actors, at) .... one picture: the place and its people painted far to near; it alone leaves out whoever is wholly
                              out of the picture (in_sight), so a shot hands over everybody and nobody can vanish in view
  stand(name, x, d, ...) ..... someone standing (z: the floor under them; `raise_`: metres off it)
  santa_sits, on_lap ......... Santa in his chair; The Patriot sideways across his lap (legs over, feet off the floor)
  arm, both .................. a hand to a place in the body's own frame
  voiced ..................... the lines with the takes the film plays in them (patriot_christmas_sound), for the voice check
  gift, fabric ............... the wrapped present; the black fabric (folded, its plain back, its front with the word)
  PANELS, board .............. the shot board: fifteen pictures of the twelve shots

    python3 source/patriot_christmas.py animatic OUT.mp4 [--redo 3,7]    |    final CLEAN.mp4 [--redo 3,7] (then finish.py)    |    check OUT.mp4 [EVERY]    |    stills OUT_DIR T [T ...]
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
LAST = {}                               # each sitter's last pose (patriot_christmas_talk lays a hand of his over somebody)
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


def stand(name, x, d, yaw=0.0, z=0.0, j=None, raise_=0.0, head_yaw=None, front=None, over=(), shadow=0.0, ground=0.0, **face):
    """An actor: {view -> (depth, draw, plan box)}. front: the depth it is painted at (a sitter, before his chair).
    shadow: how high he is in the air, metres (> 0): his shadow is then on the floor under him (z + ground), not at his feet."""
    if face.get('look'):                                # every look in this film is the picture's: - our left, + our right
        face['look'] = V.screen_look(face['look'], yaw, head_yaw)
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
                floor_shadow(im, view, x, d, z + ground, shadow)
            if j.get('seated'):
                cam = rocked(view, d, cam)
            V.person(im, cam, sx, sole - 928 * k, k, sp, 0.0, yaw, j, head_yaw=head_yaw)
            lc = B.Local(cam, sx, sole - (928 - j.get('bob', 0.0)) * k, k)
            for fn in over:
                fn(B.Pen(im, lc), im, lc, j, yaw)
        dd = d if front is None else front
        return dd, draw, (x - .28, x + .28, z, z + sp.get('height', 1.75), dd - .03, dd + .03)
    make.at, make.who, make.pose = (x, d), name, (yaw, head_yaw, j)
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


def santa_sits(yaw=0.0, x=SANTA_X, lean=-4.0, sink=0.0, arms=None, nod=0.0, tilt=0.0, kick=0.0, head_yaw=None, over=(), **face):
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
    LAST['santa'] = j
    return stand('santa', x, SANTA_D, yaw, STAGE, j, head_yaw=head_yaw, front=4.9, over=(_boots,) + tuple(over), **face)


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
    """The middle of a circle hand as the drawing kit draws it (satire_style.gesture_hand: 12 past the wrist, along the drawn forearm)."""
    e, w = (V.project(V.leaned(j[k + side], j.get('lean', 0.0)), yaw)[0] for k in ('el', 'wr'))
    n = math.dist(e, w) or 1.0
    return tuple(b + (b - a) / n * 12 for a, b in zip(e, w))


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
WORD = 'DICK/HEAD'                       # two rows (note 22): each letter twice the size of eight in a row


def _flag_word(w, h, word='DICKHEAD'):
    """The word in bold capitals, one Union Jack running across all the letters: a heavy letter, a black edge (Sam, 23 Dec: "dickhead
    doesn't read clearly enough, it might be the white outline against white interior") and the flag's blue brightened, so no part of
    a letter melts into its edge or into the dark cloth at phone size."""
    if (w, h, word) not in _ART:
        import blocks_fabric as BF
        import cv2
        import numpy as np
        from PIL import Image, ImageDraw, ImageFont
        W, H = w * 2, h * 2
        f = ImageFont.truetype(os.path.join(HERE, 'fonts', 'Montserrat-Black.ttf'), 400)
        rows = [word] if '/' not in word else word.split('/')
        bx = {c: f.getbbox(c) for c in ''.join(rows)}
        top, bot, gap, lead = min(v[1] for v in bx.values()), max(v[3] for v in bx.values()), 84 if len(rows) == 1 else 46, 58
        wid = lambda r: sum(bx[c][2] - bx[c][0] for c in r) + gap * (len(r) - 1)
        wide = max(wid(r) for r in rows)
        m = Image.new('L', (wide + 44, len(rows) * (bot - top) + (len(rows) - 1) * lead + 44), 0)
        d = ImageDraw.Draw(m)
        for i, r in enumerate(rows):
            x, k = 22, (wide - wid(r)) / max(1, len(r) - 1)                  # each row out to both edges
            for c in r:
                v = bx[c]
                d.text((x - v[0], 22 - top + i * (bot - top + lead)), c, fill=255, font=f)
                x += v[2] - v[0] + gap + k
        m = np.asarray(m.resize((W, H), Image.LANCZOS)) > 127

        def grown(a, share):
            r = max(1, round(H * share))
            return cv2.dilate(a.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))) > 0
        flag = np.asarray(BF.union_jack(W, H))[..., :3].copy()
        flag[flag[..., 2].astype(int) - flag[..., 0] > 40] = (36, 84, 198)
        out = np.zeros((H, W, 4), np.uint8)
        out[grown(m, .018)] = (12, 12, 14, 255)
        out[m, :3] = flag[m]
        _ART[(w, h, word)] = Image.fromarray(out, 'RGBA').resize((w, h), Image.BOX)
    return _ART[(w, h, word)]


def word_art():
    """The word big, with nothing round its letters: patriot_christmas_fabric lays it on the cloth however the cloth is turned."""
    return _flag_word(900, 700, WORD)


def fabric(state='open', word=False, wide=262):   # a real one laid flat is 0.31 x 0.40 m; the knit pulled taut between two hands: 0.40 x 0.42
    """Held by its two top corners. state: 'folded' (a flat folded pack) or 'open' (hanging). word: its front, turned to us."""
    def draw(p, img, cam, j, yaw):
        import patriot_christmas_fabric as FA             # one drawing of the cloth, still or moving
        a, b = sorted((_hand(j, 'L', yaw), _hand(j, 'R', yaw)))
        folded = state == 'folded'
        FA.cloth(p, img, cam, a, b, FA.PACK if folded else FA.OPEN, wide / 2, turn=(lambda v: math.pi) if word else None, folded=folded, hands=lambda: FA.hands_over(p, j, yaw))
    return draw


# ================================================================================================ the picture
PUSH = (4.90, 6.84)                     # shot 1's clock: the push-in starts as he makes for the chair, and rests with the landing


def push(t):
    """Shots 1 and 2 are one shot (Sam, 23 Dec: "a continued shot"): at t on shot 1's clock (running on through shot 2) the one
    camera's lens, height and horizon go from the queue's framing ('side') to the chair's ('wide'). Sets the view 'run'."""
    a, b = (desc()['views'][v]['camera'] for v in ('side', 'wide'))
    u = max(0.0, min(1.0, (t - PUSH[0]) / (PUSH[1] - PUSH[0])))
    u = u * u * u * (u * (6 * u - 15) + 10)             # no jolt at either end
    c = desc()['views']['run']['camera']
    c['lens'] = a['lens'] * (b['lens'] / a['lens']) ** u
    for k in ('up', 'horizon'):
        c[k] = a[k] + (b[k] - a[k]) * u
    return 'run'


REACH = 1.0                             # the furthest any part of somebody is drawn from where he stands (an arm flung out, a lean, a bag), metres


def in_sight(view, x, d):
    """Whether any of somebody at x, d can be in the picture. Asked of where he is NOW, at his own depth (note 24: the queue was left
    out by where each had stood before the shove, so a dad vanished while half of him was still in view)."""
    L = lens(view)
    return L.p(across(view, x + REACH), d, 0.0)[0] > 0 and L.p(across(view, x - REACH), d, 0.0)[0] < 1080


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
        if hasattr(a, 'at') and not in_sight(view, *a.at):
            continue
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


def _p10():
    import patriot_christmas_talk as K                      # the stare at its worst (note 26: it took the worried glance's place)
    v, who = K.take(3.75)
    return frame(v, who)


def _p11():
    return frame('close', [santa_sits(brow_up=.04, wide=.3, corners=.1, look=.7), on_lap(head_yaw=0, brow_up=.06, corners=.4, wide=.5, tears=1.0, arms=both((0, 130, 118)), over=(fabric('folded', wide=190),)), elf()])


def _p12():
    return frame('wide', [santa_sits(frown=.07, brow_up=-.02, lid4=.2, mouth='v:E', corners=-.6, arms={'L': ((-170, 330, 120), 'out')}), on_lap(wide=.6, brow_up=.04, look=-.6, arms=both((0, 230, 120)), over=(fabric('folded', wide=150),)), elf(wide=.9, brow_up=.05)])


PANELS = [('1', 'He barges along the queue', _p1a), ('1', '... until we arrive at Santa', _p1b), ('2', 'The leap', _p2a),
          ('2', 'The landing: oof', _p2b), ('3', '"I want you to stop the boats"', _p3), ('4', '"... look it up"', _p4),
          ('5', '"Naughty or nice?"', _p5), ('6', '"I sparked out a few police officers"', _p6), ('7', 'The present', _p7),
          ('8', '"Oh my god, traitor!"', _p8), ('9', 'He reads it. Silence', _p9a), ('9', '"It says dickhead on it"', _p9b),
          ('10', 'He stares, angrier and angrier', _p10), ('11', '"I love it"', _p11), ('12', '"Get the f*** off my lap"', _p12)]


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


# ================================================================================================ the film
import patriot_christmas_lines as LN    # noqa: E402

NAME = FILM
HAS = {'people', 'rooms', 'voices', 'props'}
TITLE = ()
FPS = 24                                # the file; only shots 1, 2 and 10, whose camera moves, are drawn at 24, the rest at 12
SMOOTH_WHY = 'the camera follows The Patriot through shots 1 and 2 and closes in through shot 10: at 12 a second it judders; every other shot is drawn on twos'
SMOOTH_SHOTS = ('1', '2', '10')
SHOTS, DUR = LN.SHOTS, LN.DUR
LINES = LN.film_lines()
SWEARS_OK = [(11, 'dickhead', 'Sam, 23 Dec, question 4: Y, left unbleeped and written in full')]
SHOT_CAST = {'1': ['patriot', 'santa', 'elf'] + [w + str(i) for w, n in (('mum', 3), ('dad', 3), ('kid', 5)) for i in range(1, n + 1)],
             **{str(i): ['patriot', 'santa', 'elf'] for i in range(2, 13)}}
VIEW = {'1': 'run', '2': 'run', '3': 'two', '4': 'close', '5': 'two', '6': 'close', '7': 'two', '8': 'waist', '9': 'waist', '10': 'stare', '11': 'stare', '12': 'wide'}


def shot_at(t):
    return next((s for s in SHOTS if s[1] - 1e-3 <= t < s[2] - 1e-3), SHOTS[-1])      # the shots' times are rounded: a cut lands on its own frame


def shot_of(t):
    return shot_at(t)[0]


def drawn_at(t):
    """The time a frame is drawn for: every other shot than the two with a moving camera holds each drawing for two frames."""
    s, a, _ = shot_at(t)
    return t if s in SMOOTH_SHOTS else a + max(0, math.floor((t - a) * 12 + 1e-2)) / 12


def one_film():
    """Run as a script, this file is also what the shots import: one copy, never two."""
    sys.modules.setdefault('patriot_christmas', sys.modules[__name__])


def cam_for(t):
    """(the camera's name in the plan, where it stands across the place, metres)."""
    one_film()
    s, a, _ = shot_at(t)
    if s in ('1', '2'):
        import patriot_christmas_shove as S
        return push(t), S.cam_on(t)
    import patriot_christmas_talk as K
    if VIEW[s] == 'stare':
        K.closing(t - a + (dict(LN.LENGTH)['10'] if s == '11' else 0.0))
    v = 'cross' if s == '12' and K.close_in(t - a) else VIEW[s]
    return v, K.AT[v]


def picture(t):
    one_film()
    t = drawn_at(t)
    s, a, _ = shot_at(t)
    if s == '1':
        import patriot_christmas_shove as S
        return S.picture(t - a)
    if s in ('8', '9'):
        import patriot_christmas_fabric as FA
        return FA.picture(t - SHOTS[7][1])
    import patriot_christmas_talk as K
    return K.picture(s, t - a + LN.LATE.get(s, 0.0))


def caption_at(t):
    import subtitles
    for ln in LINES:                                        # his own takes: the words break where he pauses and at a sentence's end (row 23),
        if ln.get('heard') and '_pieces' not in ln:         # each piece up on its first word
            ws, h, k, cut = (ln.get('sub') or ln['text']).split(), ln['heard'], 0, []
            for i in range(1, len(ws) + 1):
                if i == len(ws) or h[i][0] - h[i - 1][1] >= .25 or ws[i - 1][-1] in '.!?':
                    said = []                               # one breath: [first word, past its last word] of each piece
                    for c, _ in subtitles.chunks(' '.join(ws[k:i])):
                        said.append([k, k + len(c.split())])
                        k += len(c.split())
                    for a, b in zip(said, said[1:]):        # up for under half a second: it takes the next piece's first word
                        while h[b[0]][0] - h[a[0]][0] < .5 and b[1] - b[0] > 1:
                            a[1] += 1
                            b[0] += 1
                    cut += said
            ln['_pieces'] = [(' '.join(ws[a:b]), max(0.0, ln['words'][a][0] - ln['words'][0][0] - .06)) for a, b in cut]
    for ln in LINES:                                        # no voice yet: his fastest lines keep to their words, or the
        if ln['n'] in (6, 7) and '_pieces' not in ln:       # first words flash by (0.17 s) to make room for the rest
            k, out = 0, []
            for c, _ in subtitles.chunks(ln['text']):
                out.append((c, max(0.0, ln['words'][k][0] - ln['start'] - .06)))
                k += len(c.split())
            ln['_pieces'] = out
    return subtitles.caption_at(LINES, t)


def voiced():
    """The lines, each with a recording carrying the sound the film plays (the voice check and the sound read the same)."""
    import patriot_christmas_sound as SO
    return SO.give(LINES) if not any('_voice' in ln for ln in LINES) else LINES


def overlay(img, t):
    import subtitles
    img = img.convert('RGBA')
    c = caption_at(t)
    if c:
        img = subtitles.draw(img, c, ss=max(1, round(img.size[0] / 1080))) or img
    return img


SMALL = (720, 1280)
KEEP = os.path.expanduser('~/.cache/patriot-christmas')


def _kept():
    """Where this timing's drawings are kept. They are filed by frame number, so a line or a shot retimed starts a new folder: animatic 6
    nearly went out with animatic 5's drawings under the new voices (24 Dec). A drawing changed at the same timing still needs --redo."""
    import hashlib
    told = repr((SHOTS, [(ln['who'], ln['text'], ln['words']) for ln in LINES]))
    return f'{KEEP}/{hashlib.md5(told.encode()).hexdigest()[:10]}'


def _drawn(i):
    """One drawing of the film, kept: (its path, the body check's faults)."""
    import humancheck as HC
    f = f'{_kept()}/{i:04d}'
    if os.path.exists(f + '.png') and os.path.exists(f + '.json'):
        return f
    import json
    HC.frame_begin()
    im = picture(i / FPS)
    body = HC.frame_end(i / FPS)
    im.save(f + '.png', compress_level=1)
    with open(f + '.json', 'w') as fh:
        json.dump([list(b) for b in body], fh)
    return f


def _shown(job):
    """One drawing made ready for the video by one of the four workers (the paper look and the words used to wait in one queue, 24 Dec):
    (the body check's faults, the bytes of every frame that shows it)."""
    import json
    from PIL import Image
    import film_engine
    import house_look
    d, ks, clean, size = job
    f = _drawn(d)
    pic = house_look.apply(Image.open(f + '.png')).convert('RGBA')
    with open(f + '.json') as fh:
        body = [tuple(b) for b in json.load(fh)]
    if clean:
        return body, [pic.convert('RGB').resize(size, Image.LANCZOS).tobytes()] * len(ks)
    return body, [film_engine.stamp(overlay(pic.copy(), k / FPS).convert('RGB').resize(size, Image.LANCZOS), k / FPS, shot_of(k / FPS)).tobytes() for k in ks]


def animatic(out, redo=(), clean=False):
    """The rough film for Sam: the paper look, the words on screen, the voices recorded so far, the time and shot in the corner.
    clean: the final's own picture from the same kept drawings: full size, no words, no clock (finish.py adds the words and the speed)."""
    size = (1080, 1920) if clean else SMALL
    import subprocess
    import time
    from multiprocessing import Pool
    import cv2
    import imageio_ffmpeg
    import audiokit
    import humancheck as HC
    import patriot_christmas_sound as SO
    one_film()
    wav = out + '.voices.wav'
    audiokit.write_wav(wav, SO.soundtrack(LN.film_lines(), DUR))
    cv2.setNumThreads(1)
    keep = _kept()
    os.makedirs(keep, exist_ok=True)
    n = int(round(DUR * FPS))
    first = [int(round(drawn_at(i / FPS) * FPS + 1e-3)) for i in range(n)]
    if redo:
        for i in set(first):
            if shot_of(i / FPS) in redo and os.path.exists(f'{keep}/{i:04d}.json'):
                os.remove(f'{keep}/{i:04d}.json')
    p = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % size, '-r', str(FPS), '-i', '-',
                          '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '13' if clean else '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    hc, said, i, runs = HC.Writer(os.path.basename(out)), 0, 0, []
    for k, d in enumerate(first):                                  # each drawing with the frames that show it
        if runs and runs[-1][0] == d:
            runs[-1][1].append(k)
        else:
            runs.append((d, [k]))
    with Pool(4) as pool:
        for b in range(0, len(runs), 120):                         # in blocks, so finished frames never pile up in memory
            for body, shown in pool.imap(_shown, [(d, ks, clean, size) for d, ks in runs[b:b + 120]]):
                hc.frame(i / FPS, body)
                for raw in shown:
                    p.stdin.write(raw)
                    if i % 48 == 0:
                        print(f'frame {i}/{n}', flush=True)
                    i += 1
                    while said + 25 <= 100 * i // n:
                        said += 25
                        print(f'PROGRESS {said}% (frame {i}/{n}) {time.strftime("%H:%M")}', flush=True)
    p.stdin.close()
    p.wait()
    os.remove(wav)
    if not clean:                                           # (the final's is set by finish.py)
        import loudness
        print(loudness.level(out), flush=True)
    hc.finish(out)
    print('FINAL PICTURE DONE' if clean else 'ANIMATIC DONE', out, flush=True)


def checked(out, every=.5):
    """The clipping check and the solid room on the whole film, one shot at a time, written beside the video (clipstamp)."""
    import clipstamp
    one_film()
    me = sys.modules['patriot_christmas']
    faults, untested, ran = [], [], []
    for s, a, b in SHOTS:
        ts = [round((round(a * FPS) + 1 + k * round(every * FPS)) / FPS, 4) for k in range(max(1, int((b - a) / every)))]
        f, u = clipstamp.check(me, ts)
        wf, wu, wr = clipstamp.world_check(me, ts, f'{out}-shot{s}')
        faults, untested, ran = faults + f + wf, untested + u + wu, ran + wr
        print(f'shot {s}: {len(ts)} frames, {len(f + wf)} line(s)', *f, *wf, *u, *wu, sep='\n   ', flush=True)
    clipstamp.write(out, dict(kind='checked', film='patriot_christmas', times=[0.0, DUR], faults=faults, untested=untested, world=ran))


if __name__ == '__main__':
    if sys.argv[1:2] in (['animatic'], ['final']):
        animatic(sys.argv[2], sys.argv[4].split(',') if '--redo' in sys.argv else (), clean=sys.argv[1] == 'final')
    elif sys.argv[1:2] == ['check']:
        checked(sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else .5)
    elif sys.argv[1:2] == ['stills']:
        import house_look
        os.makedirs(sys.argv[2], exist_ok=True)
        for v in sys.argv[3:]:
            overlay(house_look.apply(picture(float(v))), float(v)).convert('RGB').save(f'{sys.argv[2]}/t{v}.jpg', quality=90)
    elif sys.argv[1:2] == ['panels']:
        panels(sys.argv[2], [int(v) for v in sys.argv[3].split(',')] if len(sys.argv) > 3 else None)
    elif sys.argv[1:2] == ['clip']:
        print('\n'.join(clip()) or 'clip: nobody passes through anybody')
    elif sys.argv[1:2] == ['board']:
        board(sys.argv[2])
