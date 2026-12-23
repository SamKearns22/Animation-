#!/usr/bin/env python3
"""MAP  The Patriot 5 (Sam, 27 Nov: "run The Patriot character through our new drawing style"): the Patriot on the
house head (facehouse: the measured head, house eyes and brows, the turned views) under the house balaclava
(facehouse_d), on the people kit's body, in The Patriots' own clothes (patriots3_cast: the black jacket with grey
sleeves, stand collar, zip and ribbed hem, the belly, the PP and doodle badges, the poppy, olive combat trousers with
cargo pockets, black boots). No photos: he is fictional and masked; his face under the knit is the average face pushed
thick-set (references/faces/patriot/pick, made by hand).

  patriot(mood) ..... his person (sp) and pose (j), ready for views.person; mood: MOODS key
  draw(img, cam, x, y, s, sp, j, yaw) .. one drawing of him
  sheet(OUT) ........ every view full length on one floor at 1.78 m, beside a 1.75 m person, the five turns of his
                      head large, his moods large (python3 source/patriots5_cast.py sheet OUT.jpg)
  crew(i, disguised) the seven more men (CREW: Nick and six), plain or in brief row 17's disguise (DISGUISE,
                      source/disguise.py); grey_man() the grey test man; patriot_disguised(mood)
  cast_sheets(OUT_DIR) the cast sheet (cast chat 4, 28 Nov): sheet 1 Danny (front, side, back; slumped on the cot,
                      at the window bars from outside, the side and behind; his head turned beside his photo), the two
                      officers, the boat beside the Patriot; sheet 2 the eight men plain and disguised, front, side,
                      back, true heights (python3 source/patriots5_cast.py cast OUT_DIR)
  danny_sill(sp) .... his palms on the window's inner sill (shots 5, 6: the bars are out of reach in the plan)
  tables: LINES, MOODS, CREW, FACES (each man's eyes, brows and age: Sam, 28 Nov), DISGUISE, COT, SAD
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from PIL import Image, ImageDraw, ImageFont   # noqa: E402
from ink import INK                            # noqa: E402
import facehouse as F                         # noqa: E402
import patriots3_cast as P3                   # noqa: E402  (his clothes; it also hangs the badges and cargo pockets)
import people_parts as PP                     # noqa: E402

# Note 46 (Sam, 29 Nov): "the eyes of P and some of the other members of his crew are too big ... doll-like, a bit
# chibi. Doesn't match DT or the guards." Side by side at one size (heads drawn at 1.6), his eyes were 1.6x Danny's
# width (eye_scale 1.2 on the house head; Danny's measured head draws smaller eyes at the same 1.2) and the crew's up
# to 2x (1.2 x each man's own 0.95-1.3). Now Danny's width; the earlier Patriot films' dark pupils (patriots4_cast
# patriot_eyes: white almond, small black pupil), not pale blue irises. Checked by kittest crew_eyes_match_danny.
EYE = 0.75
LINES = dict(hair='bald', outfit=('jumper', P3.JACKET), height=1.78, dome=-0.33, dome_wide=0.42, head=False,
             balaclava=True, eye_scale=EYE, liner=2.4, iris_c=INK, iris_r=0.4, pupil_r=0.4)
# Note 51 (Sam, 30 Nov, animatic 9; note 49 given twice): "the wide-eye acting ... prevalent in Patriots 3, none of it
# was implemented. The Patriot's eyes are dead and inexpressive". Why 49's fix failed: the house eye's dark iris was cut
# to the opening at 0.95 of its height, so no white ever showed above or below it and the eye read lidded whatever
# its opening. Patriots 3's eye (21.5-26.3 s): a white eye with a small black dot, white all round, the dot darting to
# the corners. Now the same: a dot (iris_r = pupil_r 0.36, ink), a lighter upper line (2.4, was 3.0). Checked on the
# drawn picture by patriots5_eyecheck.py (white above and below the dot; the dot reaching the corners).
BODY = dict(sleeve=P3.SLEEVE, trousers=P3.COMBAT, shoe=(22, 20, 22), shoulders=168, bottom=500, patches=True,
            belly=True, cargo=True, neck_c=F.BALA, neck_w=1.2, figure='stout', name='Patriot',
            collar='band')   # the stand collar a band in the jacket's black, every view (note 4)
MOODS = {   # the house moods (the old sheet's rest, talking, cross, scared), in the house face's own keys
    'rest': dict(),
    'talking': dict(mouth='v:AI'),
    'cross': dict(frown=0.03, brow_up=-0.01, lid4=0.3),
    'scared': dict(brow_up=0.05, lid4=0.0, look=0.0),
    'stare': dict(brow_up=0.035, lid4=0.0),
}


def patriot(mood='rest'):
    import views as V
    sp = F.person('patriot', 'detail', **dict(LINES))
    sp.update(BODY)
    sp.update(MOODS[mood])
    j = V.standing(sp)
    j['body_props'] = [P3.patriot_jacket] + j.get('body_props', [])
    j['_dressed'] = True
    return sp, j


# The seven more Patriot Platform men (cast chat 4, 28 Nov; brief row 7: eight in the tower, one is Nick): the house
# head under the balaclava (only eyes and brows show, so each man's eyes, brows and the skin round them differ), the
# Patriot's jacket cut in each man's own dark shade, varied heights and builds, so eight read as eight at phone size.
CREW = [   # name, height, build (figure, shoulders), jacket, sleeve, trousers, eyes, brows, skin round the eyes, eye size
    # Sam, 28 Nov: "Give them all the black outfit used in the protests" (references/patriots5/dover: black hoodies and
    # jackets, black joggers, black trainers, faces covered): every man in near-black, each a slightly different black
    # so they still read as eight; all white British men (Sam, 28 Nov), so the skin round the eyes stays fair.
    dict(name='Nick', height=1.86, figure=None, shoulders=158, jacket=(30, 31, 36), sleeve=(30, 31, 36),
         trousers=(24, 24, 28), iris=(70, 110, 150), brow=(150, 110, 70), skin=(244, 206, 186), eye=1.15),
    dict(name='Gaz', height=1.70, figure='stout', shoulders=176, jacket=(22, 22, 24), sleeve=(22, 22, 24),
         trousers=(30, 30, 34), iris=(70, 50, 36), brow=(40, 30, 26), skin=(236, 190, 160), eye=1.05),
    dict(name='Kev', height=1.80, figure=None, shoulders=150, jacket=(26, 26, 30), sleeve=(40, 40, 46),
         trousers=(22, 22, 26), iris=(90, 120, 90), brow=(196, 160, 110), skin=(250, 214, 198), eye=1.3),
    dict(name='Wayne', height=1.66, figure=None, shoulders=146, jacket=(36, 36, 40), sleeve=(36, 36, 40),
         trousers=(26, 26, 30), iris=(60, 44, 34), brow=(60, 44, 34), skin=(238, 196, 172), eye=1.0),
    dict(name='Dean', height=1.92, figure='stout', shoulders=184, jacket=(18, 18, 20), sleeve=(18, 18, 20),
         trousers=(32, 32, 36), iris=(80, 100, 130), brow=(120, 84, 56), skin=(240, 196, 176), eye=1.1),
    dict(name='Lee', height=1.75, figure=None, shoulders=162, jacket=(32, 30, 32), sleeve=(32, 30, 32),
         trousers=(20, 20, 24), iris=(56, 40, 30), brow=(30, 24, 22), skin=(242, 202, 180), eye=1.2),
    dict(name='Darren', height=1.73, figure='stout', shoulders=170, jacket=(28, 28, 34), sleeve=(28, 28, 34),
         trousers=(24, 24, 28), iris=(110, 130, 150), brow=(176, 120, 84), skin=(248, 210, 192), eye=0.95),
]
# Sam, 28 Nov (chat 11): "Please could you vary the eyes and eyebrows on the characters so that they could be
# different people and ages". Under the balaclavas only the eyes and brows show, so each man's age and character is
# carried there: brow thickness, arch, taper and angle, the eye's opening, tilt and size, a heavier lid, greying
# brows and the age lines round the eyes (crow's feet, bags). FACES: per man, his age (years), the face options
# (facehouse.person keywords) and measures set outright (the face's eye and brow measures). trait: his personality
# (Sam's Y, 28 Nov: they will come up in later films; it drives his own moves in the tower and the boat).
FACES = {
    'Nick':   dict(trait='long-suffering', age=34, face=dict(brow_thick=0.04, lid=0.2, age_boost=0.6),
                   meas=dict(eye_open=0.26, brow_slope=0.0)),                      # level, thin brows; calm, narrow
    'Gaz':    dict(trait='brash and boisterous', age=52, face=dict(brow_thick=0.07, lid=0.26, age_boost=2.0,
                                     age=dict(depth={}, strength=dict(crows_feet=0.9, eye_bags=0.9))),
                   meas=dict(brow_slope=-11.0, eye_open=0.27)),                    # heavy, bushy, sloping; lined
    'Kev':    dict(trait='over-eager, the keen kid', age=19, face=dict(brow_thick=0.03, brow_arch=0.04, brow_taper=0.5, age_boost=0.0),
                   meas=dict(eye_open=0.34)),                                      # thin arched brows, wide young eyes (note 46: not saucers)
    'Wayne':  dict(trait='sneering and mean', age=44, face=dict(brow_thick=0.07, age_boost=1.0, brow_up=-0.012,
                                     age=dict(depth={}, strength=dict(eye_bags=0.8, crows_feet=0.6))),
                   meas=dict(brow_slope=8.0, eye_size=0.165, eye_open=0.27)),      # low straight scowl, small eyes
    'Dean':   dict(trait='physically the weakest, knackered', age=63, face=dict(brow_thick=0.075, lid=0.4, age_boost=2.3, brow_c=(176, 172, 166),
                                     age=dict(depth={}, strength=dict(crows_feet=1.0, eye_bags=1.0))),
                   meas=dict(eye_tilt=-6.0, eye_open=0.22)),                       # grey bushy brows, drooping lids
    'Lee':    dict(trait='jumpy, always checking for officers', age=31, face=dict(brow_thick=0.05, brow_arch=0.035, brow_taper=0.75, age_boost=0.4),
                   meas=dict(eye_tilt=7.0, brow_slope=-2.0)),                      # sharp peaked brows, almond eyes
    'Darren': dict(trait='dim, a beat behind everyone', age=26, face=dict(brow_thick=0.026, brow_taper=0.5, age_boost=0.0),
                   meas=dict(eye_open=0.33, eyes_apart=1.4)),                      # sparse ginger brows, round eyes
}
HOOD = (34, 34, 38)          # their hoods black too (the protest photos: black hoods up over the face coverings)
# Brief row 17 (Sam's words, the news photos): the disguise each wears in shot 8. At least two in niqabs; white caps
# on some; prayer beads in one hand; orange life jackets on all. Sam, 28 Nov: "remove the scarf. Keep life jacket"
# (the red-and-white blanket round the shoulders is gone from everyone).
DISGUISE = {'Patriot': dict(kufi=True, beads='R'),
            'Nick': dict(niqab=True),
            'Gaz': dict(kufi=True, puffer=True, hood=HOOD),
            'Kev': dict(niqab=True, puffer=True),
            'Wayne': dict(kufi=True, beads='R', hood=HOOD),
            'Dean': dict(hood=HOOD, puffer=True),
            'Lee': dict(kufi=True, beads='L'),
            'Darren': dict(hood=HOOD, puffer=True)}


def _jacket_in(col):
    """The Patriot's jacket drawn in another man's shade (patriots3_cast reads its colour from JACKET)."""
    def draw(p, view, sp):
        old = P3.JACKET
        P3.JACKET = col
        try:
            P3.patriot_jacket(p, view, sp)
        finally:
            P3.JACKET = old
    return draw


def crew(i, disguised=False, kit=None):
    """Crew man i (0-6: CREW) as (sp, j); disguised: brief row 17's kit over his outfit (DISGUISE)."""
    import views as V
    c = CREW[i]
    fc = FACES.get(c['name'], {})
    sp = F.person('patriot', 'detail', **dict(dict(LINES, height=c['height'], eye_scale=EYE * (1 + 0.4 * (c['eye'] - 1)),
                                                      iris_c=c['iris'], brow_c=c['brow'], liner=3.0,   # the crew's eyes as before note 51
                                                      iris_r=0.95, pupil_r=0.42), **fc.get('face', {})))
    sp['kit_house']['meas'] = dict(sp['kit_house']['meas'], **fc.get('meas', {}))   # his own eye and brow shape
    sp.update(BODY)
    sp.update(name=c['name'], cast=c['name'], jacket=c['jacket'],   # cast: the checks' name for him (who stays 'patriot': his head kit)
              sleeve=c['sleeve'], trousers=c['trousers'], skin=c['skin'],
              shoulders=c['shoulders'], patches=i % 2 == 0)
    if c['figure']:
        sp['figure'] = c['figure']
    else:
        sp.pop('figure', None)
        sp['belly'] = False
    P3.HEIGHTS[c['name']] = c['height']               # his own height (scale_for reads it by name)
    j = V.standing(sp)
    j['body_props'] = [_jacket_in(c['jacket'])] + j.get('body_props', [])
    j['_dressed'] = True
    if disguised:
        import disguise
        sp, j = disguise.dress(sp, j, kit if kit is not None else DISGUISE[c['name']])
    return sp, j


