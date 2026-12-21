#!/usr/bin/env python3
"""Dance Losers, It's My Birthday (Sam's birthday, 21 Dec 2026). Shocking Behaviour's dance scene (Reform UK's
Millbank HQ under the pop lights: Farage front centre, Jenrick middle left, Braverman middle right, Tice back left),
with a brand new routine to Slayyyter's "Beat Up Chanel$" (Sam's screen recording, music/beat-up-chanels-slayyyter.m4a):
trashy, energetic hyperpop diva dancing, all four in perfect sync (hip pops, hair flips, vogue hands, fist pumps,
slut drops, twerks). "Dance Losers, It's My Birthday" flashes in neon disco letters above them. At the end Jenrick's
feet catch, his flailing arm floors Tice, he pitches into Farage, who goes down taking Braverman with him; the music
cuts dead on the impact.

The office, lights, desks and the four people are Shocking Behaviour's (source/shocking.py, shocking_cast.py, approved
18 Oct), hung on today's engine; the staff are the people kit's (story/birthday-people.txt).

    python3 source/birthday.py poses OUT.jpg          every key pose of the routine, Farage alone (practice sheet)
    python3 source/birthday.py sheet OUT.jpg T...     stills of the film at those seconds
    python3 source/birthday.py final OUT.mp4 [--small] the film (animatic: --small)
"""
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import views as V                # noqa: E402
_KIT_LEG = V.leg                 # today's kit legs (Shocking Behaviour swaps in its October tube legs on import:
import shocking as S             # noqa: E402  their deep-squat knees showed white notches; the office, lights, cast)
V.leg = _KIT_LEG
import body                      # noqa: E402
import figure as F               # noqa: E402
import burnham as B              # noqa: E402
import people as PEO             # noqa: E402
import film_engine as E          # noqa: E402
import mossad_audio as MA        # noqa: E402

NAME = 'birthday'
FPS, SR = 12, MA.SR
SONG = os.path.join(os.path.dirname(HERE), 'music', 'beat-up-chanels-slayyyter.m4a')


# --------------------------------------------------------------------------------------------- the cast
# Rebuilt with today's kits (Sam, 21 Dec: "Grim. Can we please rebuild these characters with our new body kits"):
# the face tool's heads on the people kit's bodies (story/birthday-people.txt), dressed as in Shocking Behaviour.
import people_famous as PF       # noqa: E402
PF.MOODS.update({   # the dance faces (the kit's house moods: brows, lids, squint, mouth)
    'grin': dict(brow=0.03, frown=-0.01, lid=0.1, squint=0.45, mouth='grin'),
    'sing': dict(brow=0.045, frown=-0.02, lid=0.08, squint=0.2, mouth='gasp'),
    'pout': dict(brow=0.02, frown=0.0, lid=0.32, squint=0.25, mouth='lips', smile=-0.2),
    'bliss': dict(brow=0.04, frown=-0.03, lid=0.62, squint=0.5, mouth='grin'),
    'smug': dict(brow=-0.005, frown=0.02, lid=0.34, squint=0.25, mouth='lips', smile=0.75),
    'cool': dict(brow=0.0, frown=0.0, lid=0.36, squint=0.1, mouth='lips', smile=0.35),
})
CAST = PEO.install(PEO.load(NAME))
STAFF = PEO.crowds(NAME)['staff']
# Sam, 21 Dec: "those faces are still not recognisable ... go back to the original faces": the four use Shocking
# Behaviour's own heads again (shocking_cast), on today's body kit; the dance moods map onto the moods those heads draw.
import shocking_cast as _C           # noqa: E402
_MOOD = {'sing': 'grin', 'bliss': 'grin', 'pout': 'cool', 'smug': 'cool', 'amazed': 'alarm'}


def _orig_head(who):
    def head(img, p, sp, t, hx, hy):
        sp = dict(sp, mood=_MOOD.get(sp.get('mood'), sp.get('mood')), skin=_C.CAST[who]['skin'])
        return _C.HEADS[who](img, p, sp, t, hx, hy)
    return head


for _who in ('farage', 'jenrick', 'tice', 'braverman'):
    body.HEADS[_who] = _orig_head(_who)
    CAST[_who].update(hw=_C.CAST[_who]['hw'], hh=_C.CAST[_who]['hh'], head_dy=_C.CAST[_who]['head_dy'])   # the original head sizes
_STAFF = {}


def staff(i):
    if i not in _STAFF:
        _STAFF[i] = PEO.crowd_person(STAFF, i)
        PEO.install({'x': _STAFF[i]})
    return dict(_STAFF[i])


# --------------------------------------------------------------------------------------------- the song's clock
BEAT = 0.448                     # 133.9 bpm, measured from the chorus (one grid through the whole clip)
B0 = 0.12                        # the first beat in the clip
CUT = B0 + 64 * BEAT             # 28.79 s: Jenrick hits Farage on a bar's downbeat; the music cuts dead here
TRIP = B0 + 59.5 * BEAT          # 26.78 s: his foot catches as he comes up out of the last slut drop
START = round(B0 + 4 * BEAT, 3)  # the film starts here, 1.9 s in, on a beat (Sam, 21 Dec: cut the first two seconds)
DUR = round(CUT + 2.9, 2)        # the heap, in silence, the sign dying


def beat_t(n):
    return B0 + n * BEAT


# --------------------------------------------------------------------------------------------- the key poses
def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def P(L, R, poleL='out', poleR='out', sway=0.0, dip=0.0, lean=0.0, head=0.0, chin=0.0, mood='grin', look=0.0,
      wide=60.0, knee=0.12, lift=0.0, hipx=0.0, on_knees=False, roll=0.0):
    """A key pose: the hands (L screen-left, R screen-right: x across, y down from the neck, z towards us), the
    elbows' direction, sway (the upper body across), dip (the body lowered; knees bend), lean (degrees forward),
    head tilt, chin, the face, wide (each foot's distance out from the middle), knee (how far the knees open
    sideways: 0.12 standing, 1 a deep wide squat), lift (feet off the floor: a hop), hipx (the hips popped across,
    the shoulders staying), on_knees (the hands put on the knees, wherever they bend to)."""
    pv = lambda q: V.POLES[q] if isinstance(q, str) else q
    return dict(L=L, R=R, poleL=pv(poleL), poleR=pv(poleR), sway=sway, dip=dip, lean=lean, head=head, chin=chin,
                mood=mood, look=look, wide=wide, knee=knee, lift=lift, hipx=hipx, on_knees=1.0 if on_knees else 0.0,
                roll=roll)


