#!/usr/bin/env python3
"""MAP  patriot_christmas_leap: shot 2's leap (The Patriot Christmas Special, 23 Dec), flat 2D, 24 drawings a second
because the camera moves: he runs out of the queue, takes off in one long split leap, turns in the air, and lands sideways on
Santa's lap. The camera keeps him in the middle all the way (Sam, 23 Dec: note 15) and rests there.

  UP, AIR, HIT .......... seconds: his foot leaves the floor, how long he is in the air, the landing
  queue(t) .............. the end of the queue behind him, carried on from shot 1 (patriot_christmas_shove)
  cam_at(t) ............. the camera: on his hips, softened over a fifth of a second
  hips(u) ............... where his hips are, u 0 to 1 through the air: a thrown thing's path, ending exactly on the lap
  flight(t) ............. him in the air: the split (side on), the gather, then sitting on nothing until the lap is there
  landed(t) ............. him on the lap: pressed down, a small bounce, shins swinging, then still and pleased
  santa(t), elf(t) ...... she sees him coming; Santa smiles for the next child until the last moment (note 11); the fold, the boots off the floor, the pained smile;
                          her hands to her mouth, then concerned, watching them
  give(t) ............... how far the cushion is pressed (metres) and how far the chair rocks (degrees)
  picture(t) ............ the frame at t (the clip's own clock)

    python3 source/patriot_christmas_leap.py clip OUT.mp4 | strip OUT.jpg [T0 T1 N] | at T OUT.png
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import patriot_christmas as P           # noqa: E402

FILM = P.FILM
V = P.V
UP, AIR = 1 / 3, 14 / 12
HANG = .28                              # how much he hangs at the top: slower there, quicker into the lap
HIT = UP + AIR
DUR = 4.4
FPS = 24
SMOOTH_WHY = 'the camera follows his leap: at 12 a second it judders'
SHOTS = [('2', 0.0, DUR)]
X0, D0, PEAK = -1.75, 3.62, .92         # where he leaves the floor (the end of the queue's lane, where shot 1 left him), his depth, how far the path rises over a straight line
HIP = (928 - V.HIP_Y) * 0.00152 * 1.78 / 1.75       # his hips over his own soles, standing, metres
SIT = .0615                             # his hips over what he sits on


def _setup():
    return {'D': P.desc()}


def shot_of(t):
    return '2'


def smooth(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def keys(t, *ks):
    """A number (or tuple) at t from (time, value) keys, eased between them; 'in': falls into the key, 'out': leaves fast."""
    if t <= ks[0][0]:
        return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if t < b[0]:
            u = (t - a[0]) / (b[0] - a[0])
            how = b[2] if len(b) > 2 else 'ease'
            u = {'ease': smooth(u), 'in': u * u, 'out': 1 - (1 - u) ** 2, 'line': u}[how]
            if isinstance(a[1], tuple):
                return tuple(p + (q - p) * u for p, q in zip(a[1], b[1]))
            return a[1] + (b[1] - a[1]) * u
    return ks[-1][1]


def bounce(t, down, rate):
    """A blow's give: a quick press to 1, then dying swings back to 0."""
    if t <= 0:
        return 0.0
    return (1 - math.exp(-t / .035)) * math.exp(-t / down) * math.cos(2 * math.pi * rate * max(0.0, t - .06))


# ------------------------------------------------------------------------------------------------ the chair
def give(t):
    q = t - HIT + 1 / 24
    if q <= 0:
        return 0.0, 0.0
    return .035 * (1 - math.exp(-q / .06)) + .05 * bounce(q, .20, 2.4), 5.2 * bounce(q - .03, .34, 1.25)


# ------------------------------------------------------------------------------------------------ The Patriot
def hips(u):
    """(x, depth, height over the stage) of his hips."""
    z0, z1 = HIP + .02 - P.STAGE, P.LAP + SIT
    return X0 + (P.LAP_X - X0) * u, D0 + (P.LAP_D - D0) * smooth(u), z0 + (z1 - z0) * u + 4 * PEAK * u * (1 - u)


