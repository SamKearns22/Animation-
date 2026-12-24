#!/usr/bin/env python3
"""MAP  patriot_christmas_talk: the acted talking shots of The Patriot Christmas Special: 3 to 7 and 10 to 12, and Santa's line at the
end of shot 2. Flat 2D, 12 drawings a second. Every move lands on a word of patriot_christmas_lines (retime there, never here).

  path(t, *keys) ........ a hand's way through places in its owner's own frame
  life(who, t) .......... blinks and a breath, each person their own, so nobody is ever a still picture
  s2 ... s12(t) ......... each shot's people at t on the shot's own clock -> (view, actors, more for P.frame)
  take(t) ............... shots 10 and 11, one take: the stare that turns to anger, then delight (LOWERED ... BREAKS: its clock)
  picture(shot, t) ...... the frame
  pats, taps, giving .... Santa's pat on the shoulder, his tap on Santa's chest, the present from hand to hand (PAT, TAP, GIFT: places)
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import patriot_christmas as P                 # noqa: E402
import patriot_christmas_leap as L            # noqa: E402
import patriot_christmas_lines as T           # noqa: E402
from patriot_christmas_leap import keys, smooth    # noqa: E402

FILM = P.FILM
SEED = {'santa': 1.3, 'patriot': 0.4, 'elf': 2.2}


def life(who, t):
    """(blinking?, breath -1 to 1): a blink every 2.6 to 4 seconds, two drawings long."""
    a = SEED[who]
    u = (t + a * 1.7) % 7.1
    return any(c <= u < c + .15 for c in (1.0 + a * .3, 4.1 + a * .5)), math.sin(2 * math.pi * (t + a) / 3.4)


path = keys


REST = dict(lip_scale=1.0, skin=(238, 186, 164))         # what a face is when it does not say (the rest: 0)


def mix(a, b, u):
    """One face u of the way to another (numbers and pairs of brows; a mouth or a blink changes over at half way)."""
    out = {}
    for k in set(a) | set(b):
        x, y = a.get(k, REST.get(k, 0.0)), b.get(k, REST.get(k, 0.0))
        if isinstance(x, (str, bool)) or isinstance(y, (str, bool)):
            v = (a if u < .5 else b).get(k)
            if v:
                out[k] = v
        elif isinstance(x, tuple) or isinstance(y, tuple):
            x, y = (v if isinstance(v, tuple) else (v, v) for v in (x, y))
            out[k] = tuple(p + (q - p) * u for p, q in zip(x, y)) if len(x) == 2 else tuple(round(p + (q - p) * u) for p, q in zip(x, y))   # (a colour)
        else:
            out[k] = x + (y - x) * u
    return out


def face(t, *ks, over=.16):
    """A face at t from (time, face) keys, each new one eased in."""
    now = ks[0][1]
    for t0, f in ks[1:]:
        if t < t0:
            break
        now = mix(now, f, smooth((t - t0) / over))
    return dict(now)


OVER = (80, 0)                                 # the line of The Patriot's far shoulder, on his own drawing (turned to our left)


def round_him(sitter, rise, press=0.0):
    """Santa's arm come round behind the sitter, his hand over the far shoulder -> (drawn with Santa, drawn with the sitter) (note 34: an arm
    laid across his own chest went under his beard and collar, and the piece of sleeve on top of the sitter began in mid air). The sleeve
    is part of Santa's own drawing, so it is always behind the sitter and shows only over his shoulder; the cuff and glove are part of the
    sitter's, so they never leave it. rise: 0 hidden behind him, 1 there; press: units the hand is lifted (the pat)."""
    j = sitter.pose[2]
    x, y = OVER[0], OVER[1] - press + 62 * (1 - rise)

    def behind(p, img, cam, js, yaw):
        lens = P.lens(VIEW_NOW[0])
        k = lens.ppm(P.LAP_D) * 0.00152 * P.C.who('patriot')[0].get('height', 1.75) / 1.75
        sx, sole = lens.p(P.across(VIEW_NOW[0], P.LAP_X), P.LAP_D, P.STAGE)
        q = P.B.Pen(img, P.B.Local(cam.cam, sx, sole - (928 - j.get('bob', 0.0)) * k, k))
        q.poly(P.curve([(x - 27, y + 80), (x - 27, y - 6), (x - 16, y - 23), (x + 4, y - 26), (x + 22, y - 15), (x + 27, y + 4), (x + 28, y + 80)], 4),
               P.C.who('santa')[0]['jacket'], P.INK, 2.4)

    def front(p, img, cam, js, yaw):
        p.poly(P.curve([(x - 28, y - 9), (x, y - 14), (x + 29, y - 7), (x + 28, y + 10), (x, y + 6), (x - 27, y + 9)], 4), (250, 250, 248), P.INK, 2.2)
        p.ell(x + 1, y + 26, 25, 25, (250, 250, 248), P.INK, 2.4)
    return (behind,), ((front,) if rise >= .999 else ())


VIEW_NOW = ['two']                             # the camera shot 7 is seen through


def alive(who, t, f):
    b, _ = life(who, t)
    if b and f.get('wide', 0) < .6 and 'blink' not in f:
        f['blink'] = True
    return f


