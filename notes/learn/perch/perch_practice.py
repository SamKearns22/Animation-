#!/usr/bin/env python3
"""Perch practice (Huang-derful note 37, rule 91, Sam's Y 5 Dec): Jensen perched on the corner of a desk, both legs
hanging over its front edge and swinging in turn on the beat, hands flat on the desk top beside him, singing his held
"year" to the lens (voice 23.6-27.5 s). The default pose tool: the sitting kit's body (seat_solid 'body') posed by its
joints, his outfit on top; his head the solid tipping head (tip3d). Reference: refs/ (the Resolute desk photo).

    python3 notes/learn/perch/perch_practice.py sheet OUT.jpg       four views at two swing moments, faults printed
    python3 notes/learn/perch/perch_practice.py clip OUT.mp4 [T0 T1] the grey practice clip with the song

Measured: the desk 0.76 m (500 body units at 1.52 mm); hips on its top (the thigh's half-thickness, 40, above it);
the front edge just behind the knee (the thigh 228 long, the edge at 175: the knee 50 past it), so the shin swings
free: back to -12 degrees (the heel would meet the desk's face at -13) and forward to +38.
"""
import math
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'source'))
import huangderful as HD          # noqa: E402
import sitting as S               # noqa: E402
from PIL import Image, ImageDraw, ImageFont   # noqa: E402

V, AS = HD.V, HD.AS
DESK_H = 500.0                    # 0.76 m
EDGE = 175.0                      # the desk's front edge, forward of the hip mark
SIDE_X = 205.0                    # the desk's end, to his right (the corner he sits at)
BACK, BEAT = -420.0, HD.BEAT
SWING = (-12.0, 38.0)
HAND_U = 0.55                     # the hands this far along the thigh to the knee             # the shin's swing (degrees from hanging straight down; + forward)


class DeskTop(S.Seat):
    """The desk as a seat: a solid block, its corner by his right hip; the rest runs away to his left and behind."""
    def __init__(self):
        super().__init__('stool', h=DESK_H, front=EDGE, rear=BACK, width=SIDE_X)

    def on_top(self, x, z):
        return x <= SIDE_X + 4 and BACK - 4 <= z <= EDGE + 4

    def draw(self, p, view, j, layer):
        if layer != 'pre' or j.get('no_desk'):
            return
        yaw = S.j2yaw(view)
        floor = S.FLOOR - j.get('bob', 0.0)
        top = floor - DESK_H
        S._box(p, yaw, -1000, SIDE_X, top + 30, floor, BACK, EDGE - 10, (92, 58, 34), None)      # the body
        S._box(p, yaw, -1010, SIDE_X + 10, top, top + 30, BACK - 10, EDGE + 6, (80, 48, 28), (112, 72, 42))   # the top
        P = lambda x, y, z: V.project((x, y, z), yaw)[0]
        if abs(yaw) < 89:                                   # the front face, a shade lighter than the end
            p.poly([P(-1000, top + 30, EDGE - 10), P(SIDE_X, top + 30, EDGE - 10), P(SIDE_X, floor, EDGE - 10),
                    P(-1000, floor, EDGE - 10)], (106, 68, 40), S.INK, 1.6)


SEAT = DeskTop()


def swing_of(t, side):
    """The shin's angle at t: a pendulum on the beat, each leg kicking forward on alternate beats (one cycle every
    two beats), the forward kick quicker than the fall back (a jovial kick, not a metronome)."""
    ph = (t / (2 * BEAT) + (0.0 if side == 'R' else 0.5)) % 1.0
    w = math.sin(2 * math.pi * ph + 0.35 * math.sin(2 * math.pi * ph))
    lo, hi = SWING
    return lo + (hi - lo) * (0.5 + 0.5 * w)


def spec(sp, t, swing=None):
    """The perch at t: legs by the knee (the thigh flat on the desk, straight forward), the shins at their swing; the
    hands flat on the desk top beside the hips; a small bounce of the trunk with each kick."""
    lean = 2.0 + 2.0 * math.sin(2 * math.pi * t / BEAT)
    base = S._spec(lean=lean)
    j0 = S.realize(sp, SEAT, base)
    ank, pole, toe = {}, {}, {}
    for sd, sg in (('L', -1), ('R', 1)):
        a = math.radians(swing[sd] if swing else swing_of(t, sd))
        hip = tuple(j0['hip' + sd])
        K, A, pole[sd] = S._leg_by_knee(hip, (sg * 0.06, 0.03, 1.0), (sg * 0.03, math.cos(a), math.sin(a)))
        ank[sd] = S._ankle_spec(j0, A)
        toe[sd] = -22.0 + 0.3 * math.degrees(a)             # the foot hangs relaxed, toes down, lifting as it kicks
    # the hands rest on the thighs (the kit's upright rest): flat on the desk beside him they fall 30-60 short
    # (his shoulder is 430 above the desk top, the arm with the hand about 410 long: measured, 5 Dec)
    arms = {s: S.arm_free(S._thigh_rest(SEAT, 1, HAND_U), (0.25, 0.3, -1.0), 'palm') for s in 'LR'}
    base.update(ankle=ank, knee_pole=pole, toe=toe, on={'L': 'air', 'R': 'air'}, arms=arms)
    return base