def _reach(side, fwd, up, out, far=.97):
    """A hand's place: from the shoulder, forward / up / out (any lengths), the arm nearly straight."""
    import figure as F
    sh = (-154.0 if side == 'L' else 154.0, 60.0, 0.0)
    v = (out * (-1 if side == 'L' else 1), -up, fwd)
    n = math.sqrt(sum(c * c for c in v))
    r = (F.UPPER + F.FORE) * .98 * far / n
    return tuple(a + c * r for a, c in zip(sh, v))


TURN = .64


def his_face(u):
    """In the air (note 13): a gasp of joy at the take-off, eyes shut and brows high like a ballet dancer over the top, and the
    wide eye only when the lap comes up at him."""
    if u < .20:
        return dict(wide=.7, brow_up=.055, frown=-.03, look=.5, mouth='v:O')
    if u < .60:
        return dict(blink=True, brow_up=.06, frown=-.02)
    return dict(wide=keys(u, (.60, .3), (.72, .9)), brow_up=.06, mouth='v:AI' if u > .74 else None)


def under(d):
    """How high what is under him stands: the stage behind its front edge, the shop's floor before it."""
    return 0.0 if d > 4.3 else -P.STAGE


def flight(t):
    w = (t - UP) / AIR
    u = w + HANG * math.sin(2 * math.pi * w) / (2 * math.pi)
    x, d, h = hips(u)
    if u < TURN:                                            # side on: the long split, chest up, arms like a dancer's
        sp, j = P.C.who('patriot')
        foot = dict(L=keys(u, (0, (-34, 742, 250)), (.30, (-30, 488, 412)), (.50, (-30, 498, 415)), (TURN, (-32, 620, 385))),
                    R=keys(u, (0, (34, 858, -120)), (.30, (34, 588, -396)), (.50, (34, 580, -398)), (TURN, (34, 660, -340))))
        for s in 'LR':
            j['foot' + s] = foot[s]
        j['toeL'], j['toeR'] = keys(u, (0, 0.0), (.3, -24.0)), keys(u, (0, 34.0), (.3, 46.0))
        j['lean'] = keys(u, (0, 12.0), (.32, 1.0), (TURN, -3.0))
        P.arm(j, 'R', _reach('R', *keys(u, (0, (.8, -.5, .3)), (.30, (1.0, .42, .25)), (TURN, (.9, .62, .5)))), (.3, 1.0, -.2))
        P.arm(j, 'L', _reach('L', *keys(u, (0, (-.7, -.7, .3)), (.30, (-1.0, .34, .45)), (TURN, (-.7, .5, .9)))), (-.3, 1.0, -.2))
        return P.stand('patriot', x, d, 90, P.STAGE, j, raise_=h - HIP, head_yaw=45 if .06 < u else None, front=min(d, 4.6), shadow=max(.05, h - HIP - under(d)), ground=under(d), **his_face(u))
    turn = 45 if u < TURN + .09 else -45                   # the turn: one drawing to the next, his head already round
    # the arm on Santa's side drops into his own lap before he lands, clear of Santa's face; the other stays flung out
    at = {'R': (keys(u, (TURN, _reach('R', .5, .8, 1.0)), (.78, LAPPED['R']), (1.0, LAPPED['R'])), (.6, .8, -.2)),
          'L': (_reach('L', *keys(u, (TURN, (.5, .8, 1.0)), (.80, (.35, .55, 1.0)), (1.0, (.4, .25, 1.0)))), (-.5, 1.0, -.2))}
    if turn > 0:
        at['R'] = (_reach('R', .5, .8, 1.0), (.5, 1.0, -.2))
    return P.on_lap(turn, head_yaw=0 if turn > 0 else -45, x=x, d=d, up=h - P.LAP - SIT, lean=keys(u, (TURN, -2.0), (1.0, -7.0)), arms=at,
                    shin=keys(u, (TURN, 62.0), (.8, 58.0), (1.0, 34.0)), front=4.6 if u < .8 else 4.8, shadow=max(.05, h - .5), **dict(his_face(u), look=-.6 if turn < 0 else .5, gaze_dy=.5))


