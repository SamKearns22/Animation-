#!/usr/bin/env python3
"""MAP  The PM at the despatch box, front on (Commons build order step 6; build chat 12, v2 after Sam's notes 9 and 10).

Sam, 20 Dec: "those motions are always filmed from the front or front diagonal, never from the side. I suggest you
look at more PMQ references" and "Ensure you're using all of the up-to-date satire film kits". The 17 Dec broadcast
(24 stills of him at the box, references/commons/pm-box/) is almost all camera 3: straight across the table from the
Opposition side, waist up, Healey seated at his door-end side, the government benches full behind him; he reads head
down, looks up over his glasses to land a line, and opens both hands in front of his chest (12:25:40).

The satire kits used (as the template and Vetoed use them): the people kit's Burnham (Sam's finished head), talking
mouths timed word by word (words.track over mouths), head life on the words (headlife.HeadLife: a tilt and nod per
phrase), blinks (figure.blinks, talking), breath, the passed acting set (actingset: 'palms up', the 'smug' feeling,
slight), the satire hands (satire_style.install_circle_hands), the house look on every drawing (house_look.for_sam).

  LINE ......... his own words from the record (Hansard, 17 Dec, the statement), each word timed (no recording: silent)
  place() ...... where he stands (at the government box) and the scale the camera draws him at
  background() . the room and the seated benches behind him through the camera, once (commons_crowd's seats; Healey
                 in his own place beside the PM)
  pose(t) ...... his joints and face at t: reading (head down, hands on the box), looking up over his glasses, the
                 palms-up gesture on "power up", back to the page
  frame(t) ..... one drawing; clip(OUT) the test at 12 drawings a second (pooled)

    python3 source/commons_pmq.py still OUT.jpg [T]
    python3 source/commons_pmq.py clip OUT.mp4
"""
import math
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import commons_set as CS                                                               # noqa: E402
import commons_box as K                                                                # noqa: E402

CAM = 3
LENS = 0.61          # camera 3 lens x this: about 1.15 m of height at his distance, his belt to above the heads behind him (the stills)
#                      lens chat 3 solved from his real head size fills the frame with the kit's bigger head)
STAND = (-1.38, 0.72)   # up against the table, as commons_box (Sam's photos, note 20)
FACING = 90.0        # towards the Opposition, square to camera 3 (straight across the table)
FPS = 12
READ = ("It is a new direction based on a different theory of change")
LAND = ("not trickle down, but power up.")
T_READ = 0.6                       # the first word
WPS = 2.9                          # words a second (his statement's pace on Parliament TV, 17 Dec: about 170 a minute)
_C = {}


def _words(text, t0):
    ws = text.split()
    out, t = [], t0
    for w in ws:
        d = 0.10 + 0.058 * len(w.strip('.,'))      # about 3 words a second over his mix of short and long words
        out.append((t, t + d * 0.88, w))
        t += d
    return out


_R = _words(READ, T_READ)
T_LAND = _R[-1][1] + 0.55                       # a breath, and his head comes up, before the line he wants heard
WORDS = _R + _words(LAND, T_LAND)
T_END = WORDS[-1][1]
SECS = round(T_END + 1.9, 1)                     # back to the page after the line


def _setup():
    if 'sp' in _C:
        return _C
    import people_parts as PP
    import mouths
    import words as WD
    import figure as F
    from satire_style import install_circle_hands
    mouths.install(PP.B)
    install_circle_hands(PP.B)
    K.STAND, K.FACING = STAND, FACING
    _C['sp'] = K._pm()
    _C['track'] = sorted(WD.track(WORDS))
    _C['blinks'] = F.blinks(7, 0.3, SECS, talking=True)
    import headlife as HL
    n = int(SECS * HL.FPS) + 1
    env = np.zeros(n)
    for a, b, _ in WORDS:                         # the voice's loudness from the word times (no recording)
        env[int(a * HL.FPS):int(b * HL.FPS) + 1] = 0.6 + 0.4 * np.abs(np.sin(np.arange(int(a * HL.FPS), int(b * HL.FPS) + 1)))
    _C['life'] = HL.HeadLife(env, 0.0)
    return _C


