#!/usr/bin/env python3
"""DWP'd (notes/dwpd.md): the DWP website, as a broken error screen, goes through a disability benefit interview at
a Jobcentre Plus desk. Chat 4 build: the set (dwpd_set.py, from the plan dwpd_plan.py), the coach seated typing
(sitting kit, her hands on the keyboard), the screen seated (dwp_screen.Rig seated), the shots on a draft clock
(about 2.6 words a second) until Sam's recordings arrive.

MAP
  coach_j(t, typing) ... the coach's seated joints: hips on her chair, forearms on the desk, hands on the keyboard
  frame(shot, t) ....... one picture: the room, the desk, both seated, through the shot's camera
  SHOTS, SHOT_CAST ..... the locked shot list (notes "Shots") on the draft clock
  picture(t) ........... the picture at t (the board and the critique ask for it by this name)

    python3 source/dwpd.py frame OUT.jpg [SHOT] [T]
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from PIL import Image          # noqa: E402

import dwpd_plan as PL         # noqa: E402

FILM = 'dwpd'
PLAN = 'dwpd_plan'
THREE_QUARTER_OK = PL.THREE_QUARTER_OK      # rule 38: the two-shot is Sam's three-quarter staging (plan)
U = 0.00152                    # metres per person unit (series.M_PER_UNIT)
_S = {}

# ---- the script on the draft clock (about 2.6 words a second, a short gap after each line; Sam's takes replace it)
SCRIPT = [
    ('coach', 'So you describe yourself as disabled and you want to make a claim.'),
    ('screen', "I'm the victim of a serious cyber attack."),
    ('coach', "Alright, so I'm gonna ask you some questions about your capabilities, okay?"),
    ('coach', 'Can you access your home page?'),
    ('screen', 'Well, I can—'),
    ('coach', 'Are you able to clear your cache?'),
    ('screen', "That's not really the problem—"),
    ('coach', 'Do you offer people the choice of accepting or denying cookies and are you able to reach across a '
              'table and grab a cookie if required?'),
    ('screen', 'I am very damaged.'),
    ('coach', "Okay, well based on what you've told me you aren't eligible for support Mr .Gov, alright?"),
    ('screen', 'I have a note from my Cybersecurity Officer.'),
    ('coach', 'Alright, thank you.'),
    ('coach', "I've added it to your journal."),
]


def _clock():
    t, out = 0.6, []
    for who, text in SCRIPT:
        n = len(text.split())
        d = max(1.0, n / 2.6)
        out.append(dict(who=who, text=text, start=round(t, 2), end=round(t + d, 2)))
        t += d + 0.45
    return out


LINES = _clock()
# script lines 3a/3b are one line in Sam's script, split for shots 1b and 2; line 11 gets the drop after it
_L = {k: LINES[i] for i, k in enumerate(['1', '2', '3a', '3b', '4', '5', '6', '7', '8', '9', '10', '11', '12'])}
DROP = _L['11']['end'] + 0.9                      # the note into the bin (11's stage direction)
DUR = round(_L['12']['end'] + 1.2, 2)
SHOTS = [('1', 0.0, _L['2']['end'] + 0.2), ('1b', _L['2']['end'] + 0.2, _L['3a']['end'] + 0.2),
         ('2', _L['3a']['end'] + 0.2, _L['3b']['end'] + 0.2), ('3', _L['3b']['end'] + 0.2, _L['4']['end'] + 0.2),
         ('4', _L['4']['end'] + 0.2, _L['5']['end'] + 0.2), ('5', _L['5']['end'] + 0.2, _L['6']['end'] + 0.2),
         ('6', _L['6']['end'] + 0.2, _L['7']['end'] + 0.2), ('7', _L['7']['end'] + 0.2, _L['8']['end'] + 0.2),
         ('8', _L['8']['end'] + 0.2, _L['9']['end'] + 0.2), ('9', _L['9']['end'] + 0.2, DUR)]
SHOT_CAM = {'1': 'two', '1b': 'two', '9': 'two', '2': 'coach', '4': 'coach', '6': 'coach', '8': 'coach',
            '3': 'screen', '5': 'screen', '7': 'screen close'}
SHOT_CAST = {n: (['screen', 'coach'] if SHOT_CAM[n] == 'two' else [SHOT_CAM[n].split()[0]]) for n, _, _ in SHOTS}
T = {f'l{k}': v['start'] for k, v in _L.items()}
T['drop'] = DROP


def shot_at(t):
    for n, a, b in SHOTS:
        if a <= t < b:
            return n
    return SHOTS[-1][0]


# ---- the people
def _setup():
    if not _S:
        import people
        import sitting as C
        _S['B'], _S['H'] = C._setup()
        _S['P'] = people.load(FILM)
        people.install(_S['P'])
    return _S


COACH_SEAT = dict(kind='office', col=(52, 84, 160), top=(72, 106, 182))   # blue office chair (photo 1)


def _coach_frame():
    """Her forward and right in the plan (unit vectors) from her facing."""
    a = math.radians(PL.COACH_FACING)
    f = (math.sin(a), math.cos(a))
    return f, (f[1], -f[0])


def _body(pt):
    """A plan point (x, z) in metres to her body frame (units across to her right, units forward)."""
    f, r = _coach_frame()
    dx, dz = pt[0] - PL.COACH_AT[0], pt[1] - PL.COACH_AT[1]
    return (dx * r[0] + dz * r[1]) / U, (dx * f[0] + dz * f[1]) / U


def coach_j(t=0.0, typing=True):
    """Seated on her chair, forearms on the desk top, hands on the keyboard (the sitting kit's arm_rest: hand and
    elbow on the surface, rule 78); typing taps each hand down in turn, quick and small."""
    import sitting as C
    s = _setup()
    sp = s['P']['coach']
    seat = C.Seat(COACH_SEAT['kind'], col=COACH_SEAT['col'], top=COACH_SEAT['top'])
    top = C.FLOOR - PL.DESK['size'][2] / U - seat.bob
    kx, kz = _body(PL.THINGS['keyboard']['at'])
    arms = {}
    for side, sg in (('L', -1), ('R', 1)):
        hx = kx + sg * 62
        a = C.arm_rest((hx * sg, top, kz - 10), top, 'palm')
        if typing:
            ph = t * 7.5 + (0.0 if side == 'L' else 0.5)
            a['hand'] = (a['hand'][0], a['hand'][1] - 8 * max(0.0, math.sin(ph * math.pi)), a['hand'][2])
        arms[side] = a
    spec = C._spec(lean=9.0, arms=arms)
    base = C.spec_upright(sp, seat)
    for k in ('feet', 'knee_pole'):
        if base.get(k):
            spec[k] = base[k]
    j = C.realize(sp, seat, spec)
    return sp, j


# ---- the picture
def cam_of(name):
    import sets as S
    c = PL.CAMS[name]
    return S.Cam(c['pos'], c['look'], c['focal'])


# ---- the screen's acting (notes "The acting list", screen rows; measured by source/screencheck.py)
def word_at(line, word):
    """When a word of a line is said on the clock (draft: words spread evenly over the line)."""
    L = _L[line]
    ws = [w.strip('.,?!\u2014-').lower() for w in L['text'].split()]
    i = next(n for n, w in enumerate(ws) if w == word.lower() or w.endswith(word.lower()))
    return round(L['start'] + (i + 0.5) / len(ws) * (L['end'] - L['start']), 3)


# Each screen row of the acting list as a demand the check measures: lean in degrees at the word (+ in, - back),
# arms (left, right) arriving on the word, rock = its talking rock on its own line (strength 3, back between words)
SCREEN_ROWS = [
    dict(line='1', body='still, hands in lap', still=True, arms=('lap', 'lap')),
    dict(line='2', lands='serious', tip=3, arms=('chest', 'chest'), rock=True, why='tips in, hands pressed to its chest'),
    dict(line='3a', lands='questions', tip=2, why='leans forward, hopeful', rest_next=True),
    dict(line='4', lands='Well', tip=3, arms=('explain', 'lap'), rock=True, why='one hand up to explain'),
    dict(line='5', frozen=True, why='hand frozen mid-air (seen at the cut back)'),
    dict(line='6', lands='problem', tip=3, arms=('shrug', 'shrug'), rock=True, why='small shrug, palms out'),
    dict(line='7', sag=True, why='sags back in the chair over the line'),
    dict(line='8', lands='very', tip=6, arms=('plead', 'plead'), rock=True, why='leans right in, both hands open'),
    dict(line='10', lands='note', tip=3, arms=('note', 'note'), rock=True, why='holds the note out, both hands'),
    dict(line='11', drop=True, arms=('lap', 'lap'), why='arms drop on the drop'),
    dict(line='12', body='still, slumped back', still=True, slump=True, still_from_drop=1.0),
]
ROCK_HZ = 1.6           # the talk test's rock (Sam's Y, 30 Nov): in on a burst of words, back between them
SAG = -7.0              # degrees back: sagging / slumped in the chair
ARM_MOVE = 0.45         # seconds an arm change takes, arriving on its word
# moves that go by way of a third pose: straight from the explaining hand to the shrug, the elbow folds flat halfway
# (the house arm rule stops a render under 25 degrees); by way of the lap it stays above 45
VIA = {('explain', 'shrug'): 'lap'}


def _move(a, b, u):
    via = VIA.get((a, b))
    if not via:
        return (a, b, u)
    return (a, via, 2 * u) if u < 0.5 else (via, b, 2 * u - 1)


def _ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def _keys():
    """The lean's base keys (arrive time, degrees, seconds to get there) and the arm keys (arrive, left, right,
    seconds), from SCREEN_ROWS; the talking rock goes on top (_rock)."""
    import dwp_screen as W
    lean = [(0.0, 0.0, 0.0)]
    arms = [(0.0, 'lap', 'lap', 0.0)]
    rocks = []
    for r in SCREEN_ROWS:
        L = _L[r['line']]
        w = word_at(r['line'], r['lands']) if r.get('lands') else None
        if r.get('rock'):
            base = W.LEAN[6] - 6 if r.get('tip') == 6 else 0.0
            lean.append((L['start'], base, 0.5))
            rocks.append((L['start'], L['end'], w, W.LEAN[r['tip']] - base))
        elif r.get('tip'):
            lean.append((w, W.LEAN[r['tip']], 0.8))
        if r.get('arms') and w is not None:
            arms.append((w - 0.05, r['arms'][0], r['arms'][1], ARM_MOVE))
        if r.get('rest_next'):                       # hands back to the lap during the next line (off camera), so
            nx = list(_L)[list(_L).index(r['line']) + 1]          # the next gesture starts from rest (chest to
            arms.append((_L[nx]['start'] + 0.8, 'lap', 'lap', 0.6))   # explain direct folds the elbow to 1 degree)
        if r.get('sag'):
            lean.append((L['end'], SAG, 0.8 * (L['end'] - L['start'])))
            arms.append((L['start'] + 0.9, 'lap', 'lap', 0.7))
        if r.get('drop'):
            arms.append((DROP + 0.35, 'lap', 'lap', 0.35))
        if r.get('slump'):
            lean.append((DROP + 0.8, SAG, 0.8))   # slumps back as its arms drop
        if r['line'] == '8':                         # after the plea, back upright while she answers (screen off)
            lean.append((_L['9']['start'] + 0.6, 0.0, 0.6))
            arms.append((_L['9']['start'] + 0.6, 'lap', 'lap', 0.6))
    return sorted(lean), sorted(arms, key=lambda a: a[0]), rocks


def _rock(t, rocks):
    for a, b, w, amp in rocks:
        if a - 0.1 <= t <= b + 0.15:
            edge = _ease((t - a + 0.1) / 0.25) * _ease((b + 0.15 - t) / 0.25)
            return amp * max(0.0, math.cos(2 * math.pi * ROCK_HZ * (t - w))) * edge
    return 0.0


def screen_state(t):
    """What the screen does at t: lean (degrees, + towards her), left and right arm (a pose or a move between two)."""
    if '_keys' not in _S:
        _S['_keys'] = _keys()
    lean_k, arm_k, rocks = _S['_keys']
    v = lean_k[0][1]
    for t1, val, dur in lean_k[1:]:
        if t >= t1:
            v = val
        elif t > t1 - dur:
            v = v + (val - v) * _ease((t - (t1 - dur)) / dur)
            break
        else:
            break
    arm = (arm_k[0][1], arm_k[0][2])
    for t1, al, ar, dur in arm_k[1:]:
        if t >= t1:
            arm = (al, ar)
        elif t > t1 - dur:
            u = _ease((t - (t1 - dur)) / dur)
            arm = tuple(a if a == b else _move(a, b, u) for a, b in zip(arm, (al, ar)))
            break
        else:
            break
    return dict(lean=round(v + _rock(t, rocks), 3), arms=arm)


def screen_rig(cam, t):
    """The screen's Rig and its picture camera for this shot camera at t (drawing and the check use this one)."""
    import dwp_screen as W
    fl, k = cam.project((PL.SCREEN_AT[0], 0.0, PL.SCREEN_AT[1]))
    a = math.radians(PL.SCREEN_FACING)
    yaw = cam.yaw_of((PL.SCREEN_AT[0], 0.0, PL.SCREEN_AT[1]), (math.sin(a), math.cos(a)))
    kk = k * U
    oy = fl[1] - (W.LAP + W.SEAT_H - W.BOT) * kk
    st = screen_state(t)
    return W.Rig(yaw, st['lean'], st['arms'][0], pose_r=st['arms'][1], seated=True), W.Cam(fl[0], oy, kk)


