#!/usr/bin/env python3
"""The Patriot 5: the film (chat 15, 29 Nov): all eleven shots joined, timed by estimate until Sam records the voices.
Danny Tommo sighs in his cell; the Patriot's head pops up at the window; the tower of eight outside; the plan; the
walking boat in its disguises at the prison gate; "Allahu Akbar"; the officers stare.

MAP (rule 61)
  setup ............. NAME, FILM, NOTES, HAS, FPS, LINES (stand-in times: about 3 words a second), SHOTS
                      [(shot, t0, t1)], DUR, SHOT_CAST, ALLOWED_POPS, HOOK and KEEP_CLEAR (Sam's Hook Text, 28 Nov), scene_of(t)
  lips .............. TRACK (mouths.track on the stand-in times), mouth_at(who, t), word_at(n, word); HEAD_LIFE /
                      head_life(who): each speaker's head tilts and nods on their lines (rule 74; the Patriot's balaclava
                      hides his mouth, so his head carries the talk)
  cell drawing ...... cell(view, t, actors): any cell view with people: who stands beyond the wall is drawn through
                      the window (paint_with's `beyond`), who is in the room over the set, in its night and moonlight;
                      the Patriot's head in the window blocks the moonbeam (his shadow in the pool; rule 5)
  people ............ patriot_at_window(t, ...) (on the tower: its sway, every window shot), danny_seated(t),
                      danny_at_sill(view, t, ...) (palms onto the sill as the set draws it)
  shot 1 ............ shot1(t): cell_front; Danny's deep sigh (SIGH), the Patriot's head pops up (POP), "Danny?"
  shot 2 ............ shot2(t): cell_side; patriots5_cell.climb (look up, stand, climb onto the cot), the Patriot's
                      head in the window
  shot 3 ............ shot3(t): cell_grate_in; the Patriot, eager, nods on "boss", fists at the bars
  shot 4 ............ shot4(t): patriots5_tower.frame (the swaying tower, side-on)
  shot 5 ............ shot5(t): cell_grate_out; Danny at the sill, sincerely touched
  shot 6 ............ shot6(t): cell_behind; the Patriot's talking hands (patriots5_cast.patriot_talk), Danny's slow
                      nods and his lean in on "invisible"
  shots 7, 9, 11 .... officers(t, look, ...): gate_front, the two officers: 7 their pupils follow the boat right to
                      left; 9 the stare, "Uuuh, what are you doing?" (a slight lean), the other one slow blink; 11
                      their pupils slide to each other (Sam: "the pupil-looking method")
  shots 8, 10 ....... boat(view, t, oh, akbar): notes/patriots5-sets/boat_clip.py (gate_road: the crossing;
                      gate_patriot: frozen on "Oh", the Patriot's startle and his stiff hands-up on "Akbar", the nods)
  picture ........... picture(t) -> the clean frame (no captions, no Hook Text: finish.py adds those)
  sound, render ..... soundtrack() (silent until Sam records), final(out, small, span), caption_at(t)

    python3 source/patriots5.py stills OUT_DIR T [T ...]
    python3 source/patriots5.py final OUT.mp4 [--small] [--span T0 T1]
"""
import math
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'notes', 'patriots5-sets'))
import people as PK                  # noqa: E402
import places as PL                  # noqa: E402
import places_rooms as PR            # noqa: E402
import patriots5_cast as PC          # noqa: E402
import patriots5_cell as PCell       # noqa: E402

CAST = PK.install(__import__('people_before').load('patriots5'))
PC.install()
B, V = PC.PP.B, PC.PP.V
W, H = 1080, 1920

# ================================================================================================= setup
NAME = 'patriots5'
FILM = 'patriots5'
NOTES = os.path.join(os.path.dirname(HERE), 'notes', 'patriots5.md')
HAS = {'people', 'rooms', 'voices'}
FPS = 12
_LEN = [('1', 5.2), ('2', PCell.BEATS['end']), ('3', 2.3), ('4', 6.0), ('5', 2.9), ('6', 9.2), ('7', 3.0),
        ('8', 5.0), ('9', 3.0), ('10', 4.5), ('11', 2.8)]
SHOTS, _t = [], 0.0
for _n, _d in _LEN:
    SHOTS.append((_n, round(_t, 3), round(_t + _d, 3)))
    _t += _d
DUR = round(_t, 3)
T0 = {n: a for n, a, _ in SHOTS}
SHOT_LEN = {n: b - a for n, a, b in SHOTS}
# shot-relative beats (estimates until Sam records)
SIGH = dict(inhale=(0.3, 1.3), exhale=(1.3, 2.5))           # shot 1: the breath in, then out and down
POP = 2.55                                                   # shot 1: his head pops up into the window
BLINK9 = 2.25                                                # shot 9: the other officer's one slow blink after "doing"
# Sam's recordings (2 Dec). 'audio' is the take; 'at' = (when his speech begins in the shot, estimate for the end);
# pauses inside a take longer than 'cap' seconds are shortened so the line fits its shot (shots are locked).
_PV, _GT = 'patriot-voice-2dec/take', 'patriots5-guard-tommo/rec'
LINES = [
    dict(who='patriot', shot='1', text='Danny?', at=(2.65, 3.6), audio=_PV + '1', crop=0.93),   # crop: Sam, 2 Dec: cut the sharp breath before "Danny"

    dict(who='tommo', shot='2', text='Boys? Is that you?', at=(0.55, 2.7), audio=_GT + '24'),
    dict(who='patriot', shot='3', text="Yeah, boss, it's us.", at=(0.3, 1.5), audio=_PV + '3'),
    dict(who='patriot', shot='4', text="Nick's head is up my arse. It's blood horrible. Anyway, we're 'ere to get you "
                                       "out.", at=(0.3, 5.6), audio=_PV + '4'),
    dict(who='tommo', shot='5', text="That's amazing, boys. What's the plan?", at=(0.25, 2.4), audio=_GT + '25'),
    dict(who='patriot', shot='6', text="We've been watching your videos, boss. We've got a plan. We've come up with a "
                                       "means of infiltration that's completely invisible to British authorities.",
         at=(0.3, 8.7), audio=_PV + '5'),
    dict(who='officer', shot='9', text='Uuuh, what are you doing?', at=(0.4, 2.0), audio=_GT + '26'),
    dict(who='patriot', shot='10', text='Oh, uh. Allahu Akbar.', at=(0.15, 2.6), audio=_PV + '6', cap=1.05),
    # note 50 (Sam, 30 Nov, animatic 9): a new line after "Danny?". Kept last so every other line keeps its number
    # (word_at(n), word_times(n)); shot 1 is a second longer for it (4.2 -> 5.2), camera unchanged.
    dict(who='patriot', shot='1', text='Danny Tommo?', at=(3.75, 4.9), audio=_PV + '2', cap=0.12),
]
DANNY2 = 9                                                   # note 50's line number
import json as _json                                         # noqa: E402
import audiokit as MA                                        # noqa: E402  (was mossad_audio: the same, 3 Dec)
SR_A = MA.SR