LAPPED = {'L': (-15, 400, 150), 'R': (15, 400, 150)}


def landed(t):
    q = t - HIT
    sink, _ = give(t)
    b = bounce(q, .20, 2.4)
    up = -sink + .035 * max(0.0, -b)
    k = smooth((q - .10) / .34)                             # one hand already in his lap; the other flung up by the drop, then down to it
    fl = _reach('L', .4, .25 + .6 * min(1.0, max(0.0, q) / .10), .9)
    at = {'R': (LAPPED['R'], 'out'), 'L': (tuple(m + (n - m) * k for m, n in zip(fl, LAPPED['L'])), 'out' if k > .4 else (-.5, 1.0, -.2))}
    return P.on_lap(up=up, lean=keys(q, (0, -7.0), (.10, 9.0, 'out'), (.42, -3.0), (.8, 0.0)), nod=keys(q, (0, 0.0), (.12, 3.0, 'out'), (.45, -.6), (.8, 0.0)),
                    shin=34 * math.exp(-q / .34) * math.cos(2 * math.pi * 1.15 * q) + 3 + 11 * smooth((q - 1.0) / .6) * math.sin(2 * math.pi * .8 * (q - 1.0)), arms=at,   # his feet swing, a happy child
                    **face_landed(q))


def face_landed(q):
    """On the lap (note 13): screwed up by the bump, delighted with himself, looking round at Santa, then all hope: brows up in the middle."""
    if q < .15:
        return dict(blink=True, frown=.07, brow_up=-.02)
    if q < 1.0:
        return dict(wide=keys(q, (.15, .5), (.28, .9, 'out'), (.7, .7), (1.0, .25)), brow_up=.055, look=-.75 * (q > .5), gaze_dy=.22 * (q > .5))
    a = smooth((q - 1.15) / .2)
    return dict(look=-.75, gaze_dy=.22, brow_up=.05 - .01 * a, frown=-.045 * a, wide=.25 + .05 * a, smile=.5 * a, blink=1.94 < q < 2.05)


SHOCK = .30                             # Santa sees him this long before he lands


def patriot(t):
    if t < UP:                                             # the last steps of shot 1's run, sinking into the push
        import patriot_christmas_shove as S
        return S.patriot(S.when(X0) - (UP - t))
    return flight(t) if t < HIT - 1e-6 else landed(t)


