"""The ten gestures as short moving clips (acting learning job, step 6; chat 7, 3 Dec). Nothing here is passed yet: Sam
passes or fails each clip; passed gestures move into the shared kit (acting.py's BODY and PLACES, the acting
language) for every film's acting list.

    python3 notes/learn/acting-library/gestures.py OUT_DIR [--who man|woman|patriot] [GESTURE ...]
        one clip per gesture, then all joined

Every gesture has the four parts the sources agree on (README "The ten gestures": S9, S10, S11 and Sam): BEFORE (a
small opposite move, about 4 frames at 24 a second), MAIN (eased, about 7 frames), HOLD (long enough to read), SETTLE
(a small overshoot back, about 7 frames). Drawn at 12 a second (each drawing held two frames), the file at 24.

Built only from kit pieces films already use (Statement Two: nothing new that only looks like it works):
  - the head: views' nod (a turn about the top of the neck, never a slide; note 26), head roll, head_dx (the face's
    slide inside the head, acting.BODY 'head shake'), head_dy; sized by the eyes' travel on screen
    (acting.screen_amount: the nod Sam passed; never under the 10-dot floor, never the old snaps: acting.HEAD_MIN);
  - the body: lean, bob, the shoulders (the arms ride, as acting.pose does);
  - the hands: acting.arm_keys through named hand places (acting.PLACES and the few added here, GPLACES);
  - the face: the feelings rows (feelings.py) eased in and out.
Arms are still flat and drawn over the body (rule 91's learn-first item "arms beyond the lap"): what that limits is
said plainly in the README, gesture by gesture.
"""
import math
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'source'))
import facerange as FR       # noqa: E402
import feelings as FE        # noqa: E402
import actingset as AS       # noqa: E402
import acting as A           # noqa: E402
import body as B             # noqa: E402
import views as V            # noqa: E402

FPS, DRAW = 24, 12           # the file's frames a second; drawings a second (each held FPS // DRAW frames)
S = 1.15                     # views.person scale: the face about 240 dots tall on the 1080 x 1920 frame (medium shot)
NECK = (540, 760)            # the neck base on the frame
LEAD, TAIL = 0.5, 0.6        # still at rest before the gesture, and after its settle (s)

PLACES = A.PLACES            # the gesture hand places ('g shrug' ...) moved into the shared kit (actingset.GPLACES)


def ease(u):
    return u * u * (3 - 2 * u)


def keyed(keys, t):
    """A value through timed keys [(t, v)], eased between each pair (the before, main, hold and settle are the keys)."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t < t1:
            u = ease((t - t0) / max(1e-6, t1 - t0))
            if isinstance(a, tuple) or isinstance(b, tuple):
                a = a if isinstance(a, tuple) else (a, a)
                b = b if isinstance(b, tuple) else (b, b)
                return tuple(x + (y - x) * u for x, y in zip(a, b))
            return a + (b - a) * u
    return keys[-1][1]


def face_at(keys, t):
    """The face through timed keys [(t, feelings setting)], each channel eased between the keys."""
    names = sorted({c for _, d in keys for c in d})
    out = {}
    for c in names:
        if c in ('blink', 'shout'):
            out[c] = next((d.get(c) for tk, d in reversed(keys) if tk <= t), False)
            continue
        out[c] = keyed([(tk, d.get(c, 0.0 if c != 'lid4' else FR.REST['lid4'])) for tk, d in keys], t)
    return out


# ---------------------------------------------------------------------------------------------- the ten gestures
# Each: (view yaw, length s, {channel: keys}, face keys, {'L'/'R': hand keys}, what it is, said plainly). Times are
# seconds from the gesture's start (after LEAD). Channel units: nod as acting.BODY's (views_c.NOD_DEG degrees each),
# 'nod px' a nod sized by the eyes' travel (dots on the frame), head_roll degrees, head_dx face units, head_dy and bob
# person units down, lean degrees forward, shL / shR the shoulders (person units, - is up).
F = 1 / FPS                  # one frame


G = AS.G                     # the ten gestures moved into the shared kit (source/actingset.py, chat 10)
ORDER = AS.ORDER


def pose(sp, g, t):
    """(joints, face extras) for gesture g at t seconds from its start (the shared kit's actingset.pose)."""
    return AS.pose(sp, g, t, S)


def frame(sp, g, t, label):
    img = B.canvas(FR.BG)
    j, face = pose(sp, g, t)
    if sp.get('_patriot'):                               # under the mask: the feelings on his own eye (feelings.py)
        keep = {c: face[c] for c in ('focus', 'focus_eyes', 'head_dx') if c in face}
        d = {**sp, **FE.patriot_eye({c: v for c, v in face.items() if c not in keep}), **keep}
    else:
        d = {**sp, **FR.REST, **face}
    V.person(img, B.Cam(1.0, 540, 960), NECK[0], NECK[1], S, d, 0.0, float(g[0]), j)
    img = img.convert('RGB').resize((1080, 1920), Image.LANCZOS)
    import house_look as HL
    img = HL.for_sam(img).convert('RGB')                 # rule S7: the paper look on what Sam sees
    dr = ImageDraw.Draw(img)
    fnt = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 54)
    dr.text((60, 90), label, fill=(20, 20, 20), font=fnt)
    dr.text((60, 160), g[5], fill=(80, 80, 80), font=ImageFont.truetype(
        '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 38))
    return img


WHO = {'man': lambda: FR.person('disgraced', 'journalist'), 'woman': lambda: FR.person('dwpd', 'coach'),
       'patriot': lambda: dict(FE.patriot(), _patriot=True)}


def clip(sp, name, out_dir, who='man'):
    """One gesture: LEAD s at rest, the gesture, TAIL s at rest; drawn at DRAW a second, written at FPS."""
    g = G()[name]
    tag = name.replace(' ', '-') + ('' if who == 'man' else '-' + who)
    fr = os.path.join(out_dir, 'frames-' + tag)
    os.makedirs(fr, exist_ok=True)
    n = int(round((LEAD + g[1] + TAIL) * DRAW))
    hold = FPS // DRAW
    k = 0
    for i in range(n):
        t = i / DRAW - LEAD
        im = frame(sp, g, max(0.0, t) if t > 0 else 0.0, name)
        for _ in range(hold):
            im.save(os.path.join(fr, f'{k:04d}.png'))
            k += 1
    out = os.path.join(out_dir, tag + '-practice.mp4')   # practice: never read as a finished film (17 Dec)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(fr, '%04d.png'),
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', out], check=True)
    return out


def join(paths, out):
    lst = out + '.txt'
    with open(lst, 'w') as f:
        f.writelines(f"file '{os.path.abspath(p)}'\n" for p in paths)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out],
                   check=True)
    os.remove(lst)
    return out


if __name__ == '__main__':
    out_dir = sys.argv[1]
    args = sys.argv[2:]
    who = 'man'
    if args[:2] and args[0] == '--who':                 # --who man | woman | patriot (job step 5's three people)
        who, args = args[1], args[2:]
    names = args or list(ORDER)
    os.makedirs(out_dir, exist_ok=True)
    sp = WHO[who]()
    paths = [clip(sp, n, out_dir, who) for n in names]
    for p in paths:
        print(p)
    if len(paths) > 1:
        print(join(paths, os.path.join(out_dir, 'gestures' + ('' if who == 'man' else '-' + who) + '-practice.mp4')))
