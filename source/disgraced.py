#!/usr/bin/env python3
"""Disgraced (notes/disgraced.md): Channel 4 interview with Huw Edwards in his living room. Chat 2 build: the room
(story/disgraced-places.txt, places kit, three locked views: two, huw, jour), the cast (story/disgraced-people.txt),
both seated in the sitting kit's 'armchair, head level'. Voices, timing and moves come once Sam's takes arrive.

MAP
  frame(view, who_at) ... one view painted with the people seated: [(who, x metres, depth metres, turn degrees)]
  stills ................ the three views: python3 source/disgraced.py stills OUT_DIR
  LINES, SHOTS .......... the script on STAND-IN times (no takes yet; retime from Sam's takes: words.py)
  state(who, t) ......... one person's pose, mouth, blink, eyes at t (acting list: notes/disgraced.md)
  frame_at(t) ........... the picture at t; clip OUT T0 T1: python3 source/disgraced.py clip OUT.mp4 T0 T1
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import people          # noqa: E402
import sitting as C    # noqa: E402
import places as PL    # noqa: E402
import views as V      # noqa: E402
from PIL import Image  # noqa: E402

FILM = 'disgraced'
SHOT_VIEWS = {'two': [('journalist', -0.75, 3.5, 65), ('huw', 0.75, 3.5, -65)],
              'huw': [('huw', 0.0, 1.7, -65)], 'jour': [('journalist', 0.0, 1.7, 65)]}
_S = {}
import math                # noqa: E402
import figure as F         # noqa: E402
import mouths              # noqa: E402

# ---- the script on stand-in times (about 2.6 words a second; Sam's takes replace them). 'who': j journalist, h Huw
LINES = [
    dict(who='j', text='Would you describe yourself as a paedophile?', start=0.4, end=3.4),
    dict(who='h', text='Yes, I am a broadcaster.', start=3.9, end=5.5),
    dict(who='j', text="That's not what I asked you.", start=6.0, end=7.5),
    dict(who='h', text="Oh, I'm sorry, could you repeat that?", start=8.0, end=10.0),
    dict(who='j', text='I asked you whether you consider yourself a paedophile.', start=10.5, end=13.7),
    dict(who='h', text='I would describe my legacy in the media as successful and accomplished.', start=14.3, end=19.4),
    dict(who='j', text='Okay, Huw, say it with me. I,', start=20.0, end=23.0),
    dict(who='h', text='I.', start=23.3, end=23.8),
    dict(who='j', text='Am.', start=24.2, end=24.7),
    dict(who='h', text='Am.', start=25.0, end=25.5),
    dict(who='j', text='A.', start=25.9, end=26.3),
    dict(who='h', text='A.', start=26.6, end=27.0),
    dict(who='j', text='Paedophile.', start=27.5, end=28.5),
    dict(who='h', text='Broadcaster.', start=28.9, end=29.9),
    dict(who='h', text='Really, really good broadcaster.', start=32.6, end=35.0),
]
# the cuts: 1 two, 2 huw, 3 jour, 4 huw, 5 jour, 6 huw, 7 two (to the silence), 8 huw (the line), then back to the two
SHOTS = [('two', 0.0, 3.8), ('huw', 3.8, 5.9), ('jour', 5.9, 7.9), ('huw', 7.9, 10.4), ('jour', 10.4, 14.2),
         ('huw', 14.2, 19.9), ('two', 19.9, 32.2), ('huw', 32.2, 35.4), ('two', 35.4, 37.0)]
DUR = 37.0
WHO = {'j': 'journalist', 'h': 'huw'}
TRACK = {w: [(a + ln['start'], b + ln['start'], sh) for ln in LINES if ln['who'] == w
             for a, b, sh in mouths.track(ln['text'], [(0.0, ln['end'] - ln['start'])])] for w in 'jh'}
BLINKS = {w: F.blinks(7 if w == 'j' else 11, 0.5, DUR, talking=True) for w in 'jh'}


import moves as _moves    # noqa: E402
_orig_pose = _moves.pose


def _pose(sp, name, beat=0.0, target=None):
    """'shape': both open hands up in front at chest height, a small chop down on each word (the journalist
    shaping the words for Huw; no kit gesture raises both hands there, so it is added here: move to shared)."""
    if name != 'shape':
        return _orig_pose(sp, name, beat, target)
    g = _orig_pose(sp, 'palm_open', beat, target)
    dy = 45.0 * beat
    # both hands out in front of the chest, side by side (chat 4: from the two-shot's turned angle the old near hand
    # sat tucked on his chest and read as nothing: "one-armed", critique hunts 1-2; four poses tried side by side)
    g.update(wrL=(-60, 170 + dy, 360), elL=(-190, 280, 150), wrR=(130, 170 + dy, 340), elR=(220, 280, 130))
    g['hand'] = {'L': 'palm', 'R': 'palm'}
    return g


_moves.pose = _pose


def view_of(t):
    return next((s[0] for s in SHOTS if s[1] <= t < s[2]), SHOTS[-1][0])


def _trap(t, a, b, c, d):
    """0 -> 1 -> 0: up from a to b, held to c, down to d."""
    if t <= a or t >= d:
        return 0.0
    if t < b:
        return (t - a) / (b - a)
    return 1.0 if t <= c else (d - t) / (d - c)


def _say(who, t):
    return any(ln['who'] == who and ln['start'] <= t <= ln['end'] for ln in LINES)


def _setup():
    if not _S:
        _S['B'], _S['H'] = C._setup()
        _S['P'] = people.load(FILM)
        people.install(_S['P'])
        _S['D'] = PL.load(FILM)
    return _S


def frame(view, who_at=None):
    s = _setup()
    B, P, D = s['B'], s['P'], s['D']
    img = Image.new('RGBA', (1080, 1920), (255, 255, 255, 255))
    cam = B.Cam(1.0, 540, 960)
    for layer in ('back', 'mid'):
        f = PL.painter(D, view, layer)
        if f:
            f(img, cam, 0.0)
    v = D['views'][view]['camera']
    for who, x, d, yaw in (who_at or SHOT_VIEWS[view]):
        ppm = v['lens'] / d
        k = ppm * 0.00152
        ny = v['horizon'] + v['up'] * ppm - 928 * k
        sp = P[who]
        V.person(img, cam, 540 + x * ppm, ny, k, sp, 0.0, float(yaw), C.pose(sp, 'armchair, head level'))
    f = PL.painter(D, view, 'front')
    if f:
        f(img, cam, 0.0)
    return img.convert('RGB')


def stills(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    for v in SHOT_VIEWS:
        frame(v).save(os.path.join(out_dir, f'still-{v}.jpg'), quality=88)
        print(os.path.join(out_dir, f'still-{v}.jpg'))


def _line(i):
    return LINES[i]


def state(who, t):
    """(sp, joints, head_yaw) for 'j' or 'h' at t (the acting list in notes/disgraced.md)."""
    s_ = _setup()
    sp = dict(s_['P'][WHO[who]])
    seat = C.seat_for('armchair')
    seat = seat() if callable(seat) else seat
    base = C.spec_armrests_level(sp, seat)
    L = LINES
    me = who == 'j'
    # body: the journalist leans in on lines 5 and 7 (0-based 4, 6) and slumps in the last part; Huw nods on his lines
    if me:
        lean_in = max(_trap(t, L[4]['start'] - .3, L[4]['start'], L[4]['end'], L[4]['end'] + .6),
                      _trap(t, L[6]['start'] - .3, L[6]['start'], L[12]['end'], L[12]['end'] + .8))
        slump = _trap(t, L[12]['end'], L[12]['end'] + 1.5, DUR + 5, DUR + 6)
        base['lean'] = base['lean'] + 7.0 * lean_in - 18.0 * slump
        base['head_lean'] = base.get('head_lean', 0.0) - 2.0 * lean_in + 12.0 * slump
        base['head_dy'] = base.get('head_dy', 0.0) + 26.0 * slump
        sp['mood'] = 'neutral'
    else:
        nod = 0.0
        for i in (1, 7, 8, 9, 14):                    # slow nods on "broadcaster", the copied words, the last line
            ln = L[i]
            u = (t - ln['start']) / max(0.4, ln['end'] - ln['start'])
            if 0 <= u <= 1:
                nod += math.sin(math.pi * u) * (6.0 if i in (1, 14) else 3.0)
        base['head_dy'] = base.get('head_dy', 0.0) + nod * 2.0
        # the lips' own channel (sp['mood'] is read by no head kit: the lips never moved, Sam's "static lips"):
        # a closed-lip smirk, one corner up, when he is pleased with himself (acting list: line 1 listening, the
        # end of the legacy line, the silence and the last line)
        sp['smirk'] = 0.6 * max(_trap(t, -1, 0, 3.4, 3.9), _trap(t, L[5]['end'] - .2, L[5]['end'] + .2, 20.6, 21.0),
                                _trap(t, L[13]['end'], L[13]['end'] + .6, DUR + 5, DUR + 6))
    j = C.realize(sp, seat, C.idle(base, t, 3 if me else 5, talking=_say(who, t)))
    # hands: the journalist shapes each word of "I, am, a" with open hands; Huw lifts a hand on "repeat"
    g, beat = 0.0, 0.5
    if me:
        for i in (6, 8, 10):
            u = (t - L[i]['start']) / (L[i]['end'] - L[i]['start'])
            if 0 <= u <= 1:
                beat = math.sin(math.pi * u)
            g = max(g, _trap(t, L[i]['start'] - .25, L[i]['start'] + .05, L[i]['end'] - .1, L[i]['end'] + .25))
        if g == 0.0:
            g = 0.35 * _trap(t, L[6]['start'] + 1.0, L[6]['start'] + 1.4, L[6]['end'] - .3, L[6]['end'])   # "say it with me"
        name = 'shape'
    else:
        g = 0.8 * _trap(t, L[3]['start'] + .8, L[3]['start'] + 1.2, L[3]['end'] - .3, L[3]['end'] + .2)
        name = 'palm_open'
    if g > 0.01:
        j = C.gesture(sp, seat, name, beat, base=base, t=t, seed=3 if me else 5, amount=min(1.0, g))
    shape = mouths.at(TRACK[who], t)
    sp['mouth'] = 'set' if shape == 'rest' else 'v:' + shape
    sp['blink'] = F.blinking(t, BLINKS[who])
    # eyes on the other person. The turned head reads look in its OWN frame (+ towards where the face points;
    # the kit adds 0.3 for that), not on screen: Huw's -0.6 put his pupils on the far side, away from the journalist
    # (measured +0.11 on screen, the journalist on his left; Sam 29 Nov, note 2: "make sure Huw is actually looking
    # at the person he's interacting with"). Both faces point at each other, so both look the same way: +0.3.
    sp['look'] = 0.3
    if not me and L[5]['start'] + .6 < t < L[5]['start'] + 2.2:       # "I would describe..." the considering look
        sp['look'], sp['gaze_dy'] = -0.6, -1.6                       # up and away from him (face frame), then back
    return sp, j


def frame_at(t):
    s_ = _setup()
    B, D = s_['B'], s_['D']
    view = view_of(t)
    img = Image.new('RGBA', (1080, 1920), (255, 255, 255, 255))
    cam = B.Cam(1.0, 540, 960)
    for layer in ('back', 'mid'):
        f = PL.painter(D, view, layer)
        if f:
            f(img, cam, t)
    v = D['views'][view]['camera']
    for who, x, d, yaw in SHOT_VIEWS[view]:
        w = 'j' if who == 'journalist' else 'h'
        sp, j = state(w, t)
        ppm = v['lens'] / d
        k = ppm * 0.00152
        ny = v['horizon'] + v['up'] * ppm - 928 * k
        j2 = V.person(img, cam, 540 + x * ppm, ny, k, sp, t, float(yaw), j)
        _eyeline(w, t, view, 540 + x * ppm, ny, j2)
    f = PL.painter(D, view, 'front')
    if f:
        f(img, cam, t)
    return img.convert('RGB')


# rule 43: who each one looks at, and where that is from each camera (views' yaw: + screen right). Two-shot: the
# other chair straight across (90); a single: the other one just off the frame's edge beside the lens, as the
# chairs are turned (65). The considering look on line 6 is away on purpose (acting list).
AIM = {('two', 'j'): 90.0, ('two', 'h'): -90.0, ('jour', 'j'): 65.0, ('huw', 'h'): -65.0}
LOOK_AWAY = [('huw', LINES[5]['start'] + .5, LINES[5]['start'] + 2.3, 'acting list line 6: eyes drift up as if '
              'thinking, then settle on him')]


def _eyeline(w, t, view, x, y, j2):
    import filmkit
    if (view, w) not in AIM:
        return
    other = 'huw' if w == 'j' else 'journalist'
    aim = AIM[(view, w)]
    filmkit.eyeline(WHO[w], t, (x, y), (math.copysign(1, aim), 0.0), (x + 1000 * math.copysign(1, aim), y),
                    aim=aim, drawn=j2 if isinstance(j2, dict) else None, at=other)


def audits(step=0.25):
    """Pre-flight's film audit (preflight.py calls it): the eyelines on every quarter second (rule 43, now
    measuring turned faces' pupils: Sam 29 Nov, note 2) and the turned mouths at rest, one per shot and person
    (turnhead.mouth_seen_faults: Sam 29 Nov, note 1). Returns faults."""
    import filmkit
    filmkit.EYES.clear()
    for i in range(int(DUR / step)):
        frame_at(i * step)
    faults = filmkit.check_eyelines(allow=LOOK_AWAY)
    seat = C.seat_for('armchair')
    seat = seat() if callable(seat) else seat
    for who in ('huw', 'journalist'):
        faults += [f'HANDS: {who}: {f}' for f in C.armrest_end_faults(seat, C.spec_armrests_level(_setup()['P'][who], seat))]
    return faults + room_faults() + mouth_faults()


# ONE ROOM (Sam 29 Nov: "the bookcase isn't lined up with how we see the bookcase when we see Huw close up"): each
# single sees the wall straight behind its person where the two-shot's line of sight through them lands (Huw at
# 0.75 m across, 3.5 m out, the wall at 5.2: 0.75 x 5.2 / 3.5 = 1.11), so single x = room x - ROOM_SHIFT[view].
ROOM_SHIFT = {'huw': 0.75 * 5.2 / 3.5, 'jour': -0.75 * 5.2 / 3.5}
BLANK_MAX = 0.20     # no one plain patch over this share of any view (Sam 29 Nov: "too much blank wall and floor in the
#                      wide shot": the old wide's sage wall was one patch of 29%; now 14%)


def _x(it):
    a, _, b = it['raw']['x'].partition(' to ')
    return float(a), float(b)


def room_faults(D=None):
    """The room's three views as ONE room (Sam's three notes on the room, 29 Nov). Faults: a back-wall piece named
    in a single and in the two-shot at a different place (more than 5 cm after ROOM_SHIFT); a view whose biggest
    plain patch is over BLANK_MAX; a rug drawn as an upright band ('carpet': "it looks like a vertical block that
    they're standing on"; a floor covering is a flat 'table top' at floor height, in perspective)."""
    import numpy as np
    import cv2
    D = D or PL.load(FILM)
    out = []
    wide = {it['name']: it for it in D['views']['two']['items'] if it.get('name') and 'x' in it['raw']}
    for view, shift in ROOM_SHIFT.items():
        for it in D['views'][view]['items']:
            w = wide.get(it.get('name'))
            if not w or 'x' not in it['raw'] or abs(float(w['raw']['depth']) - 5.2) > 0.2:
                continue                                    # the back wall's own pieces only
            (a, b), (c, d) = _x(it), _x(w)
            if d - c >= 6.0:
                continue                                    # a band past both edges (wall, dado, cornice): no place
            if abs(a + shift - c) > 0.05 or abs(b + shift - d) > 0.05:
                out.append(f'ROOM: {it["name"]} in the {view} single at room x {a + shift:.2f} to {b + shift:.2f}, in '
                           f'the two-shot at {c:.2f} to {d:.2f} (one room: Sam 29 Nov)')
    for view in D['views']:
        out += [f'ROOM: {it["name"]} in {view} is an upright band (carpet): a rug lies flat (table top at z 0; Sam '
                f'29 Nov)' for it in D['views'][view]['items'] if it['kind'] == 'carpet']
        img = frame(view)
        a = np.asarray(img.resize((270, 480))).astype(int) // 6
        key = a[..., 0] * 10000 + a[..., 1] * 100 + a[..., 2]
        big = 0
        for k in np.unique(key):
            n, _, st, _ = cv2.connectedComponentsWithStats((key == k).astype(np.uint8), 4)
            if n > 1:
                big = max(big, int(st[1:, cv2.CC_STAT_AREA].max()))
        if big / (270 * 480) > BLANK_MAX:
            out.append(f'ROOM: the {view} view has one plain patch of {big / (270 * 480):.0%} of the picture (over '
                       f'{BLANK_MAX:.0%}: "too much blank wall and floor", Sam 29 Nov)')
    return out


def mouth_faults():
    """Each person's closed mouth in each shot they are in, drawn with and without it (turnhead.mouth_seen_faults)."""
    import numpy as np
    import turnhead as TH
    out, real_state, real_mouth = [], state, TH.mouth
    for view, a, b in SHOTS:
        t = (a + b) / 2
        for who, x, d, yaw in SHOT_VIEWS[view]:
            w = 'j' if who == 'journalist' else 'h'

            def st(w2, t2, w=w):
                sp, j = real_state(w2, t2)
                sp['blink'] = False
                if w2 == w:
                    sp['mouth'] = 'set'
                return sp, j
            globals()['state'] = st
            try:
                with_m = np.asarray(frame_at(t))
                TH.mouth = lambda p, f, L, sp, lip_c, rest, _w=WHO[w]: (False if sp.get('who') == _w or
                                                                         _w in str(sp.get('name', '')).lower() else
                                                                         real_mouth(p, f, L, sp, lip_c, rest))
                without = np.asarray(frame_at(t))
            finally:
                globals()['state'], TH.mouth = real_state, real_mouth
            faults, _ = TH.mouth_seen_faults(with_m, without, facing_right=yaw > 0)
            out += [f'MOUTH: {who} in {view} at {t:.1f} s: {f} (rule 30, Sam 29 Nov)' for f in faults]
    return out


def clip(out, t0, t1, fps=12, small=True):
    import subprocess
    import tempfile
    tmp = tempfile.mkdtemp()
    n = int(round((t1 - t0) * fps))
    for i in range(n):
        im = frame_at(t0 + i / fps)
        if small:
            im = im.resize((540, 960))
        im.save(os.path.join(tmp, f'f{i:04d}.jpg'), quality=85)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(fps), '-i', os.path.join(tmp, 'f%04d.jpg'),
                    '-pix_fmt', 'yuv420p', '-c:v', 'libx264', out], check=True)
    print(out)


if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        stills(sys.argv[2])
    elif sys.argv[1:2] == ['clip']:
        clip(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif sys.argv[1:2] == ['frame']:
        frame_at(float(sys.argv[3])).save(sys.argv[2], quality=90)
    else:
        raise SystemExit(__doc__)


def picture(t):
    """the critique tool asks a film for its frame by this name"""
    return frame_at(t)
