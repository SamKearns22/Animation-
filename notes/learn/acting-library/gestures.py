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
import acting as A           # noqa: E402
import body as B             # noqa: E402
import views as V            # noqa: E402

FPS, DRAW = 24, 12           # the file's frames a second; drawings a second (each held FPS // DRAW frames)
S = 1.15                     # views.person scale: the face about 240 dots tall on the 1080 x 1920 frame (medium shot)
NECK = (540, 760)            # the neck base on the frame
LEAD, TAIL = 0.5, 0.6        # still at rest before the gesture, and after its settle (s)

# Hand places added for gestures (the acting language's format: sw multiple, x, y, z, elbow pole, hand shape; the
# right hand, the left mirrored). Each says what it is for.
GPLACES = {
    # the shrug's open hands: forearms out to the sides from elbows kept by the waist, palms up, a little forward
    # (Sam: "both arms up, palms open, like 'beats me!'"; the elbows low and close: Huwbris's open palm, three rounds)
    'shrug': (1.0, 170.0, 190.0, 80.0, 'down', 'palm'),
    # palms up: both forearms forward and a little out, hands at the waist's height, palms open, elbows LOW and close
    'palms up': (1.0, 70.0, 235.0, 160.0, 'down', 'palm'),
    # a point out to the side at a little under shoulder height, the arm nearly straight (acting 'point side')
    'point': (1.0, 330.0, 120.0, 190.0, 'down', 'point'),
    # the hand to the chest: the palm flat on the breastbone (acting 'heart', Blessed's arrival)
    'chest': A.PLACES['heart'],
}
PLACES = {**A.PLACES, **GPLACES}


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