# ------------------------------------------------------------------------------------------------ Santa and her, at rest
KNEE = (-105, 418, 170)                       # his free hand on his own thigh
OPEN = (-190, 330, 110)                       # out on the arm of the chair
SPREAD = (-262, 205, 175)                     # an open hand offered to the room
# Santa's four stages (note 20), each a face that reads at phone size: polite, worried, horrified (the colour goes), cross (it comes back red)
SKIN, PALE, RED = (238, 186, 164), (246, 216, 200), (241, 168, 146)
STAGE = dict(polite=dict(smile=1.0, corners=1.5, squint=.3, brow_up=.03, frown=-.02, skin=SKIN),
             uneasy=dict(smile=.5, corners=.5, brow_up=.0, frown=-.07, wide=.15, lip_scale=.85, skin=SKIN),          # the smile is still on, the brows have given up
             worried=dict(corners=-1.4, brow_up=-.01, frown=-.12, wide=.25, lip_scale=.75, skin=SKIN),
             horrified=dict(corners=-1.8, brow_up=.035, frown=-.10, wide=1.0, lip_scale=.6, skin=PALE),
             kind=dict(smile=.5, corners=.6, brow_up=.01, frown=-.10, wide=.35, lip_scale=.8, skin=PALE),            # still white, being kind anyway
             laugh=dict(smile=1.0, corners=1.8, squint=.9, brow_up=.05, frown=-.02, skin=SKIN),
             cross=dict(corners=-1.8, frown=.17, brow_up=.02, lid4=.25, squint=.3, lip_scale=.7, skin=RED))
PALED = dict(skin=PALE)
HIM = dict(look=.8, gaze_dy=-.2)              # his eyes on The Patriot, a little above him


def st(stage, **more):
    return dict(STAGE[stage], **dict(HIM, **more))


ACHE = dict(squint=.25, frown=.01, brow_up=.025, corners=-.2)


def santa(t, f, hand=((0, OPEN),), n=None, lean=0.0, nod=0.0, tilt=0.0, pole='out', sink=0.0, size=1.0):
    _, br = life('santa', t)
    tl = nd = 0.0
    if n is not None:
        tl, nd = T.beat(n, t, size)
        m = T.mouth(n, t)
        if m:
            f = dict(f, mouth=m)
    return P.santa_sits(lean=-4 + lean + .5 * br + .8 * nd, nod=nod + nd, tilt=tilt + tl, sink=sink, arms={'L': (path(t, *hand), pole)}, **alive('santa', t, f))


def elf(t, f, hands='clasp', x=.98, yaw=-20.0):
    f = dict(dict(brow_up=.045, frown=-.035, wide=.45, corners=-.6, look=-.75), **f)          # concerned, her eyes on the two of them (Sam, 23 Dec)
    return P.elf(x=x, yaw=yaw, hands=hands, **alive('elf', t, f))


LAP = {'L': (-15, 400, 150), 'R': (15, 400, 150)}


def patriot(t, f, hands=None, n=None, yaw=-45.0, size=1.0, pole='out', nod=0.0, tilt=0.0, lean=0.0, swing=1.0, **more):
    _, br = life('patriot', t)
    tl = nd = 0.0
    if n is not None:
        tl, nd = T.beat(n, t, size)
        m = T.mouth(n, t)
        if m:
            f = dict(f, mouth=m)
    hands = hands or {}
    arms = {s: (path(t, *hands[s]) if s in hands else LAP[s], pole if not isinstance(pole, dict) else pole.get(s, 'out')) for s in 'LR'}
    return P.on_lap(yaw=yaw, arms=arms, nod=nod + nd, tilt=tilt + tl, lean=lean + .4 * br, shin=5 + 6 * swing * math.sin(2 * math.pi * .55 * t), **more, **alive('patriot', t, f))


# The Patriot's eyes (note 19): whom he speaks to and what he thinks decides where he looks. ON_SANTA: Santa, on our left and a
# little lower than him. Anything else is a thought (up), a thing (the present, his counting hand) or shame (down and away).
ON_SANTA = dict(look=-.75, gaze_dy=.22)
PLEAD = dict(brow_up=.045, frown=-.05, wide=.45)                          # puppy brows
CALM = dict(brow_up=.0)


# ------------------------------------------------------------------------------------------------ shot 2: Santa's line on top of the leap
def s2(t):
    n = T.line('2')
    a, c = T.LINES[n]['start0'], T.word(n, 'christmas')
    got = L.actors(t)
    if t < a - .5:
        return got
    q = smooth((t - a + .5) / .35)
    shift = keys(t, (c - .12, 0.0), (c + .10, 1.0, 'out'), (c + .45, .6), (c + 1.0, 0.0))      # the strained shift in the chair
    f = face(t, (0, dict(ACHE, **HIM, smile=.3, skin=SKIN)), (a - .15, st('polite', squint=.5)),
             (c - .08, dict(smile=.3, corners=-1.4, squint=1.0, frown=.12, brow_up=.0, look=.3, skin=SKIN)), (c + .42, st('polite', squint=.45)), (T.ends(n) + .25, st('polite')))
    tl, nd = T.beat(n, t)
    m = T.mouth(n, t)
    if m:
        f['mouth'] = m
    lean = -1.0 - 3.0 * q + 5 * shift + .8 * nd
    got = [g for g in got]
    i = len(L.queue(t))
    got[i] = P.santa_sits(lean=lean, nod=nd + 1.2 * shift, tilt=-2.0 - 4 * shift + tl, kick=.02 * shift,
                          arms={'L': (keys(t, (a - .5, (-150, 372, 130)), (a - .1, OPEN), (c - .12, OPEN), (c + .10, (-205, 300, 95), 'out'), (c + .9, OPEN)), 'out')}, **alive('santa', t, f))
    return got