def pose(t, swing=None):
    """(joints, mouth, face) at voice time t."""
    sp = HD.CAST['huang']
    j = S.realize(sp, SEAT, spec(sp, t, swing))
    j['head_roll'] = 5.0 * math.sin(2 * math.pi * t / (2 * BEAT))       # his head rocks with the legs
    j['tip3d'] = True
    o = float(HD.OPEN[min(len(HD.OPEN) - 1, int(t * 100))])
    m = 'v:rest' if o < .08 else 'v:etc' if o < .2 else 'v:E' if o < .35 else 'v:O' if o < .6 else 'v:AI'
    face = dict(AS.feeling('proud', 'big'), blink=1.0 if (t % 3.1) < .12 else 0.0)
    return j, m, face


def faults(j, t):
    """The kit's checks, and each hand reaching its rest on the thigh (rule 78: never sinks, never floats)."""
    out = S.check_frame(j, t, 'perched')
    for s, sg in (('L', -1), ('R', 1)):
        want = S._thigh_rest(SEAT, 1, HAND_U)
        want = V.leaned((sg * want[0], want[1], want[2]), -j['lean'])
        got = j['wr' + s]
        gap = math.dist(got, want) - S.F.HAND.get('palm', 14)
        if abs(gap) > 12:
            out.append(f'perched at {t:.2f} s: {s} hand {gap:.0f} from its rest on the thigh')
    return out


def draw(img, x, y, s, t, yaw, swing=None, head_yaw=None):
    sp = HD.CAST['huang']
    j, m, face = pose(t, swing)
    V.person(img, HD.CAM2, x, y, s, dict(sp, mouth=m, **face), t, yaw, j, head_yaw=head_yaw)
    return j


def sheet(out):
    B, H = S._setup()
    sp = HD.CAST['huang']
    tiles, bad = [], 0
    for yaw in (0, -30, -55, -90):
        for sw in ({'L': -12, 'R': 38}, {'L': 38, 'R': -12}):
            j, m, face = pose(24.5, sw)
            fs = faults(j, 24.5)
            bad += len(fs)
            for f in fs:
                print(yaw, f)
            im, hf = S.draw_one(B, H, sp, j, yaw, size=(600, 900), at=(300, 200))
            for f in hf:
                print(yaw, 'hand check:', f.get('kind'))
            ImageDraw.Draw(im).text((10, 10), f'yaw {yaw}', fill=(0, 0, 0))
            tiles.append(im.convert('RGB'))
    img = Image.new('RGB', (600 * 4, 900 * 2))
    for i, t_ in enumerate(tiles):
        img.paste(t_, ((i // 2) * 600, (i % 2) * 900))
    img.save(out, quality=88)
    print('sheet:', out, '| faults:', bad)


def clip(out, t0=23.6, t1=27.5, fps=24):
    """The grey practice clip, phone shape: big, the way the shot will see him (body turned 30 degrees, head to the
    lens); below, small, from the side (the swing) and the front. Plain grey, the song under it."""
    B, H = S._setup()
    sp = HD.CAST['huang']
    tmp = tempfile.mkdtemp()
    font = ImageFont.truetype(B.SANS, 30)
    n = int(round((t1 - t0) * fps))
    bad = []
    for i in range(n):
        t = t0 + i / fps
        frame = Image.new('RGB', (1080, 1920), (150, 150, 152))
        for (deg, hy, at, s, size) in ((-30, 30, (560, 400), 0.9, (1080, 1240)),
                                       (-90, None, (300, 270), 0.46, (540, 680)),
                                       (0, None, (270, 270), 0.46, (540, 680))):
            j, m, face = pose(t)
            if deg == -30:
                bad += faults(j, t)
            im = Image.new('RGBA', size, (150, 150, 152, 255))
            jj = dict(j)
            V.person(im, B.Cam(1.0, 540, 960), at[0], at[1], s, dict(sp, mouth=m, **face), t, float(deg), jj,
                     head_yaw=hy)
            if deg == -30:
                frame.paste(im.convert('RGB'), (0, 0))
            else:
                frame.paste(im.convert('RGB'), (0 if deg == -90 else 540, 1240))
        d = ImageDraw.Draw(frame)
        d.text((24, 20), 'Practice: perched on a desk corner, legs swinging', font=font, fill=(30, 30, 30))
        d.text((24, 1250), 'from the side', font=font, fill=(30, 30, 30))
        d.text((564, 1250), 'from the front', font=font, fill=(30, 30, 30))
        frame.save(os.path.join(tmp, f'{i:04d}.png'))
    song = os.path.join(ROOT, 'music', 'parody-chorus', 'wonderful-time-parody-chorus.m4a')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(fps), '-i', os.path.join(tmp, '%04d.png'),
                    '-ss', str(t0), '-t', str(t1 - t0), '-i', song, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264',
                    '-pix_fmt', 'yuv420p', '-crf', '22', '-c:a', 'aac', '-shortest', out], check=True)
    print('clip:', out, '| faults:', len(bad))
    for f in bad[:10]:
        print('  ', f)


if __name__ == '__main__':
    if sys.argv[1] == 'sheet':
        sheet(sys.argv[2])
    else:
        a = [float(x) for x in sys.argv[3:5]]
        clip(sys.argv[2], *a)
