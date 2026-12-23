#!/usr/bin/env python3
"""MAP  blocks_scene: the TEST SCENE (building-blocks trial, 22 Dec; Sam's pick 4 of seven): ten seconds, two invented
people, one cafe. Every later change to a drawing tool is drawn on it, so old and new can be put side by side.
It is a trial piece, apart from the kit: it imports the kit and edits none of it.

THE SCRIPT (12 drawings a second, 120 drawings)
  s1  0.0-2.6  wide      Len stands with a full cup; Dot sits at the table; her bag lies on the floor between them.
                         LEN: "Forty years a waiter. Never dropped a cup."
  s2  2.6-3.9  Dot, near her eyes drop to the bag, then she points at it. DOT: "Mind the bag."
  s3  3.9-6.3  wide      He walks to the table looking at her, not the floor; his foot catches the bag (4.75), three
                         stumbling steps, the coffee leaves the cup, he steadies himself: the cup still in his hand.
  s4  6.3-7.4  Dot, near her shock from the trip (she jumped as he fell), and it turns into a grin.
  s5  7.4-10   wide      He sits down with dignity, coffee all down his shirt, and holds up the cup.
                         LEN: "Not one cup." She looks at the shirt, and laughs.

  ACTING  len_at(t) / dot_at(t): dict(x, d, yaw, sp, j, head_yaw): change a person here
  picture(t)          one drawing, no captions (1080 x 1920)        overlay(img, t)  the caption on it
  HOOKS               [fn(t, shot, people)] called before the drawing (a tool on trial swaps a person here;
                      people = {'len': dict, 'dot': dict, 'bag': dict}); AFTER: [fn(t, shot, img, people)] on the picture
  sound()             (samples, rate): two computer voices standing in, footsteps, the trip, the splash
  render(OUT)         the film as MP4; --fps 12

    python3 source/blocks_scene.py render OUT.mp4 [--small] [--record REC.json]      python3 source/blocks_scene.py frame T OUT.jpg
"""
import json
import math
import os
import subprocess
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import numpy as np                            # noqa: E402
from PIL import Image                         # noqa: E402
import people as P                            # noqa: E402
import people_parts as PP                     # noqa: E402
import people_hats                            # noqa: E402,F401
import places as PL                           # noqa: E402
import moves as M                             # noqa: E402
import mouths                                 # noqa: E402
from ink import INK                           # noqa: E402

B, V = PP.B, PP.V
NAME = 'blocks-scene'
FPS, DUR = 12, 10.0
SR = 44100
SHOTS = [('s1', 0.0, 2.6), ('s2', 2.6, 3.9), ('s3', 3.9, 6.3), ('s4', 6.3, 7.4), ('s5', 7.4, 10.0)]
LINES = [dict(who='len', text='Forty years a waiter. Never dropped a cup.', start=0.25, end=2.45),
         dict(who='dot', text='Mind the bag.', start=2.95, end=3.75),
         dict(who='len', text='Not one cup.', start=8.65, end=9.45)]
TRIP, SPLASH, STEADY = 4.75, 5.05, 5.6       # the foot meets the bag; the coffee lands on him; he has his balance
SIT0, SIT1 = 7.5, 8.45

# ---- the cafe, in metres: x across, d from the lens, z up. One room, two cameras.
FLOOR_D = 4.4                                 # everyone acts on this line
LEN_X, BAG_X, CHAIR_X, TABLE_X, DOT_X = -1.02, -0.46, 0.02, 0.5, 1.0
CAMS = {'wide': PL.LevelCam(1.25, 815, 1690), 'dot': PL.LevelCam(1.12, 790, 4100, 540 - 0.86 * 932)}
VIEW = {'s1': 'wide', 's2': 'dot', 's3': 'wide', 's4': 'dot', 's5': 'wide'}
_CAST, HOOKS, AFTER = {}, [], []
CUP = (244, 244, 240)
COFFEE = (104, 62, 36)


def cast():
    if not _CAST:
        from satire_style import install_circle_hands
        install_circle_hands(B)
        c = P.install(dict(P.load(NAME)))
        c['len'].update(kit_hat='beanie', hat_c=((176, 40, 44), (130, 26, 32)))
        for w in c.values():
            w['_faithful'] = True                 # turned heads act with the face's own settings
        B.SS = 1
        _CAST.update(c)
    return _CAST