# ------------------------------------------------------------------------------------------------ shot 3
CHIN = {'L': (-15, 66, 215), 'R': (15, 66, 215)}        # both hands seen, clear in front of him, elbows hanging: never an elbow in Santa's beard


def s3(t):
    a, b = T.line('3', 'patriot'), T.line('3', 'santa')
    w, boats, erm, giv = T.word(a, 'want'), T.word(a, 'boats'), T.word(b, 'erm'), T.word(b, 'giving')
    hands = {s: ((w - .30, LAP[s]), (w + .05, CHIN[s], 'out'), (giv - .5, CHIN[s]), (giv + .1, (LAP[s][0], 330, 150))) for s in 'LR'}
    pf = face(t, (0, dict(PLEAD, **ON_SANTA)), (w - .1, dict(ON_SANTA, brow_up=.06, frown=-.05, wide=1.0)),                   # a child telling Santa: never off him
              (T.ends(a) + .55, dict(PLEAD, **dict(ON_SANTA, wide=.7))), (giv, dict(ON_SANTA, sly=.35, brow_up=(.045, .0))))              # already not convinced
    sf = face(t, (0, st('polite')), (boats + .12, st('uneasy', wide=.5)), (T.ends(a) + .30, st('worried', look=-.1, gaze_dy=0.0)),
              (erm - .05, st('worried', look=1.0, gaze_dy=0.0)),                                                              # "erm": round to her for help
              (erm + .62, st('uneasy')), (giv - .1, st('polite', frown=-.06, brow_up=.02)), (T.ends(b) + .1, st('uneasy')))
    sh = ((0, OPEN), (giv - .28, OPEN), (giv + .02, SPREAD, 'out'), (T.ends(b) - .1, SPREAD), (T.ends(b) + .4, OPEN))
    ef = face(t, (0, dict(look=-.75)), (boats + .2, dict(wide=.7, brow_up=.05, look=-.6)), (erm + .15, dict(wide=.6, brow_up=(.05, .03), look=-.7, corners=-.7)),
              (erm + .65, dict(wide=.55, brow_up=.055, frown=-.04, look=-.75, corners=-.8)))                                          # he wants help; she has none to give
    return 'two', [santa(t, sf, sh, b, nod=.6 * smooth((t - giv + .3) / .4)), patriot(t, pf, hands, a, pole='down', tilt=-3.5 * smooth((t - w) / .3) * (1 - smooth((t - giv) / .4))), elf(t, ef)]


# ------------------------------------------------------------------------------------------------ shot 4
TAP = (215, 185, 150)                                    # Santa's chest, in The Patriot's own frame: his hand on Santa's side


def s4(t):
    n = T.line('4')
    ch, wh, lk, it, up = (T.word(n, w) for w in ('christ', 'white', 'look', 'it', 'up'))
    shake = 0.0
    if ch - .1 < t < ch + .75:                                                 # a small shake of the head on "Christ"
        shake = 4.5 * math.sin(2 * math.pi * (t - ch + .1) / .42) * (1 - (t - ch + .1) / .85)
    near = (150, 240, 150)
    # one tap on Santa's chest: up on "look", on it at "up", off, away
    R_ = ((0, LAP['R']), (lk - .30, LAP['R']), (lk + .02, near, 'out'), (up - .10, near), (up, TAP, 'in'), (up + .14, TAP), (up + .40, near, 'out'), (up + .9, LAP['R']))
    pf = face(t, (0, dict(ON_SANTA, sly=.6, brow_up=.05)), (ch - .1, dict(ON_SANTA, blink=True, brow_up=.055)), (ch + .30, dict(ON_SANTA, sly=.45, brow_up=.045)),
              (T.word(n, 'everything') - .05, dict(sly=.2, brow_up=.055, look=.35, gaze_dy=-.6)), (wh - .05, dict(ON_SANTA, wide=.35, brow_up=.06)), (wh + .4, dict(ON_SANTA, sly=.7, brow_up=(.055, -.01))),
              (up - .16, dict(sly=.5, brow_up=.04, look=-.7, gaze_dy=.8)),                                                    # where he is about to tap
              (up + .28, dict(ON_SANTA, sly=.8, squint=.3, brow_up=(.055, .02))))                                                  # and up into his eyes
    if t < ch - .1:
        pf.setdefault('blink', False)                                              # his one shut-eyed moment is on "Christ"
    hit = keys(t, (up - .02, 0.0), (up + .08, 1.0, 'out'), (up + .5, 0.0))
    sf = face(t, (0, st('uneasy')), (ch + .3, st('worried', brow_up=(.03, -.01))), (wh + .1, st('worried', wide=.7)),
              (min(wh + .9, up - .30), st('worried', look=.2, gaze_dy=0.0)), (up - .04, st('worried', wide=.7, look=.5, gaze_dy=.5)), (up + .45, st('worried')))
    return 'close', [santa(t, sf, lean=-2.5 * hit, nod=.6 * hit), patriot(t, pf, {'R': R_}, n, pole={'R': 'down'}, nod=-.8, tilt=shake, size=.8, head_yaw=-45), elf(t, {})]