UP = -330                        # hands high over the head
KEYS = {
    'ready': P((-150, 420, 70), (150, 420, 70), 'back', 'back', mood='smug'),
    # hip pops: the hips thrown to one side, that hand on it, the other arm flung out and up the other way
    'hip_L': P((-150, 400, 40), (300, 40, 80), 'out', 'down', sway=16, hipx=-46, dip=16, head=-10, mood='pout',
               wide=80),
    'hip_R': P((-300, 40, 80), (150, 400, 40), 'down', 'out', sway=-16, hipx=46, dip=16, head=10, mood='pout',
               wide=80),
    # the hair flip: one hand sweeps up over the head, the head thrown back and to the side
    'flip_R': P((-170, 380, 60), (120, -230, 40), 'back', 'up', sway=24, head=12, chin=-0.7, mood='bliss', wide=80),
    'flip_L': P((-120, -230, 40), (170, 380, 60), 'up', 'back', sway=-24, head=-12, chin=-0.7, mood='bliss', wide=80),
    # vogue: sharp angular hands framing the face
    'vogue_a': P((-90, -10, 150), (190, 120, 120), 'down', 'out', sway=-20, head=-6, mood='smug', wide=75),
    'vogue_b': P((-190, 120, 120), (90, -10, 150), 'out', 'down', sway=20, head=6, mood='smug', wide=75),
    'vogue_c': P((-120, -150, 90), (120, -150, 90), 'out', 'out', dip=24, mood='pout', wide=75),
    'vogue_d': P((-200, 30, 160), (200, 30, 160), 'down', 'down', dip=10, chin=0.2, mood='cool', wide=75),
    # the body roll, top down: chest out, then the hips, hands sliding down the thighs
    'roll_a': P((-120, 150, 120), (120, 150, 120), 'out', 'out', lean=-10, chin=-0.4, mood='bliss', wide=90),
    'roll_b': P((-150, 420, 90), (150, 420, 90), 'back', 'back', lean=20, dip=60, chin=0.2, mood='pout', wide=90),
    # the slut drop: feet wide, knees open, straight down to a deep squat, hands on the knees, then pop back up
    'drop': P((-200, 600, 90), (200, 600, 90), 'out', 'out', dip=205, lean=2, wide=195, knee=1.0, on_knees=True,
              chin=-0.2, mood='sing'),
    'drop_up': P((-200, 200, 90), (200, 200, 90), 'out', 'out', dip=80, lean=2, wide=160, knee=0.8, chin=-0.5,
                 mood='grin'),
    # fist pumps: one fist punched to the sky on the beat, down on the and
    'pump_up': P((-160, 380, 80), (160, UP, 60), 'back', 'out', sway=-10, dip=0, chin=-0.5, mood='sing', wide=95),
    'pump_dn': P((-160, 380, 80), (230, -20, 90), 'back', 'down', sway=-10, dip=50, chin=-0.1, mood='sing', wide=95),
    'v_arms': P((-300, -280, 40), (300, -280, 40), 'out', 'out', lift=0, chin=-0.6, mood='sing', wide=110),
    # the twerk: bent right over, hands on the knees, hips bouncing
    'twerk_a': P((-200, 600, 90), (200, 600, 90), 'out', 'out', dip=95, lean=24, wide=160, knee=0.7, on_knees=True,
                 chin=-0.5, mood='grin'),
    'twerk_b': P((-200, 600, 90), (200, 600, 90), 'out', 'out', dip=120, lean=28, wide=160, knee=0.7, on_knees=True,
                 chin=-0.5, mood='pout'),
    # hair whip: arms up, the head thrown round side to side
    'whip_L': P((-230, UP, 40), (180, UP + 40, 40), 'out', 'out', sway=-30, head=-12, chin=-0.3, dip=30, mood='bliss',
                wide=100),
    'whip_R': P((-180, UP + 40, 40), (230, UP, 40), 'out', 'out', sway=30, head=12, chin=-0.3, dip=30, mood='bliss',
                wide=100),
    # pointing straight at us: losers
    'point_R': P((-150, 400, 40), (90, 90, 330), 'out', 'down', sway=-20, hipx=30, lean=8, head=6, mood='smug',
                 wide=90),
    'point_L': P((-90, 90, 330), (150, 400, 40), 'down', 'out', sway=20, hipx=-30, lean=8, head=-6, mood='smug',
                 wide=90),
    # the opening's new moves: star jump, crossed arms, sprinkler, shoulder shimmy, lasso, dab
    'star': P((-300, -250, 40), (300, -250, 40), 'out', 'out', lift=45, wide=135, knee=0.3, chin=-0.5, mood='sing'),
    'arms_cross': P((130, 170, 150), (-130, 170, 150), 'in', 'in', dip=40, chin=0.1, mood='smug', wide=80),
    'sprink_a': P((-90, -170, -20), (330, -30, 60), 'out', 'down', sway=22, head=10, dip=20, mood='grin', wide=85),
    'sprink_b': P((-330, -30, 60), (90, -170, -20), 'down', 'out', sway=-22, head=-10, dip=20, mood='grin', wide=85),
    'shimmy_L': P((-230, 250, 70), (230, 250, 70), 'out', 'out', sway=-34, dip=26, mood='bliss', wide=85),
    'shimmy_R': P((-230, 250, 70), (230, 250, 70), 'out', 'out', sway=34, dip=26, mood='bliss', wide=85),
    'lasso_a': P((-170, 330, 60), (190, -310, 60), 'back', 'out', sway=-16, hipx=24, head=8, mood='sing', wide=90),
    'lasso_b': P((-170, 330, 60), (-60, -330, 70), 'back', 'up', sway=16, hipx=-24, head=-8, mood='sing', wide=90),
    'dab_R': P((-300, -170, 60), (-40, -60, 130), 'out', 'out', head=-14, chin=0.5, dip=20, mood='cool', wide=85),
    'dab_L': P((40, -60, 130), (300, -170, 60), 'out', 'out', head=14, chin=0.5, dip=20, mood='cool', wide=85),
    'pose_end': P((-140, 400, 40), (240, UP, 60), 'out', 'out', hipx=40, sway=-14, chin=-0.4, mood='smug', wide=90),
}


def build(sp, k):
    """Joints for a key pose (Shocking Behaviour's build, grown for this routine): the sway moves the whole upper
    body across over planted feet; the feet stand `wide` apart; the dip lowers the body and the knees bend, opening
    sideways as far as `knee` asks (a slut drop's knees go out over the toes, never forward through the trousers);
    `lift` takes the whole person off the floor; `on_knees` puts the hands on the knees wherever they bent to."""
    j = V.standing(sp)
    sw = k['sway'] + k['hipx']
    dip, lift = k['dip'], k['lift']
    for side, sg in (('L', -1), ('R', 1)):
        x, y, z = j['foot' + side]
        out = max(0.0, sw * sg) * 0.4                     # the leading foot steps out with the sway
        j['foot' + side] = (sg * k['wide'] - sw + sg * out, y - dip, z + 10 * k['knee'])
        kn = k['knee']
        j['knee_pole' + side] = (sg * kn, 0.0, 1.0 - 0.55 * kn)
    for side in 'LR':
        sx, sy, sz = j['sh' + side]
        tx, ty, tz = k[side]
        if k['on_knees'] > 0.0:                           # hands on the knees: where the knee is, in the torso's frame
            kx, ky, kz = V.knee_of(j, side)
            kx, ky, kz = V.leaned((kx, ky - 30, kz + 40), -k['lean'])
            u = k['on_knees']
            tx, ty, tz = tx + (kx - tx) * u, ty + (ky - ty) * u, tz + (kz - tz) * u
        d = math.sqrt((tx - sx) ** 2 + (ty - sy) ** 2 + (tz - sz) ** 2)
        if d < 180:                                       # never fold the elbow tighter than a real one can
            f = 180 / max(d, 1e-6)
            tx, ty, tz = sx + (tx - sx) * f, sy + (ty - sy) * f, sz + (tz - sz) * f
        V.arm_to(j, side, (tx, ty, tz), k['pole' + side], 'fist')
    for side in 'LR':                                     # a stumbling step: that foot lifted and forward
        h = k.get('step' + side, 0.0)
        if h:
            x, y, z = j['foot' + side]
            j['foot' + side] = (x, y - h, z + h * 0.8)
    j['lean'] = k['lean']
    j['bob'] = dip - lift
    j['head_dy'] = 30 * max(0.0, k['chin'])
    j['head_roll'] = k.get('roll', 0.0)
    j['_sway'] = sw
    return j