CAM_Y = 2.6          # m: a little above his eye line, as the 17 Dec stills look at him (camera 3 as
#                      chat 3 placed it, 4.4 m up and looking down 24 degrees, put a seated Healey as high as the
#                      standing PM and the box across the frame's lower half)
AIM_Y = 1.30         # m (x CS.PEOPLE): the frame's foot just under the box top, his hands and the folder on it in
#                      frame, as Sam's camera 3 photo (references/commons/pm-at-box-sam/2; note 20: "not leaning on a
#                      physical desk"); was 1.62, the box below the frame


def cam():
    """Camera 3 framed on him: its height and aim scale with him (CS.PEOPLE: build chat 15, the PM at the room's
    size; at the full size's 1.62 m aim he dropped to the frame's foot, cut at the chest)."""
    from sets import Cam
    x, y, z, yaw, pitch, f = CS.CAMS[CAM]
    k = CS.PEOPLE
    return Cam((x, CAM_Y * k, z), (STAND[0], AIM_Y * k, STAND[1]), f * 1920 / 1080 * LENS)


def _sm(t, a, b):
    import moves
    return moves.ease(min(1.0, max(0.0, (t - a) / (b - a))))


def beats(t):
    """read: head down over the page; up: looking up over his glasses at the Opposition; palms: the palms-up
    gesture's own time (actingset, 2.0 s) from just before "power up"."""
    up = _sm(t, T_LAND - 0.7, T_LAND - 0.15) * (1 - _sm(t, T_END + 1.2, T_END + 1.8))
    t_palms = next(a for a, b, w in WORDS if w.startswith('power')) - 0.75
    return dict(read=1.0 - up, up=up, palms=t - t_palms)


def hands_px(cm, half=0.15):   # 0.30 m apart, inside his shoulders at the room's size, on the folder (Sam's photos)
    """Where the camera draws his two palms on the box's top, either side of his papers, each hand on its own side of
    the picture (the kit's 'R' is the picture's right at a front view: with them the other way round his forearms
    crossed over his belly)."""
    x0, x1, y, zs, zn = K.box_top()
    zc = STAND[1]
    pts = [(x0 + 0.06, y + 0.02, zc + d) for d in (-half, half)]
    px = sorted((cm.project(p)[0] for p in pts), key=lambda q: q[0])
    return {'L': px[0], 'R': px[1]}


def _share(keys, t):
    """How far a gesture's hand is from its rest (0) to its place (1) at t, from its timed keys [(t, 'rest' | place)]."""
    import actingset as AS
    pts = [(tk, 0.0 if nm == 'rest' else 1.0) for tk, nm in keys]
    if t <= pts[0][0]:
        return pts[0][1]
    for (t0, a), (t1, b) in zip(pts, pts[1:]):
        if t < t1:
            return a + (b - a) * AS.ease((t - t0) / (t1 - t0))
    return pts[-1][1]


def pose(t, cm):
    import views as V
    import actingset as AS
    import mouths
    import figure as F
    import gown
    C = _setup()
    sp = C['sp']
    x, y, s, yaw = K.place(sp, cm)
    b = beats(t)
    j = V.standing(sp)
    j['lean'] = 1.5                                    # upright: he bows his head to read, not his body
    j['nod'] = 12.0 * b['read']
    j, _ = V.hands_onto(K.FLAT_CAM(), x, y, s, dict(sp, full=True, pose='custom'), yaw, j, hands_px(cm), shape='palm',
                        rounds=4)
    face = {}
    g = AS.gesture('palms up')
    if 0.0 <= b['palms'] <= g[1]:
        face = AS.apply(j, sp, g, b['palms'], scale=s)     # the passed gesture: its timing, shoulders and head
        k = _share(g[4]['R'], b['palms'])
        if k > 0:                                          # its hands at waist height in front are where his rest on
            import figure as F                             # the box already: lifted to his chest, out to the sides,
            sw = sp.get('shoulders', 150)                  # palms up, as his own at 12:25:40 (references/commons/pm-box)
            for sd, sg in (('L', -1.0), ('R', 1.0)):
                el, wr = np.array(j['el' + sd], float), np.array(j['wr' + sd], float)
                here = wr + (wr - el) / (np.linalg.norm(wr - el) or 1.0) * F.HAND['palm']
                V.arm_to(j, sd, tuple(here + (np.array((sg * (sw - 20.0), 90.0, 260.0)) - here) * k), 'down', 'palm')
            j['over'] = {'L', 'R'}
    roll, nod = C['life'].at_time(t)
    j['head_roll'] = j.get('head_roll', 0.0) + roll
    j['nod'] = j.get('nod', 0.0) + nod
    shape = mouths.at(C['track'], t)
    spt = gown.glasses_down(sp, b['up'])               # over his glasses when he looks up (behaviour study 1)
    spt = dict(spt, mouth='rest' if shape == 'rest' else 'v:' + shape, blink=F.blinking(t, C['blinks']),
               look=0.0, lid4=0.5 * b['read'])   # reading: lids down on the page
    smug = AS.feeling('smug', 'slight')
    for k, v in smug.items():                          # the line he wants heard: a slight smug as he looks up
        if k in ('smirk', 'lid4', 'corners', 'squint'):
            spt[k] = spt.get(k, 0.0) + v * b['up']
    spt.update({k: v for k, v in face.items() if k not in ('look',)})
    return j, spt, (x, y, s, yaw)