# ------------------------------------------------------------------------------------------------ shot 5
def s5(t):
    n = T.line('5')
    nau, nice, e = T.word(n, 'naughty'), T.word(n, 'nice'), T.ends(n)
    sf = face(t, (0, st('uneasy')), (nice - .05, st('polite', frown=-.06, brow_up=.02)), (e + .35, st('uneasy')), (e + .85, st('worried')))
    pf = face(t, (0, dict(ON_SANTA, sly=.3, brow_up=.02)), (nau + .1, dict(PLEAD, **dict(ON_SANTA, wide=.4))), (e + .05, dict(brow_up=.05, look=.55, gaze_dy=-.8)), (e + .75, dict(brow_up=(.055, .01), sly=.2, look=-.3, gaze_dy=-.85)))
    th = smooth((t - e - .02) / .3)
    turn = 0 if t > e else -45                                                   # up and away, honestly thinking
    return 'two', [santa(t, sf, n=n), patriot(t, pf, nod=-1.6 * th, tilt=4.0 * th * (1 if t < e + .75 else -1 + 2 * (1 - smooth((t - e - .75) / .3))), head_yaw=turn),
                   elf(t, {})]


# ------------------------------------------------------------------------------------------------ shot 6
PALM = (34, 196, 236)                         # his open hand, held up in front of his chest
GUARD = (-128, 214, 176)                      # his fist waiting near it
WOUND = (-196, 262, 62)                       # drawn back to his side, still in the picture
SWEEP = (-318, 120, 236)                      # the way round: out past his elbow, not through his chest
LANDS = (-8, 192, 232)                        # knuckles in the palm


def punch(t, at):
    """His fist at t for a punch that lands at `at` (note 33, Sam, 23 Dec: "come round his body and land just before him, like he's punching
    into his open palm"): drawn back, a fast round swing, held in the palm, back to waiting. -> (place, how hard it is landing 0 to 1)."""
    q = t - at
    if q < -.20:
        return keys(q, (-.62, GUARD), (-.26, WOUND)), 0.0
    if q < 0:
        u = ((q + .20) / .20) ** 1.5
        return tuple((1 - u) ** 2 * a + 2 * u * (1 - u) * b + u * u * c for a, b, c in zip(WOUND, SWEEP, LANDS)), 0.0
    return keys(q, (.17, LANDS), (.50, GUARD)), keys(q, (0.0, 1.0), (.22, 0.0))




def s6(t):
    n = T.line('6')
    well, off, thr, bai, mis, came, allin, bl, ex = (T.word(n, w) for w in ('well', 'officers', 'threw', 'baileys', 'missus', 'came', 'all', 'bloody', 'excellent'))
    e = T.ends(n)
    pol, port = T.word(n, 'police'), T.word(n, 'portsmouth')

    one, two = pol + .12, bai + .02                                              # the two punches: "police officers", "Baileys"
    fist, hard = punch(t, one if t < (one + two) / 2 else two)
    up = keys(t, (pol - .85, 0.0), (pol - .45, 1.0), (mis + .5, 1.0), (mis + 1.0, 0.0))
    L_ = tuple(m + (c - m) * up for m, c in zip(LAP['L'], fist))
    R_ = tuple(m + (c - m) * up + d * hard for m, c, d in zip(LAP['R'], PALM, (12, 6, 10)))       # the palm gives as it is hit
    proud = smooth((t - bl + .3) / .4)
    hand_ = dict(look=-.25, gaze_dy=.85)                                                                            # the hand he counts on
    pf = face(t, (0, dict(brow_up=(.055, .01), look=.3, gaze_dy=-.8)), (well + .42, dict(ON_SANTA, brow_up=.045)), (pol - .1, dict(hand_, brow_up=.03)),
              (off + .1, dict(ON_SANTA, brow_up=(.05, .02))), (thr - .1, dict(brow_up=.05, frown=-.02, look=.5, gaze_dy=-.6)), (bai - .1, dict(hand_, brow_up=.03)), (mis - .05, dict(ON_SANTA, brow_up=.05, wide=.3)),
              (allin, dict(sly=.3, brow_up=.045, look=.3, gaze_dy=-.6)), (bl - .05, dict(ON_SANTA, wide=.55, brow_up=.06)), (e - .1, dict(ON_SANTA, sly=.55, squint=.4, smile=.6, brow_up=.05)))
    head = 0 if t < well + .42 or allin - .04 <= t < bl - .08 else -45                                                # square to us only while he thinks
    yes = keys(t, (ex - .05, 0.0), (ex + .15, 1.0), (ex + .45, 0.0), (ex + .65, .7), (ex + .95, 0.0))       # a satisfied nod
    sf = face(t, (0, st('uneasy')), (off + .15, st('worried', wide=.5)), (port + .3, st('worried')), (bai + .2, st('worried', wide=.7)),
              (mis + .15, st('horrified', mouth='v:O')), (mis + 1.0, st('horrified', look=.1, gaze_dy=0.0)), (allin + .5, st('horrified')))
    back = smooth((t - off) / .5) * 1.5 + smooth((t - mis) / .3) * 2.5
    return 'close', [santa(t, sf, lean=-back, tilt=-1.0 * smooth((t - off) / .4) - 4.0 * smooth((t - mis) / .3)), patriot(t, pf, {'L': ((0, L_),), 'R': ((0, R_),)}, n, nod=-1.2 * (1 - smooth((t - pol + .4) / .4)) + 1.3 * hard + 2.2 * yes - 1.0 * proud, size=.75, head_yaw=head),
                     elf(t, {})]