def face_of(sp, k):
    sp['mood'] = k['mood']
    sp['head_dx'] = max(-12.0, min(12.0, k['head']))
    sp['down'] = k['chin']
    sp['look'] = k.get('look', 0.0)


def make_person(img, cam3, who, X, Z, k, t, extra=None):
    """One dancer at (X, Z) in key pose k, front view, on today's engine."""
    sp = dict(CAST[who])
    j = build(sp, k)
    face_of(sp, k)
    sp['blink'] = F.blinking(t, S.BLINKS.get(who, ()))
    sp.update(extra or {})
    x, y, s = cam3.person(X, Z)
    V.person(img, B.Cam(1.0, 540, 960), x + j['_sway'] * s, y, s, sp, t, 0, j)
    return x, y, s


def poses_sheet(out, who='farage', keys=None):
    keys = keys or list(KEYS)
    cell_w, cell_h = 360, 640
    cols = min(6, len(keys))
    rows = (len(keys) + cols - 1) // cols
    sheet = Image.new('RGB', (cell_w * cols, cell_h * rows), (226, 222, 216))
    cam = S.Cam3(1400.0, horizon=820.0)
    for i, name in enumerate(keys):
        im = Image.new('RGBA', (1080, 1920), (226, 222, 216, 255))
        make_person(im, cam, who, 0.0, 2.75, KEYS[name], 0.0)
        im = im.crop((140, 300, 940, 1720)).resize((cell_w, int(cell_w * 1420 / 800)))
        d = ImageDraw.Draw(im)
        d.text((8, 6), name, fill=(0, 0, 0))
        sheet.paste(im.convert('RGB').crop((0, 0, cell_w, cell_h)), ((i % cols) * cell_w, (i // cols) * cell_h))
    sheet.save(out, quality=88)
    print(out)


# --------------------------------------------------------------------------------------------- the routine
# On the song's beats (beat n at B0 + n * BEAT). Verse (beats 0-35): hip pops, hair flips, pointing, vogue hands, a
# body roll and the first slut drop, then fist pumps building into the drop. Chorus (36-63): V arms on the drop,
# hair whips, two slut drops, the twerk, double-time fist pumps, hip pops, two more drops; Jenrick's foot catches as
# he comes up out of the last one (59.5) while the others hit their final poses.
_R = [(0, 'star'), (1, 'arms_cross'), (2, 'star'), (3, 'arms_cross'), (4, 'sprink_a'), (5, 'sprink_b'),
      (6, 'sprink_a'), (7, 'sprink_b'), (8, 'shimmy_L'), (9, 'shimmy_R'), (10, 'shimmy_L'), (11, 'shimmy_R'),
      (12, 'lasso_a'), (13, 'lasso_b'), (14, 'dab_R'), (15, 'dab_L'),
      (16, 'hip_L'), (17, 'hip_R'), (18, 'flip_R'), (19, 'flip_L'), (20, 'roll_a'), (21, 'roll_b'), (22, 'roll_a'),
      (23, 'roll_b'), (24, 'vogue_a'), (25, 'vogue_b'), (26, 'vogue_c'), (27, 'vogue_d'), (28, 'drop'), (29.3, 'drop'),
      (30, 'drop_up'), (31, 'flip_R'),
      (32, 'pump_up'), (32.5, 'pump_dn'), (33, 'pump_up'), (33.5, 'pump_dn'), (34, 'pump_up'), (34.5, 'pump_dn'),
      (35, 'crouch'),
      (36, 'v_arms'), (37, 'whip_L'), (38, 'whip_R'), (39, 'whip_L'),
      (40, 'drop'), (41, 'drop_up'), (42, 'drop'), (43, 'drop_up'),
      (44, 'twerk_a'), (44.5, 'twerk_b'), (45, 'twerk_a'), (45.5, 'twerk_b'), (46, 'twerk_a'), (46.5, 'twerk_b'),
      (47, 'drop_up'),
      (48, 'pump_up'), (48.5, 'pump_dn'), (49, 'pump_up'), (49.5, 'pump_dn'), (50, 'pump_up'), (50.5, 'pump_dn'),
      (51, 'v_arms'),
      (52, 'hip_L'), (53, 'hip_R'), (54, 'flip_R'), (55, 'flip_L'),
      (56, 'drop'), (57, 'drop_up'), (58, 'drop'), (59, 'drop_up'),
      (60, 'point_R'), (61, 'point_L'), (62, 'vogue_c'), (63, 'pose_end')]
ROUTINE = [(beat_t(n), key) for n, key in _R]
HOP = (beat_t(36) - 0.02, 0.34, 70.0)       # the hop on the chorus drop: off the floor at, for, how high (units)
KEYS['crouch'] = P((-200, 300, 90), (200, 300, 90), 'out', 'out', dip=110, lean=10, wide=110, knee=0.6, chin=0.3,
                   mood='smug')
SNAP = 0.16                                  # seconds to hit each new pose: sharp, then held (hyperpop hits)


def blend_keys(a, b, u):
    out = {}
    for k, v in a.items():
        w = b.get(k, v)
        if isinstance(v, tuple) and isinstance(w, tuple):
            out[k] = tuple(x + (y - x) * u for x, y in zip(v, w))
        elif isinstance(v, (int, float)) and not isinstance(v, bool):
            out[k] = v + (w - v) * u
        else:
            out[k] = v if u < 0.5 else w
    return out


def routine_pose(m):
    """The dance at film time m: each pose hit sharply (in SNAP s, with a small overshoot), then held with a groove
    bounce in the knees on every beat until the next."""
    if m <= ROUTINE[0][0]:
        return blend_keys(KEYS['ready'], KEYS[ROUTINE[0][1]], ease((m - ROUTINE[0][0] + SNAP) / SNAP))
    i = max(j for j in range(len(ROUTINE)) if ROUTINE[j][0] <= m)
    t0, key = ROUTINE[i]
    prev = KEYS[ROUTINE[i - 1][1]] if i else KEYS['ready']
    gap = (ROUTINE[i + 1][0] - t0) if i + 1 < len(ROUTINE) else BEAT
    snap = min(SNAP, gap * 0.6)
    u = (m - t0) / snap
    if u < 1.0:
        k = blend_keys(prev, KEYS[key], ease(u) * 1.08 if u > 0.5 else ease(u))   # a touch past, then settles
    else:
        k = blend_keys(prev, KEYS[key], 1.0 + 0.08 * max(0.0, 1 - (u - 1) * 2.5))
    k = dict(k)
    ph = ((m - B0) % BEAT) / BEAT                       # the groove: a little dip just after every beat
    k['dip'] = k['dip'] + 14 * math.exp(-((ph - 0.12) / 0.12) ** 2)
    h0, hl, hh = HOP
    if h0 <= m < h0 + hl:                               # the hop: a parabola, feet off the floor
        v = (m - h0) / hl
        k['lift'] = hh * 4 * v * (1 - v)
    return k


def dance_pose(m):
    """Follow-through: the body leads, the hands arrive 0.04 s later and the head 0.06 s later."""
    k = routine_pose(m)
    arms = routine_pose(m - 0.04)
    head = routine_pose(m - 0.06)
    for f in ('L', 'R', 'poleL', 'poleR', 'on_knees'):
        k[f] = arms[f]
    for f in ('head', 'chin'):
        k[f] = head[f]
    return k


# --------------------------------------------------------------------------------------------- the neon sign
FONT = os.path.join(HERE, 'fonts')


def _font(size):
    for f in ('Anton-Regular.ttf', 'BebasNeue-Regular.ttf', 'Bangers-Regular.ttf'):
        p = os.path.join(FONT, f)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', size)


NEON = [(255, 60, 200), (60, 230, 255), (190, 90, 255), (255, 230, 60)]
SIGN_LINES = ('DANCE LOSERS,', "IT'S MY BIRTHDAY")


def neon_layer(t, size=(1080, 1920)):
    """'Dance Losers, It's My Birthday' in flashing neon disco letters above them: each line a glowing tube of
    colour (a wide soft glow, a bright core, a white-hot centre), flashing on the beat and swapping colours every
    bar; the two lines alternate on the off-beats. When the music cuts it buzzes, flickers and dies."""
    W, H = size
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    if t >= CUT + 0.9:
        return img
    bar = int(max(0.0, t - B0) / (BEAT * 4))
    ph = ((t - B0) % BEAT) / BEAT
    flash = 1.0 if ph < 0.18 else 0.72
    for li, txt in enumerate(SIGN_LINES):
        col = NEON[(bar + li * 2) % len(NEON)]
        on = flash if (int((t - B0) / BEAT) + li) % 2 == 0 else 0.8
        if t >= CUT:                                        # the plug pulled: a dying flicker
            dt = t - CUT
            on = (0.0 if int(dt * 24 + li) % 3 == 0 else 0.5) * max(0.0, 1 - dt / 0.9)
        if on <= 0:
            continue
        f = _font(140 if li == 0 else 132)   # Sam, 21 Dec (final): 'make the top text bigger'
        tw = f.getbbox(txt)[2]
        x, y = (W - tw) // 2, 80 + li * 160
        tube = Image.new('L', size, 0)
        ImageDraw.Draw(tube).text((x, y), txt, font=f, fill=255)
        core = tube.filter(ImageFilter.MaxFilter(3))
        outline = Image.new('L', size, 0)
        ImageDraw.Draw(outline).text((x, y), txt, font=f, fill=0, stroke_width=4, stroke_fill=255)
        glow = outline.filter(ImageFilter.GaussianBlur(18))
        a = lambda m, k: m.point(lambda v: int(v * k))
        img.alpha_composite(Image.merge('RGBA', [Image.new('L', size, c) for c in col] + [a(glow, 0.95 * on)]))
        img.alpha_composite(Image.merge('RGBA', [Image.new('L', size, c) for c in col] + [a(outline, on)]))
        img.alpha_composite(Image.merge('RGBA', [Image.new('L', size, 255)] * 3 + [a(tube, 0.85 * on)]))
    return img


# --------------------------------------------------------------------------------------------- the office
# Shocking Behaviour's office and lights, on this song's clock: its lights read S.BEAT and song_clock (t - S.SLAM),
# so they pulse on our beats; nothing of its crash (desk shake, flung things, coffee) ever happens here.
S.BEAT = BEAT
S.SLAM = B0 - BEAT
S.SWIPE = CUT
S.CRASH = 1e9
S.SPOT = dict(S.SPOT)
CAM = S.DANCE_CAM         # the original dance shot's lens, close (Sam, 21 Dec: 'the camera angle is so far away compared to the original')
# The formation as in Shocking (Farage front centre, Jenrick middle left, Braverman middle right, Tice back left),
# spread out so no one's arms reach a neighbour in the widest moves (V arms, slut drops).
S.SPOT.update({'farage': (0.0, 2.75), 'jenrick': (-0.85, 3.4), 'braverman': (0.85, 3.4), 'tice': (-1.3, 4.05)})
S.PHONE_AT = (1.12, 2.1, -135)          # the phone man further right, half out of shot, clear of Braverman
WORKERS = [(i, X, Z, yaw) for i, (_sp, X, Z, yaw) in enumerate(S.WORKERS)]      # the same desks, kit people
PHONE = 5


def seated_worker(img, cam3, i, X, Z, yaw, t):
    """The office watches the dance (Sam, 21 Dec: 'a bit aimless ... facing towards the dancers, delighted, clapping,
    whooping'): turned to the dancers, grinning, clapping on the beat or fists up whooping; when the music cuts,
    hands to faces, stunned."""
    import moves
    sp = staff(i)
    sp['santa'] = i in (0, 2, 3)
    j = moves.seated(dict(sp))
    yaw = 28 if X < 0 else -28                              # turned in towards the dancers
    n = int((S.song_clock(t) - B0) / BEAT) if t < CUT else 0
    beat = (S.song_clock(t) % BEAT) / BEAT
    kind = i % 3
    if t >= CUT:
        for side, sg in (('L', -1), ('R', 1)):
            V.arm_to(j, side, (sg * 40, 40.0, 150.0), 'out', 'fist')           # hands up to the face
        sp['mood'] = 'amazed'
    else:
        sp['mood'] = 'grin' if (i + n // 4) % 2 == 0 else 'sing'
        if kind == 0:                                       # clapping: hands meet in front of the chest on the beat
            gap = 150.0 * abs(math.cos(math.pi * beat)) + 10.0
            for side, sg in (('L', -1), ('R', 1)):
                V.arm_to(j, side, (sg * gap / 2, 300.0, 170.0), 'down', 'palm')
        elif kind == 1:                                     # whooping: one fist pumped up on every beat
            up = 260.0 + 90.0 * math.sin(math.pi * beat)
            V.arm_to(j, 'R', (150.0, -up, 60.0), 'out', 'fist')
            V.arm_to(j, 'L', (-60.0, 300.0, 170.0), 'down', 'palm')
        else:                                               # both fists up
            up = 200.0 + 100.0 * math.sin(math.pi * beat)
            for side, sg in (('L', -1), ('R', 1)):
                V.arm_to(j, side, (sg * 170.0, -up, 40.0), 'out', 'fist')
    x, y, s = cam3.person(X, Z)
    V.person(img, B.Cam(1.0, 540, 960), x, y, s, dict(sp, blink=F.blinking(t, S.BLINKS.get(f'w{i + 1}', ()))), t,
             yaw, j)


def phone_guy(img, cam3, t):
    """The man at the front right filming it all on his phone, seen from behind, phone held up (as in Shocking)."""
    sp = staff(PHONE)
    j = V.standing(sp)
    X, Z, yaw = S.PHONE_AT
    V.arm_to(j, 'R', (20.0, -150.0, 260.0), 'down', 'fist')
    S.PHONE_GUY = dict(S.PHONE_GUY, skin=sp.get('skin', S.PHONE_GUY['skin']))
    j['props'] = [lambda p, j2: S.phone_in_hand(p, j2, t)]
    x, y, s = cam3.person(X, Z)
    V.person(img, B.Cam(1.0, 540, 960), x, y, s, sp, t, yaw, j)


def music_on(t):
    return t < CUT


# --------------------------------------------------------------------------------------------- the ending
# Jenrick's foot catches as he comes up out of the last slut drop (TRIP). He staggers back a step, arms windmilling,
# and his flung-back left arm catches Tice in the chest (TICE_HIT): Tice goes over backwards. Then Jenrick lurches
# forward and right in three stumbling, ever-faster steps, pitches into a dive (DIVE) and slams into Farage's back on
# the downbeat (CUT, the music cut dead): Farage goes face first towards us; Jenrick's flying arms take Braverman's
# legs (BRAV_HIT) and she goes over backwards; Jenrick lands face down where they stood. Each fall is the standing
# body tipped over its feet like a felled post (gravity: the angle grows with the square of the time), then settled
# into the lying kit's pose on the floor (lying.py), with a thud as each lands.
import lying as LY               # noqa: E402
import sets as SETS              # noqa: E402
CAM3D = SETS.Cam((0.0, CAM.h, 0.0), (0.0, CAM.h, 1.0), focal=CAM.foc, shake=(0.0, CAM.horizon - 960.0))
TICE_HIT = TRIP + 0.42
DIVE = CUT                              # the lunge ends slamming into Farage's left side on the downbeat (CUT)
BRAV_HIT = CUT + 0.22                   # Farage's flung shoulders reach Braverman (he goes over fast: T_OF)
BACK_AT = (-0.95, 3.5)                 # where his stagger back takes him (Tice's chest within his arm's reach)
DIVE_FROM = (-0.62, 2.38)              # his feet at the impact: just in front of Farage's left shoulder
T_FALL = 0.6                            # a felled 1.8 m body, standing to floor (pushed: a little quicker than free)
#            who: (start, direction it falls (x, z), lying pose)
# Each fall goes the way it was pushed: Tice backwards (hit in the chest); Jenrick sideways right (his stumble's
# momentum); Farage the way Jenrick hit him (right and a little back), which takes him onto Braverman; she goes over
# backwards and to the right. They land touching, a heap, none through another.
FALLS = {'tice': (TICE_HIT, (-0.93, 0.2), 'back'),
         'jenrick': (CUT + 0.06, (0.98, -0.08), 'face_down'),
         'farage': (CUT, (0.9, 0.44), 'face_down'),
         'braverman': (BRAV_HIT, (0.6, 0.8), 'back')}
# Sam, 21 Dec: 'Jenrick clips through Farage, and Farage topples a second afterwards ... make sure Farage gets knocked
# fucking flat': the hit and Farage's fall are the same instant (CUT); Farage, hit at a run, goes over fastest and is
# carried furthest; Jenrick crumples a beat after, in front of him (nearer us), and stops against him, never through.
# Sam, 21 Dec (final): 'half a second delay between Jenrick hitting and Farage falling': the hit sends Farage over at once
# (a shove, not a slow topple: tilt from the first frame), the others keep the gravity curve.
FALL_EXP = {'tice': 1.7, 'jenrick': 1.7, 'farage': 0.85, 'braverman': 1.7}
T_OF = {'tice': 0.6, 'jenrick': 0.55, 'farage': 0.42, 'braverman': 0.55}
LANDS = {w: FALLS[w][0] + T_OF[w] for w in FALLS}


def _u(d):
    d = np.asarray(d, float)
    return d / np.linalg.norm(d)


def stumble(t):
    """Jenrick from the trip to the dive: (X, Z, key pose). Never steady: each catch of a foot checks him a little."""
    u = t - TRIP
    k0 = KEYS['drop_up']
    if t < TICE_HIT + 0.08:                               # the snag, then the stagger back
        u1 = u / (TICE_HIT + 0.08 - TRIP)
        snag = P((-210, -80, 230), (210, -80, 230), 'out', 'out', lean=22, dip=60, chin=-0.3, mood='scared', wide=110)
        back = P((-330, -120, -160), (260, -240, 60), 'out', 'up', lean=-22, dip=45, chin=-0.6, mood='scared',
                 wide=90, roll=-10)
        if u1 < 0.35:                                     # his left foot hooks the cable: he pitches forward, arms out
            k = blend_keys(k0, snag, ease(u1 / 0.35))
        else:                                             # overbalancing back, hopping on the right foot
            k = blend_keys(snag, back, ease((u1 - 0.35) / 0.65))
        k['mood'] = 'scared'
        v = ease(max(0.0, (u1 - 0.2) / 0.8))
        X = S.SPOT['jenrick'][0] + (BACK_AT[0] - S.SPOT['jenrick'][0]) * v
        Z = S.SPOT['jenrick'][1] + (BACK_AT[1] - S.SPOT['jenrick'][1]) * v
        k['stepL'] = 80 * math.sin(math.pi * min(1.0, u1 / 0.6))     # the caught foot, yanked up behind the cable
        return X, Z, k
    v = max(0.0, min(1.0, (t - TICE_HIT - 0.08) / (DIVE - TICE_HIT - 0.08)))  # the lunge: sideways, ever faster, arms windmilling
    w = v ** 1.5
    X = BACK_AT[0] + (DIVE_FROM[0] - BACK_AT[0]) * w
    Z = BACK_AT[1] + (DIVE_FROM[1] - BACK_AT[1]) * w
    th = 2 * math.pi * (1.6 * v + 0.3)                    # both arms wheeling round, half a turn apart
    arm = lambda ph, sg: (sg * 150 + 230 * math.cos(th + ph), -40 + 330 * math.sin(th + ph), 90)
    k = blend_keys(P((-330, -120, -160), (260, -240, 60), 'out', 'up', lean=-14, dip=30, chin=-0.6, mood='sing',
                     wide=90), P(arm(0.0, -1), arm(math.pi, 1), 'out', 'out', sway=150, hipx=60, lean=14, dip=70,
                                 chin=-0.7, mood='sing', wide=120), ease(min(1.0, v * 2.2)))
    k['L'], k['R'] = arm(0.0, -1), arm(math.pi, 1)
    k['mood'] = 'alarm' if v > 0.85 else 'scared'         # panic all the way across; teeth gritted at the hit
    step = (v * 3.0) % 1.0
    side = 'stepL' if int(v * 3.0) % 2 == 0 else 'stepR'
    k[side] = 90 * math.sin(math.pi * step)
    k['lift'] = 25 * max(0.0, math.sin(math.pi * step * 2)) * v
    return X, Z, k


def body3d(who, t, k, X, Z):
    """The dancer's views pose at t as the lying kit's 3D body, standing at (X, Z) facing us."""
    sp = CAST[who]
    j = build(dict(sp), k)
    return LY.from_views(j, sp, X + j['_sway'] * LY.M, Z, (0.0, -1.0))


def _rot(k, pivot, d, deg):
    """The body tipped `deg` degrees over towards direction d (on the floor), about the floor line through pivot."""
    a = math.radians(deg)
    ax = _u((d[1], 0.0, -d[0]))                            # up x d: tipping about it takes the head towards d
    K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
    R = np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K
    out = LY.Body()
    for n, v in k.items():
        v = np.asarray(v, float)
        out[n] = R @ (v - pivot) + pivot if n in LY.POINTS else R @ v
    return out


_START = {}
TWIST = {'tice': 25.0, 'jenrick': 30.0, 'farage': -40.0, 'braverman': -30.0}     # the spin as each goes over (degrees)
SLIDE = {'tice': 0.25, 'jenrick': 0.3, 'farage': 0.75, 'braverman': 0.3}         # metres carried along
_FLAIL = {}


def _twist(k, pivot, deg):
    a = math.radians(deg)
    R = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    out = LY.Body()
    for n, v in k.items():
        v = np.asarray(v, float)
        out[n] = R @ (v - pivot) + pivot if n in LY.POINTS else R @ v
    return out


def fallen(who, t):
    """('3d', Body, surfaces) for someone falling or down at t (None before their fall)."""
    t0, d, pose = FALLS[who]
    if t < t0:
        return None
    d = _u(d)
    if who not in _START:
        if who == 'jenrick':
            X, Z, k = stumble(t0 - 1e-3)
            k = dict(k, lean=0.0)                         # he goes over sideways, not towards us
        else:
            X, Z = S.SPOT[who]
            k = dance_pose(t0)
        k0 = body3d(who, t0, k, X, Z)
        pv = (np.asarray(k0['anL']) + np.asarray(k0['anR'])) / 2
        pv[1] = 0.0
        _START[who] = (k0, pv)
        fk = dict(k, L=(-290, -230, 90), R=(290, -230, 90), sway=0.0, hipx=0.0, dip=k.get('dip', 0.0) + 40, lean=-8,
                  chin=-0.8, wide=120, knee=0.5, lift=0.0, on_knees=0.0, poleL=V.POLES['out'], poleR=V.POLES['out'])
        fk['stepL'] = fk['stepR'] = 0.0
        _FLAIL[who] = body3d(who, t0, fk, X, Z)
    k0, pv = _START[who]
    T = LANDS[who] - t0
    u = (t - t0) / T
    deg = 86 * min(1.0, u) ** FALL_EXP[who]
    kf = _FLAIL[who]
    kb = LY.blend(k0, kf, ease(u / 0.5)) if u < 0.5 else kf        # the limbs fly out while he goes over: not a statue
    kd = _rot(kb, pv, (d[0], d[1]), deg)
    kd = _twist(kd, pv, TWIST[who] * min(1.0, u) ** 1.5)
    sl = SLIDE[who] * (1 - (1 - min(1.0, (t - t0) / (T + 0.5))) ** 2)   # carried along by his momentum
    for n in kd:
        if n in LY.POINTS:
            kd[n] = np.asarray(kd[n], float) + np.array([d[0] * sl, 0.0, d[1] * sl])
    yaw = math.degrees(math.atan2(-d[1], d[0]))
    px, pz = float(kd['pelvis'][0]), float(kd['pelvis'][2])
    k1, surf = LY.lie(CAST[who], pose, px, pz, yaw)
    if u < 1.0:
        return ('3d', kd, surf)
    v = ease((t - LANDS[who]) / 0.3)
    return ('3d', LY.blend(kd, k1, v), surf)


def dancer_states(t):
    """(who, X, Z, key pose or None, extra) for the four at t; a fallen one carries its 3D body in extra."""
    out = []
    for who in S.DANCERS:
        X, Z = S.SPOT[who]
        f = fallen(who, t) if t >= min(v[0] for v in FALLS.values()) else None
        if f is not None:
            k3 = f[1]
            out.append((who, float(k3['pelvis'][0]), float(k3['pelvis'][2]), None, {'3d': f}))
        elif who == 'jenrick' and t >= TRIP:
            X, Z, k = stumble(t)
            out.append((who, X, Z, k, {}))
        elif t >= CUT and who != 'jenrick':                 # the survivors freeze in their last pose, then look round
            k = blend_keys(dance_pose(CUT), dict(dance_pose(CUT), mood='amazed', chin=0.1),
                           ease((t - CUT - 0.25) / 0.3))
            out.append((who, X, Z, k, {}))
        else:
            out.append((who, X, Z, dance_pose(t), {}))
    return out


def draw_dancer(img, cam3, who, X, Z, k, t, extra):
    if extra.get('3d'):
        _, k3, surf = extra['3d']
        LY.draw(img, CAM3D, k3, CAST[who], t, surfaces=surf)
    else:
        make_person(img, cam3, who, X, Z, k, t)


def sign_wires(img, t):
    """The two thin wires the neon sign hangs from (it is a real sign over the dance floor, not a caption)."""
    if t >= CUT + 0.9 and False:
        return
    d = ImageDraw.Draw(img)
    k = img.size[0] / 1080
    for x in (250, 830):
        d.line([(x * k, 0), (x * k, 150 * k)], fill=(40, 40, 44), width=max(1, int(2 * k)))


def reform_sign(img):
    """A Reform UK HQ board hung from the ceiling on the right (Sam, 21 Dec): Reform turquoise, white lettering."""
    W, H = img.size
    k = W / 1080
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = 760 * k, 470 * k, 1050 * k, 640 * k
    for x in (800, 1010):
        d.line([(x * k, 0), (x * k, y0)], fill=(40, 40, 44), width=max(1, int(2 * k)))
    d.rounded_rectangle([x0, y0, x1, y1], radius=int(10 * k), fill=(18, 182, 207), outline=(8, 90, 105), width=max(1, int(4 * k)))
    f1, f2 = _font(int(64 * k)), _font(int(46 * k))
    for txt, f, cy in (('REFORM UK', f1, (y0 + 55 * k)), ('HQ', f2, (y0 + 128 * k))):
        tw = f.getbbox(txt)[2]
        d.text(((x0 + x1) / 2 - tw / 2, cy - f.getbbox(txt)[3] / 2), txt, font=f, fill=(255, 255, 255))


# --------------------------------------------------------------------------------------------- Christmas (Sam, 21 Dec)
import people_hats as _PH            # noqa: E402
_XM = [(215, 40, 50), (240, 200, 60), (60, 200, 120), (70, 160, 240), (240, 110, 200)]


_MEASURING = []


def santa_hat(p, view, sp, hx, hy):
    """views.HEAD_WEAR: a red Santa hat, white fur band, a white bobble flopped to one side."""
    if not sp.get('santa') or _MEASURING:
        return
    _MEASURING.append(1)                   # the hat box is measured on the bare head: no hat while measuring
    try:
        l, r, t = _PH.head_box(sp, view)
    finally:
        _MEASURING.pop()
    H = -t
    top, brow = hy + t - 0.2 * H, hy + t + 0.5 * H
    w = r - l
    cx = hx + (l + r) / 2
    cone = [(hx + l - 6, brow), (hx + l + 0.1 * w, top + 0.5 * H), (cx + 0.1 * w, top + 0.1 * H),
            (cx + 0.55 * w, top + 0.45 * H), (cx + 0.5 * w, top + 0.7 * H), (hx + r + 6, brow)]
    p.poly(_PH.curve(cone, 3), (200, 30, 44), _PH.INK, 2.2)
    p.poly([(hx + l - 9, brow - 0.18 * H), (hx + r + 9, brow - 0.18 * H), (hx + r + 8, brow + 7), (hx + l - 8, brow + 7)],
           (246, 244, 238), _PH.INK, 2.2)
    bx, by = cx + 0.55 * w, top + 0.78 * H
    p.poly(_PH.curve([(bx - 12, by), (bx, by - 12), (bx + 12, by), (bx, by + 12)], 3), (250, 250, 246), _PH.INK, 2.0)


if santa_hat not in V.HEAD_WEAR:
    V.HEAD_WEAR.append(santa_hat)


def _tree(d, k, x, y, h, t):
    """A decorated tree, foot at (x, y), h tall (pixels): green tiers, baubles, twinkling lights, a gold star. When
    Jenrick's foot yanks its light string the tree is pulled over towards him, then rocks back (a damped wobble)."""
    ink = (24, 40, 30)
    u = t - TRIP
    lean = 0.0 if u < 0 else 0.22 * math.exp(-u / 0.45) * math.cos(u * 11.0) * min(1.0, u / 0.08)
    _d = d

    class _Lean:                                         # every point of the tree skewed over its foot by `lean`
        def _p(self, pts):
            return [(px + (y - py) * math.tan(lean), py) for px, py in pts]

        def polygon(self, pts, **kw):
            _d.polygon(self._p(pts), **kw)

        def ellipse(self, box, **kw):
            (cx, cy), = self._p([((box[0] + box[2]) / 2, (box[1] + box[3]) / 2)])
            rx, ry = (box[2] - box[0]) / 2, (box[3] - box[1]) / 2
            _d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], **kw)

        def rectangle(self, box, **kw):
            x0, y0, x1, y1 = box
            _d.polygon(self._p([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), fill=kw.get('fill'), outline=kw.get('outline'))
    d = _Lean()
    d.rectangle([x - 0.05 * h, y - 0.1 * h, x + 0.05 * h, y], fill=(110, 76, 50), outline=ink, width=max(1, int(2 * k)))
    tiers = [(0.1, 0.5, 0.36), (0.3, 0.72, 0.28), (0.52, 0.93, 0.2)]
    for b, tp, hw in tiers:
        d.polygon([(x - hw * h, y - b * h), (x + hw * h, y - b * h), (x, y - tp * h)], fill=(34, 130, 66), outline=ink)
    rng = np.random.default_rng(5)
    for n in range(22):
        tier = tiers[n % 3]
        yy = rng.uniform(tier[0] + 0.05, tier[1] - 0.08)
        frac = (tier[1] - yy) / (tier[1] - tier[0])
        xx = rng.uniform(-1, 1) * tier[2] * frac * 0.8
        on = ((int(S.song_clock(t) / BEAT) + n) % 3 != 0 or t >= CUT) and not _tugged(t, n)
        c = _XM[n % 5] if on else (80, 80, 70)
        r = 0.022 * h
        d.ellipse([x + xx * h - r, y - yy * h - r, x + xx * h + r, y - yy * h + r], fill=c, outline=ink)
    sx, sy, r = x, y - 0.96 * h, 0.07 * h
    star = [(sx + (r if i % 2 == 0 else r * 0.45) * math.sin(i * math.pi / 5), sy - (r if i % 2 == 0 else r * 0.45) * math.cos(i * math.pi / 5)) for i in range(10)]
    d.polygon(star, fill=(250, 210, 60), outline=ink)


# The trip's cause, in view from the first frame (Sam, 21 Dec: "make his initial trip more believable and evidenced"):
# the tree's fairy-light string runs across the dance floor to a socket off the bottom left, straight between
# Jenrick's feet. Coming up out of the last slut drop his left foot hooks it: the string goes taut from the tree to his
# lifted shoe and every light on it and the tree stutters; then it lies where his foot dragged it.
CABLE_A, CABLE_E = (-2.25, 7.0), (-0.2, 1.4)            # the tree's foot; the socket, off the bottom of the picture
SNAG = 0.5                                              # seconds the foot holds it


def _tugged(t, n):
    """The lights stutter while the string is yanked."""
    return TRIP <= t < TRIP + SNAG + 0.15 and int((t - TRIP) * 30 + n) % 3 != 0


def _cable_path(t):
    """(points behind Jenrick, points in front of him): (X, Z, Y) metres along the string at t."""
    if t < TRIP:
        return [CABLE_A, CABLE_E], []
    X, Z, k = stumble(min(t, TRIP + SNAG))
    fx, fz = X - 0.2, Z
    if t < TRIP + SNAG:                                  # taut, up to his caught shoe
        h = k.get('stepL', 0.0) * V.M_PER_UNIT + 0.04
        return [CABLE_A + (0.0,), (fx, fz, h)], [(fx, fz, h), CABLE_E + (0.0,)]
    return [CABLE_A, (fx, fz), CABLE_E], []              # dropped where he dragged it


def _string(d, k, cam3, pts, t):
    pts = [p if len(p) == 3 else (p[0], p[1], 0.0) for p in pts]
    sc = []
    for (x0, z0, y0), (x1, z1, y1) in zip(pts, pts[1:]):
        for i in range(24):
            u = i / 24
            sc.append(cam3.pt(x0 + (x1 - x0) * u, z0 + (z1 - z0) * u, y0 + (y1 - y0) * u))
    x1, z1, y1 = pts[-1]
    sc.append(cam3.pt(x1, z1, y1))
    sc = [(float(x) * k, float(y) * k) for x, y in sc]
    d.line(sc, fill=(30, 30, 34), width=max(4, int(10 * k)), joint='curve')        # a white flex, dark-edged:
    d.line(sc, fill=(240, 240, 236), width=max(2, int(6 * k)), joint='curve')     # it reads on the coloured floor
    for n, (x, y) in enumerate(sc[3::6]):                 # a bulb every so often: it is a string of lights
        lit = ((int(S.song_clock(t) / BEAT) + n) % 2 == 0 or t >= CUT) and not _tugged(t, n)
        c = _XM[n % 5] if lit else (90, 90, 80)
        r = 9 * k
        d.ellipse([x - r, y - r, x + r, y + r], fill=c, outline=(30, 30, 34))


def cable_front(img, cam3, t):
    """The taut string's run from his shoe towards us, drawn over him (it is in front of his leg)."""
    front = _cable_path(t)[1]
    if front:
        _string(ImageDraw.Draw(img), img.size[0] / 1080, cam3, front, t)


def christmas(img, cam3, t):
    """Fairy lights across the glass wall, a tree at the back left, tinsel and a wreath on the Reform board."""
    W, H = img.size
    k = W / 1080
    d = ImageDraw.Draw(img)
    for x0, x1 in ((-20, 540), (540, 1100)):              # two drooping strings of lights along the glass wall
        pts = [(x0 + (x1 - x0) * u / 24, 700 + 46 * math.sin(math.pi * u / 24)) for u in range(25)]
        d.line([(x * k, y * k) for x, y in pts], fill=(30, 30, 34), width=max(1, int(2 * k)))
        for n, (x, y) in enumerate(pts[1:-1:2]):
            lit = ((int(S.song_clock(t) / BEAT) + n) % 2 == 0 or t >= CUT) and not _tugged(t, n)
            c = _XM[n % 5] if lit else (90, 90, 80)
            d.ellipse([(x - 6) * k, (y + 2) * k, (x + 6) * k, (y + 18) * k], fill=c, outline=(30, 30, 34))
    X, Z = CABLE_A
    x, y = cam3.pt(X, Z)
    _tree(d, k, x * k, y * k, cam3.foc / Z * 2.3 * k, t)
    for n in range(14):                                     # tinsel along the top of the Reform board
        x = (760 + n * 21) * k
        d.line([(x, 470 * k), (x + 10 * k, 458 * k)], fill=_XM[n % 5], width=max(2, int(5 * k)))
    d.ellipse([1020 * k, 440 * k, 1068 * k, 488 * k], outline=(30, 120, 60), width=max(2, int(8 * k)))   # a wreath
    for n in range(5):
        a = n * 1.25
        d.ellipse([(1044 + 22 * math.cos(a) - 4) * k, (464 + 22 * math.sin(a) - 4) * k,
                   (1044 + 22 * math.cos(a) + 4) * k, (464 + 22 * math.sin(a) + 4) * k], fill=(215, 40, 50))


def dance_frame(t):
    cam3 = CAM
    img = S.room(cam3)
    reform_sign(img)
    christmas(img, cam3, t)
    on = music_on(t)
    if on:
        S.pop_lights(img, t, cam3)
        S.ring_lights(img, cam3, S.song_clock(t))
    _string(ImageDraw.Draw(img), img.size[0] / 1080, cam3, _cable_path(t)[0], t)   # the light string, over the floor's pools
    for i, X, Z, yaw in sorted(WORKERS, key=lambda w: -w[2]):
        seated_worker(img, cam3, i, X, Z, yaw, t)
    for who, X, Z, k, extra in sorted(dancer_states(t), key=lambda q: -q[2]):
        draw_dancer(img, cam3, who, X, Z, k, t, extra)
    cable_front(img, cam3, t)
    S.crash_desk(img, cam3, t, top_only=None)
    phone_guy(img, cam3, t)
    if on:
        tint = Image.new('RGBA', img.size, S.wash_colour(S.song_clock(t)) + (22,))
        img.alpha_composite(tint)
        if (S.song_clock(t) % BEAT) / BEAT < 0.12:
            img.alpha_composite(Image.new('RGBA', img.size, (255, 255, 255, 70)))
    return img


def picture(t):
    return dance_frame(t)


THANKS = "thanks for watching my stupid jokes!"


def thanks_line(img, t):
    """Sam, 21 Dec: a new line at the bottom, on the whole film."""
    a = 1.0                                           # on the whole film (Sam, 21 Dec)
    W, H = img.size
    k = W / 1080
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = _font(int(64 * k))
    tw = f.getbbox(THANKS)[2]
    x, y = (W - tw) / 2, 1390 * k                     # inside the phone's safe area (above y 1500)
    d.text((x, y), THANKS, font=f, fill=(255, 255, 255, int(255 * a)), stroke_width=max(2, int(5 * k)),
           stroke_fill=(20, 20, 30, int(255 * a)))
    img.alpha_composite(lay)


def overlay(img, t):
    sign_wires(img, t)
    thanks_line(img, t)
    img.alpha_composite(neon_layer(t, img.size))
    return img


SHOTS = [('dance', 0.0, DUR)]          # one wide shot, as Shocking's dance


def shot_of(t):
    return 'dance'


def cam_for(t):
    return CAM3D


def frame_image(t):
    return overlay(picture(t), t)


def stills_sheet(out, times, w=360):
    ims = [frame_image(t).convert('RGB').resize((w, int(w * 16 / 9))) for t in times]
    sheet = Image.new('RGB', (w * len(ims), int(w * 16 / 9) + 30), (20, 20, 20))
    for i, (t, im) in enumerate(zip(times, ims)):
        sheet.paste(im, (i * w, 30))
        ImageDraw.Draw(sheet).text((i * w + 6, 8), f'{t:.2f}s', fill=(255, 255, 255))
    sheet.save(out, quality=88)
    print(out)


# --------------------------------------------------------------------------------------------- the sound
def load_song():
    """Sam's screen recording's sound, as the film's mono track at the film's rate."""
    import imageio_ffmpeg
    raw = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-v', 'error', '-i', SONG, '-ac', '1', '-ar', str(SR),
                          '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)


def thud(rng, heavy=1.0):
    """A body hitting an office floor: a low thump, a short slap of cloth and limbs on carpet tiles."""
    n = int(0.5 * SR)
    tt = np.arange(n) / SR
    x = np.sin(2 * np.pi * 62 * tt) * np.exp(-tt * 12) + 0.6 * np.sin(2 * np.pi * 105 * tt) * np.exp(-tt * 18)
    slap = np.convolve(rng.standard_normal(n), np.ones(8) / 8, 'same') * np.exp(-tt * 35)
    return (x + 0.8 * slap) * heavy


def soundtrack(stems=False):
    """The song from the first frame, cut dead on the impact (CUT: a 6 ms edge, no click), then silence but for the
    bodies: Tice's thud first (under the music), then Jenrick, Farage and Braverman landing one after another."""
    n = int((DUR + 0.3) * SR)
    mix = np.zeros(n)
    song = load_song()
    s1 = min(len(song), int(CUT * SR))
    seg = song[:s1].copy() * 0.9
    f = int(0.006 * SR)
    seg[-f:] *= np.linspace(1, 0, f)
    mix[:len(seg)] += seg
    rng = np.random.default_rng(21)
    hit = thud(rng, 0.7)                                   # Jenrick's body slamming into Farage, on the cut
    i = int(CUT * SR)
    mix[i:i + len(hit)] += hit[:n - i] * 0.8
    for who, heavy in (('tice', 0.6), ('jenrick', 1.0), ('farage', 1.1), ('braverman', 0.8)):
        x = thud(rng, heavy)
        i = int(LANDS[who] * SR)
        mix[i:i + len(x)] += x[:n - i]
    end = int(DUR * SR)
    mix, g = MA.master(mix, end)
    mix[end:] = 0
    return (mix, mix * 0, mix) if stems else mix


def set_ss(v):
    """The drawing scale for both engines: burnham (the flat people, the office) and body (the lying kit's 3D
    people read body.SS; left at 2 they came out twice the size, half off the picture)."""
    B.SS = v
    body.SS = v


def main():
    a = sys.argv[1:]
    if a[0] == 'poses':
        set_ss(1)
        poses_sheet(a[1], *(a[2:3] or ['farage']))
    elif a[0] == 'sheet':
        set_ss(1)
        stills_sheet(a[1], [float(x) for x in a[2:]])
    elif a[0] == 'final':
        small = '--small' in a
        E.render(NAME, a[1], size=(540, 960) if small else (1080, 1920), ss=1 if small else 2, fps=FPS, dur=DUR,
                 picture=picture, overlay=overlay, shot_of=shot_of, sound=soundtrack, write_wav=MA.write_wav,
                 set_ss=set_ss, crf=26 if small else 20, stamp=False if '--nostamp' in a else None, reuse='--reuse' in a,
                 redo=tuple(a[a.index('--redo') + 1].split(',')) if '--redo' in a else (),
                 span=(float(a[a.index('--span') + 1]), float(a[a.index('--span') + 2])) if '--span' in a else (START, DUR))


if __name__ == '__main__':
    main()


def caption_at(t):
    """No added captions (Sam, 21 Dec: Y): the film has no spoken words; its one line of writing is drawn in the picture."""
    return None