# ------------------------------------------------------------------------------------------------ the two who see it
def santa(t):
    q = t - HIT
    sink, _ = give(t)
    if q < -1e-6:                                          # note 11: beaming at the queue for the next child, no idea, until the shadow is on him
        a = smooth((q + SHOCK) / .16)
        rest = {'L': (-105, 418, 170), 'R': (105, 418, 170)}
        up = {'L': (-215, 70, 90), 'R': (215, 70, 90)}
        arms = {s: (tuple(m + (n - m) * a for m, n in zip(rest[s], up[s])), 'down' if a > .5 else 'out') for s in 'LR'}
        calm = 1.2 * math.sin(2 * math.pi * on_one(t) / 1.7)
        return P.santa_sits(lean=-4 + calm * (1 - a) - 8 * a, arms=arms, look=-.8 if q < -SHOCK else -1.0, wide=.3 + .65 * a,
                            smile=1.0 * (1 - a), corners=1.5 * (1 - a) - .4 * a, brow_up=.03 + .02 * a, frown=-.02 - .07 * a, tilt=-2.0 - 13 * a, mouth='v:O' if a > .5 else None)
    f = bounce(q, .55, .55)                                # the fold: down hard, a long slow way back up
    lean = keys(q, (0, -8.0), (.10, 25.0, 'out'), (.42, 21.0), (1.15, 4.0), (1.9, -1.0))
    nod = keys(q, (0, -1.0), (.12, 4.4, 'out'), (.45, 3.4), (1.2, .6), (1.9, 0.0))
    arms = {'L': (keys(q, (0, (-215, 70, 90)), (.10, (-240, 210, 130), 'out'), (.42, (-165, 330, 130)), (1.2, (-150, 372, 130))),
                  (-.3, 1.0, 0.0) if q < .05 else 'out'),
            'R': (keys(q, (0, (215, 70, 90)), (.12, (96, 405, 150))), (.05, .5, -1.0))}
    oof = q < .62
    face = dict(blink=True, frown=.06, brow_up=-.01, mouth='v:O' if q < .42 else 'v:U') if oof else \
        dict(squint=keys(q, (.62, .9), (1.7, .35)), frown=keys(q, (.62, .055), (1.8, .02)), brow_up=keys(q, (.62, 0.0), (1.9, .035)),
             smile=keys(q, (1.1, 0.0), (1.8, .5)), corners=keys(q, (.62, -.7), (1.2, -.4), (1.8, .35)), look=keys(q, (1.0, 0.0), (1.05, .8)))
    lean += .9 * math.sin(2 * math.pi * q / 2.6) * smooth((q - 1.2) / .6)         # getting his breath back
    return P.santa_sits(lean=lean, nod=nod, tilt=keys(q, (0, -15.0), (.12, -7.0, 'out'), (1.2, -4.0), (2.0, -2.0)), sink=sink,
                        kick=.13 * max(0.0, f) * (q < .5) * smooth((.5 - q) / .3), arms=arms, **face)


def elf(t):
    q = t - HIT
    clasp, mouth = {'L': (-14, 330, 74), 'R': (14, 330, 74)}, {'L': (-25, -80, 104), 'R': (25, -80, 104)}
    a = smooth((q - .02) / .20) * (1 - smooth((q - 1.55) / .40))
    sp, j = P.C.who('elf')
    for s, sg in (('L', -1), ('R', 1)):
        at = tuple(m + (n - m) * a for m, n in zip(clasp[s], mouth[s]))
        at = (at[0] + sg * 70 * math.sin(math.pi * a), at[1], at[2] + 50 * math.sin(math.pi * a))
        P.arm(j, s, at, (1.0 * sg if a < .5 else 1.0, .55, .1) if a > .5 else 'out')
    if a > .6:
        j['on_face'] = ('L', 'R')
    j['bob'] = 5 * bounce(q - .04, .16, 2.0)               # she starts
    k = smooth((t - .4) / .3)                              # she saw him coming in shot 1 (patriot_christmas_shove.waiting)
    if q < 1.75:
        face = dict(wide=.85 + .05 * k, brow_up=.03 + .02 * k, corners=-.3, look=-1.0)
        if .72 < t:                                       # he goes over: her mouth falls open and her head follows him in
            face.update(look=-.8 if q < 0 else -.4, wide=.95, brow_up=.055, mouth='v:O')
    else:                                                  # her hands come down but she stays concerned, her eyes on the two of them (Sam, 23 Dec)
        k = smooth((q - 1.75) / .3)
        face = dict(wide=.95 - .4 * k, brow_up=.055, frown=-.04 * k, corners=-.3 - .5 * k, look=-.4 - .35 * k)
    return P.stand('elf', .98, 5.95, -20.0, P.STAGE, j, head_yaw=-45 if .6 < t and q < -.05 else None, **face)


def queue(t):
    """The end of the queue he has just burst out of, still staggering and gaping, carried straight on from shot 1."""
    import patriot_christmas_shove as S
    then = S.when(X0) - UP + t
    c = cam_at(t)
    return [S.grown(r, then) for r in S.QUEUE if r['x'] > -3.5 and abs(r['x'] + r['go'][0] - c) < 2.4] + \
           [S.child(r, then) for r in S.KIDS if r['x'] > -3 and abs(r['x'] - c) < 2.2]


def his_x(t):
    if t < UP:
        import patriot_christmas_shove as S
        return X0 - S.SP * (UP - t)
    w = min(1.0, (t - UP) / AIR)
    return hips(w + HANG * math.sin(2 * math.pi * w) / (2 * math.pi))[0]