def grey_man():
    """A plain grey test man under the house balaclava (rule 89: people in tests are the crowd pack or grey)."""
    import views as V
    sp = F.person('patriot', 'detail', **dict(LINES))
    sp.update(BODY)
    grey = (150, 150, 156)
    sp.update(name='grey', jacket=grey, sleeve=grey, trousers=(120, 120, 126), patches=False, belly=False)
    sp.pop('figure', None)
    j = V.standing(sp)
    j['_dressed'] = True
    return sp, j


# The tower's sway as the window sees it (chat 9; brief rows 8 and 11): the Patriot is the top of the tower, so at the
# window he moves exactly as shot 4's top man does (shoulder_tower.sway: the column pivots about the base's feet, each
# tier a little later and further). Tier heights from the lesson: base shoulders 1.45 m, 0.6 m a tier. Side-on in
# shot 4 that sway is towards and away from the wall, so from inside he nears and leaves the bars; a small sideways
# wobble too (a real stack wobbles both ways; side-on at 6 m it is too small to see, so the shots agree).
NEAR_PAST_BARS = 0.1         # his neck at the sway's near end (m past the bars): chat 8's place, his face at the bars
#                              (between two of them); the sway only ever carries him back from there, never through
WOBBLE = (0.03, 3.1)         # the sideways wobble at the top: metres either way, seconds a cycle