def _squeeze(x, stretches, cap):
    """The take with each pause longer than cap cut down to cap; returns (audio, map of [(raw_t, new_t)] knots)."""
    parts, knots, pos, new = [], [(0.0, 0.0)], 0.0, 0.0
    for (a0, b0), (a1, b1) in zip(stretches[:-1], stretches[1:]):
        gap = a1 - b0
        if gap > cap:
            cut_a, cut_b = b0 + cap / 2, a1 - cap / 2        # keep half the cap at each side of the silence
            seg = x[int(pos * SR_A):int(cut_a * SR_A)]
            parts.append(seg)
            new += len(seg) / SR_A
            knots += [(cut_a, new), (cut_b, new)]
            pos = cut_b
    seg = x[int(pos * SR_A):]
    parts.append(seg)
    knots.append((len(x) / SR_A, new + len(seg) / SR_A))
    return np.concatenate(parts), knots


def _warp(knots, t):
    for (r0, n0), (r1, n1) in zip(knots[:-1], knots[1:]):
        if t <= r1:
            return n0 + (t - r0) * ((n1 - n0) / (r1 - r0) if r1 > r0 else 0)
    return knots[-1][1]


for _i, _ln in enumerate(LINES):
    _v = MA.line(_ln['audio'])
    if _ln.get('crop'):
        _v = _v[int(_ln['crop'] * SR_A):].copy()
        _f = int(0.01 * SR_A)
        _v[:_f] *= np.linspace(0.0, 1.0, _f)
    _st = MA.pauses(_v, 0.12)
    _v, _kn = _squeeze(_v, _st, _ln.get('cap', 0.35))
    _st = MA.pauses(_v, 0.12)
    _ln['_voice'], _ln['_stretches'], _ln['_voice0'] = _v, _st, _st[0][0]
    _w = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio', _ln['audio'] + '.words.json')))['words']
    _ln['_wt'] = [max(0.0, _warp(_kn, a - _ln.get('crop', 0.0)) - _st[0][0]) for a, _, _ in _w]       # each spoken word's start, from his first sound
    _ln['_wn'] = len(_w)
    _ln.update(start=T0[_ln['shot']] + _ln['at'][0], n=_i + 1)
    _ln['end'] = _ln['start'] + _st[-1][1] - _st[0][0]
    _ln['_dur'] = _ln['end'] - _ln['start']
# The acting check's rows (Sam, 29 Nov: "the acting notes ... have not been convincingly implemented"): each acting-
# list row a person must visibly carry, measured on the drawing by source/actcheck.py (shot, who, talk|react, from, to).
ACT_ROWS = [('1', 'tommo', 'react', 2.9, 5.1), ('3', 'patriot', 'talk', None, None), ('5', 'tommo', 'talk', None, None),
            ('6', 'patriot', 'talk', None, None), ('10', 'patriot', 'talk', None, None)]
SHOT_MARKS = {'1': ['tommo'], '2': [], '3': ['patriot'], '4': [], '5': ['tommo'], '6': [], '7': ['officer', 'guard2'],
              '8': [], '9': ['officer', 'guard2'], '10': [], '11': ['officer', 'guard2']}   # rule 38: who is front on
SHOT_CAST = {'1': ['tommo', 'patriot'], '2': ['tommo', 'patriot'], '3': ['patriot'], '4': ['patriot'] + [c['name'] for c in
             PC.CREW], '5': ['tommo'], '6': ['patriot', 'tommo'], '7': ['officer', 'guard2'],
             '8': ['patriot'] + [c['name'] for c in PC.CREW], '9': ['officer', 'guard2'],
             '10': ['patriot'] + [c['name'] for c in PC.CREW], '11': ['officer', 'guard2']}
FACE_ASKED = [('1', 'patriot', POP - 0.1, POP + 1.5, 'note 25 (Sam, 29 Nov): "Give him wide eyes as he suddenly pops '
               'up"; they settle after 0.9 s')]   # actcheck.face_faults: saucer eyes allowed only where Sam asked
ALLOWED_POPS = [('patriot', POP - 0.1, POP + 0.25, 'his head rises into the window from behind the sill, hidden by the '
                 'wall below it (the screenplay beat; seen frame by frame, chat 17)')]
HOOK = ('Danny Tommo Prison Break 🇬🇧', {'y': 300, 'until': 3.0, 'tilt': -7})   # Sam's words (28 Nov); the diagonal card (rule 75, Sam 2 Dec); above the window (KEEP_CLEAR)
KEEP_CLEAR = [("the cell window (the Patriot's head pops up in it)",
               lambda t: (330, 560, 750, 900) if t < SHOTS[0][2] else None)]


def scene_of(t):
    for n, t0, t1 in SHOTS:
        if t < t1:
            return n, t - t0
    n, t0, _ = SHOTS[-1]
    return n, t - t0


def shot_of(t):
    return scene_of(t)[0]