def G():
    sad, slight = FE.FEELINGS, 0
    return {
        # NOD (Sam passed the tip): chin down AND in about the top of the neck, down quicker than up; a small lift
        # first (the before), two beats of talk, the second smaller, a settle.
        'nod': (0, 1.7, {'nod px': [(0, 0), (4 * F, -4), (11 * F, 16), (17 * F, 2), (23 * F, 11), (31 * F, -2),
                                    (38 * F, 0)]},
                [(0, {}), (0.2, dict(brow_up=0.015, corners=0.25)), (1.4, dict(brow_up=0.015, corners=0.25))], {},
                'yes, agreeing'),
        # HEAD SHAKE (Sam: "a little bit back and forth, like 'no idea'"): the head turns each way, 2-3 swings, each
        # smaller; the eyes lead (0.17 s). The turn is focus.py's front-on turn (Sam's Y, C2): acting's 'head shake'
        # (the face's slide 8.4 and a roll) moved under 10 dots at this size (chat 7's look: no shake on a phone).
        'head shake': (0, 1.9, {'focus': [(0, 0), (4 * F, 0.15), (11 * F, -0.85), (19 * F, 0.7), (27 * F, -0.45),
                                          (35 * F, 0.15), (42 * F, 0)],
                                'focus_eyes': [(0, 0), (2 * F, 0.2), (7 * F, -0.95), (15 * F, 0.8), (23 * F, -0.5),
                                               (31 * F, 0.15), (38 * F, 0)]},
                       [(0, {}), (0.25, dict(brow_up=0.03, frown=-0.015, corners=-0.5)),
                        (1.6, dict(brow_up=0.03, frown=-0.015, corners=-0.5))], {}, "no, or 'no idea'"),
        # SHRUG: shoulders up, one a frame or two before the other (S11), arms up and open, palms up; brows up,
        # corners down; hold; the drop quicker than the rise (S10). The before: a small dip.
        'shrug': (0, 2.0, {'shL': [(0, 0), (4 * F, 4), (12 * F, -14), (30 * F, -13), (36 * F, 3), (42 * F, 0)],
                           'shR': [(0, 0), (5 * F, 4), (14 * F, -14), (31 * F, -13), (37 * F, 3), (43 * F, 0)],
                           'head_roll': [(0, 0), (12 * F, 3), (30 * F, 3), (40 * F, 0)],
                           'nod': [(0, 0), (12 * F, -0.6), (30 * F, -0.6), (40 * F, 0)]},
                  [(0, {}), (10 * F, dict(brow_up=0.06, corners=-0.9)), (30 * F, dict(brow_up=0.06, corners=-0.9)),
                   (42 * F, {})],
                  {'L': [(4 * F, 'rest'), (13 * F, 'shrug'), (30 * F, 'shrug'), (40 * F, 'rest')],
                   'R': [(5 * F, 'rest'), (14 * F, 'shrug'), (31 * F, 'shrug'), (41 * F, 'rest')]},
                  "'beats me!'"),
        # POINT (Sam, GTA: the eyes and the head go to the target first), then the arm in an arc, the elbow natural,
        # hold on the target, back.
        'point': (0, 2.2, {'focus': [(0, 0), (3 * F, -0.1), (10 * F, 0.75), (40 * F, 0.75), (48 * F, 0)],
                           'focus_eyes': [(0, 0), (2 * F, -0.1), (6 * F, 0.9), (38 * F, 0.9), (44 * F, 0)]},
                  [(0, {}), (8 * F, dict(brow_up=0.03, wide=0.1)), (40 * F, dict(brow_up=0.03, wide=0.1)),
                   (48 * F, {})],
                  {'R': [(6 * F, 'rest'), (16 * F, 'point'), (40 * F, 'point'), (50 * F, 'rest')]},
                  'look first, then point: "over there"'),
        # SIGH: the breath in first (chest and shoulders up a little), then a long breath out: shoulders and head
        # drop, the mouth opens and lets the air go, lids lower (Sam: "body compressing into itself").
        'sigh': (0, 2.6, {'shL': [(0, 0), (10 * F, -9), (16 * F, -9), (40 * F, 10), (60 * F, 8)],
                          'shR': [(0, 0), (10 * F, -9), (16 * F, -9), (40 * F, 10), (60 * F, 8)],
                          'nod': [(0, 0), (10 * F, -0.7), (16 * F, -0.7), (40 * F, 2.4), (60 * F, 2.0)],
                          'bob': [(0, 0), (10 * F, -2), (16 * F, -2), (40 * F, 5), (60 * F, 4)]},
                 [(0, {}), (10 * F, dict(brow_up=0.02, wide=0.1)), (16 * F, dict(brow_up=0.02, wide=0.1)),
                  (24 * F, dict(lid4=0.45, frown=-0.03, brow_up=0.01, jaw=0.25, corners=-0.4)),
                  (40 * F, dict(lid4=0.5, frown=-0.03, brow_up=0.01, jaw=0.1, corners=-0.6)),
                  (60 * F, dict(lid4=0.45, frown=-0.02, corners=-0.5))], {},
                 'the breath in, then the long breath out'),
        # STARTLE (Startled's how-to): a blink and a small dip, the pop (brows up level, the stare, jaw dropped),
        # over in under a second, settle; then a look about (Sam). Top size never "cartoony".
        'startle': (0, 2.0, {'bob': [(0, 0), (3 * F, 3), (6 * F, -6), (14 * F, -4), (22 * F, 0)],
                             'nod': [(0, 0), (3 * F, 0.5), (6 * F, -1.2), (14 * F, -0.8), (22 * F, 0)],
                             'look': [(0, 0), (24 * F, 0), (30 * F, 0.5), (38 * F, 0.5), (44 * F, -0.3)]},
                    [(0, {}), (2 * F, dict(blink=True)), (4 * F, dict(blink=False)),
                     (6 * F, dict(brow_up=0.09, wide=0.5, jaw=0.8)), (12 * F, dict(brow_up=0.09, wide=0.5, jaw=0.8)),
                     (22 * F, dict(brow_up=0.06, wide=0.3, jaw=0.2)), (40 * F, dict(brow_up=0.04, wide=0.2))], {},
                    'a jump at a sudden noise, then a look round'),
        # LEAN IN: the head leads, the body follows a few frames later (S12, S11); sized so it reads (Brexit's 0.8
        # degrees was invisible, then "comically large"): about acting's 'house' lean. Side on: turned three-quarter the lean barely showed (chat 7's own look).
        'lean in': (90, 2.0, {'nod': [(0, 0), (3 * F, -0.4), (10 * F, 1.6), (34 * F, 1.6), (44 * F, 0)],
                              'head_roll': [(0, 0), (10 * F, 3), (34 * F, 3), (44 * F, 0)],
                              'lean': [(0, 0), (4 * F, -1), (14 * F, 7), (34 * F, 7), (46 * F, 0)]},
                    [(0, {}), (10 * F, dict(brow_up=(0.03, 0.06), look=0.0, wide=0.1)),
                     (34 * F, dict(brow_up=(0.03, 0.06), wide=0.1)), (44 * F, {})], {},
                    'leaning in to listen'),
        # SLUMP: the breath out first, then head, shoulders, chest in that order (S11), a long slow ease out (S9).
        'slump': (0, 2.6, {'nod': [(0, 0), (6 * F, -0.4), (20 * F, 3.0), (60 * F, 3.0)],
                           'shL': [(0, 0), (6 * F, -4), (26 * F, 12), (60 * F, 12)],
                           'shR': [(0, 0), (6 * F, -4), (27 * F, 12), (60 * F, 12)],
                           'bob': [(0, 0), (8 * F, -1), (32 * F, 8), (60 * F, 8)],
                           'lean': [(0, 0), (10 * F, 0), (34 * F, 4), (60 * F, 4)]},
                  [(0, {}), (6 * F, dict(jaw=0.15)), (20 * F, FE.FEELINGS['defeated'][1]),
                   (60 * F, FE.FEELINGS['defeated'][1])], {},
                  'giving up'),
        # PALMS UP: the forearms rise, the hands turn open, elbows LOW and close (Huwbris's open palm, three rounds).
        'palms up': (0, 2.0, {'shL': [(0, 0), (14 * F, -6), (32 * F, -6), (42 * F, 0)],
                              'shR': [(0, 0), (14 * F, -6), (32 * F, -6), (42 * F, 0)],
                              'head_roll': [(0, 0), (14 * F, 3), (32 * F, 3), (42 * F, 0)]},
                     [(0, {}), (12 * F, dict(brow_up=0.04, frown=-0.01, corners=-0.3)),
                      (32 * F, dict(brow_up=0.04, frown=-0.01, corners=-0.3)), (42 * F, {})],
                     {'L': [(3 * F, 'rest'), (14 * F, 'palms up'), (32 * F, 'palms up'), (42 * F, 'rest')],
                      'R': [(4 * F, 'rest'), (15 * F, 'palms up'), (33 * F, 'palms up'), (43 * F, 'rest')]},
                     "'what can I do?'"),
        # HAND TO CHEST: the palm flat on the breastbone, a small bow or tilt; sincere (the face: sincere's row).
        'hand to chest': (0, 2.2, {'nod': [(0, 0), (14 * F, 0), (22 * F, 1.2), (34 * F, 1.2), (44 * F, 0)],
                                   'head_roll': [(0, 0), (16 * F, 2.5), (36 * F, 2.5), (46 * F, 0)]},
                          [(0, {}), (14 * F, FE.FEELINGS['sincere'][1]), (40 * F, FE.FEELINGS['sincere'][1]),
                           (50 * F, {})],
                          {'R': [(2 * F, 'rest'), (14 * F, 'chest'), (40 * F, 'chest'), (50 * F, 'rest')]},
                          '"I mean it"'),
    }