_TOP = []


def top_sway(t, n=8):
    """The top man's movement at time t (m): (towards the wall +, sideways +). Chat 13: shot 4's own tower
    (patriots5_tower: Dean's knees drive an irregular sway, each man his own moves, the Patriot's seat shift on
    "arse"), followed at his face, so the window shots (3, 5, 6) move exactly as shot 4 does."""
    import patriots5_tower as PT
    if not _TOP:
        _TOP.append(PT.tower(PT.REF_PPM * 1.78 * 0.84 / 928.0, (400.0, 1834.0)))
    fr = _TOP[0].frames(t % PT.SECS)
    toward = (fr[-1].W(PT.FACE_LOCAL)[0] - 400.0) / PT.REF_PPM
    return toward, WOBBLE[0] * math.sin(2 * math.pi * t / WOBBLE[1] + 0.8)


def window_depth(t, bars=4.5):     # note 28: the wall 0.3 m thick (was 0.45)
    """The Patriot's plan depth at the window at time t: the near end of the sway puts his neck NEAR_PAST_BARS past
    the bars (his face at them); every other moment is further back by the sway."""
    import patriots5_tower as PT
    near = max(top_sway(k / 50.0)[0] for k in range(int(PT.SECS * 50)))
    return bars + NEAR_PAST_BARS + (near - top_sway(t)[0])


# Brief row 12 (shot 6, "He is exaggerating with his hands"): talking hands up in the window's opening, beside his face
# (his body is below the sill, out of sight), behind the bars (never past them: z under 60, the bars 0.15 m out). Each
# gesture is held, then moved to the next over GESTURE_MOVE s, eased; the beats are laid on Sam's recorded line later.
GESTURES = {   # (left hand, right hand) targets, torso frame (x across, y down from the neck, z forward); shape
    # chat 11 (shot 6's open note: the hands read small and half-hidden): the window shows only his head (his chin at
    # the sill, the opening barely wider than him), so every gesture happens IN FRONT of his face, where the pale hands
    # read on the black balaclava: up above the chin, inside the head's width (views RAISED_OVER then draws them over
    # the head), z 40-55 (in front of his face, behind the bars). A hand not gesturing drops below the sill (out of
    # sight, holding the man under him). Bigger moves: the chop travels from over his head to his chin.
    'open':  (((-78, -118, 48), 'palm'), ((78, -118, 48), 'palm')),      # "we've got a plan": both palms out, wide
    'point': (((-60, 40, 30), 'fist'), ((25, -150, 55), 'point')),       # "boss": a finger at Danny, the other down
    'chop':  (((-60, 40, 30), 'fist'), ((30, -265, 45), 'palm')),        # "infiltration": a hand up over his head ...
    'chop2': (((-60, 40, 30), 'fist'), ((20, -105, 55), 'palm')),        # ... chopping down to his chin
    'wide':  (((-82, -175, 45), 'palm'), ((82, -175, 45), 'palm')),      # "completely invisible": spread by his eyes
    'hush':  (((-60, 40, 30), 'fist'), ((0, -112, 55), 'point')),        # "British authorities": a finger to the mask
    'temple': (((-60, 40, 30), 'fist'), ((70, -205, 40), 'point')),      # "watching your videos": a tap at his temple
}
GESTURE_ORDER = ['open', 'point', 'chop', 'chop2', 'wide', 'hush']
GESTURE_HOLD, GESTURE_MOVE = 0.9, 0.3
ARC_OUT, ARC_FWD = 28.0, 12.0    # a moving hand's arc at mid-move: out to his side, forward (torso units)