# ------------------------------------------------------------------------------------------------ shot 7
TUCKED = (96, 405, 150)                                    # Santa's other hand, down behind the sitter
ROUND_ = (330, 150, 20)                                    # coming up behind his back
GIVE = (30, 196, 200)                                     # where the present changes hands, in Santa's frame
TAKE = {'L': (-44, 262, 262), 'R': (-14, 262, 262)}       # the same place in The Patriot's
HAVE = {'L': (-47, 268, 215), 'R': (47, 268, 215)}        # shot 8 starts with it here


def s7(t):
    a, w, b = T.line('7', 'santa'), T.line('7', 'patriot'), T.line('7', 'santa', 1)
    boy, sure, pw, sm, g = (T.word(a, v) for v in ('boy', 'sure', 'power', 'smash', 'gangs'))
    aw, per, this, smile, e = T.word(w, 'aww'), T.word(b, 'perhaps'), T.word(b, 'this'), T.word(b, 'smile'), T.ends(b)
    took = e + .35
    pats = 26 * keys(t, (boy - .05, 0.0), (boy + .10, 1.0, 'out'), (boy + .24, 0.0, 'in'), (boy + .40, .8, 'out'), (boy + .55, 0.0, 'in'))
    down = (-40, 400, 190)                                                         # behind his own knee, where the present was
    round_ = ((0, TUCKED), (boy - .62, TUCKED), (boy - .30, ROUND_), (sure + .16, ROUND_), (sure + .5, TUCKED))
    hand = ((0, OPEN), (per - .35, OPEN), (per + .05, down), (this - .25, down),
            (this + .15, GIVE, 'out'), (took + .1, GIVE), (took + .6, OPEN))
    sag = keys(t, (g + .1, 0.0), (aw + .55, 1.0), (this, 1.0), (this + .3, .55), (took + .08, .4), (took + .25, -.25, 'out'), (took + .5, 0.0))
    gasp = took + .12
    sf = face(t, (0, st('worried', skin=PALE)), (boy - .3, st('kind')), (sure, st('worried', skin=PALE)), (sm, st('kind')), (aw + .25, st('worried', skin=PALE)),
              (per - .3, st('kind', look=.2, gaze_dy=.6)), (this - .1, st('kind', smile=.8, corners=1.2)), (took + .5, st('kind', smile=.8, corners=1.2)))
    this_ = dict(look=-.6, gaze_dy=.85)                                                                             # the present
    pf = face(t, (0, dict(PLEAD, **ON_SANTA)), (boy, dict(PLEAD, **dict(ON_SANTA, wide=.55))), (sm + .1, dict(PLEAD, **dict(ON_SANTA, wide=.7, brow_up=.06))), (g + .25, dict(ON_SANTA, brow_up=.03, frown=-.06, wide=.2)),
              (aw - .05, dict(brow_up=.04, frown=-.08, sly=.35, look=.15, gaze_dy=.8)),                                       # let down: he can't look at him
              (this + .05, dict(this_, brow_up=(.06, .02), wide=.2)), (smile - .05, dict(ON_SANTA, brow_up=.055, frown=-.05, wide=.45)),      # for me?
              (took - .40, dict(this_, brow_up=.06, wide=.6)), (gasp - .06, dict(this_, brow_up=.065, wide=1.0)), (gasp + .45, dict(ON_SANTA, brow_up=.065, wide=.95, frown=-.03)),
              (gasp + 1.15, dict(this_, brow_up=.065, wide=.9, frown=-.03)))
    if gasp <= t < gasp + .60:
        pf['mouth'] = 'v:O'                                                        # the small gasp
    m = T.mouth(w, t)
    if m:
        pf['mouth'] = 'v:O' if t < aw + .5 else 'v:U'
    hands = {s: ((0, LAP[s]), (took - .38, LAP[s]), (took, TAKE[s], 'out'), (took + .25, TAKE[s]), (took + .6, HAVE[s])) for s in 'LR'}
    ef = face(t, (0, dict(look=-.75)), (per - .1, dict(wide=.6, brow_up=.05, look=-.5, gaze_dy=.4)), (this + .1, dict(wide=1.0, brow_up=.06, corners=-.8, look=-.5, gaze_dy=.3)), (took + .4, dict(wide=1.0, brow_up=.06, corners=-1.0, look=-.75)))
    give = (P.gift('L'),) if per + .02 <= t < took else ()
    him = lambda g_: patriot(t, pf, hands, sag=max(0.0, sag), up=.02 * max(0.0, -sag), lean=-6 * max(0.0, -sag) * 4, nod=2.0 * max(0.0, sag) * (1 - smooth((t - this) / .3)) - 1.2 * smooth((t - gasp) / .1) * (1 - smooth((t - gasp - .6) / .4)),
                swing=1 - .9 * max(0.0, min(1.0, sag)), over=((P.gift('both'),) if t >= took else ()) + g_)
    q, sleeve = him(()), ()
    rise = keys(t, (boy - .36, 0.0), (boy - .14, 1.0, 'out'), (sure - .02, 1.0), (sure + .18, 0.0, 'in'))
    if boy - .34 < t < sure + .17:
        sleeve, glove = round_him(q, rise, pats)
        q = him(glove)
    s = giver(t, sf, hand, a if t < aw else b, give + sleeve, other=round_, nod=1.6 * keys(t, (per - .35, 0.0), (per + .05, 1.0), (this - .25, 1.0), (this + .1, 0.0)))
    return 'two', [s, q, elf(t, ef)]