def _screen(img, cam, t):
    rig, c = screen_rig(cam, t)
    rig.draw(img, c)


def _coach(img, cam, t, after_body):
    import views as V
    s = _setup()
    sp, j = coach_j(t)
    fl, k = cam.project((PL.COACH_AT[0], 0.0, PL.COACH_AT[1]))
    kk = k * U
    a = math.radians(PL.COACH_FACING)
    yaw = cam.yaw_of((PL.COACH_AT[0], 0.0, PL.COACH_AT[1]), (math.sin(a), math.cos(a)))
    j['mid'] = list(j.get('mid', [])) + [lambda p, j2, view: after_body()]
    return V.person(img, s['B'].Cam(1.0, 540, 960), fl[0], fl[1] - 928 * kk, kk, sp, t, yaw, j)


def frame(name='two', t=0.0):
    import sets as S
    import dwpd_set as D
    _setup()
    cam = cam_of(name)
    img = Image.new('RGBA', (1080, 1920), (230, 230, 226, 255))
    D.room(img, cam)
    D.divider(img, cam)
    S.draw_parts(img, cam, D.bin_parts())

    def desk():
        D.draw_desk(img, cam)
        D.on_desk(img, cam)
    _coach(img, cam, t, desk)
    _screen(img, cam, t)
    return img.convert('RGB')


def picture(t):
    """the board and the critique ask a film for its frame by this name: the shot's own camera (SHOT_CAM)"""
    return frame(SHOT_CAM[shot_at(t)], t)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['frame']:
        frame(a[2] if len(a) > 2 else 'two', float(a[3]) if len(a) > 3 else 0.0).save(a[1], quality=90)
    else:
        raise SystemExit(__doc__)