def shot_of(t):
    return next((n for n, a, b in SHOTS if a <= t < b), SHOTS[-1][0])


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def bump(t, a, b, rise=0.15, fall=0.3):
    return ease((t - a) / rise) * (1 - ease((t - b) / fall))


# ================================================================================================ the voices
def _espeak(text, voice, pitch, speed):
    p = f'/tmp/blocks-voice-{abs(hash((text, voice, pitch, speed)))}.wav'
    subprocess.run(['espeak-ng', '-v', voice, '-p', str(pitch), '-s', str(speed), '-w', p, text], check=True)
    with wave.open(p) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
        r = w.getframerate()
    keep = np.nonzero(np.abs(x) > 0.02)[0]
    x = x[keep[0]:keep[-1]]
    return np.interp(np.arange(0, len(x) / r, 1 / SR), np.arange(len(x)) / r, x)


_VOICE = {}


def voice(n):
    """Line n's stand-in voice, squeezed to its slot (computer speech: Sam's real recordings are never used in tests)."""
    if n not in _VOICE:
        ln = LINES[n]
        v, pitch, sp = ('en-gb', 28, 165) if ln['who'] == 'len' else ('en-gb+f3', 62, 160)
        x = _espeak(ln['text'], v, pitch, sp)
        want = ln['end'] - ln['start']
        if len(x) / SR > want:
            x = _espeak(ln['text'], v, pitch, int(sp * len(x) / SR / want * 1.03))
        _VOICE[n] = x / max(1e-6, np.abs(x).max()) * 0.7
    return _VOICE[n]


_TRACK = {}