def giver(t, f, hand, n, over, nod, other=((0, TUCKED),)):
    """Santa with something in his free hand (a thing drawn over the hand); other: his arm on the sitter's side."""
    _, br = life('santa', t)
    tl, nd = T.beat(n, t)
    m = T.mouth(n, t)
    if m:
        f = dict(f, mouth=m)
    return P.santa_sits(lean=-4 + .5 * br + .8 * nd + 3 * nod, nod=nod + nd, tilt=tl, arms={'L': (path(t, *hand), 'out'), **({'R': (path(t, *other), 'out')} if other[0][1] != path(t, *other) else {})}, over=over, **alive('santa', t, f))


# ------------------------------------------------------------------------------------------------ shots 10 and 11, on from shot 9: one take
# He lowers the balaclava, turns to Santa and stares, angrier and angrier; then it breaks into delight (note 26). No cut from shot 9 (note
# 28: "smoother transition, his poses aren't fluid between them"): it opens on shot 9's own last pose, his body square to us all through,
# and the camera closes in on them while it builds (`closing`). Shot 10's clock:
LOWERED, ROUND = .95, .60                       # the balaclava is down (his eyes are on Santa already); his head follows them round
SETS, DARKENS, BOILS = 1.45, 2.30, 3.15         # the three steps of the anger
BREAKS = 4.40                                   # it goes: a blank moment, then delight
CLOSES = (.30, 3.60)                            # the camera's slow push, over before he boils
FURY = (230, 130, 110)                          # his face at its worst
HELD = {'L': (-138, 218, 160), 'R': (138, 218, 160)}
HUG = {'L': (-15, 130, 118), 'R': (15, 130, 118)}


def closing(t):
    """The one camera of shots 9 to 11 at t on shot 10's clock: shot 9's framing gliding into the close one. Sets the view 'stare'."""
    v = P.desc()['views']
    a, b, c = v['waist']['camera'], dict(v['close']['camera'], lens=5600), v['stare']['camera']      # (a touch wider than "close": his body is square to us)
    u = max(0.0, min(1.0, (t - CLOSES[0]) / (CLOSES[1] - CLOSES[0])))
    u = u * u * u * (u * (6 * u - 15) + 10)
    c['lens'] = a['lens'] * (b['lens'] / a['lens']) ** u
    for k in ('up', 'horizon'):
        c[k] = a[k] + (b[k] - a[k]) * u
    AT['stare'] = AT['waist'] + (.112 - AT['waist']) * u
    return 'stare'


def gathered(u):
    """The open balaclava, its word to us, gathered up into the pack he hugs: u 0 to 1."""
    def draw(p, img, cam, j, yaw):
        import patriot_christmas_fabric as FA
        a, b = sorted((P._hand(j, 'L', yaw), P._hand(j, 'R', yaw)))
        pack = u > .72
        FA.cloth(p, img, cam, a, b, FA.OPEN + (FA.PACK - FA.OPEN) * u, FA.WIDE - 51 * u, turn=None if pack else (lambda v: math.pi), sway=.8 * math.sin(math.pi * u),
                 phase=5 * u, folded=pack, hands=lambda: FA.hands_over(p, j, yaw))
    return draw