def cam_at(t):
    """On his hips, him in the middle; softened over a fifth of a second so that it comes to rest with the landing, not with a jolt."""
    return sum(his_x(t + (i - 6) / 60) for i in range(13)) / 13


def actors(t):
    return queue(t) + [santa(t), patriot(t), elf(t)]


def on_one(t):
    """t on shot 1's clock (shots 1 and 2 are one shot)."""
    import patriot_christmas_shove as S
    return S.when(X0) - UP + t


def picture(t):
    sink, rock = give(t)
    return P.frame(P.push(on_one(t)), actors(t), at=cam_at(t), rock=rock, sink=sink)


# ------------------------------------------------------------------------------------------------ to look at (any move of this film)
FILMING = [None]


def _save(a):
    t, out = a
    FILMING[0].picture(t).save(out)
    return out


def frames(mod, ts, where):
    import cv2
    from multiprocessing import Pool
    cv2.setNumThreads(1)                                    # four drawings at once: each keeps to its own processor
    FILMING[0] = mod
    os.makedirs(where, exist_ok=True)
    with Pool(4) as p:
        yield from p.imap(_save, [(t, f'{where}/{i:04d}.png') for i, t in enumerate(ts)])


def times(mod, t0, t1, fps=None):
    fps = fps or mod.FPS
    return [round(t0 * fps) / fps + i / fps for i in range(int(round((t1 - t0) * fps)))]


def clip(mod, out, t0=0.0, t1=None):
    """The clip for Sam: the paper look, a 24 a second file, its shot and time in the corner."""
    import subprocess
    import imageio_ffmpeg
    from PIL import Image, ImageDraw, ImageFont
    import house_look
    ts = times(mod, t0, mod.DUR if t1 is None else t1)
    p = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(mod.FPS), '-i', '-',
                          '-r', '24', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    f, said = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), 30), 0
    for i, g in enumerate(frames(mod, ts, '/tmp/pcs-clip-' + mod.shot_of(t0))):
        im = house_look.for_sam(Image.open(g).convert('RGB'))
        ImageDraw.Draw(im).text((24, 24), f'Shot {mod.shot_of(ts[i])}  {ts[i]:.1f} s', font=f, fill=(255, 255, 255), stroke_width=3, stroke_fill=(20, 20, 20))
        p.stdin.write(im.tobytes())
        while said + 25 <= 100 * (i + 1) // len(ts):
            said += 25
            print(f'PROGRESS {said}%', flush=True)
    p.stdin.close()
    p.wait()


def strip(mod, out, t0=0.0, t1=None, fps=12, crop=(0, 400, 1080, 1700), w=300, cols=6):
    from PIL import Image, ImageDraw
    ts = times(mod, t0, mod.DUR if t1 is None else t1, fps)
    fs = list(frames(mod, ts, '/tmp/pcs-strip-' + mod.shot_of(t0)))
    h = w * (crop[3] - crop[1]) // (crop[2] - crop[0])
    S = Image.new('RGB', (cols * w, (len(ts) + cols - 1) // cols * h))
    for i, (t, f) in enumerate(zip(ts, fs)):
        im = Image.open(f).crop(crop).resize((w, h), Image.LANCZOS)
        ImageDraw.Draw(im).text((4, 4), f'{t:.2f}', fill=(0, 0, 0))
        S.paste(im, (i % cols * w, i // cols * h))
    S.save(out, quality=90)


def main(mod, argv):
    cmd, rest = argv[1:2], argv[2:]
    if cmd == ['strip']:
        strip(mod, rest[0], *[float(v) for v in rest[1:4]])
    elif cmd == ['clip']:
        clip(mod, rest[0], *[float(v) for v in rest[1:3]])
    elif cmd == ['at']:
        mod.picture(float(rest[0])).save(rest[1])


if __name__ == '__main__':
    main(sys.modules['__main__'], sys.argv)