def _seg(t, a, b):
    u = max(0.0, min(1.0, (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def _bump(t, at, rise=0.12, hold=0.2, fall=0.2):
    return _seg(t, at, at + rise) * (1 - _seg(t, at + rise + hold, at + rise + hold + fall))


# ================================================================================================= lips
import mouths                        # noqa: E402
TRACK = {}
for _ln in LINES:
    _s0 = _ln['_stretches'][0][0]
    TRACK.setdefault(_ln['who'], []).extend((a + _ln['start'], b + _ln['start'], sh) for a, b, sh in
                                            mouths.track(_ln['text'], [(a - _s0, b - _s0) for a, b in _ln['_stretches']]))
for _v in TRACK.values():
    _v.sort()                        # note 50's line sits last in LINES but second in time


def word_at(n, word):
    """Film time line n reaches `word` (its syllables spread evenly over the stand-in time)."""
    ln = LINES[n - 1]
    words = ln['text'].split()
    k = next(i for i, w in enumerate(words) if w.strip(',.?!').startswith(word))
    if ln['_wn'] == len(words):                      # his real word times (Sam's recording)
        return ln['start'] + ln['_wt'][k]
    syl = [mouths._syllables(w) for w in words]
    return ln['start'] + ln['_dur'] * sum(syl[:k]) / sum(syl)


def word_times(n, shot):
    """Shot-relative start of every word of line n (for moves.word_beat: the hands beat on the words)."""
    ln = LINES[n - 1]
    words = ln['text'].split()
    if ln['_wn'] == len(words):
        return [ln['start'] - T0[shot] + w for w in ln['_wt']]
    syl = [mouths._syllables(w) for w in words]
    return [ln['start'] - T0[shot] + ln['_dur'] * sum(syl[:k]) / sum(syl) for k in range(len(words))]


def mouth_at(who, t):
    """'v:SHAPE' while who is speaking at film time t, else None."""
    if who not in TRACK:
        return None
    s = mouths.at(TRACK[who], t)
    return None if s == 'rest' else 'v:' + s


HEAD_LIFE = {}


def head_life(who):
    """Rule 74: who's head tilts and nods on their own lines (headlife, from the stand-in syllables until Sam's takes
    give the loudness), in film time."""
    if who not in HEAD_LIFE:
        import headlife
        n = int(DUR * FPS) + 2
        env = np.zeros(n)
        for a, b, sh in TRACK.get(who, ()):
            if sh != 'rest':
                env[int(a * FPS):int(b * FPS) + 1] = 0.6
        HEAD_LIFE[who] = headlife.HeadLife(env, 0.0, fps=FPS, seed=31 + len(HEAD_LIFE))
    return HEAD_LIFE[who]


for _w in TRACK:                     # rule 74: filled at load, so the checks see it
    head_life(_w)


# the beats on the words (shot-relative; move with the stand-in times, and with Sam's takes once laid in)
NOD3 = word_at(3, 'boss') - T0['3']                          # shot 3: the nod on "boss"
OH = LINES[7]['start'] - T0['10']                            # shot 10: "Oh": the startle, the boat freezes
FACE_ASKED.append(('10', 'patriot', LINES[7]['start'] - 0.1, LINES[7]['start'] + 0.75 * (LINES[7]['end'] - LINES[7]['start']),
                   'note 43 (shot 10, Sam, 29 Nov): "\'Oh!\' - eyes go wide ... \'Um\' - eyes still wide" (to Allahu)'))
AKBAR = word_at(8, 'Akbar') - T0['10']                       # ... "Akbar": his hands go up, the nods
INVISIBLE = word_at(6, 'invisible') - T0['6']                # shot 6: Danny leans in
# note 19 (Sam, 29 Nov: "more expression with the Patriot's eyes ... check Patriots 3"): his eyes act each phrase
# (shot-relative time, the face from there on; eased over EYE_MOVE s): look -1..1 is his pupils left..right
EYES6 = [(0.0, dict(brow_up=0.03, lid4=0.05, look=0.0)),                             # eager, proud
         (word_at(6, 'watching') - T0['6'], dict(brow_up=0.055, lid4=0.0, look=0.0)),  # wide: "we've been watching"
         (word_at(6, 'plan') - T0['6'] - 0.2, dict(brow_up=-0.01, lid4=0.4, look=0.0, sly=1.0)),   # "a plan": conspiratorial narrowing (Sam, 30 Nov)
         (word_at(6, 'means') - T0['6'] - 0.3, dict(brow_up=0.0, lid4=0.3, look=-0.8)),   # a glance left ...
         (word_at(6, 'means') - T0['6'] + 0.15, dict(brow_up=0.0, lid4=0.3, look=0.8)),   # ... and right
         (word_at(6, 'infiltration') - T0['6'], dict(brow_up=-0.015, lid4=0.45, look=0.0)),   # narrow, sly
         (INVISIBLE - 0.1, dict(brow_up=0.065, lid4=0.0, look=0.0)),                      # wide: "invisible"
         (word_at(6, 'authorities') - T0['6'] - 0.2, dict(brow_up=0.01, lid4=0.4, look=0.5, lopsided=0.5))]   # knowing
EYE_MOVE = 0.18
BAR_HAND = ((-100.0, -55.0, 55.0), 'fist')                   # shot 6: his left fist round a bar (shot 3's grip)


def eyes6(u):
    """The Patriot's eyes in shot 6 at shot time u (EYES6, eased; blinks from head_life stay on top)."""
    k = max([i for i, (a, _) in enumerate(EYES6) if a <= u] or [0])
    a = EYES6[k - 1][1] if k > 0 else EYES6[0][1]
    b = EYES6[k][1]
    e = _seg(u, EYES6[k][0], EYES6[k][0] + EYE_MOVE)
    return {key: a.get(key, 0.0) + (b.get(key, 0.0) - a.get(key, 0.0)) * e for key in set(a) | set(b)}
GEST6 = [(0.0, 'open')] + [(word_at(6, w) - T0['6'] + d, g) for w, d, g in (   # shot 6's hands, each on its word
    ('We', -0.1, 'open'), ('watching', -0.1, 'temple'), ('your', -0.1, 'point'), ('boss', 0.1, 'open'),
    ('got', -0.1, 'point'), ('plan', -0.25, 'temple'), ('come', -0.1, 'open'), ('infiltration', -0.45, 'chop'),
    ('infiltration', 0.0, 'chop2'), ('completely', -0.1, 'open'), ('invisible', -0.1, 'wide'),
    ('authorities', -0.15, 'hush'))]
# actcheck (chat 25: travel 0.24, beats 0.11 against Patriots 3's energy): a new gesture on nearly every phrase, the
# talking hand beats on every word (moves.word_beat), and on the two-handed words ('open', 'wide') his bar hand lets
# go to join in, back to the bar after
BEAT6 = (0.0, -85.0, 12.0)           # torso units the talking hand lifts on each word (out, up, forward)
NARROW6 = 0.35   # chat 25: the window is barely wider than his head (seen at full size): any hand further out than
                 # this is behind the wall, so every gesture is made in front of his face
TWO6 = ('open', 'wide')


# ================================================================================================= cell drawing
D = PL.load(FILM)
_PCS = {}


def pieces(view):
    if view not in _PCS:
        _PCS[view] = {p.it['kind']: p for p in PL.pieces(D, view)}
    return _PCS[view]


def cell(view, t, actors, backlight=None):
    """One cell view with people at film time t (the shared places_rooms.night_room). actors: [(draw(im), plan x,
    plan depth)]. backlight: the moon behind whoever is outside the window (note 39; places_rooms.moon_behind); None:
    the place's own (its moonbeam's 'behind', note 44: one light in every view of the cell)."""
    B.SS = 1
    return PR.night_room(D, view, t, actors, backlight=backlight)


def _placed(view, sp, j, px, pd, facing, nz):
    """A standing person (no feet shown) at plan (px, pd), facing on the plan (0: towards shot 1's lens), neck nz m up."""
    L = PL.LevelCam.of(D, view)
    win = pieces(view)['grated window']
    cx, cd = win.cam_xd(px, pd)
    yaw = (D['views'][view]['camera'].get('facing', 0.0) - facing) % 360
    s = L.ppm(cd) * sp['height'] * 0.84 / 928.0
    X, neck_y = L.p(cx, cd, nz)
    return X, neck_y, s, yaw


def _drawer(X, neck_y, s, sp, yaw, j, t=0.0, head_turn=0.0):
    cam = B.Cam(1.0, 540, 960)
    hy = yaw + head_turn if head_turn else None
    return lambda im: V.person(im, cam, X, neck_y, s, dict(sp, full=True, pose='custom'), t, yaw, j, head_yaw=hy)


# ================================================================================================= people
WIN_X = 0.0                          # note 27: his face centred between the bars, a fist on each (was 0.07)
WALL = 0.3                           # note 28: the cell wall's thickness (m; the set's 'deep', was 0.45)
NECK_AT_SILL = 2.06                  # the Patriot's neck (m): his chin just over the outer sill (chat 8)


def patriot_at_window(view, t, sp, j, nz=NECK_AT_SILL, dx=0.0):
    """The Patriot on top of the tower at film time t: the tower's own sway (shot 4's, its clock running on through
    the window shots so they agree), his face at the bars at the sway's near end."""
    tt = t - T0['4']
    toward, side = PC.top_sway(tt)
    px, pd = WIN_X + dx + side, PC.window_depth(tt)
    X, neck_y, s, yaw = _placed(view, sp, j, px, pd, 0.0, nz)
    return _drawer(X, neck_y, s, sp, yaw, j, t), px, pd


def danny_seated(view, t, lean, head_dy, face, pose=None, head_turn=0.0):
    """head_turn: degrees the head turns from the body (note 24: he looks about with his head, not only his eyes)."""
    import stepup as SU
    sp, j, R, heading, feet, planted = PCell.seated(face, lean, head_dy)
    if pose:
        j = pose(j)
    room = SU.Room(D, view, sp['height'])
    X, neck_y, s, yaw, j = SU.place(room, j, R, heading, feet, planted)
    j['chair_draw'] = lambda *a, **k: None
    cam = B.Cam(1.0, 540, 960)
    hy = yaw + head_turn if head_turn else None
    return (lambda im: V.person(im, cam, X, neck_y, s, sp, t, yaw, j, head_yaw=hy)), R[0], R[1]


def danny_at_sill(view, t, face, px=-0.02, nod=0.0, lean=0.0, pose=None, head_turn=0.0):
    """Up on the cot on his toes, palms onto the inner sill as the set draws it (chat 9's contact by screen); lean:
    his head and shoulders that many metres nearer the window (the palms stay put on the sill)."""
    L = PL.LevelCam.of(D, view)
    win = pieces(view)['grated window']
    sp = dict(CAST['tommo'], **face)
    sp['head_life'] = head_life('tommo')
    j = PC.danny_sill(sp)
    X, neck_y, s, yaw = _placed(view, sp, j, px, 4.0 + lean, 180.0, 2.0)
    want = {}
    for sd, sg in (('L', -1), ('R', 1)):
        sx_, sy_ = L.p(*win.cam_xd(px - sg * 0.17, win.d0 + 0.1), win.z0)
        want[sd] = (sx_, sy_ - 0.6 * 26 * s)
    cam = B.Cam(1.0, 540, 960)
    j, _ = V.hands_onto(cam, X, neck_y, s, dict(sp, full=True, pose='custom'), yaw, j, want)
    if nod:
        j['nod'] = nod
    if pose:                                       # shot 5 (note 32): the hands leave the sill to act
        j = pose(j)
    return _drawer(X, neck_y, s, sp, yaw, j, t, head_turn=head_turn), px, 4.0 + lean


def sill_want(view, px, s, away=False):
    """Where each palm lands on the inner sill (screen): the window's middle +-0.17 m, just into the room. away: he
    faces the wall with his back to the lens (shot 2), so his left hand is on the screen's left."""
    L = PL.LevelCam.of(D, view)
    win = pieces(view)['grated window']
    want = {}
    for sd, sg in (('L', 1), ('R', -1)) if away else (('L', -1), ('R', 1)):
        sx_, sy_ = L.p(*win.cam_xd(px - sg * 0.17, win.d0 + 0.1), win.z0)
        want[sd] = (sx_, sy_ - 0.6 * 26 * s)
    return want


def sill_hands(view, cam, X, neck_y, s, sp, yaw, j, px, k=1.0):
    """The reach to the sill (note 17, shot 2): the hands move from their pose j to the palms on the sill's middle
    (contact by screen) as k goes 0 -> 1."""
    jt, _ = V.hands_onto(cam, X, neck_y, s, dict(sp, full=True, pose='custom'), yaw, dict(j), sill_want(view, px, s, away=True), pole='out')
    out = dict(j)
    for key in ('elL', 'elR', 'wrL', 'wrR'):
        if key in jt and key in j:
            out[key] = tuple(a + (b - a) * k for a, b in zip(j[key], jt[key]))
    if k > 0.5:
        out['hand'] = dict(jt.get('hand', j.get('hand', {})))
    return out


def _patriot_sp(mood, t, extra=None):
    sp, j = PC.patriot(mood)
    sp.update(extra or {})
    sp['head_life'] = head_life('patriot')
    return sp, j


# ================================================================================================= shot 1
STARTLE_WIDE, STARTLE_BROW = 0.35, 0.03                 # note 24 again: a held-back start (was 1.0 and 0.06)
LOOK_TURN = 45.0                                          # note 24: degrees the head turns as his eyes look about
LOOK_UP = 14.0          # actcheck (chat 25, head 0.31): on the last look his head tips up to the window, puzzled
HOLD_HEAD = dict(x=64.0, y=-92.0, z=50.0)                 # note 18: the palms at his cheekbones (torso frame)


def danny1(u):
    """Danny in shot 1 at u seconds: (lean, head drop, face, pose(j), head turn). Note 45 (Sam, 29 Nov): shot 2
    starts from exactly this at the cut (danny1(shot 1's length)), so the two are one drawing, never two copies."""
    import views as VV
    i, o = SIGH['inhale'], SIGH['exhale']
    up, down = _seg(u, *i), _seg(u, *o)
    hold = 1 - _seg(u, POP - 0.35, POP + 0.25)                 # hands at his head until the pop
    # Note 24 (Sam, 29 Nov): "a strong startled reaction when P speaks, jumping out his skin then looking about for
    # the speaking". jolt: up in a tenth of a second on "Danny?", held, half down; look: eyes left, right, left.
    said = LINES[0]['start'] - T0['1']
    jolt = _seg(u, said + 0.04, said + 0.14) * (1 - 0.55 * _seg(u, said + 0.5, said + 0.8))
    said2 = LINES[DANNY2 - 1]['start'] - T0['1']               # note 50: "Danny Tommo?": he is still searching
    look = _seg(u, said + 0.45, said + 0.6) * (1 - 2 * _seg(u, said + 0.75, said + 0.95)) + \
        _seg(u, said2 + 0.25, said2 + 0.45)
    lean = 9.0 - 3.0 * up + 7.0 * down - 15.0 * jolt
    head = 16.0 - 8.0 * up + 16.0 * down * hold + 6.0 * down * (1 - hold) - 26.0 * jolt
    upward = _seg(u, said2 + 0.6, said2 + 0.85)                  # the last look: up, towards the voice (end of "Tommo?")
    head -= LOOK_UP * upward
    face = dict(PC.SAD)
    face['lid4'] = PC.SAD['lid4'] + 0.3 * up * (1 - down) + 0.25 * down   # eyes shut on the breath out
    face['brow_up'] = PC.SAD['brow_up'] + 0.02 * up * (1 - down)
    # Note 21 (Sam, 29 Nov): "The sigh is better but requires the mouth action": the lips part on the breath in,
    # open wide as the breath goes out, close to a loose 'O' and shut as it ends.
    if i[0] + 0.25 <= u < i[1] - 0.1:
        face['mouth'] = 'v:etc'                              # the breath in through parted lips
    elif o[0] <= u < o[0] + 0.45:
        face['mouth'] = 'v:O'                                # the breath out, round and open
    elif o[0] + 0.45 <= u < o[1] - 0.2:
        face['mouth'] = 'v:U'                                # the last of it blown out, lips forward
    if jolt > 0.05:
        # Sam, 29 Nov (on the clip): "shocked face too cartoony": a real start, not saucer eyes and a round O: the
        # lids open a little past rest, the brows lift a little, the lips part
        face.update(lid4=0.0, wide=STARTLE_WIDE * jolt, brow_up=STARTLE_BROW * jolt + PC.SAD['brow_up'] * (1 - jolt),
                    frown=0.0, smile=-0.25, look=look)
        face['mouth'] = 'v:etc'                              # lips parted (the gasp, then as he looks about)
        searching = _seg(u, said + 0.45, said + 0.65)        # then puzzled as he searches: brows knit, lips shut
        if searching > 0.5:
            face.update(frown=0.0, brow_up=PC.SAD['brow_up'] + 0.02 * searching, wide=0.0)   # searching, open, not cross
            face['mouth'] = 'v:MBP' if upward < 0.5 else 'v:etc'
    pose = lambda j: _startle(VV, _hold_head(VV, j, up, down, hold), jolt)
    return lean, head, face, pose, (LOOK_TURN * look if jolt > 0.05 else 0.0)


def shot1(t):
    """Note 18 (Sam, 29 Nov): the sigh front on, his head held in his hands, sighing downwards. Little forward lean
    (a deep lean from the front squashes the flat body: "compressing into itself ... cardboard cutout"); the breath
    shows in the shoulders (up on the breath in, down past rest on the long breath out) and the head sinking into
    the hands; the hands go back to his lap before "Danny?" (shot 2 starts there)."""
    import views as VV
    u = t - T0['1']
    lean, head, face, pose, turn = danny1(u)
    draw, rx, rd = danny_seated('cell_front', t, lean, head, face, pose=pose, head_turn=turn)
    actors = [(draw, rx, rd)]
    if u >= POP:                                             # his head pops up from below the sill, overshoots
        k = _seg(u, POP, POP + 0.14)
        nz = 1.70 + (NECK_AT_SILL + 0.05 - 1.70) * k - 0.05 * _seg(u, POP + 0.14, POP + 0.3)
        # note 25 (Sam, 29 Nov): "Give him wide eyes as he suddenly pops up": wide on the pop, settling a little
        # note 50/51: no answer to "Danny?", so on "Danny Tommo?" he leans further in, eyes wide, darting round the
        # cell (left, right, then down at Danny), brows up
        s2 = LINES[DANNY2 - 1]['start'] - T0['1']
        again = _seg(u, s2 - 0.2, s2 + 0.1)
        dart = -_seg(u, s2 - 0.15, s2 + 0.0) + 2 * _seg(u, s2 + 0.3, s2 + 0.45) - _seg(u, s2 + 0.65, s2 + 0.8)
        sp, j = _patriot_sp('stare', t, dict(wide=1.0 - 0.4 * _seg(u, POP + 0.9, POP + 1.4) * (1 - again),
                                             brow_up=0.06 + 0.02 * again, look=dart))
        actors.append(patriot_at_window('cell_front', t, sp, j, nz + 0.04 * again))
        # note 39 (Sam, 29 Nov): the light comes from the moon behind him, round his outline, never from his face
        return cell('cell_front', t, actors, backlight=0.8 + 0.2 * _seg(u, POP - 0.1, POP + 0.1))
    return cell('cell_front', t, actors, backlight=0.8)


def _startle(VV, j, k):
    """Note 24: Danny jumps out of his skin: shoulders up round his ears, both hands fly up off his lap, fingers
    spread, to chest height (k 0..1)."""
    if k <= 0.02:
        return j
    for key in ('shL', 'shR'):
        if key in j:
            j[key] = (j[key][0], j[key][1] - 22.0 * k, j[key][2])
    for sd, sg in (('L', -1), ('R', 1)):
        w0, e0 = tuple(j['wr' + sd]), tuple(j['el' + sd])
        VV.arm_to(j, sd, (sg * 118.0, -40.0, 70.0), 'down', 'palm')
        j['wr' + sd] = tuple(a + (b - a) * k for a, b in zip(w0, j['wr' + sd]))
        j['el' + sd] = tuple(a + (b - a) * k for a, b in zip(e0, j['el' + sd]))
    if k > 0.4:
        j['hand'] = dict(j.get('hand', {}), L='palm', R='palm')
    return j


def _hold_head(VV, j, up, down, hold):
    """The arms of shot 1's sigh on the seated pose j: shoulders up on the breath in, down past rest on the breath
    out (the sigh reads in them); hands at his cheekbones while hold is 1, back to the lap as it falls to 0."""
    sh = -12.0 * up * (1 - down) + 7.0 * down
    for key in ('shL', 'shR'):
        if key in j:
            j[key] = (j[key][0], j[key][1] + sh, j[key][2])
    if hold <= 0:
        return j
    lap = {sd: tuple(j['wr' + sd]) for sd in 'LR'}
    el0 = {sd: tuple(j['el' + sd]) for sd in 'LR'}
    sink = -14.0 * down                                      # the hands stay at his cheeks as the head goes down into them
    for sd, sg in (('L', -1), ('R', 1)):
        VV.arm_to(j, sd, (sg * HOLD_HEAD['x'], HOLD_HEAD['y'] + sink - 0.4 * sh, HOLD_HEAD['z']), (0.55, 1.0, 0.6), 'palm')   # elbows down, out, forward to the knees
        if hold < 1:
            j['wr' + sd] = tuple(a + (b - a) * hold for a, b in zip(lap[sd], j['wr' + sd]))
            j['el' + sd] = tuple(a + (b - a) * hold for a, b in zip(el0[sd], j['el' + sd]))
    if hold > 0.5:
        j['hand'] = dict(j.get('hand', {}), L='palm', R='palm')
    return j


# ================================================================================================= shot 2
def shot2(t):
    import stepup as SU
    u = t - T0['2']
    sp, j, R, heading, feet, planted = PCell.climb(u)
    # Note 45 (Sam, 29 Nov): "have shot 2 pick up from exactly where DT leaves off in 1 and give him some energy and
    # speed as he moves up": the cut starts on shot 1's last drawing of him (pose, head, hands, face), and the quick
    # rise (BEATS 'stand') carries him out of it; checked by cut_match (cutmatch.py) at every cut he spans.
    a0 = PCell.BEATS['stand'][0]
    w = _seg(u, a0 - 0.1, a0 + 0.25)
    if w < 1:
        import moves as MV
        l1, h1, f1, pose1, _ = danny1(T0['2'] - T0['1'])
        f1, j1 = PCell.seated(f1, l1, h1)[:2]
        j1 = pose1(j1)
        j = MV.mix_poses(j1, j, w)
        m = _seg(u, 0.0, a0 + 0.1)                           # the face: only its settings (numbers), never colours
        sp = dict(sp, **{k: v + (sp[k] - v) * m for k, v in f1.items() if k in sp and type(v) is float
                         and type(sp[k]) in (float, int)})
        if m < 0.5 and 'mouth' in f1:
            sp['mouth'] = f1['mouth']
    sp['head_life'] = head_life('tommo')
    room = SU.Room(D, 'cell_side', sp['height'])
    X, neck_y, s, yaw, j = SU.place(room, j, R, heading, feet, planted)
    j['chair_draw'] = lambda *a, **k: None
    cam = B.Cam(1.0, 540, 960)
    k = _seg(u, PCell.BEATS['step'][0] + 0.3, PCell.BEATS['sill'][1])
    if k > 0:                                                # note 17: the palms land on the sill's middle by screen
        j = sill_hands('cell_side', cam, X, neck_y, s, sp, yaw, j, 0.0, k)   # the window's middle
    psp, pj = _patriot_sp('stare', t)
    return cell('cell_side', t, [(lambda im: V.person(im, cam, X, neck_y, s, sp, t, yaw, j), R[0], R[1]),
                                 patriot_at_window('cell_side', t, psp, pj)])


# ================================================================================================= shot 3
# Notes 26-27 (Sam, 29 Nov, shot 3): "No visible acting from P. A lot of his character is conveyed with eye and head
# movements." "Hands should hold onto bars as he wobbles and sways." Patriots 3's energy, drawn better: eyes dart
# (checking nobody is coming), the brows pop on "Yeah", a big nod on "boss", the head cocks with a proud squint on
# "it's us", then a glance back over his shoulder; his fists stay wrapped round the outer bars (contact by screen)
# while the tower sways him, so his arms take up the sway. (shot time, face, head turn degrees, head roll)
ACT3 = [(0.0, dict(brow_up=0.04, lid4=0.0, look=-0.9), -14.0, 0.0),        # rising into view, eyes darting left
        (0.18, dict(brow_up=0.04, lid4=0.0, look=0.9), 12.0, 0.0),         # ... and right
        (word_at(3, 'Yeah') - T0['3'] - 0.05, dict(brow_up=0.075, lid4=0.0, look=0.0, wide=0.7), 0.0, -0.08),  # "Yeah!" (note 44: lifted, not psycho-wide; note 51: his stress, 0..1)
        (NOD3 + 0.1, dict(brow_up=0.04, lid4=0.0, look=0.0, wide=0.5), 0.0, 0.0),    # the nod on "boss"
        (word_at(3, 'us') - T0['3'] - 0.15, dict(brow_up=0.04, lid4=0.0, look=0.3, wide=0.1, lopsided=0.6), 10.0, 0.14),  # proud, eyes stay open (note 44: a half-shut squint read drunk)
        (1.75, dict(brow_up=0.05, lid4=0.0, look=-1.0, wide=0.6), -45.0, 0.0),   # a look back: anyone coming?
        (2.05, dict(brow_up=0.04, lid4=0.1, look=0.2), 0.0, 0.05)]               # back to Danny, eager
BAR_X = 0.2                                                 # the outer bars, either side of his face (window x)
BAR_Z = (2.3, 2.26)                                         # his fists' height on them (left, right: not a mirror)
# actcheck (chat 25: travel 0.19, beats 0): the fists stay on the bars (note 27) but act: they jump up the bars as he
# hauls himself up on "Yeah" (HAUL3 m), and on "it's us" the right one lets go for a little wave, then grips again
YEAH3 = word_at(3, 'Yeah') - T0['3']
HAUL3 = 0.09
WAVE3 = (word_at(3, 'it') - T0['3'], 1.55)


def act3(u):
    k = max([i for i, r in enumerate(ACT3) if r[0] <= u] or [0])
    a, b = ACT3[max(0, k - 1)], ACT3[k]
    e = _seg(u, b[0], b[0] + 0.14)
    face = {key: a[1].get(key, 0.0) + (b[1].get(key, 0.0) - a[1].get(key, 0.0)) * e for key in set(a[1]) | set(b[1])}
    return face, a[2] + (b[2] - a[2]) * e, a[3] + (b[3] - a[3]) * e


def shot3(t):
    u = t - T0['3']
    face, turn, roll = act3(u)
    sp, j = _patriot_sp('rest', t, face)
    for sd, sg in (('L', -1), ('R', 1)):                             # fists at the bars, beside his face
        V.arm_to(j, sd, (sg * 100.0, -110.0, 55.0), 'out', 'fist')
    j['nod'] = j.get('nod', 0.0) + 0.45 * _bump(u, NOD3, 0.1, 0.08, 0.2) - 0.15 * _bump(u, NOD3 + 0.4, 0.1, 0.05, 0.2)
    j['head_roll'] = roll
    view = 'cell_grate_in'
    tt = t - T0['4']
    px, pd = WIN_X + PC.top_sway(tt)[1], PC.window_depth(tt)
    X, neck_y, s, yaw = _placed(view, sp, j, px, pd, 0.0, NECK_AT_SILL)
    L = PL.LevelCam.of(D, view)
    win = pieces(view)['grated window']
    haul = _seg(u, YEAH3 - 0.1, YEAH3 + 0.05)                   # "Yeah!": both fists jump up the bars, the right first
    haul_r = _seg(u, YEAH3 - 0.15, YEAH3)
    zs = (BAR_Z[0] + HAUL3 * haul, BAR_Z[1] + HAUL3 * haul_r)
    want = {sd: L.p(*win.cam_xd(sg * BAR_X, win.d0 + WALL), zs[k]) for k, (sd, sg) in enumerate((('L', -1), ('R', 1)))}
    cam = B.Cam(1.0, 540, 960)
    j, _ = V.hands_onto(cam, X, neck_y, s, dict(sp, full=True, pose='custom'), yaw, j, want, pole='out')
    w = _seg(u, WAVE3[0] - 0.15, WAVE3[0]) * (1 - _seg(u, WAVE3[1], WAVE3[1] + 0.15))
    if w > 0.01:                                                # "it's us": the right hand lets go, a little wave
        jw = dict(j)                                            # beside his face, then grips the bar again
        V.arm_to(jw, 'R', (75.0 + 38.0 * math.sin(2 * math.pi * 3.2 * (u - WAVE3[0])), -150.0, 60.0), 'out', 'palm')
        for key in ('elR', 'wrR'):
            j[key] = tuple(a + (b - a) * w for a, b in zip(j[key], jw[key]))
        if w > 0.5:
            j['hand'] = dict(j.get('hand', {}), R='palm')
    return cell(view, t, [(_drawer(X, neck_y, s, sp, yaw, j, t, head_turn=turn), px, pd)])


# ================================================================================================= shot 4
_TW = {}


def shot4(t):
    import patriots5_tower as PT
    img, tw = PT.frame(t - T0['4'], _TW.get('tw'))
    _TW['tw'] = tw
    for c in tw.clips:         # note 40 (Sam: "find out why the clipping tools aren't picking up on it"): the tower's
        print(f'tower check FAULT: {c}', file=sys.stderr)   # own checks ran on every drawing but nothing printed them
    return img


# ================================================================================================= shot 5
TOUCHED = dict(smile=0.4, brow_up=0.03, frown=-0.02, lid4=0.1)      # sincerely touched (Sam: Y, 27 Nov)


# Note 32 (Sam, 29 Nov: "weak acting on DT"): "That's amazing, boys. What's the plan?" sincerely touched, then eager.
# Chat 25 (actcheck, travel 0.89): the rubbing hands were below the sill, hidden by the wall: now at his chin, and
# "the plan?" asks with palms up and out (every hand move above the sill, where the grate shows it).
# (shot time, hands: None on the sill or {side: (torso point, shape)}, face, lean m, head turn, head roll)
_W5 = {w: word_at(5, w) - T0['5'] for w in ('amazing', 'boys', 'What', 'plan')}
ACT5 = [(0.0, None, dict(TOUCHED, lid4=0.0, brow_up=0.05), 0.0, 0.0, 0.0),                       # wide, taking it in
        (_W5['amazing'] - 0.2, {'L': ((-62.0, -150.0, 70.0), 'palm'), 'R': ((62.0, -150.0, 70.0), 'palm')},  # hands to
         dict(TOUCHED, brow_up=0.075, lid4=0.0, smile=0.7, wide=0.5), 0.03, 0.0, 0.12),     # his cheeks, moved
        (_W5['amazing'] + 0.35, {'L': ((-62.0, -150.0, 70.0), 'palm'), 'R': ((62.0, -150.0, 70.0), 'palm')},
         dict(TOUCHED, brow_up=0.06, lid4=0.25, smile=0.8), 0.03, 0.0, -0.12),              # a slow shake of the head
        (_W5['boys'] - 0.15, {'L': ((-150.0, -120.0, 95.0), 'palm'), 'R': ((150.0, -120.0, 95.0), 'palm')},   # palms
         dict(TOUCHED, brow_up=0.05, lid4=0.1, smile=0.9), 0.0, 0.0, 0.0),                  # open out: "boys!"
        (_W5['What'] - 0.05, {'L': ((-22.0, -140.0, 120.0), 'palm'), 'R': ((22.0, -140.0, 120.0), 'palm')},   # hands
         dict(brow_up=0.02, lid4=0.35, smile=0.5, look=0.3), 0.06, 12.0, 0.0),              # together, rubbing: eager
        (_W5['plan'] - 0.1, {'L': ((-165.0, -125.0, 95.0), 'palm'), 'R': ((150.0, -105.0, 95.0), 'palm')},
         dict(brow_up=0.075, lid4=0.0, smile=0.6, look=0.0), 0.1, 0.0, -0.1),              # leans in, palms up: "plan?"
        (2.6, None, dict(brow_up=0.05, lid4=0.0, smile=0.5), 0.08, 0.0, -0.06)]           # back on the sill, waiting
ACT5_MOVE = 0.2
BEAT5 = (40.0, -85.0, 15.0)        # torso units a hand lifts on its word (out, up, forward)


def _act5(u):
    k = max([i for i, r in enumerate(ACT5) if r[0] <= u] or [0])
    a, b = ACT5[max(0, k - 1)], ACT5[k]
    e = _seg(u, b[0], b[0] + ACT5_MOVE)
    rub = 14.0 * math.sin(2 * math.pi * 4 * u) if ACT5[4][0] + 0.15 < u < ACT5[5][0] else 0.0
    return a, b, e, rub


def shot5(t):
    u = t - T0['5']
    a, b, e, rub = _act5(u)
    face = {key: a[2].get(key, 0.0) + (b[2].get(key, 0.0) - a[2].get(key, 0.0)) * e for key in set(a[2]) | set(b[2])}
    m = mouth_at('tommo', t)
    if m:
        face['mouth'] = m
    mix = lambda i: a[i] + (b[i] - a[i]) * e
    import moves as MV                    # actcheck (chat 25, travel 0.82): his hands beat on his words, the two
    wt = word_times(5, '5')               # hands alternating, so they talk, not just hold each pose
    beat = {'R': MV.word_beat(u, wt, every=2), 'L': MV.word_beat(u, wt[1:], every=2)}

    def pose(j):
        def solved(h):
            if h is None:
                return j
            jj = dict(j)
            for sd, (pt, shape) in h.items():
                bx, by, bz = BEAT5[0] * beat[sd], BEAT5[1] * beat[sd], BEAT5[2] * beat[sd]
                pt = (pt[0] + (rub if sd == 'R' else -rub) + (bx if sd == 'R' else -bx), pt[1] + by, pt[2] + bz)
                V.arm_to(jj, sd, pt, 'out', shape)
            return jj
        ja, jb = solved(a[1]), solved(b[1])
        out = dict(j)
        for key in ('elL', 'elR', 'wrL', 'wrR'):
            if key in ja and key in jb:
                out[key] = tuple(p + (q - p) * e for p, q in zip(ja[key], jb[key]))
        out['hand'] = dict((jb if e > 0.5 else ja).get('hand', j.get('hand', {})))
        out['head_roll'] = mix(5)
        return out
    return cell('cell_grate_out', t, [danny_at_sill('cell_grate_out', t, face, lean=mix(3), pose=pose,
                                                    head_turn=mix(4))])


# ================================================================================================= shot 6


# note 33 (Sam, 29 Nov: "not clear what P is conveying with his acting"): Danny's head hid half the Patriot's face and
# his talking hand; Danny stands a little left (his palms still on the sill) and the Patriot a little right, so the
# whole face and every gesture show beside Danny's head (the camera unchanged); each gesture says its words: a point at
# Danny on "your videos", palms open on "boss", a tap at the temple on "a plan", the chop on "infiltration", spread
# hands on "invisible", a finger to the mask on "authorities"
DANNY6_X, PAT6_DX = -0.1, 0.06


def shot6(t):
    u = t - T0['6']
    import moves as MV
    words = word_times(6, '6')
    k = MV.word_beat(u, words, every=2)                           # the stressed words, flowing (note 41)
    bump = tuple(c * k for c in BEAT6)
    sp, j = PC.patriot_talk(u, mood='rest', beats=GEST6, free='R', narrow=NARROW6, bump=bump)   # the free hand talks
    sp.update(eyes6(u))                                              # in front of his face (note 19: eyes act)
    sp['wide'] = max(sp.get('wide', 0.0), k)                         # note 49/51: eyes widen with the hand beats (0..1 stress)
    ga, gb, ge = PC.gesture_at(u, beats=GEST6)
    w = (ga in TWO6) + ((gb in TWO6) - (ga in TWO6)) * ge            # 1: both hands talk; 0: the left on its bar
    if w > 0.01:
        la, lb = PC.GESTURES[ga][0], PC.GESTURES[gb][0]
        lt = tuple((la[0][i] + (lb[0][i] - la[0][i]) * ge) * (NARROW6 if i == 0 else 1.0) for i in range(3))
        lt = (lt[0] - bump[0], lt[1] + bump[1], lt[2] + bump[2])
        tgt = tuple(BAR_HAND[0][i] + (lt[i] - BAR_HAND[0][i]) * w for i in range(3))
        V.arm_to(j, 'L', tgt, 'out', 'palm' if w > 0.5 else BAR_HAND[1])
    else:
        V.arm_to(j, 'L', BAR_HAND[0], 'out', BAR_HAND[1])            # one fist on a bar, the free hand talks
    sp['head_life'] = head_life('patriot')
    nod = 0.18 * max(0.0, math.sin(2 * math.pi * (u - 1.0) / 2.6)) if 1.0 < u < 6.2 else 0.0   # slow nods
    lean = 0.06 * _seg(u, INVISIBLE - 0.3, INVISIBLE + 0.3)          # m nearer the window on "invisible"
    d = danny_at_sill('cell_behind', t, dict(TOUCHED, smile=0.2), px=DANNY6_X, nod=round(nod / 0.04) * 0.04, lean=lean)
    return cell('cell_behind', t, [patriot_at_window('cell_behind', t, sp, j, dx=PAT6_DX), d])


# ================================================================================================= shots 7, 9, 11
OFFICERS = (('officer', -0.45), ('guard2', 0.45))   # (who, plan x): the one on the left speaks (shot 9)
OFF_D = 1.8                                          # m from gate_front's lens (chat 13b)


def officers(t, looks, faces=None, leans=None):
    view = 'gate_front'
    L = PL.LevelCam.of(D, view)
    acts = []
    for k, (who, x) in enumerate(OFFICERS):
        sp = dict(CAST[who], full=True, pose='custom', look=looks[k], head_life=head_life(who))
        sp.update((faces or [{}, {}])[k])
        s = L.ppm(OFF_D) * sp['height'] * 0.84 / 928.0
        X, foot_y = L.p(x, OFF_D, 0.0)
        j = V.standing(sp)
        if leans and leans[k]:
            j['lean'] = leans[k]
        cam = B.Cam(1.0, 540, 960)
        acts.append((OFF_D, (lambda X, foot_y, s, sp, j: lambda im: V.person(im, cam, X, foot_y - 928.0 * s, s, sp,
                                                                                t, 0.0, j))(X, foot_y, s, sp, j)))
    img = Image.new('RGBA', (W, H), (255, 255, 255, 255))
    B.SS = 1
    cam = B.Cam(1.0, 540, 960)
    PL.paint_with(img, D, view, cam, t, acts, layers=('back', 'mid', 'front'))
    pieces(view)['night'].draw(img, cam, t)
    return img.convert('RGB')


def shot7(t):
    u = t - T0['7']
    k = _seg(u, 0.3, 2.8)                    # the boat passes behind the lens: right to left, slowly
    look = round((1.6 - 1.3 * k) / 0.05) * 0.05      # (+-1.8: the pupils in the eyes' corners)
    return officers(t, (look, look))


def shot9(t):
    u = t - T0['9']
    f0 = dict(lid4=0.3, smile=-0.3)          # flat, unimpressed
    m = mouth_at('officer', t)
    if m:
        f0['mouth'] = m
    f1 = dict(lid4=0.3, smile=-0.2)
    if BLINK9 <= u < BLINK9 + 0.42:
        f1['blink'] = True
    lean = 4.0 * _seg(u, 0.3, 0.9)           # a slight lean in as he asks
    return officers(t, (0.0, 0.0), (f0, f1), (lean, 0.0))


def shot11(t):
    u = t - T0['11']
    k = _seg(u, 0.25, 0.75)                  # heads still, only the pupils slide to each other; held
    shock = dict(brow_up=0.045, lid4=0.0, smile=-0.4)
    return officers(t, (round(1.8 * k / 0.05) * 0.05, -round(1.8 * k / 0.05) * 0.05), (shock, dict(shock)))


# ================================================================================================= shots 8, 10
_BOAT = {}


def boat(view, t, oh=None, akbar=None, **kw):
    import boat_clip as BC
    key = (view, oh, akbar)
    if key not in _BOAT:
        _BOAT[key] = BC.setup(view, oh, akbar)
    bt, bg, gy = _BOAT[key]
    img = BC.frame(view, bt, bg, gy, t, **kw)
    B.SS = 1
    return img


def shot8(t):
    return boat('gate_road', t - T0['8'], walk_in=True)      # note 20: diagonally forward to the gate


PUSH10 = (word_at(8, 'Allahu') - T0['10'] - 0.1, 1.12, (540.0, 1000.0))   # note 20: start, how far, about where


def shot10(t):
    """Note 20 (Sam: "zoom in a bit on the Allahu Akbar line"): a slow push-in from "Allahu" to the cut."""
    u = t - T0['10']
    a, z, c = PUSH10
    k = max(0.0, min(1.0, (u - a) / (SHOT_LEN['10'] - a)))
    k = k * k * (3 - 2 * k) * 0.6 + k * 0.4          # eased in, still moving at the cut
    return boat('gate_patriot', u, OH, AKBAR, zoom=(1.0 + (z - 1.0) * k, c))


# ================================================================================================= picture
SHOT_FN = {'1': shot1, '2': shot2, '3': shot3, '4': shot4, '5': shot5, '6': shot6, '7': shot7, '8': shot8,
           '9': shot9, '10': shot10, '11': shot11}


def picture(t):
    img = SHOT_FN[shot_of(t)](t)
    return img.convert('RGB') if img.size == (W, H) else img.resize((W, H), Image.LANCZOS).convert('RGB')


def frame_image(t):
    return picture(t)


# ================================================================================================= sound and render
def _feet(n, voice):
    """The shuffling feet (freesound), from shot 7's start to the boat's stop at "Oh"; a touch quieter under voices."""
    from audiokit import load                  # (was burnham_film.load: the same samples, 3 Dec)
    f = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio', 'patriots5-2dec-b', 'feet.mp3'))
    a, b = T0['7'], LINES[7]['start']
    x = f[int(10 * SR_A):int(10 * SR_A) + int((b - a) * SR_A)].copy()
    x *= 10 ** ((-40.0 - 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)) / 20)
    fi, fo = int(0.4 * SR_A), int(0.08 * SR_A)
    x[:fi] *= np.linspace(0, 1, fi)
    x[-fo:] *= np.linspace(1, 0, fo)
    out = np.zeros(n)
    s0 = int(a * SR_A)
    out[s0:s0 + len(x)] = x
    env = np.convolve(np.abs(voice), np.ones(int(0.2 * SR_A)) / int(0.2 * SR_A), 'same')
    duck = 1.0 - 0.4 * np.clip(env / (env.max() * 0.3 + 1e-9), 0, 1)       # about 4 dB down while someone speaks
    return out * duck


def soundtrack():
    """Sam's recorded voices (cleaned, levelled, long pauses shortened), mastered; no sound effects."""
    n = int((DUR + 0.3) * SR_A)
    mix = np.zeros(n)
    for ln in LINES:
        s0 = int((ln['start'] - ln['_voice0']) * SR_A)
        v = ln['_voice']
        a = max(0, -s0)
        seg = v[a:a + max(0, n - s0 - a)]
        mix[s0 + a:s0 + a + len(seg)] += seg
    # Sam, 2 Dec: Danny's sigh (his recording) under the breath in shot 1, from 0.25 s so its exhale lands on SIGH
    sg = MA.line('patriots5-2dec-b/sigh')
    s0 = int((T0['1'] + 0.25) * SR_A)
    mix[s0:s0 + len(sg)] += sg
    # Sam, 2 Dec: shuffling feet from the first sight of the officers (shot 7) until the boat stops (at "Oh")
    mix += _feet(n, voice=mix.copy())
    mix, _ = MA.master(mix, int(DUR * SR_A))
    return mix


def final(out, small=False, span=None):
    import film_engine as E
    import audiokit as MA                        # (was mossad_audio: the same, 3 Dec)
    E.render(NAME, out, size=(540, 960) if small else (1080, 1920), ss=1, fps=FPS, dur=DUR,
             picture=picture, overlay=lambda img, t: img, shot_of=shot_of, sound=soundtrack, write_wav=MA.write_wav,
             set_ss=lambda v: setattr(B, 'SS', 1), crf=26 if small else 20, span=span)


def caption_at(t):
    """The subtitle on screen at t (finish.py burns them in; rule 62): the screenplay's lines on their stand-in times
    (Sam, 28 Nov: "Please ensure animatic contains predicted subtitles")."""
    import re
    import subtitles as SUB
    c = SUB.caption_at(sorted(LINES, key=lambda ln: ln["start"]), t)   # note 50: in time order
    # Sam, 29 Nov: "Make blood subtitle say b***** (bloody)": the spoken word stays, the subtitle is starred
    return re.sub(r'\bblood(y)?\b', 'b*****', c) if c else c


def main(argv):
    if len(argv) >= 3 and argv[1] == 'final':
        a = argv
        final(a[2], '--small' in a, (float(a[a.index('--span') + 1]), float(a[a.index('--span') + 2]))
              if '--span' in a else None)
    elif len(argv) >= 3 and argv[1] == 'stills':
        os.makedirs(argv[2], exist_ok=True)
        for v in argv[3:]:
            p = os.path.join(argv[2], f'patriots5-{float(v):05.2f}.jpg')
            picture(float(v)).save(p, quality=88)
            print(p)
    else:
        print(__doc__)


if __name__ == '__main__':
    main(sys.argv)