def take(t):
    """The one take: t on shot 10's clock, running on through shot 11."""
    import patriot_christmas_fabric as FA
    n, cut = T.line('11'), dict(T.LENGTH)['10']
    lo, this, best, ev, e = (cut + v for v in (T.word(n, 'love'), T.word(n, 'this'), T.word(n, 'best'), T.word(n, 'ever'), T.ends(n)))
    q = t - cut                                                                  # the line's own clock
    boil = keys(t, (ROUND, 0.0), (SETS, .15), (DARKENS, .45), (BOILS + .5, 1.0), (BREAKS - .05, 1.0), (BREAKS + .15, 0.0))
    shake = 0.0 if t < BOILS + .3 or t > BREAKS else (1 if int(t * 12) % 2 else -1)                 # he is shaking with it
    # the hands: down, held there, the knuckles tightening; then swept up into a hug on "love"
    hug = keys(t, (lo - .34, 0.0), (lo + .06, 1.0, 'out'))
    sq = keys(t, (best - .05, 0.0), (best + .2, 1.0), (best + .6, .3), (ev + .1, 1.0), (e + .5, .5))
    down = smooth((t - .08) / (LOWERED - .08))
    last = FA.grip(FA.DUR)                                                       # where shot 9 leaves his hands
    hands = {}
    for s in 'LR':
        at = tuple(a + (b - a) * down for a, b in zip(last[s], HELD[s]))
        at = (at[0] * (1 - .10 * boil), at[1] - 10 * boil + 1.5 * shake, at[2])
        hands[s] = ((0, tuple(a + (b - a) * hug + d * sq for a, b, d in zip(at, HUG[s], (0, -12, -4)))),)
    LEFT = dict(sly=.65, squint=.45, frown=.05, gaze_dy=.15, look=-1.0, brow_up=0.0)              # shot 9's last face: suspicious, his eyes on Santa
    pf = face(t, (0, LEFT), (ROUND, dict(ON_SANTA, sly=.6, squint=.45, brow_up=.0, frown=.05)), (SETS, dict(ON_SANTA, sly=.5, squint=.5, brow_up=-.015, frown=.07)),
              (DARKENS, dict(ON_SANTA, sly=.5, squint=.7, brow_up=-.015, frown=.095)), (BOILS, dict(ON_SANTA, wide=.7, brow_up=-.012, frown=.118)),
              (BREAKS, dict(ON_SANTA, brow_up=.0, frown=.0, wide=.2)), (BREAKS + .20, dict(ON_SANTA, brow_up=.065, frown=-.05, wide=1.0)),       # blank, then a child on Christmas morning
              (lo - .2, dict(ON_SANTA, brow_up=.06, frown=-.08, wide=.7)),
              (this - .05, dict(brow_up=.06, frown=-.08, wide=.4, look=-.2, gaze_dy=.85)), (best - .1, dict(ON_SANTA, brow_up=.06, frown=-.09, wide=.6)), (e + .1, dict(ON_SANTA, brow_up=.055, frown=-.09, wide=.3)), over=.22)
    pf['blink'] = SETS - .12 < t < SETS or BREAKS <= t < BREAKS + .08 or e + .35 < t < e + .75       # one slow blink before it starts, one as it goes
    red = keys(t, (SETS, 0.0), (BOILS + .6, 1.0), (BREAKS, 1.0), (BREAKS + .3, 0.0))              # it comes up red in the slot, as Santa's will in shot 12
    pf['skin'] = tuple(round(a + (b - a) * red) for a, b in zip(P.C.who('patriot')[0]['skin'], FURY))
    if q > -.25:
        pf['tears'] = min(1.0, .2 + .8 * smooth((t - lo - .1) / 1.4))
    # Santa: white, staring back, leaning away as it comes; he cannot look away; then he dares to hope
    sf = face(t, (0, st('horrified', wide=1.0, look=-.15, gaze_dy=-.3)), (ROUND + .25, st('horrified', wide=.8)), (DARKENS + .1, st('horrified', brow_up=.045)), (BOILS + .1, st('horrified', wide=1.0, brow_up=.06, frown=-.12, mouth='v:E')),
              (BREAKS + .25, st('horrified', wide=.9, brow_up=(.06, .02))), (lo + .25, st('horrified', wide=.5, brow_up=(.06, .02), corners=-.8, lip_scale=.7)), (best, st('kind', skin=SKIN)), (ev + .1, st('polite')))
    sf['blink'] = DARKENS - .45 < t < DARKENS - .36 or q > .9 and life('santa', t)[0]
    away = keys(t, (ROUND, 0.0), (DARKENS, .45), (BOILS + .4, 1.0), (BREAKS + .2, 1.0), (best + .3, 0.0))
    gulp = keys(t, (BOILS + .55, 0.0), (BOILS + .68, 1.0), (BOILS + .9, 0.0))
    s = santa(t, sf, ((0, KNEE),), lean=-2.5 * (1 - smooth(t / .8)) - 3.0 * away, tilt=-4.5 * (1 - smooth(t / .8)) - 5.0 * away, nod=.8 * smooth((t - ev) / .4) + 1.2 * gulp - .6 * away)
    joy = keys(t, (BREAKS + .1, 0.0), (BREAKS + .32, 1.0, 'out'), (lo, .3))                                         # he sits up with it
    m = T.mouth(n, q)
    if m:
        pf['mouth'] = m
    elif BREAKS + .28 <= t < cut + T.LINES[n]['start0'] - .08:
        pf['mouth'] = 'v:O'                                                      # the breath before "I love it"
    tl, nd = T.beat(n, q, .8)
    p = patriot(t, pf, hands, pole='down', yaw=0, x=P.LAP_X - .045 * boil, up=.012 * joy, tilt=tl - 5.0 * boil + .5 * shake - 3.0 * smooth((t - lo) / .4),       # he leans his head at Santa
                nod=nd + 1.0 * boil - .9 * joy - .5 * hug, swing=1 - .95 * smooth((t - .3) / .4) + .95 * smooth((t - BREAKS) / .5),
                head_yaw=0 if t < ROUND else -45, over=(gathered(hug),))
    ef = face(t, (0, dict(wide=.8)), (BOILS, dict(wide=1.0, brow_up=.06)), (best, {}))
    return closing(t), [s, p, elf(t, ef, x=1.12)]


def s10(t):
    return take(t)


def s11(t):
    return take(dict(T.LENGTH)['10'] + t)


# ------------------------------------------------------------------------------------------------ shot 12
def close_in(t):
    """The one cut inside shot 12 (note 21, Sam's Y): after "little boy" the camera is close on Santa for the last line."""
    n = T.line('12')
    return t >= T.ends(n) + .2                                                  # he holds "boy": the cut waits for the end of it