def background(cm):
    """The room and the government benches behind him, seated MPs on them (commons_crowd's seats and crowd), drawn
    once: what camera 3 shows behind and beside him. Healey sits in his own front-bench place at the PM's door end."""
    if 'bg' in _C:
        return _C['bg'].copy()
    import commons_crowd as CC
    import commons_cast as CCa
    import people
    from sets import draw_parts
    img = Image.new('RGBA', (1080, 1920), (255, 255, 255, 255))
    CS.draw(cm, img)
    seats = [p for p in CC.seats() if p[0] < 0 and abs(p[4] - STAND[1]) < 4.0]
    mps = people.crowds('commons')['mps']
    healey_at = min((p for p in seats if p[1] == 0 and p[4] < STAND[1] - 0.3), key=lambda p: STAND[1] - p[4])
    cast = {p: people.crowd_person(mps, i) for i, p in enumerate(sorted(seats, key=lambda q: (q[4], q[1])))}
    hc = CCa.cast('A', who=('healey',))
    cast[healey_at] = hc['healey']
    people.install({**{str(i): sp for i, sp in enumerate(cast.values())}, 'healey': hc['healey']})
    for k in range(4, -1, -1):
        row = sorted([p for p in seats if p[1] == k], key=lambda p: -math.dist((p[2], p[3] + 1.0, p[4]), cm.pos))
        for p in row:
            X = cm.project((p[2], p[3] + 1.0, p[4]))[0][0]
            i = sorted(cast).index(p)
            pose = 'upright' if cast[p] is hc['healey'] else CC.pose_for(i)   # the crowd mix (Sam's Y, build chat 15)
            eyes = (dict(lid4=0.5, look=0.0) if 'reading' in pose else   # reading their papers
                    dict(look=max(-0.8, min(0.8, (540.0 - X) / 350.0))))   # the rest look at him (17 Dec stills), not at us
            CC.put_on_bench(img, cm, dict(cast[p], **eyes), p[2], p[3], p[4], 90.0, pose=pose, speaker=STAND)
        if k > 0:
            only = {(-1, k - 1)}
            draw_parts(img, cm, CS.bench_rows(only) + CS.bench_end_posts(only), per_pixel=True)
    _C['bg'] = img
    return img.copy()


def frame(t=0.0):
    import views as V
    import sets
    CS.B.SS = 1
    sets.B.SS = 1
    cm = cam()
    img = background(cm)
    j, spt, (x, y, s, yaw), = pose(t, cm)
    j['mid'] = [lambda p, j2, view: p.img.alpha_composite(K.table_layer(cm))]
    V.person(img, sets.FLAT, x, y, s, dict(spt, full=True, pose='custom'), t, yaw, j)
    return img


def _render(args):
    tmp, i = args
    import house_look
    house_look.for_sam(frame(i / FPS).convert('RGB')).save('%s/f%04d.png' % (tmp, i))
    return i


def clip(out, workers=4):
    import subprocess
    import tempfile
    from multiprocessing import Pool
    tmp = tempfile.mkdtemp()
    with Pool(workers) as pool:
        pool.map(_render, [(tmp, i) for i in range(int(SECS * FPS))])
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', tmp + '/f%04d.png',
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-vf', 'scale=540:960', out], check=True)
    return tmp


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['still']:
        import house_look
        house_look.for_sam(frame(float(a[2]) if len(a) > 2 else 0.0).convert('RGB')).save(a[1], quality=90)
        print(a[1])
    elif a[:1] == ['clip']:
        print(clip(a[1]), a[1])