def gesture_at(t, order=None, beats=None):
    """(name before, name after, 0..1 eased) at time t through the gesture list; beats [(time, name)] (chat 15):
    each gesture lands at its own time (on its word), moving there over the GESTURE_MOVE s before it."""
    if beats:
        k = max([i for i, (a, _) in enumerate(beats) if a <= t] or [0])
        if k + 1 >= len(beats):
            return beats[k][1], beats[k][1], 0.0
        a1 = beats[k + 1][0]
        u = max(0.0, min(1.0, (t - (a1 - GESTURE_MOVE)) / GESTURE_MOVE))
        return beats[k][1], beats[k + 1][1], u * u * (3 - 2 * u)
    order = order or GESTURE_ORDER
    step = GESTURE_HOLD + GESTURE_MOVE
    k = int(t // step)
    u = max(0.0, (t - k * step - GESTURE_HOLD) / GESTURE_MOVE)
    a, b = order[k % len(order)], order[(k + 1) % len(order)]
    return a, b, u * u * (3 - 2 * u)


def patriot_talk(t, mood='talking', order=None, beats=None, free=None, narrow=1.0, bump=(0.0, 0.0, 0.0)):
    """The Patriot at the window, talking with his hands at time t (shot 6; the same in 3 and 5 if they need it).
    free='L' or 'R' (note 19): only that hand talks (a left one takes each gesture's right-hand move, mirrored); the
    other is left to the caller (a fist on a bar). narrow: the talking hand's distance across from his middle scaled,
    to keep it in front of his face inside a narrow window."""
    import views as V
    sp, j = patriot(mood)
    a, b, u = gesture_at(t, order, beats)

    def pair(name):
        g = GESTURES[name]
        (p, sh) = g[1]
        r = ((p[0] * narrow, p[1], p[2]), sh)
        if free == 'L':
            return (((-r[0][0], p[1], p[2]), sh), g[1])
        return (g[0], r) if free == 'R' else g
    for k, sd in enumerate(('L', 'R')):
        if free and sd != free:
            continue
        (pa, sa), (pb, sb) = pair(a)[k], pair(b)[k]
        tgt = tuple(pa[i] + (pb[i] - pa[i]) * u for i in range(3))
        if a != b and math.dist(pa, pb) > 60:   # chat 17 (pre-flight, 21.46 s: the straight line from 'open' down to the fist
            arc = math.sin(math.pi * u)   # folded his elbow across his chest): a hand travels on an arc out to his
            tgt = (tgt[0] + (-1 if sd == 'L' else 1) * ARC_OUT * arc, tgt[1], tgt[2] + ARC_FWD * arc)   # side
        tgt = (tgt[0] + (-1 if sd == 'L' else 1) * bump[0], tgt[1] + bump[1], tgt[2] + bump[2])   # the word's beat
        shape = sa if u < 0.5 else sb
        # elbows out: hands inside his shoulders' width (the rig's check: an elbow never folds across the chest)
        V.arm_to(j, sd, tgt, 'out', shape)
    return sp, j


def patriot_disguised(mood='rest', kit=None):
    import disguise
    sp, j = patriot(mood)
    return disguise.dress(sp, j, kit if kit is not None else DISGUISE['Patriot'])


_READY = []


# Note 49 (Sam, 30 Nov, animatic 8): "his neutral eyes here are too closed and need to be open a little bit more. He
# should only squint to that level if he's expressing hatred or distaste, like when he fires the machine gun in
# Patriots 3. He emphasises lines by moving his hands and widening his eyes ... you made them really wide and really
# weird. Find the middle ground." One rule for every drawing of him (the head itself applies it, so no shot can
# forget): the upper lid never comes down unless the film marks hatred (sp['hate']); his resting eyes a touch open
# (EYE_REST); a stare no wider than EYE_MID (the saucer 1.0 is gone). Checked by kittest patriot_eyes_open.
EYE_REST, EYE_REST_LID = 0.0, 0.18   # his calm eye: no lift, the lid just resting (Patriot Christmas, Sam, 23 Dec: "his default
#   eyes seem a bit too wide and shocked, keep those moments for his comical expressiveness"; the lift was 0.5, from note 51:
#   all white round the dot is what reads as shock). Any stress (sp['wide'] from 0.25) lifts the lid clear again.
EYE_MID = 1.0           # the widest he goes, on stressed words and surprise (x1.55; with the small dot it reads wide,
#                         not the old saucer: note 51, was 0.55)
EYE_LOOK = 1.6          # his sideways look reaches the eye's corners as in Patriots 3 (the house moves it 0.38 of the
#                         half width; the dot is cut to the opening)
EYE_HATE_LID = 0.45     # the squint, for hatred or distaste only
EYE_SLY_LID = 0.3       # Sam, 30 Nov: "a conspiratorial eye narrowing on 'plan' sounds good": sp['sly'] (0..1, eased)


def patriot_eyes(sp):
    """The Patriot's eye opening by note 49's rule (a new sp; others' unchanged)."""
    if sp.get('name') != 'Patriot':
        return sp
    sp = dict(sp)
    if sp.get('hate'):
        sp['lid4'], sp['wide'] = max(sp.get('lid4', 0.0), EYE_HATE_LID), 0.0
        return sp
    sp['look'] = float(sp.get('look', 0.0) or 0.0) * EYE_LOOK
    sly = max(0.0, min(1.0, float(sp.get('sly', 0.0))))
    k = max(0.0, min(1.0, float(sp.get('wide', 0.0) or 0.0)))     # note 51: the film's 'wide' is HOW MUCH he stresses
    sp['lid4'] = max(EYE_SLY_LID * sly, EYE_REST_LID * (1 - min(1.0, k / 0.25)))   # calm: the lid rests; stressed: clear
    sp['wide'] = (EYE_REST + (EYE_MID - EYE_REST) * k) * (1 - sly)  # (0 at rest .. 1 his widest), never below rest
    return sp


def _patriot_head(img, p, sp, t, hx, hy):
    return F.house_head(img, p, patriot_eyes(sp), t, hx, hy)


def install():
    if _READY:
        return
    from satire_style import install_circle_hands
    install_circle_hands(PP.B)
    TC = F.install()
    F.install_turned()
    TC.HEADS['patriot'] = _patriot_head
    turned = PP.V.TURNED_HEADS['kit_house']        # acting learning chat 6: note 49's rule on his TURNED head too

    def turned_head(img, p, sp, *a, **k):          # (before, only the front applied it: turned, his eyes went back
        return turned(img, p, patriot_eyes(sp), *a, **k)   # to lidded and never widened)
    PP.V.TURNED_HEADS['kit_house'] = turned_head
    _READY.append(TC)


def draw(img, cam, x, y, s, sp, j, yaw=0):
    install()
    P3.FROM_BEHIND[0] = yaw in (135, 180)
    return PP.V.person(img, cam, x, y, P3.scale_for(sp, s), dict(sp, full=True, pose='custom'), 0.0, yaw, j)


def sheet(out):
    import body as B
    install()
    B.SS = 1
    W, H = 2900, 2500
    img = Image.new('RGBA', (W, H), (232, 228, 222, 255))
    d = ImageDraw.Draw(img)
    big = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), 40)
    small = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), 26)
    d.text((30, 16), 'THE PATRIOT 5: the Patriot in the new house style', font=big, fill=(30, 30, 30))
    floor = 1380
    views = [(0, 'front'), (45, 'three-quarter'), (90, 'side'), (135, '3/4 back'), (180, 'back')]
    for i, (yaw, name) in enumerate(views):
        sp, j = patriot()
        x = 230 + i * 440
        cam = B.Cam(1.0, 0, 0)
        tile = Image.new('RGBA', (1080, 2600), (0, 0, 0, 0))
        draw(tile, B.Cam(1.0, 540, 960), 540, 1500, 0.62, sp, j, yaw)
        bb = tile.getbbox()
        part = tile.crop(bb)
        img.alpha_composite(part, (x - part.width // 2, floor - part.height))
        d.text((x - 60, floor + 14), name, font=small, fill=(30, 30, 30))
    # a 1.75 m person beside him (grey): his height against it
    tile = Image.new('RGBA', (1080, 2600), (0, 0, 0, 0))
    sp, j = patriot()
    draw(tile, B.Cam(1.0, 540, 960), 540, 1500, 0.62, sp, j, 0)
    bb = tile.getbbox()
    h175 = int((bb[3] - bb[1]) * 1.75 / 1.78)
    x = 230 + 5 * 440
    d.rounded_rectangle([x - 60, floor - h175 + 110, x + 60, floor], 26, fill=(150, 150, 160))
    d.ellipse([x - 45, floor - h175, x + 45, floor - h175 + 100], fill=(150, 150, 160))
    d.text((x - 110, floor + 14), 'Patriot 1.78 m', font=small, fill=(30, 30, 30))
    # the head turned, large; then his moods, large
    T = 420
    for row, items in enumerate(([(n, yaw, 'rest') for yaw, n in views],
                                 [(m, 0, m) for m in MOODS])):
        y = 1490 + row * (T + 70)
        for k, (label, yaw, mood) in enumerate(items):
            sp, j = patriot(mood)
            tile = Image.new('RGBA', (1080, 1920), (255, 255, 255, 255))
            draw(tile, B.Cam(1.0, 540, 960), 540, 900, 1.6, sp, j, yaw)
            crop = tile.crop((150, 230, 930, 1010)).convert('RGBA').resize((T, T))
            img.alpha_composite(crop, (60 + k * (T + 120), y))
            d.text((60 + k * (T + 120), y + T + 8), label, font=small, fill=(30, 30, 30))
    a = img.convert('RGB')                        # the empty band over the figures taken out
    top = min(r for r in range(70, floor) if any(px != (232, 228, 222) for px in a.crop((0, r, W, r + 1)).getdata())) - 30
    a = Image.fromarray(__import__('numpy').vstack([__import__('numpy').asarray(a)[:70], __import__('numpy').asarray(a)[top:]]))
    a.save(out, quality=88)
    return out


# ---------------------------------------------------------------------------------------------- the cast sheets
COT = dict(h=230, front=120, rear=-260, width=200, col=(96, 98, 104), top=(150, 156, 168))   # the cell's cot (a seat)
SAD = dict(brow_up=0.012, frown=-0.05, lid4=0.55, smile=-0.8)    # Danny downcast (shot 1: sighing deeply)
BARS = (60, 62, 70)


def danny_slumped(sp):
    """Shot 1: on the cot's edge, leaning forward, hands in his lap, head dropped."""
    import sitting as ST
    seat = ST.Seat('stool', **COT)
    spec = ST.spec_upright(sp, seat, hands='lap')
    spec['lean'] = 16.0
    j = ST.realize(sp, seat, spec)
    j['head_dy'] = j.get('head_dy', 0) + 14
    return j


def danny_window(sp):
    """Shots 2, 5, 6: standing on the bunk, a fist round a bar of the grate either side of his face."""
    import views as V
    j = V.standing(sp)
    for sd, sg in (('L', -1), ('R', 1)):
        V.arm_to(j, sd, (sg * 82.0, -150.0, 130.0), 'down', 'fist')
    j['head_dy'] = -6
    return j


def danny_sill(sp):
    """Shots 5 and 6 (chat 8): up on the cot on his toes, both palms flat on the window's inner sill (the cell plan:
    the sill 2.05 m up at the wall's room face, 0.2 m in front of his face; the bars 0.45 m further out, out of his
    reach, so danny_window's fists round the bars cannot happen in this wall)."""
    import views as V
    j = V.standing(sp)
    for sd, sg in (('L', -1), ('R', 1)):
        V.arm_to(j, sd, (sg * 100.0, -30.0, 150.0), 'down', 'palm')
    j['head_dy'] = -6
    return j


def _grate(p, x, y, s, view, front):
    """The cell window's bars at his fists (body frame: fists at +-82 across, 150 up, 130 forward)."""
    if view == 'side':                  # the cell wall, cut through: brick above and below the window's opening, the
        wx = x + 136 * s                # bars in it where his fists hold them
        brick = (150, 96, 74)
        for y0, y1 in ((y - 400 * s, y - 250 * s), (y - 40 * s, y + 300 * s)):
            p.poly([(wx, y0), (wx + 150 * s, y0), (wx + 150 * s, y1), (wx, y1)], brick, INK, 2.4)
            for yy in np.arange(y0 + 34 * s, y1, 34 * s):
                p.line([(wx, yy), (wx + 150 * s, yy)], (120, 74, 56), 1.4)
        p.poly([(wx, y - 250 * s), (wx + 12 * s, y - 250 * s), (wx + 12 * s, y - 40 * s), (wx, y - 40 * s)], BARS, INK, 1.8)
        return
    top, bot = y - 270 * s, y - 30 * s
    hw = 150 if front else 230
    if not front:                       # from behind: the moonlit window beyond him (wider than his head), its bars
        p.poly([(x - hw * s, top), (x + hw * s, top), (x + hw * s, bot), (x - hw * s, bot)], (40, 52, 84), INK, 3)
    for bx in ((-82, -28, 28, 82) if front else (-190, -136, -82, 82, 136, 190)):
        p.poly([(x + (bx - 6) * s, top), (x + (bx + 6) * s, top), (x + (bx + 6) * s, bot), (x + (bx - 6) * s, bot)],
               BARS, INK, 1.8)
    for by in (top, bot):
        p.poly([(x - hw * s, by - 6 * s), (x + hw * s, by - 6 * s), (x + hw * s, by + 6 * s), (x - hw * s, by + 6 * s)],
               BARS, INK, 1.8)


def _crop(tile, bg):
    import numpy as np
    a = np.asarray(tile.convert('RGB')).astype(int)
    m = (np.abs(a - np.array(bg)).sum(2) > 12)
    ys, xs = np.nonzero(m)
    return tile.crop((xs.min() - 6, ys.min() - 6, xs.max() + 7, ys.max() + 7))


def _carry(sp, j):
    """The man as the boat and the tower take him: his clothes and kit ride in sp['_dress'] (they rebuild his pose)."""
    sp = dict(sp)
    sp['_dress'] = {k: j[k] for k in ('body_props', 'head_props', 'props', '_dressed') if k in j}
    return sp


def boat_men():
    """Shot 8's eight in the boat (Sam, 28 Nov: "Include The Patriot in the boat, at the front"), disguised: the near
    row first (left to right), the far row after. The far row stands half a place ahead, so its last place is the
    very front of the boat (the boat walks left to right): the Patriot's, with Wayne (the shortest) in front of him in
    the near row so his head and badges show. The tall men stand in the far row, their heads over the near row.
    Chat 13b: Kev (over-eager) stands beside the Patriot and Dean (knackered) at the back, so Kev's eager nod on
    "Akbar" is in shot 10's closer frame."""
    order = BOAT_ORDER

    def kit(name, near):
        # beads only in a hand we see: the near row's near (right) hand on the tube; a far hand is inside the boat,
        # and beads drawn there would show through the tube (seen 28 Nov, Lee's beads over the near tube)
        k = dict(DISGUISE[name])
        k.pop('beads', None)
        if near and DISGUISE[name].get('beads'):
            k['beads'] = 'R'
        return k
    men = {}
    for n in order:
        near = order.index(n) < 4
        if n == 'Patriot':
            men[n] = _carry(*patriot_disguised(kit=kit(n, near)))
        else:
            men[n] = _carry(*crew([c['name'] for c in CREW].index(n), True, kit=kit(n, near)))
    return [men[n] for n in order]


BOAT_ORDER = ['Darren', 'Gaz', 'Lee', 'Wayne', 'Dean', 'Nick', 'Kev', 'Patriot']
# Each man's own walk in the boat (Sam's Y, 28 Nov: each his own touches from his trait; brief row 23). The boat moves
# at one speed (BOAT_SPEED), so a man with quicker steps takes shorter ones: sps his steps a second (every man his
# own: two at one speed read as the same walk a step apart, 85% alike), lift his foot's lift, duty the share of the step his
# foot is down (a shuffle is long), hunch and tip his shoulders and head (degrees), amp how hard he pushes the boat
# up each step, phase his moment in it.
BOAT_SPEED = 0.42             # m/s: sheepish
BOAT_WALK = {
    'Darren':  dict(sps=1.65, phase=0.55, lift=38, duty=0.62, hunch=6.0, tip=10.0, amp=2.4),  # dim: plods, gawps
    'Gaz':     dict(sps=1.5, phase=0.10, lift=54, duty=0.58, hunch=2.0, tip=3.0, amp=3.4),   # brash: big strides
    'Lee':     dict(sps=2.4, phase=0.80, lift=30, duty=0.56, hunch=9.0, tip=12.0, amp=2.0),  # jumpy: quick steps
    'Wayne':   dict(sps=1.95, phase=0.30, lift=40, duty=0.60, hunch=5.0, tip=6.0, amp=2.6),   # mean: chin up
    'Dean':    dict(sps=2.25, phase=0.65, lift=16, duty=0.68, hunch=13.0, tip=20.0, amp=1.8), # knackered: quick shuffle
    'Nick':    dict(sps=1.4, phase=0.95, lift=28, duty=0.66, hunch=11.0, tip=18.0, amp=2.2), # long-suffering
    'Kev':     dict(sps=2.1, phase=0.05, lift=50, duty=0.55, hunch=4.0, tip=5.0, amp=3.0),   # keen: bouncy
    'Patriot': dict(sps=1.8, phase=0.40, lift=42, duty=0.60, hunch=5.0, tip=4.0, amp=2.6),   # leads, eyes front
}


def _bump(t, at, rise=0.12, hold=0.3, fall=0.18):
    """0 -> 1 -> 0 around a moment: up over `rise` s, held `hold` s, down over `fall` s (smoothstep)."""
    def ss(u):
        u = min(1.0, max(0.0, u))
        return u * u * (3 - 2 * u)
    return ss((t - at) / rise) * (1 - ss((t - at - rise - hold) / fall))


def _q(v, step):
    return round(v / step) * step


def _seg01(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


_REST10 = ((-60.0, 380.0, 60.0), 'fist')
# shot 10's Patriot (notes 34 and 41): (word, seconds after "Oh" or from "Akbar" when the move STARTS, {side: (torso
# point, shape)}, face, head yaw +, nod, seconds the move takes). Note 41 (Sam, 29 Nov: "spasmodic ... far too fast ...
# looks very AI generated ... think about the words he's saying and really make that emotion flow naturally"): chat
# 23's ten keys snapped every 0.2-0.3 s to beat actcheck's numbers. Now choreographed from the line, "stumbling yet
# sincere" (Sam, 27 Nov): five held poses, each move eased in and out, a small move the other way before each big
# one (anticipation), an overshoot that settles after it (follow-through), the right hand a beat behind the left.
# Note 43 (Sam, 29 Nov, the line beat by beat): "'Oh!' - eyes go wide and 'caught in the act'. 'Um' - looks left
# and right, eyes still wide. 'Allahu Akbar' - looks directly at camera, raises right hand in the air, as though making
# a political statement." The moves stay held and eased (note 41).
TO_CAMERA10 = -45.0      # head yaw (added to his 45) that faces him straight at the camera
_LOW10 = {'L': ((-70.0, 330.0, 90.0), 'fist'), 'R': ((70.0, 330.0, 90.0), 'fist')}             # hands low, frozen
_WIDE10 = dict(brow_up=0.09, lid4=0.0, wide=1.0)
P10 = [('oh', 0.0, {'L': _REST10, 'R': ((60.0, 380.0, 60.0), 'fist')}, dict(brow_up=0.0), 0.0, 0.0, 0.2),
       # "Oh!": caught in the act: eyes wide, a small start back, the hands jump a little and freeze
       ('oh', 0.0, _LOW10, dict(_WIDE10, look=1.0), 0.0, -0.25, 0.2),
       ('oh', 0.2, _LOW10, dict(_WIDE10, look=1.0), 0.0, -0.15, 0.2),                            # settles, frozen
       # "Um": looks left, then right, eyes still wide (his head with them)
       ('oh', 0.35, _LOW10, dict(_WIDE10, look=-1.0), -25.0, -0.1, 0.28),
       ('oh', 0.7, _LOW10, dict(_WIDE10, look=1.0), 25.0, -0.1, 0.32),
       # "Allahu Akbar": straight at the camera, the right fist up into the air. His
       # right is the far side: forwards and up. It is his FAR arm:
       # drawn behind his body it comes out from behind his chest and rises clear in front of his face (drawn over his
       # body it grew out of the middle of his chest, Sam 29 Nov); the left stays low
       ('akbar', -0.95, {'L': _LOW10['L'], 'R': ((60.0, -300.0, 380.0), 'fist')},
        dict(brow_up=0.04, lid4=0.15, frown=0.03, look=0.0), TO_CAMERA10, 0.05, 0.75),
       ('akbar', -0.2, {'L': _LOW10['L'], 'R': ((60.0, -350.0, 400.0), 'fist')},                  # up on "Akbar"
        dict(brow_up=0.05, lid4=0.1, frown=0.04, look=0.0), TO_CAMERA10, 0.1, 0.3),
       ('akbar', 0.1, {'L': _LOW10['L'], 'R': ((60.0, -335.0, 392.0), 'fist')},                  # settles, held
        dict(brow_up=0.04, lid4=0.15, frown=0.03, look=0.0), TO_CAMERA10, 0.05, 0.3)]
P10_STAGGER = 0.1        # the right hand starts this share of each move after the left


def _p10(t, oh, akbar):
    """(index, (pose before, pose after, 0..1 through the move)) for the Patriot in shot 10 (P10), each move over its
    own time. A move starts from wherever the last one had got to (note 41: when the words come close together a move
    is overtaken mid-way, never snapped to its end)."""
    ts = [(oh if w == 'oh' else akbar) + d for w, d, *_ in P10]
    k = max([i for i, x in enumerate(ts) if x <= t] or [0])
    mix = lambda x, y, e: x + (y - x) * e

    def blend(pa, pb, e):
        arms = {sd: (tuple(mix(q0, q1, e) for q0, q1 in zip(pa[0][sd][0], pb[0][sd][0])),
                     pb[0][sd][1] if e > 0.5 else pa[0][sd][1]) for sd in 'LR'}
        face = {kk: mix(pa[1].get(kk, 0.0), pb[1].get(kk, 0.0), e) for kk in set(pa[1]) | set(pb[1])}
        return (arms, face, mix(pa[2], pb[2], e), mix(pa[3], pb[3], e))
    a = P10[0][2:6]
    for i in range(1, k):
        a = blend(a, P10[i][2:6], _seg01((ts[i + 1] - ts[i]) / P10[i][6]))
    return k, (a, P10[k][2:6], (t - ts[k]) / P10[k][6])


def boat_acts(oh=None, akbar=None):
    """Each man's own moves in the boat (BOAT_ORDER), times in the shot's seconds: his trait (FACES) in the walk, and
    shot 10's beats (the acting list): on "Oh" (oh) the walk freezes (Boat.freeze) and each turns his eyes, or head,
    to the officers, Darren a beat late; on "Akbar" (akbar) Kev nods along eagerly, Lee a few quick nervous nods
    (Sam's Y, 28 Nov: "one or two nod along on Akbar, trying to play the part too"). The officers are on the lens's
    side (shots 8 and 10 look from beside them): a head turned to them is head_yaw towards the front view."""
    def after(t, at, d=0.0):
        return at is not None and t >= at + d

    def darren(t):                     # a beat behind: looks round at the officers only after the others have
        a = {}
        if after(t, oh, 0.55):
            a['head_yaw'] = 45.0
            a['face'] = {'look': 0.0}
        elif _bump(t, 2.2, hold=0.6) > 0.5:          # gawps round at nothing in particular, late, slowly
            a['head_yaw'] = 45.0
        if after(t, akbar, 0.5):                     # nods once, late, copying the others
            a['nod'] = _q(0.5 * _bump(t, akbar + 0.5, rise=0.2, hold=0.1, fall=0.25), 0.1)
        return a

    def gaz(t):                        # brash: swaggers, head rolling side to side with his big steps
        a = {'head_roll': _q(4.0 * math.sin(2 * math.pi * t * BOAT_WALK['Gaz']['sps'] / 2.0), 2.0)}
        if after(t, oh):
            a = {'face': {'look': 0.8}, 'tip': -2.0}  # caught: chin up, eyes on them, bluffing
        return a

    def lee(t):                        # jumpy: keeps snapping his head round to check for officers
        a = {}
        if any(_bump(t, g, rise=0.06, hold=0.25, fall=0.1) > 0.5 for g in (0.5, 1.9, 3.3, 4.7)):
            a['head_yaw'] = 45.0
        if after(t, oh, 0.05):
            a = {'head_yaw': 45.0, 'face': {'look': 0.0}}
        if after(t, akbar):                          # quick small nervous nods
            u = t - akbar
            if u < 0.9:
                a['nod'] = _q(0.25 * max(0.0, math.sin(2 * math.pi * u / 0.3)), 0.05)
        return a

    def wayne(t):                      # mean: sneers about, chin up, narrowed eyes
        a = {'face': {'lid4': 0.45}}
        if _bump(t, 1.2, hold=0.9) > 0.5 or after(t, oh, 0.15):
            a['head_yaw'] = 45.0
        return a

    def dean(t):                       # knackered: head sinks lower as he goes, a heavy breath now and then
        a = {'tip': _q(min(6.0, 1.5 * t), 1.5), 'hunch': _q(3.0 * _bump(t, 1.4, rise=0.4, hold=0.1, fall=0.6)
                                                         + 3.0 * _bump(t, 3.6, rise=0.4, hold=0.1, fall=0.6), 1.0)}
        if after(t, oh, 0.2):
            a['face'] = {'look': 0.8}                # too tired to turn his head: only his eyes go
        return a

    def nick(t):                       # long-suffering: one big sigh, shoulders up and down
        a = {'hunch': _q(-5.0 * _bump(t, 2.6, rise=0.35, hold=0.15, fall=0.7), 1.0)}
        if after(t, oh, 0.1):
            a = {'face': {'look': 0.8}}
        return a

    def kev(t):                        # over-eager: bobs his head with his own steps, nods hard on "Akbar"
        a = {'nod': _q(0.12 * max(0.0, math.sin(2 * math.pi * t * BOAT_WALK['Kev']['sps'] / 2.0)), 0.04)}
        if after(t, oh):
            a = {'head_yaw': 45.0, 'face': {'look': 0.0}}
        if after(t, akbar):
            u = t - akbar
            a['nod'] = _q(0.6 * max(0.0, math.sin(2 * math.pi * u / 0.5)) if u < 1.5 else 0.0, 0.1)
        return a

    def patriot(t):                    # leads, eyes front, a little "come on" jerk of the head now and then; on "Oh"
        a = {'nod': _q(0.3 * (_bump(t, 1.0, 0.1, 0.1, 0.2) + _bump(t, 3.1, 0.1, 0.1, 0.2)), 0.05)}   # his head jolts up
        if after(t, oh):
            # note 34 (Sam, 29 Nov: "Weak acting on P. Look at the 'Jesus Christ lads' scene from Patriots 3 ... his
            # comic exaggerated hand and eye movements"; then "done in a more rudimentary way than what we are capable
            # of now"): the energy, drawn better. A new pose on every word (about two a second, as Patriots 3), each
            # hand moving on an arc (staggered: the left leads), eyes darting between the officers and his crew:
            # "Oh" caught, palms out; "uh" a finger up, eyes up, stalling; "Allahu" palms up, presenting; "Akbar" both
            # hands thrust up over his head, eyes shut tight (committing), held; then a sly glance: did it work?
            k, (pa, pb, u) = _p10(t, oh, akbar)
            e = _seg01(u)                                                        # eased in and out
            ef = _seg01(u * 1.6)                                                 # the eyes and brows lead the hands
            a = {'head_yaw': 45.0 + pa[2] + (pb[2] - pa[2]) * e}
            a['nod'] = pa[3] + (pb[3] - pa[3]) * e
            a['face'] = {kk: pa[1].get(kk, 0.0) + (pb[1].get(kk, 0.0) - pa[1].get(kk, 0.0)) * ef
                         for kk in set(pa[1]) | set(pb[1])}
            arms = {}
            for i, sd in enumerate('LR'):
                ee = _seg01((u - P10_STAGGER * i) / (1 - P10_STAGGER))        # the right hand a beat behind
                p0, p1 = pa[0][sd], pb[0][sd]
                arc = 4 * ee * (1 - ee) * min(1.0, math.dist(p0[0], p1[0]) / 300.0)   # big moves swing out on an arc
                p = tuple(q0 + (q1 - q0) * ee for q0, q1 in zip(p0[0], p1[0]))
                p = (p[0] + (-1 if sd == 'L' else 1) * 25.0 * arc, p[1], p[2] + 20.0 * arc)
                arms[sd] = (p, 'out', p1[1] if ee > 0.5 else p0[1])
            a['arms'] = arms
            arms.pop('L', None)          # note 43 (Sam, 29 Nov: the left arm was stuck flat down his vest): his near
            #                              hand keeps its grip on the boat's edge the whole line
        return a
    fns = dict(Darren=darren, Gaz=gaz, Lee=lee, Wayne=wayne, Dean=dean, Nick=nick, Kev=kev, Patriot=patriot)
    return [fns[n] for n in BOAT_ORDER]


def film_boat(s, ground_y, x0, oh=None, akbar=None, men=None):
    """Shots 8 and 10's boat: the crew (boat_men), each with his own walk and moves, frozen on "Oh" if given."""
    import walking_boat as WB
    bt = WB.Boat(men or boat_men(), s, ground_y, x0, speed=BOAT_SPEED,
                 styles=[BOAT_WALK[n] for n in BOAT_ORDER], acts=boat_acts(oh, akbar))
    if oh is not None:
        bt.freeze(oh)
    return bt


def tower_men():
    """Shot 4's tower (brief row 7: all eight), plain: the heaviest at the base, Nick under the Patriot ("Nick's
    head is up my arse"), the Patriot on top at the window."""
    sp, j = patriot()
    men = {c['name']: _carry(*crew(i, False)) for i, c in enumerate(CREW)}
    men['Patriot'] = _carry(sp, j)
    order = ['Dean', 'Gaz', 'Darren', 'Lee', 'Kev', 'Wayne', 'Nick', 'Patriot']
    return [men[n] for n in order]


def boat_panel():
    """The orange walking boat (source/walking_boat.py) with shot 8's crew in it, disguised, the Patriot at the bow
    (Sam, 28 Nov: "Include The Patriot in the boat, at the front, not outside it")."""
    import walking_boat as WB
    install()
    B = WB.B
    bt = film_boat(WB.S, WB.GROUND_Y, 540.0)
    ss, B.SS = B.SS, 2
    img = B.canvas(WB.NIGHT)
    cam = B.Cam(1.0, 540, 960)
    WB.scene(img, cam, bt.X(0.0), bt)
    bt.draw(img, cam, 0.0)
    B.SS = ss
    return img.resize((1080, 1920), Image.LANCZOS).crop((0, 700, 1080, 1450)).convert('RGBA')


def cast_sheets(out_dir):
    import numpy as np
    import body as B
    import people
    import views as V
    from PIL import Image, ImageDraw
    os.makedirs(out_dir, exist_ok=True)
    install()
    cast = people.install(__import__('people_before').load('patriots5'))
    B.SS = 1
    BG = (232, 228, 222)
    big = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), 40)
    small = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), 34)
    S0 = 0.5                                            # a 1.78 m man's scale on the sheets

    def fig(drawfn, yaw, s=S0, extra=None, under=None):
        tile = Image.new('RGBA', (1400, 2600), BG + (255,))
        y = 1000.0
        if under:
            under(B.Pen(tile, B.Cam(1.0, 540, 960)), 700, y, s)
        drawfn(tile, 700, y, s, yaw)
        if extra:
            extra(B.Pen(tile, B.Cam(1.0, 540, 960)), 700, y, s)
        return tile, y + 928 * s

    def kit(sp, j=None):
        return lambda img, x, y, s, yaw: V.person(img, B.Cam(1.0, 540, 960), x, y, s * sp['height'] / 1.78,
                                                  dict(sp), 0.0, float(yaw), j)

    def lay(img, row, floor, d):                         # row: [(tile, foot_y, label)], one floor, left to right
        x = 30
        for tile, foot, label in row:
            part = _crop(tile, BG)                       # (the whole figure: a taller man's feet are lower)
            img.alpha_composite(part, (x, floor - part.height + 6))
            d.text((x + 4, floor + 12), label, font=small, fill=(30, 30, 30))
            x += part.width + 30
        return x

    # ---- sheet 1: Danny, the officers, the boat
    W, H = 2600, 2760
    img = Image.new('RGBA', (W, H), BG + (255,))
    d = ImageDraw.Draw(img)
    d.text((30, 16), 'THE PATRIOT 5: Danny Tommo, the prison officers, the boat', font=big, fill=(30, 30, 30))
    img.alpha_composite(Image.new('RGBA', (1, 1), BG + (255,)), (0, 0))
    row = []
    for who, lab in (('tommo', 'Danny'), ('officer', 'officer 1'), ('guard2', 'officer 2')):
        sp = cast[who]
        for yaw, vn in ((0, 'front'), (90, 'side'), (180, 'back')):
            t, f = fig(kit(sp), yaw)
            row.append((t, f, lab if vn == 'front' else ''))
    lay(img, row, 780, d)
    d.text((1900, 740), 'each: front, side, back', font=small, fill=(90, 90, 90))
    sp = dict(cast['tommo'], **SAD)
    row = []
    for yaw, lab in ((0, 'on his cot'), (90, '')):
        t, f = fig(kit(sp, danny_slumped(sp)), yaw)
        row.append((t, f, lab))
    sp = cast['tommo']
    for yaw, lab, front in ((0, 'at the bars', True), (90, '', None), (180, 'from behind', False)):
        t, f = fig(kit(sp, danny_window(sp)), yaw,
                   extra=(lambda p, x, y, s, fr=front, yw=yaw: _grate(p, x, y, s, 'side' if yw == 90 else 'front', True))
                   if front else None,
                   under=(lambda p, x, y, s: _grate(p, x, y, s, 'side' if yaw == 90 else 'back', False))
                   if not front else None)
        row.append((t, f, lab))
    x = lay(img, row, 1500, d)
    # his head turned, beside his photo
    T = 300
    for k, yaw in enumerate((0, 45, 90, 135, 180)):
        tile = Image.new('RGBA', (1080, 1920), (255, 255, 255, 255))
        V.person(tile, B.Cam(1.0, 540, 960), 540, 900, 1.6, dict(sp), 0.0, float(yaw))
        img.alpha_composite(tile.crop((300, 300, 780, 780)).resize((T, T)), (30 + k * (T + 14), 1580))
    ph = Image.open(os.path.join(HERE, '..', 'references', 'faces', 'tommo', '04-front-mirror.jpg')).convert('RGBA')
    ph.thumbnail((2 * T, T))
    img.alpha_composite(ph, (30 + 5 * (T + 14), 1580))
    d.text((30, 1580 + T + 8), "Danny's head beside his photo", font=small, fill=(30, 30, 30))
    boat = boat_panel()
    if boat is not None:
        boat.thumbnail((1100, 760))
        img.alpha_composite(boat, (30, 1960))
        d.text((30 + boat.width + 20, 1980), 'the orange boat: the eight\nin disguise, the Patriot\nat the front (right)', font=small, fill=(30, 30, 30))
    out1 = os.path.join(out_dir, 'patriot-5-cast-sheet-1.jpg')
    a = img.convert('RGB')
    a.crop((0, 0, W, min(H, 1960 + (boat.height + 20 if boat is not None else 0)))).save(out1, quality=86)

    # ---- sheet 2: the eight men, plain and disguised
    men = [('Patriot', lambda dis: patriot_disguised() if dis else patriot())]
    men += [(c['name'], (lambda dis, i=i: crew(i, dis))) for i, c in enumerate(CREW)]
    rows = [(False, 0, 'front'), (False, 90, 'side'), (False, 180, 'back'),
            (True, 0, 'disguised front'), (True, 90, 'disguised side'), (True, 180, 'disguised back')]
    W2 = 2700
    img = Image.new('RGBA', (W2, 120 + len(rows) * 640), BG + (255,))
    d = ImageDraw.Draw(img)
    d.text((30, 16), 'THE PATRIOT 5: the eight Patriot Platform men (true heights), plain and in the shot 8 disguise',
           font=big, fill=(30, 30, 30))
    for r, (dis, yaw, rname) in enumerate(rows):
        row = []
        for name, make in men:
            sp, j = make(dis)
            t, f = fig(lambda img_, x, y, s, yw, sp=sp, j=j: draw(img_, B.Cam(1.0, 540, 960), x, y, s, sp, j, yw), yaw,
                       s=0.42)
            row.append((t, f, name if r in (0, 3) else ''))
        floor = 120 + (r + 1) * 640 - 60
        lay(img, row, floor, d)
        d.text((W2 - 330, floor - 40), rname, font=small, fill=(90, 90, 90))
    out2 = os.path.join(out_dir, 'patriot-5-cast-sheet-2.jpg')
    img.convert('RGB').save(out2, quality=86)
    return out1, out2