ORDER = ('nod', 'head shake', 'shrug', 'point', 'sigh', 'startle', 'lean in', 'slump', 'palms up', 'hand to chest')


def pose(sp, g, t):
    """(joints, face extras) for gesture g at t seconds from its start."""
    yaw, _, ch, fk, hands, _ = g
    j = V.standing(sp)
    at = {c: keyed(k, t) for c, k in ch.items()}
    if 'nod px' in at:                         # a nod sized by the eyes' travel on screen (the nod Sam passed)
        per = A.screen_amount('nod', 'house', sp, S, yaw) / A.SIZE_PX['house']
        at['nod'] = at.get('nod', 0.0) + per * at.pop('nod px')
    for sd in 'LR':                            # the shoulders up (-) or down; the arms ride (acting.pose's way)
        up = at.pop('sh' + sd, 0.0)
        if up:
            for jt in ('sh', 'el', 'wr'):
                x0, y0, z0 = j[jt + sd]
                j[jt + sd] = (x0, y0 + up * (1.0 if jt == 'sh' else 0.6), z0)
    size = dict(sw=sp.get('shoulders', 150), hw=sp.get('hw', 70))
    for sd, keys in hands.items():
        spec = [(tk, None if nm == 'rest' else A.place(nm, sd, size, PLACES)) for tk, nm in keys]
        A.arm_keys(j, sp, sd, t, spec)
    for c in ('nod', 'head_roll', 'head_dy', 'lean', 'bob'):
        if c in at:
            j[c] = j.get(c, 0.0) + at[c]
    face = face_at(fk, t) if fk else {}
    for c in ('head_dx', 'look', 'focus', 'focus_eyes'):     # focus: the front-on turn Sam passed (focus.py, C2)
        if c in at:
            face[c] = face.get(c, 0.0) + at[c]
    return j, face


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
    out = os.path.join(out_dir, tag + '.mp4')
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
        print(join(paths, os.path.join(out_dir, 'gestures' + ('' if who == 'man' else '-' + who) + '.mp4')))