def mouth(who, t):
    """The mouth's shape for who at t from the voice ('' when silent)."""
    for n, ln in enumerate(LINES):
        a = ln['start']
        if ln['who'] != who or not a - 0.1 <= t < ln['end'] + 0.1:
            continue
        if n not in _TRACK:
            x = voice(n)
            env = np.array([np.sqrt(np.mean(x[i:i + SR // 100] ** 2)) for i in range(0, len(x), SR // 100)])
            env = env / max(1e-6, env.max())
            on = env > 0.08
            st, i = [], 0
            while i < len(on):
                if on[i]:
                    k = i
                    while k < len(on) and on[k:k + 12].any():
                        k += 1
                    st.append((i / 100, k / 100))
                    i = k
                i += 1
            _TRACK[n] = mouths.track(ln['text'], st, env)
        s = mouths.at(_TRACK[n], t - a)
        return '' if s == 'rest' else 'v:' + s
    return ''


# ================================================================================================ the props
def cup_prop(sp, side='R', full=True):
    """A cafe mug in the hand: held upright, the hand's fingers drawn over it."""
    k = 1.0

    def draw(p, j2):
        x, y = j2['wr' + side]
        y -= 6
        w, h = 34 * k, 58 * k
        p.poly([(x - w, y - h), (x + w, y - h), (x + w * 0.86, y + h * 0.5), (x - w * 0.86, y + h * 0.5)], CUP, INK, 2.6)
        p.ell(x, y - h, w, 9, COFFEE if full else (210, 208, 202), INK, 2.2)
        p.ell(x, y + 2, 25, 23, sp['skin'], INK, 2.6)
    return draw


def stain_prop(k):
    """Coffee down the shirt front, in the torso's own frame, k 0-1 of its full size."""
    def draw(p, view, sp):
        cx = {'front': 0, 'three': 34, 'side': 46}.get(view, 0)
        if view in ('back', 'three_back') or k <= 0:
            return
        w = 62 * k * (0.7 if view == 'side' else 1.0)
        pts = [(cx - w * 0.8, 150), (cx - w * 0.2, 122), (cx + w * 0.7, 138), (cx + w, 200), (cx + w * 0.75, 262),
               (cx + w * 0.55, 330 * (0.7 + 0.3 * k)), (cx + w * 0.3, 270), (cx + w * 0.02, 372 * (0.6 + 0.4 * k)),
               (cx - w * 0.25, 280), (cx - w * 0.6, 312), (cx - w, 220)]
        p.poly(pts, COFFEE, (74, 42, 24), 1.6)
    return draw


def bag(img, L, x, d, lift=0.0, k=1.0):
    """Dot's shoulder bag on the floor, its strap in a loop towards him."""
    cam = B.Cam(1.0, 540, 960)
    p = B.Pen(img, cam)
    q = lambda dx, z: L.p(x + dx * k, d, z * k + lift)                                  # noqa: E731
    from ink import open_curve
    pts = [q(-0.17, 0.02), q(-0.3, 0.03), q(-0.34, 0.075), q(-0.24, 0.13), q(-0.1, 0.17)]
    p.line(pts, INK, 11)
    p.line(pts, (150, 84, 46), 6)
    p.poly([q(-0.17, 0.0), q(0.19, 0.0), q(0.16, 0.23), q(-0.13, 0.23)], (176, 100, 54), INK, 3.0)
    p.poly([q(-0.14, 0.23), q(0.165, 0.23), q(0.17, 0.12), q(0.015, 0.075), q(-0.15, 0.12)], (150, 84, 46), INK, 2.4)
    p.ell(*q(0.012, 0.1), 5, 5, (226, 190, 90), INK, 1.6)
    return [*q(-0.35, 0.25), *q(0.2, 0.0)]


def drops(img, L, t, x):
    """The coffee in the air between the trip and the splash."""
    u = (t - (TRIP + 0.06)) / (SPLASH - TRIP + 0.05)
    if not 0 <= u <= 1:
        return
    p = B.Pen(img, B.Cam(1.0, 540, 960))
    for i, (dx, dz, r) in enumerate([(0, 0, 12), (0.09, 0.05, 8), (-0.07, 0.07, 9), (0.04, 0.12, 6), (-0.13, 0.01, 6)]):
        z = 1.12 + dz + 0.6 * u - 0.65 * u * u
        X, Y = L.p(x + 0.5 - 0.3 * u + dx * (0.4 + u), FLOOR_D, z)
        p.ell(X, Y, r, r * 1.25, COFFEE, (74, 42, 24), 1.6)


# ================================================================================================ the acting
def _face(sp, **kw):
    s = dict(sp)
    s.update(kw)
    return s


def blink(t, times):
    return 1.0 if any(0 <= t - b < 0.13 for b in times) else 0.0


def len_at(t):
    """Len at t: where he stands (metres), the way he faces, his pose and face."""
    sp = cast()['len']
    s = shot_of(t)
    j = V.standing(sp)
    x, yaw, hy, face = LEN_X, 45, 45, {}
    full = t < TRIP + 0.08
    if s in ('s1', 's2'):
        beat = M.word_beat(t, [0.3, 0.75, 1.55, 2.0], rise=0.16, fall=0.42)
        V.arm_to(j, 'R', (150, 205 - 45 * beat, 190), 'down', 'fist')
        chest = bump(t, 1.35, 2.3, 0.25, 0.35)                 # the free hand to the heart on "Never"
        V.arm_to(j, 'L', (-8 - 150 * (1 - chest), 150 + 300 * (1 - chest), 90), 'out', 'palm' if chest > 0.5 else 'fist')
        j['lean'] = -3 * chest - 1.2 * beat
        j['head_dy'] = -5 * chest + 3 * beat
        face = dict(brow_up=0.015 + 0.02 * chest, lid4=0.2 * chest, corners=0.7 + 0.6 * chest, squint=0.2, look=0.35)
    elif s == 's3':
        if t < TRIP:
            x = LEN_X + 0.62 * 0.9 * (t - 3.9)
            j = _walk(sp, t)
            V.arm_to(j, 'R', (120, 190, 200), 'down', 'fist')
            face = dict(corners=1.0, brow_up=0.02, look=0.2, squint=0.2)
        else:
            x, j, face = _stumble(sp, t)
        yaw = hy = 90
    else:
        yaw = hy = 45
        x = CHAIR_X - 0.02
        u = ease((t - SIT0) / (SIT1 - SIT0))
        j = M.sit_down(sp, u)
        if u > 0.8:
            j = M.mix_poses(j, M.seated(sp), ease((u - 0.8) / 0.2))
            j['seated'] = True
        up = ease((t - 8.55) / 0.3)
        V.arm_to(j, 'R', (150 + 14 * up, 200 - 130 * up, 200), 'down', 'fist')
        face = dict(brow_up=0.045 * up, lid4=0.4, corners=0.9 * up, look=0.3)
        j['chair_draw'] = lambda *a, **k: None
        x -= 0.0
    if s != 's3':
        _breath(j, t)
    m = mouth('len', t)
    if m:
        face['mouth'] = m
    sp = _face(sp, blink=blink(t, [1.2, 2.5, 8.2, 9.6]), **face)
    j['props'] = list(j.get('props', [])) + [cup_prop(sp, 'R', full)]
    j['grip'] = set(j.get('grip', ())) | {'R'}
    if t >= SPLASH:
        j['body_props'] = list(j.get('body_props', [])) + [stain_prop(ease((t - SPLASH) / 0.5) if s == 's3' else 1.0)]
    return dict(x=x, d=FLOOR_D, yaw=yaw, head_yaw=hy, sp=sp, j=j)


def _stumble(sp, t):
    """The trip: the back foot is caught by the bag, the body goes on over it, three catching steps, he steadies. Every
    foot is planted in the ROOM (metres from where the trip began) and swings through the air between, so none slides."""
    A, U = V.ANKLE_Y, V.M_PER_UNIT
    x0 = LEN_X + 0.62 * 0.9 * (TRIP - 3.9)
    g = _walk(sp, TRIP)
    b, f = ('L', 'R') if g['footL'][2] < g['footR'][2] else ('R', 'L')            # the back foot (caught), the front one
    bz, fz = g['foot' + b][2] * U, g['foot' + f][2] * U
    # time, body dx, lean, dip, head, back foot x, front foot x, near hand, cup hand
    keys = [(TRIP, 0.0, 2, 6, 0, bz, fz, (-120, 330, -60), (120, 190, 200)),
            (TRIP + 0.12, 0.06, 14, 16, 6, bz, fz, (-130, 210, -200), (130, 80, 250)),
            (TRIP + 0.30, 0.19, 26, 40, 9, 0.40, fz, (-130, 90, -270), (150, -20, 260)),
            (TRIP + 0.52, 0.31, 21, 36, 4, 0.40, 0.55, (-130, 190, -200), (150, 40, 260)),
            (TRIP + 0.74, 0.38, 9, 24, 0, 0.40, 0.55, (-150, 350, -60), (150, 70, 250)),
            (TRIP + 1.00, 0.40, -5, 10, -3, 0.40, 0.42, (-150, 420, 40), (150, 100, 230)),
            (TRIP + 1.34, 0.40, 1, 0, 0, 0.40, 0.42, (-150, 430, 50), (130, 190, 200))]
    k = max(i for i, q in enumerate(keys) if q[0] <= t + 1e-9)
    p, q = keys[k], keys[min(k + 1, len(keys) - 1)]
    u = ease((t - p[0]) / max(1e-6, q[0] - p[0]))
    mix = lambda m, n: tuple(i + (j - i) * u for i, j in zip(m, n)) if isinstance(m, tuple) else m + (n - m) * u   # noqa: E731
    dx, lean, dip, hd = (mix(p[i], q[i]) for i in (1, 2, 3, 4))
    j = V.standing(sp)
    j['lean'], j['bob'], j['head_dy'] = lean, dip, hd
    for sd, i in ((b, 5), (f, 6)):
        up = 46 * math.sin(math.pi * u) if abs(p[i] - q[i]) > 0.01 else 0.0
        j['foot' + sd] = ((-1 if sd == 'L' else 1) * 60, A - dip - up, (mix(p[i], q[i]) - dx) / U)
    V.arm_to(j, 'L', mix(p[7], q[7]), 'out', 'fist')
    V.arm_to(j, 'R', mix(p[8], q[8]), 'down', 'fist')
    scared = t < STEADY + 0.05
    face = dict(wide=0.5, brow_up=0.09, jaw=0.8) if scared else dict(brow_up=0.02, lid4=0.3, corners=0.2)
    return x0 + dx, j, face


def _walk(sp, t):
    v, sps = 0.62 * 0.9, M.GAITS['walk']['sps']
    return M.gait(sp, t - 3.9 + 0.12, 'walk', stride=v / sps / V.M_PER_UNIT)


def _shock(j, jump, grin):
    """Dot's start: back in her chair, both hands up; the grin lets the far hand down."""
    j['lean'] = -7 * jump * (1 - 0.7 * grin)
    j['head_dy'] = -7 * jump * (1 - grin)
    V.arm_to(j, 'L', (-60 + 50 * jump, 400 - 240 * jump, 215 - 110 * jump), 'out', 'palm')
    V.arm_to(j, 'R', (80 + 20 * jump * (1 - grin), 395 - 250 * jump * (1 - grin), 215), 'out', 'palm' if jump > 0.5 else 'fist')


def _breath(j, t, phase=0.0):
    """Nobody is a statue: a slow breath lifts the chest a little, whatever else they do."""
    j['bob'] = j.get('bob', 0.0) + 2.6 * math.sin(2 * math.pi * (t / 3.1 + phase))


def dot_at(t):
    """Dot at t: seated at the table the whole scene, facing him."""
    sp = cast()['dot']
    s = shot_of(t)
    j = M.seated(sp)
    j['chair_draw'] = lambda *a, **k: None
    face = dict(corners=0.4, look=0.3)
    hy = -45
    V.arm_to(j, 'L', (-60, 400, 215), 'back', 'fist')
    V.arm_to(j, 'R', (80, 395, 215), 'back', 'fist')
    if s == 's1':
        face = dict(corners=0.6, lid4=0.15 + 0.3 * bump(t, 1.5, 2.6), brow_up=0.02, look=0.3)
    elif s == 's2':
        down = ease((t - 2.66) / 0.17)
        pt = ease((t - 2.88) / 0.25)
        face = dict(gaze_dy=0.85 * down, look=0.3 + 0.2 * down, brow_up=0.05 * down, wide=0.15 * down, corners=-0.3 * down)
        j['head_dy'] = 5 * down
        if pt > 0:
            to = tuple(a + (b - a) * pt for a, b in zip((-60, 400, 215), (-90, 205, 400)))
            V.arm_to(j, 'L', to, 'down', 'point' if pt > 0.35 else 'fist')
        j['lean'] = 6 * pt
    elif s == 's3':
        face = dict(brow_up=0.07, wide=0.4, look=0.3) if t > TRIP + 0.15 else dict(brow_up=0.03, look=0.4, gaze_dy=0.3)
        jump = ease((t - TRIP - 0.17) / 0.14)
        if jump > 0:
            _shock(j, jump, 0.0)
            face = dict(wide=0.5 * jump, brow_up=0.09 * jump, look=0.3, jaw=0.8 * jump)
    elif s == 's4':
        grin = ease((t - 6.72) / 0.22)
        _shock(j, 1.0, grin)
        face = dict(wide=0.5 * (1 - grin), brow_up=0.09 * (1 - 0.6 * grin), look=0.3,
                    jaw=0.8 if grin < 0.4 else 0.0, corners=0.3 + 1.2 * grin, squint=0.5 * grin)
    else:
        laugh = ease((t - 9.5) / 0.12)
        look = ease((t - 8.95) / 0.15)
        face = dict(gaze_dy=0.7 * look * (1 - laugh), brow_up=0.05 * look, corners=0.3 + 1.2 * laugh, look=0.35,
                    squint=0.5 * laugh, jaw=0.45 if laugh > 0.4 else 0.0)
        if laugh > 0:
            j['bob'] = j['bob'] + 0
            j['head_dy'] = 5 * abs(math.sin((t - 9.5) * 2 * math.pi * 2.6))
            j['lean'] = -4 * laugh
    _breath(j, t, 0.35)
    if s == 's1':
        j['head_dy'] = 5 * bump(t, 1.0, 1.1, 0.2, 0.25)
    m = mouth('dot', t)
    if m:
        face['mouth'] = m
    sp = _face(sp, blink=blink(t, [0.9, 2.62, 5.9, 8.92]), **face)
    return dict(x=DOT_X, d=FLOOR_D, yaw=-45, head_yaw=hy, sp=sp, j=j)


# ================================================================================================ the picture
WALL, WALL2, WOOD, WOOD_D = (236, 218, 190), (96, 138, 142), (188, 138, 92), (142, 98, 62)


def _room(img, L):
    p = B.Pen(img, B.Cam(1.0, 540, 960))
    D = 6.4
    q = L.p
    box = lambda x0, x1, z0, z1, d, c, lw=3.0: p.poly([q(x0, d, z0), q(x1, d, z0), q(x1, d, z1), q(x0, d, z1)], c,     # noqa: E731
                                                       INK if lw else None, lw)
    p.poly([(-20, -20), (1100, -20), (1100, 1940), (-20, 1940)], WALL, None, 0)
    box(-6, 6, 0, 1.0, D, WALL2, 0)
    box(-6, 6, 1.0, 1.06, D, WOOD_D, 2.0)
    box(-6, 6, 0, 0.12, D, WOOD_D, 2.0)
    fy = q(0, D, 0)[1]
    p.poly([(-20, fy), (1100, fy), (1100, 1940), (-20, 1940)], (206, 176, 142), INK, 2.4)
    for d in (5.4, 4.6, 3.9, 3.35, 2.9):
        y = q(0, d, 0)[1]
        p.line([(-20, y), (1100, y)], (184, 152, 118), 3)
    # a window, a shelf of cups, a menu board
    box(-1.75, -0.55, 1.25, 2.55, D, (250, 246, 238))
    box(-1.68, -0.62, 1.32, 2.48, D, (178, 212, 226), 2.0)
    box(-1.68, -0.62, 1.32, 1.6, D, (150, 176, 150), 0)
    box(-1.18, -1.12, 1.32, 2.48, D, (250, 246, 238), 2.0)
    box(-0.2, 0.75, 1.65, 2.5, D, (52, 60, 58))
    for k, w in enumerate((0.55, 0.7, 0.45, 0.62)):
        z = 2.34 - 0.17 * k
        p.line([q(-0.1, D, z), q(-0.1 + w, D, z)], (226, 224, 212), 6)
    box(1.05, 2.1, 1.72, 1.78, D, WOOD)
    for k in range(4):
        box(1.12 + 0.23 * k, 1.27 + 0.23 * k, 1.78, 1.93, D, ((222, 120, 84), CUP, (120, 160, 168), CUP)[k], 2.2)
    for x in (-0.95, 1.0):
        X, Y = q(x, 5.0, 2.75)
        p.line([(X, -20), (X, Y)], INK, 5)
        p.poly([(X - 62, Y + 52), (X + 62, Y + 52), (X + 26, Y), (X - 26, Y)], (214, 158, 60), INK, 3)


def _chair(img, L, x, d, face):
    """A bent-wood cafe chair, side-on; face +1 looks right."""
    p = B.Pen(img, B.Cam(1.0, 540, 960))
    q = L.p
    for dx in (-0.17, 0.17):
        p.line([q(x + dx, d, 0.44), q(x + dx * 1.25, d, 0.0)], INK, 15)
        p.line([q(x + dx, d, 0.44), q(x + dx * 1.25, d, 0.0)], WOOD_D, 9)
    b = x - face * 0.2
    for dd in (0.0,):
        p.line([q(b, d, 0.44), q(b - face * 0.06, d, 0.95)], INK, 16)
        p.line([q(b, d, 0.44), q(b - face * 0.06, d, 0.95)], WOOD_D, 10)
    p.poly([q(b - face * 0.09, d, 0.98), q(b - face * 0.02, d, 0.98), q(b + face * 0.0, d, 0.72), q(b - face * 0.07, d, 0.72)],
           WOOD, INK, 2.6)
    p.poly([q(x - 0.22, d, 0.40), q(x + 0.22, d, 0.40), q(x + 0.22, d, 0.455), q(x - 0.22, d, 0.455)], WOOD, INK, 2.8)


def _table(img, L):
    p = B.Pen(img, B.Cam(1.0, 540, 960))
    q = L.p
    d = FLOOR_D - 0.12
    x = TABLE_X
    p.poly([q(x - 0.03, d, 0.03), q(x + 0.03, d, 0.03), q(x + 0.03, d, 0.72), q(x - 0.03, d, 0.72)], (60, 58, 62), INK, 2.6)
    p.poly([q(x - 0.2, d, 0.0), q(x + 0.2, d, 0.0), q(x + 0.05, d, 0.06), q(x - 0.05, d, 0.06)], (60, 58, 62), INK, 2.6)
    p.poly([q(x - 0.31, d, 0.71), q(x + 0.31, d, 0.71), q(x + 0.31, d, 0.755), q(x - 0.31, d, 0.755)], WOOD, INK, 3)
    X, Y = q(x + 0.13, d, 0.755)
    k = L.ppm(d)
    p.poly([(X - 0.04 * k, Y - 0.085 * k), (X + 0.04 * k, Y - 0.085 * k), (X + 0.034 * k, Y), (X - 0.034 * k, Y)], (222, 120, 84), INK, 2.4)


def scale_of(L, sp, d=FLOOR_D):
    return L.ppm(d) * V.M_PER_UNIT * sp.get('height', 1.75) / 1.75


def draw_person(img, L, st, t):
    sp = st['sp']
    k = scale_of(L, sp, st['d'])
    X, sole = L.p(st['x'], st['d'], 0.0)
    if st.get('draw'):                                     # a tool on trial draws the person itself
        return st['draw'](img, L, st, t, X, sole, k)
    V.person(img, B.Cam(1.0, 540, 960), X, sole - 928 * k, k, sp, t, st['yaw'], st['j'], st.get('head_yaw'))


def people_at(t):
    s = shot_of(t)
    nudge = 0.0
    if t >= TRIP and s == 's3':
        nudge = 0.10 * ease((t - TRIP) / 0.2)
    elif t >= TRIP:
        nudge = 0.10
    who = {'len': len_at(t), 'dot': dot_at(t), 'bag': dict(x=BAG_X + nudge, d=FLOOR_D - 0.05, k=1.0)}
    for h in HOOKS:
        h(t, s, who)
    return who


def picture(t):
    cast()
    s = shot_of(t)
    L = CAMS[VIEW[s]]
    who = people_at(t)
    img = B.canvas((255, 255, 255))
    _room(img, L)
    _chair(img, L, DOT_X + 0.02, FLOOR_D, -1)
    _chair(img, L, CHAIR_X - 0.02, FLOOR_D, 1)
    if VIEW[s] == 'wide' and 'len' in who and s != 's3':
        draw_person(img, L, who['len'], t)
    draw_person(img, L, who['dot'], t)
    _table(img, L)
    if 'bag' in who:
        bag(img, L, who['bag']['x'], who['bag']['d'], k=who['bag']['k'])
    if s == 's3' and 'len' in who:
        draw_person(img, L, who['len'], t)
        drops(img, L, t, who['len']['x'])
    for h in AFTER:
        img = h(t, s, img, who) or img
    import house_look
    out = house_look.apply(img)
    return (out if isinstance(out, Image.Image) else img).convert('RGB')


def look_things(t):
    """[(name, box on the picture)] of the loose things that matter, for blocks_look's record."""
    L, b = CAMS[VIEW[shot_of(t)]], people_at(t).get('bag')
    if not b or VIEW[shot_of(t)] != 'wide':
        return []
    (x0, y0), (x1, y1) = L.p(b['x'] - 0.17 * b['k'], b['d'], 0.23 * b['k']), L.p(b['x'] + 0.19 * b['k'], b['d'], 0.0)
    return [('bag', [x0, y0, x1, y1])]


def overlay(img, t):
    import subtitles as SUB
    c = next((ln['text'] for ln in LINES if ln['start'] - 0.05 <= t < ln['end'] + 0.25), None)
    if c:
        SUB.draw(img, c)
    return img


# ================================================================================================ the sound
def sound():
    out = np.zeros(int(DUR * SR) + SR)
    r = np.random.default_rng(7)

    def put(x, t, g=1.0):
        i = int(t * SR)
        x = x[:max(0, len(out) - i)]
        out[i:i + len(x)] += g * x

    def thud(n, f, dec, g=1.0):
        a = np.arange(int(n * SR)) / SR
        return g * np.sin(2 * np.pi * f * a * (1 - 0.3 * a / n)) * np.exp(-a * dec)

    def hiss(n, dec, lo=0.2):
        x = r.standard_normal(int(n * SR))
        x = np.convolve(x, np.ones(6) / 6, 'same') - lo * np.convolve(x, np.ones(60) / 60, 'same')
        return x * np.exp(-np.arange(len(x)) / SR * dec)
    murmur = np.convolve(r.standard_normal(len(out)), np.ones(160) / 160, 'same')
    out += murmur * 0.05
    for n, ln in enumerate(LINES):
        put(voice(n), ln['start'], 1.0)
    for t in (4.0, 4.38):
        put(thud(0.09, 120, 40), t, 0.25)
    put(thud(0.25, 80, 14), TRIP, 0.8)
    put(hiss(0.12, 30), TRIP, 0.3)
    for t in (TRIP + 0.30, TRIP + 0.52, TRIP + 1.0):
        put(thud(0.12, 95, 28), t, 0.45)
    put(hiss(0.4, 11), SPLASH, 0.55)
    put(thud(0.16, 150, 25), 8.3, 0.4)                       # he lands on the chair
    a = np.arange(int(0.5 * SR)) / SR                        # her laugh: four short breaths
    for k in range(3):
        put(np.sin(2 * np.pi * (330 - 25 * k) * a[:4400]) * np.hanning(4400), 9.52 + 0.14 * k, 0.22)
    return np.clip(out[:int(DUR * SR)], -1, 1), SR


def write_wav(path, x=None):
    x = sound()[0] if x is None else x
    with wave.open(path, 'w') as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32000).astype(np.int16).tobytes())
    return path


_REC = [False]


def _one(a):
    n, size, d, caps = a
    if _REC[0]:                                             # the engine's own record of who is where, as it draws
        import blocks_look as BL
        with BL.Recorder() as r:
            im = picture(n / FPS + 1e-6)
        with open(f'{d}/{n:04d}.json', 'w') as f:
            json.dump(BL.frame_record(sys.modules[__name__], n / FPS + 1e-6, r), f)
    else:
        im = picture(n / FPS + 1e-6)
    if caps:
        im = overlay(im, n / FPS)
    im.resize(size, Image.LANCZOS).save(f'{d}/{n:04d}.png')


def render(out, size=(1080, 1920), caps=True, workers=4, sound_to=None, setup=None, record=None):
    """The whole scene as an MP4 (24 a second, each drawing held for two). setup: called first (a tool on trial).
    record: also write blocks_look's record of the film (who is where in every drawing) to this file."""
    import tempfile
    _REC[0] = bool(record)
    from multiprocessing import get_context
    if setup:
        setup()
    cast()
    for n in range(len(LINES)):
        voice(n)
    with tempfile.TemporaryDirectory() as d:
        with get_context('fork').Pool(workers) as pool:
            N = int(DUR * FPS)
            for i, _ in enumerate(pool.imap_unordered(_one, [(n, size, d, caps) for n in range(N)]), 1):
                if i % (N // 4) == 0:
                    print(f'PROGRESS {100 * i // N}%', flush=True)
        if record:
            import blocks_look as BL
            shots, lines, fps, dur = BL.film_facts(sys.modules[__name__])
            BL.save(dict(fps=fps, dur=dur, shots=shots, lines=lines,
                         frames=[json.load(open(f'{d}/{n:04d}.json')) for n in range(N)]), record)
        w = write_wav(d + '/s.wav', sound_to() if sound_to else None)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{d}/%04d.png', '-i', w, '-r', '24',
                        '-c:v', 'libx264', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', '-movflags', '+faststart', out], check=True)
    return out


if __name__ == '__main__':
    if sys.argv[1] == 'frame':
        t = float(sys.argv[2])
        overlay(picture(t), t).save(sys.argv[3], quality=88)
    elif sys.argv[1] == 'render':
        render(sys.argv[2], (540, 960) if '--small' in sys.argv else (1080, 1920),
               record=sys.argv[sys.argv.index('--record') + 1] if '--record' in sys.argv else None)
    print(sys.argv[-1] if sys.argv[1] == 'frame' else sys.argv[2])