def disguise_sheet(out):
    """Each piece alone on a grey test person (rule 89; people in tests are grey), five turns."""
    from PIL import Image, ImageDraw
    import disguise as D
    import sys as _s
    P5 = _s.modules[__name__]
    P5.install()
    B = D.B
    B.SS = 1
    rows = [('life jacket', dict(life=True)), ('puffer + hood + life jacket', dict(puffer=True, hood=True)),
            ('blanket + beads', dict(life=False, blanket=True, beads='R')), ('niqab', dict(life=False, niqab=True)),
            ('kufi', dict(life=False, kufi=True))]
    T = 300
    img = Image.new('RGB', (5 * T + 220, len(rows) * (T + 30) + 20), (232, 228, 222))
    d = ImageDraw.Draw(img)
    for r, (name, kit) in enumerate(rows):
        d.text((10, 20 + r * (T + 30) + T // 2), name, fill=(0, 0, 0))
        for k, yaw in enumerate((0, 45, 90, 135, 180)):
            sp, j = P5.grey_man()
            sp, j = D.dress(sp, j, kit)
            tile = Image.new('RGBA', (1080, 2600), (232, 228, 222, 255))
            P5.draw(tile, B.Cam(1.0, 540, 960), 540, 1500, 0.62, sp, j, yaw)
            t = tile.crop((290, 1250, 790, 2110)).convert('RGB')
            t.thumbnail((T, T))
            img.paste(t, (220 + k * T, 20 + r * (T + 30)))
    img.save(out, quality=88)
    return out



if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'cast':
        print(cast_sheets(sys.argv[2]))
    elif len(sys.argv) > 2 and sys.argv[1] == 'sheet':
        print(sheet(sys.argv[2]))
    elif len(sys.argv) > 2 and sys.argv[1] == 'disguise':
        print(disguise_sheet(sys.argv[2]))
    else:
        print(__doc__)