def s12(t):
    n = T.line('12')
    last = T.line('12', k=1)
    ho = [T.word(n, 'ho', k) for k in range(3)]
    am, like, e = T.word(n, 'im'), T.word(n, 'like'), T.ends(n)              # "I'm glad"
    get = T.LINES[last]['start0']                                                  # "Now,"
    b = max(keys(t, (h - .04, 0.0), (h + .09, 1.0, 'out'), (h + .30, 0.0, 'in')) for h in ho)        # the belly laugh: each one bounces him
    cross = smooth((t - e - .36) / .3)                                         # the smile drops after "little boy"
    if t < e + .36:
        sf = face(t, (0, st('polite')), (ho[0] - .05, st('laugh')), (am, st('polite', squint=.5)))
    else:
        sf = face(t, (0, st('polite', squint=.5)), (e + .36, dict(HIM, corners=-1.0, frown=.03, brow_up=.02, lip_scale=.7, skin=SKIN)), (get - .20, st('cross')), over=.18)
    hand = ((0, OPEN), (ho[0] - .2, OPEN), (ho[0] + .05, (-96, 300, 175)), (am, (-96, 300, 175)), (am + .5, OPEN))   # a hand on his belly for the laugh
    tl, nd = T.beat(n if t < e + .2 else last, t)
    m = T.mouth(n, t) or T.mouth(last, t)
    if m:
        sf['mouth'] = m
    s = P.santa_sits(lean=-4 - 5 * b + 3.0 * cross + .8 * nd * (1 - cross), nod=-1.2 * b + nd * (1 - .6 * cross) + .5 * cross, tilt=tl * (1 - cross), sink=.012 * b, arms={'L': (path(t, *hand), 'out')},
                     **(sf if cross > 0 else alive('santa', t, sf)))
    pf = face(t, (0, dict(brow_up=.055, frown=-.06, tears=.8, blink=True)), (am - .1, dict(ON_SANTA, brow_up=.055, frown=-.05, wide=.5)), (like, dict(ON_SANTA, brow_up=.05, frown=-.03, smile=.8, squint=.35)),
              (e + .7, dict(brow_up=.05, frown=-.03, smile=.8, blink=True)), (get + .55, dict(ON_SANTA, brow_up=.055, frown=-.05, wide=.4)))      # blissful, then gazing at him: none of it has gone in
    hug = {k: ((0, (x, 230, 120)),) for k, x in (('L', -15), ('R', 15))}
    up = .055 * b
    rock = 3.0 * smooth((t - am) / .5)
    p = patriot(t, pf, hug, up=up, lean=-2 * b, nod=.8 * b, tilt=rock * math.sin(2 * math.pi * .45 * t), over=(P.fabric('folded', wide=150),), head_yaw=-45)
    br = am + .15                                                                 # she breathes out for the first time
    sigh = keys(t, (br, 0.0), (br + .35, -.6), (br + 1.1, 1.0), (br + 1.7, .5))
    ef = face(t, (0, dict(wide=.9, brow_up=.055, corners=-.8, look=-.7)), (br, dict(wide=.5, brow_up=.06, look=-.4, mouth='v:O')), (br + .45, dict(blink=True, brow_up=.035, mouth='v:U')), (br + 1.2, dict(corners=-.45, frown=-.03, brow_up=.045, wide=.35, look=-.7)),
              (get + .15, dict(wide=.8, brow_up=.06, corners=-.2, look=-.8)))
    sp, j = P.C.who('elf')
    P.arm(j, 'L', (-14, 330 + 8 * sigh, 74), 'out'), P.arm(j, 'R', (14, 330 + 8 * sigh, 74), 'out')
    j['bob'] = 7 * max(0.0, sigh)
    j['nod'] = 1.0 * max(0.0, sigh) * (1 - smooth((t - get) / .2))
    she = P.stand('elf', .98, 5.95, -20.0, P.STAGE, j, **alive('elf', t, ef))
    return 'cross' if close_in(t) else 'wide', [s, p, she], dict(sink=.012 * b, rock=.8 * b)


SHOT = {'3': s3, '4': s4, '5': s5, '6': s6, '7': s7, '10': s10, '11': s11, '12': s12}


def picture(shot, t):
    if shot == '2':
        sink, rock = L.give(t)
        return P.frame(P.push(L.on_one(t)), s2(t), at=L.cam_at(t), rock=rock, sink=sink)
    view, who, *more = SHOT[shot](t)
    return P.frame(view, who, at=AT[view], **(more[0] if more else {}))


AT = {'wide': 0.0, 'two': .24, 'close': .075, 'waist': .10, 'stare': .10, 'cross': -.01}      # each locked camera's own place (story/patriot-christmas-places.txt)

if __name__ == '__main__':
    from PIL import Image, ImageDraw
    from multiprocessing import Pool
    # python3 source/patriot_christmas_talk.py OUT.jpg SHOT T [T ...] | OUT.jpg SHOT:T [SHOT:T ...]
    ask = [tuple(a.split(':')) for a in sys.argv[2:]] if ':' in sys.argv[2] else [(sys.argv[2], a) for a in sys.argv[3:]]
    with Pool(4) as pool:
        ims = pool.starmap(picture, [(s, float(t)) for s, t in ask], 1)
    w, h = 360, 640
    c = min(6, len(ims))
    S = Image.new('RGB', (c * w, -(-len(ims) // c) * h))
    d = ImageDraw.Draw(S)
    for i, ((s, t), im) in enumerate(zip(ask, ims)):
        S.paste(im.resize((w, h), Image.LANCZOS), (i % c * w, i // c * h))
        d.text((i % c * w + 6, i // c * h + 6), f'{s}: {t}', fill=(255, 0, 0))
    S.save(sys.argv[1], quality=90)
