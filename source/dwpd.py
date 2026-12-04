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

# ---- the script on Sam's clock (chat 7): each line's voice is his take, cleaned by the shared takes.clean (hum and
# hiss out, cut to the speech, tone matched, levelled), its words' times heard by speech-to-text (source/words.py,
# saved beside each take). His words differ from the script in five lines: the take wins (captions follow the voice,
# notes "Chat 6"; line 1 came last, without the second "you"). A line with no take would fall back to the draft clock
# (about 2.6 words a second), silent.
SOUNDS = os.path.join(os.path.dirname(HERE), 'sounds', 'dwpd')
SR = 48000
KEYS = ['1', '2', '3a', '3b', '4', '5', '6', '7', '8', '9', '10', '11', '12']
SCRIPT = [
    ('coach', 'So you describe yourself as disabled and want to make a claim.', 'Coach_1'),
    ('screen', "I'm the victim of a serious cyber attack.", 'Screen_1'),
    ('coach', "Alright, so I'm gonna ask you some questions about your capabilities, okay?", 'Coach_2'),
    ('coach', 'Can you access your home page?', 'Coach_3'),
    ('screen', 'Well, I can\u2014', 'Screen_2'),
    ('coach', 'Are you able to clear your cache?', 'Coach_4'),
    ('screen', "That's not really the point\u2014", 'Screen_3'),
    ('coach', 'Can you offer people the choice of accepting or denying cookies and are you able to reach across a '
              'table and grab a cookie if required?', 'Coach_5'),
    ('screen', 'I am very damaged. You have cookies?', 'Screen_4'),
    ('coach', "Okay, well based on what you've told me you aren't eligible for support on this occasion, Mr .Gov, "
              "alright?", 'Coach_6'),
    ('screen', 'I have a note from my Cybersecurity Officer.', 'Screen_5'),
    ('coach', 'Okay, thank you very much.', 'Coach_7'),
    ('coach', "I've added it to your journal.", 'Coach_8'),
]
# the silence before each line, from the end of the one before (seconds): 5 and 7 talk over the screen's cut-off
# lines (acting list: "talks over it"); 8 waits after her long list (the sad beat); 11 leaves her reach across the
# desk for the note; 12 comes after the drop into the bin
GAP = {'1': 0.6, '2': 0.45, '3a': 0.5, '3b': 0.45, '4': 0.35, '5': 0.05, '6': 0.35, '7': 0.08, '8': 0.55,
       '9': 0.6, '10': 0.45, '11': 0.7, '12': 1.4}
DROP_AFTER = 0.9            # the note into the bin, after "thank you very much" (11's stage direction)


def _clock():
    import takes as TK
    try:
        return TK.timed_lines(SOUNDS, [(k,) + ln for k, ln in zip(KEYS, SCRIPT)], GAP, after={'11': DROP_AFTER})
    except Exception as e:                          # no sound tools: the draft clock, so a drawing still draws
        print(f'dwpd: takes not read ({e}); draft clock', file=sys.stderr)
        return TK.timed_lines(SOUNDS, [(k,) + ln[:2] + (None,) for k, ln in zip(KEYS, SCRIPT)], GAP,
                              after={'11': DROP_AFTER})


LINES = _clock()
# script lines 3a/3b are one line in Sam's script, split for shots 1b and 2; line 11 gets the drop after it
_L = dict(zip(KEYS, LINES))
for _ln in LINES:                                   # the talking stretches (seconds into the line): caption timing
    if '_stretches' not in _ln:
        import audiokit as _MA
        _ln['_stretches'] = _MA.pauses(_ln['_voice'], 0.18) if _ln.get('_voice') is not None else [(0.0, _ln.get('_dur', 1.0))]
DROP = _L['11']['end'] + DROP_AFTER               # the note into the bin (11's stage direction)
DUR = round(_L['12']['end'] + 1.2, 2)


def _cut(a, b):
    """The cut between line a and the next line b: just before b's first sound (at most 0.2 s after a ends)."""
    return round(min(_L[a]['end'] + 0.2, max(_L[a]['end'], _L[b]['start'] - 0.04)), 3)


# the opening broken up (Sam, 4 Dec, twice): the wide shot for her line 1; a close-up on the screen for its line 2 ("I'm
# the victim of a serious cyber attack"); a close-up on her from "Alright" (line 3) and back to the wide shot before
# the middle of that line (word 6 of 12, "you", the line is 5.9 s long and the cut is at 2.2 s of it); then the film goes on
_C = {'1': round(_L['2']['start'] - 0.04, 3), '1s': round(_L['3a']['start'] - 0.04, 3),
      '1c': round(_L['3a']['words'][5][0] - 0.04, 3)}
_C.update({n: _cut(a, b) for n, a, b in [('1b', '3a', '3b'), ('2', '3b', '4'), ('3', '4', '5'),
                                        ('4', '5', '6'), ('5', '6', '7'), ('6', '7', '8'), ('7', '8', '9'),
                                        ('8', '9', '10')]})
_ORDER = ['1', '1s', '1c', '1b', '2', '3', '4', '5', '6', '7', '8', '9']
SHOTS = [(n, 0.0 if i == 0 else _C[_ORDER[i - 1]], _C.get(n, DUR)) for i, n in enumerate(_ORDER)]
SHOT_CAM = {'1': 'two', '1s': 'screen close', '1c': 'coach close', '1b': 'two', '9': 'two', '2': 'coach', '4': 'coach',
            '6': 'coach', '8': 'coach', '3': 'screen', '5': 'screen', '7': 'screen close'}
SHOT_CAST = {n: (['screen', 'coach'] if SHOT_CAM[n] == 'two' else [SHOT_CAM[n].split()[0]]) for n, _, _ in SHOTS}
SHOT_MARKS = SHOT_CAST                 # rule 38: who the front-on check looks at, per shot
KEEP_CLEAR = []                        # no Hook Text in this film (NO_HOOK), nothing for it to cover
T = {f'l{k}': v['start'] for k, v in _L.items()}
T['drop'] = DROP


def shot_at(t):
    for n, a, b in SHOTS:
        if a <= t < b:
            return n
    return SHOTS[-1][0]


# ---- the people
def _setup():
    if 'P' not in _S:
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


# her hands through the film (the acting list): her right hand on the mouse for lines 1-2, then to the keyboard on
# "Alright" (3a: "starts typing"), typing from then on (under the screen's answers too: the typing sound), and one
# more burst on line 12; the reach for the note (line 11) waits on Sam's answer about the hand-over
TYPE_FROM_WORD = ('3a', 'Alright')
TO_KEYS = 0.45              # seconds the hand takes from the mouse to the keys
TAP = 40.0                  # units a typing hand lifts (chat 12: 8 was lost at phone size)


def _typing_at(t):
    """Is she typing at t (both hands on the keys, tapping)?"""
    t0 = word_at(*TYPE_FROM_WORD)
    if t < t0:
        return False
    if _L['9']['start'] - 0.1 <= t < _L['9']['end'] + 0.35:     # Sam, 3 Dec: she stops typing for her verdict (line 9)
        return False
    if t < _L['11']['start']:
        return True
    return t >= STARE_END + 0.25          # Sam, 3 Dec (animatic 2): she stares through the pause and her last line, then types


LEAN_TAKE = 30.0            # degrees: she leans across the desk to take the note (it is just in reach at 30; chat 8)


def _lean_at(t):
    """Her lean: 9 at the keys; across the desk for the take; then (Sam, 3 Dec, animatic 2) fully back in her chair
    with the sheet in her fist before she looks at him, crumples it and throws it; back to the keys after her line."""
    take_in = _ease((t - (TAKE - 0.7)) / 0.7)
    back = _ease((t - BACK[0]) / (BACK[1] - BACK[0]))
    v = (9.0 + (LEAN_TAKE - 9.0) * take_in) * (1.0 - back) + SIT_BACK * back
    v += (9.0 - SIT_BACK) * _ease((t - STARE_END) / 0.4)                                     # back to the keys
    wind = _ease((t - (DROP - 0.22)) / 0.1) * (1.0 - _ease((t - (DROP - 0.1)) / 0.08))      # a short cock, no big wind-up
    snap = math.sin(math.pi * min(1.0, max(0.0, (t - (DROP - 0.1)) / 0.5)))                  # then her whole weight in
    return v - 3.0 * wind + 16.0 * snap          # Sam, 3 Dec: "Really make her yeet it": one forceful throw (was +9)


SIT_BACK = 3.0              # degrees: sat fully back in her chair for the stare (9 is her lean at the keys)
ROLL_TAKE = 420.0           # units her chair rolls in towards the desk as she reaches (a leaning reach is not enough)


def _roll_at(t):
    return ROLL_TAKE * _ease((t - (TAKE - 0.7)) / 0.7) * (1.0 - _ease((t - BACK[0]) / (BACK[1] - BACK[0])))


def coach_j(t=0.0, typing=None):
    """Seated on her chair, forearms on the desk top, hands on the keyboard (the sitting kit's arm_rest: hand and
    elbow on the surface, rule 78); typing taps each hand down in turn, quick and small. Before "Alright" her right
    hand rests on the mouse."""
    import sitting as C
    s = _setup()
    sp = s['P']['coach']
    seat = C.Seat(COACH_SEAT['kind'], col=COACH_SEAT['col'], top=COACH_SEAT['top'])
    top = C.FLOOR - PL.DESK['size'][2] / U - seat.bob
    kx, kz = _body(PL.THINGS['keyboard']['at'])
    mx, mz = _body(PL.THINGS['mouse']['at'])
    typing = _typing_at(t) if typing is None else typing
    to_keys = _ease((t - (word_at(*TYPE_FROM_WORD) - TO_KEYS)) / TO_KEYS)
    arms = {}
    for side, sg in (('L', -1), ('R', 1)):
        hx, hz = kx + sg * 62, kz - 10
        if side == 'R' and to_keys < 1.0:        # from the mouse to the keys: lifted a little on the way
            hx, hz = mx + (hx - mx) * to_keys, mz + (hz - mz) * to_keys
        a = C.arm_rest((hx * sg, top, hz), top, 'palm')
        if side == 'R' and 0.0 < to_keys < 1.0:
            a['hand'] = (a['hand'][0], a['hand'][1] - 18 * math.sin(math.pi * to_keys), a['hand'][2])
        if typing:
            ph = t * 10.5 + (0.0 if side == 'L' else 0.5)
            burst = 0.85 + 0.15 * math.sin(t * 2.3 + (0.0 if side == 'L' else 1.7))      # taps come in bursts, not a metronome
            a['hand'] = (a['hand'][0], a['hand'][1] - TAP * max(0.0, burst) * max(0.0, math.sin(ph * math.pi)),
                         a['hand'][2])
        arms[side] = a
    spec = C._spec(lean=_lean_at(t), arms=arms, roll=_roll_at(t))
    base = C.spec_upright(sp, seat)
    for k in ('feet', 'knee_pole'):
        if base.get(k):
            spec[k] = base[k]
    j = C.realize(sp, seat, spec)
    # an arm reaching forward in front of her is drawn over the body with the one-outline join (Sam, 3 Dec: "a clear
    # barrier between the shoulder and the torso"; drawn behind her, the jumper's outline ran over its shoulder top);
    # an arm back behind her (to the bin) stays behind. Check handcheck.cap_faults
    j['over'] = {sd for sd in 'LR' if j['wr' + sd][2] > j['sh' + sd][2] + 40}
    return sp, j


# ---- her face (chat 7): lips on her own takes' words (words.track), blinks, the head moving on her voice's loudness
# (headlife, rule 74), and the acting list's face: bored, flat, eyes on her monitor; ONE look at the screen on
# "Mr .Gov" (Sam's answer 1, 30 Nov), then back to the monitor
FPS = 12
COACH_FACE = dict(smile=-0.18, lid4=0.34, frown=0.01)       # bored: heavy upper lids, a flat mouth, no brow life
# Her eye contact with him (Sam, 3 Dec: "the occasional bit of eye contact, especially at the end when she's talking
# about his claim being rejected"): short glances on a few words, then the whole verdict (line 9) staring at him.
# (line, word, starts this long before the word, lasts this long)
GLANCES = [('1', 'disabled', -0.1, 0.8), ('3a', 'questions', -0.1, 0.7), ('7', 'reach', -0.1, 0.7)]
VERDICT = ('9', -0.15, 0.25)   # the stare: line 9 from just before its first word to this long after its end


def _ramp(u, up=0.25, down=0.25):
    return min(1.0, max(0.0, u / up)) * min(1.0, max(0.0, (1.0 - u) / down))


def eye_contact(t):
    """How far her eyes are on him at t (0 = the monitor, 1 = on his screen)."""
    k = 0.0
    for line, word, lead, dur in GLANCES:
        w = word_at(line, word) + lead
        k = max(k, _ramp((t - w) / dur, 0.2, 0.3))
    ln = _L[VERDICT[0]]
    for a, b in ((ln['start'] + VERDICT[1], ln['end'] + VERDICT[2]), (LOOK_AT, STARE_END)):
        if a <= t <= b:
            k = max(k, min(1.0, (t - a) / 0.25) * min(1.0, (b - t) / 0.3))
    return k


def hard_stare(t):
    """0..1: the hard stare (Sam, 3 Dec, animatic 2): from the look at him, through the crumple, the throw, the pause
    and her last line; brows down, lids a little lower."""
    return min(1.0, max(0.0, (t - LOOK_AT) / 0.3)) * min(1.0, max(0.0, (STARE_END - t) / 0.3))


def _coach_face():
    if 'face' not in _S:
        import numpy as np
        import figure as FG
        import headlife
        import mouths
        import words as WD
        mine = [ln for ln in LINES if ln['who'] == 'coach']
        track = sorted(x for ln in mine for x in WD.track(ln['words']))
        n = int(DUR * FPS) + 2
        env = np.zeros(n)
        for ln in mine:
            if ln['_voice'] is None:
                continue
            loud = mouths.loudness_open(ln['_voice'], SR, rate=FPS)
            i0 = int(round(ln['start'] * FPS))
            env[i0:i0 + len(loud)] = np.maximum(env[i0:i0 + len(loud)], loud[:max(0, n - i0)])
        _S['face'] = dict(track=track, blinks=FG.blinks(23, 0.0, DUR, talking=True),
                          life=headlife.HeadLife(env, 0.0, fps=FPS, seed=47), gov=word_at('9', 'Gov'))
    return _S['face']


class _CoachHead:
    """Her head life from her voice, with a slow dip down to the keys and back while she types (chat 12: the voice's
    tilts alone moved her head 0.05 head-heights a second, measured: frozen)."""
    def __init__(self, life):
        self.life = life

    def at_time(self, t):
        roll, nod = self.life.at_time(t)
        dip = 0.0
        if _typing_at(t):
            dip = DIP * math.sin(math.pi * (t % 2.1) / 2.1) ** 2
        e = EMPH_NOD.get('t')
        if e is None:
            e = EMPH_NOD['t'] = word_at('9', 'alright')
        bump = math.sin(math.pi * min(1.0, max(0.0, (t - e + 0.15) / 0.5))) if e - 0.15 <= t <= e + 0.35 else 0.0
        return roll * 1.4, max(nod, dip, bump)


DIP = 0.45
EMPH_NOD = {}              # the emphasis on her last "alright" (Sam, 3 Dec): a firm nod on the word


def coach_sp(sp, t):
    """Her build with the face for t: the bored face, lips, blinks, head life, the one look on "Mr .Gov"."""
    import figure as FG
    import mouths
    f = _coach_face()
    d = dict(sp, **COACH_FACE)
    shape = mouths.at(f['track'], t)
    if shape != 'rest':
        d['mouth'] = 'v:' + shape
    d['blink'] = FG.blinking(t, f['blinks'])
    d['head_life'] = _CoachHead(f['life'])
    d['look'], d['gaze_dy'] = -0.3, 1.5       # on her monitor: a little to our left and down
    k = eye_contact(t)                        # eyes slide over to the screen (further to our left), her lids lifting
    d['look'] += -0.45 * k
    d['gaze_dy'] -= 1.5 * k
    d['lid4'] = COACH_FACE['lid4'] - 0.18 * k
    h = hard_stare(t)
    if h:
        d['frown'] = COACH_FACE['frown'] + HARD_FROWN * h
        d['lid4'] = d['lid4'] + HARD_LID * h
    return d


HARD_FROWN, HARD_LID = 0.12, 0.12   # 0.45 and 0.2 drew the near brow down into the nose line (a stray line)


# ---- the picture
def cam_of(name):
    import sets as S
    c = PL.CAMS[name]
    cam = S.Cam(c['pos'], c['look'], c['focal'], shake=c.get('shift', (0.0, 0.0)))
    cam.name = name
    return cam


# ---- the screen's acting (notes "The acting list", screen rows; measured by source/screencheck.py)
def word_at(line, word, k=1):
    """When a word of a line is said: the moment Sam says it on his take (line 1: the draft clock's even spread)."""
    import words as WD
    return round(WD.at_word(_L[line]['words'], word, k), 3)


# Each screen row of the acting list as a demand the check measures: lean in degrees at the word (+ in, - back),
# arms (left, right) arriving on the word, rock = its talking rock on its own line (strength 3, back between words)
SCREEN_ROWS = [
    dict(line='1', body='still, hands in lap', still=True, arms=('lap', 'lap')),
    dict(line='2', lands='serious', tip=3, arms=('chest', 'chest'), rock=True, why='tips in, hands pressed to its chest'),
    dict(line='3a', lands='questions', tip=2, why='leans forward, hopeful', rest_next=True),
    dict(line='4', lands='Well', tip=3, arms=('explain', 'lap'), rock=True, why='one hand up to explain'),
    dict(line='5', frozen=True, why='hand frozen mid-air (seen at the cut back)'),
    dict(line='6', lands='point', tip=3, arms=('shrug', 'shrug'), rock=True, why='small shrug, palms out'),
    dict(line='7', sag=True, why='sags back in the chair over the line'),
    dict(line='8', lands='very', tip=6, arms=('plead', 'plead'), rock=True, freeze='cookies', why='leans right in, both hands open'),
    dict(line='10', lands='note', tip=3, arms=('note', 'note'), rock=True, rise=True,
         why='half rises, picks the note up off the desk, holds it out over the desk in both hands'),
    dict(line='11', drop=True, arms=('lap', 'lap'), why='arms drop on the drop'),
    dict(line='12', body='still, slumped back', still=True, slump=True, still_from_drop=1.0),
]
SIT_UP = 4.0            # degrees in: sitting up and attentive from the start (Sam, 3 Dec: "a bit slumped")
UPRIGHT = 0.0           # degrees: sat up straight on the unspoken "wait" (Sam, 4 Dec; LOOK_UP 48 back was too far)
ASK_IN = 10.0           # degrees in (6 did not show at phone size): a little forward on "You have cookies?" (Sam, 4 Dec)
ARMS_SINK = 0.6         # share of the way from the pleading arms down to the lap as it looks up
ROCK_HZ = 1.6           # the talk test's rock (Sam's Y, 30 Nov): in on a burst of words, back between them
SAG = -7.0              # degrees back: sagging / slumped in the chair
ARM_MOVE = 0.45         # seconds an arm change takes, arriving on its word
# moves that go by way of a third pose: straight from the explaining hand to the shrug, the elbow folds flat halfway
# (the house arm rule stops a render under 25 degrees); by way of the lap it stays above 45
VIA = {('explain', 'shrug'): 'lap'}
# the note (Sam's pick 1, 3 Dec; dwpd_note.py): he half rises as line 10 begins, his far hand picks the note up off
# the desk and both hands hold it out over the desk on "note"; he leans in further as she takes it on "thank you",
# stays up, hands out and empty, while she carries it off, and sinks back as it goes into the bin (arms drop on the
# drop, acting row 11)
RISE_LEAN = 22.0        # degrees: leaning over the desk, half risen
NOTE_ROCK = 7.0         # the talking rock on top of the lean (back between words by at least screencheck.ROCK_BACK)
TAKE_LEAN = 38.0        # he pushes it out to her as she reaches (Sam, 3 Dec, animatic 2: at 30 her hand fell 86 dots short
#                         of the corner and the sheet slid out of his hands to meet it; now 8)
RISE_TWIST = 4.0        # degrees the lid turns on its hips towards her as it rises (it faces 30 off her: the staging
#                         cheat); at 20 and 8 the far arm, reaching in to the page's middle, showed end-on (screencheck squashed)


def _note_times():
    t_note = word_at('10', 'note')
    rise = (_L['10']['start'] - 0.15, t_note - 0.05)
    return rise, rise[0] + 0.42, word_at('11', 'thank')


RISE, PICK_T, TAKE = _note_times()   # rise (start, end); the far hand on the note; her pinch on its corner
RELEASE = TAKE + 0.25                # he lets go
# her half after the take (Sam, 3 Dec, animatic 2): "the paper is firmly in her hand and she's sat fully back before
# she looks him dead in the screen and crumples it and chucks it hard in the bin. A pause whilst she stares hard at
# him. Then her final line."
BACK = (RELEASE + 0.05, RELEASE + 0.85)          # sits fully back, the sheet gripped in her fist
LOOK_AT = BACK[1] - 0.1                          # her eyes go to him, dead on
CRUMPLE_T = (LOOK_AT + 0.3, DROP - 0.6)           # crumples it in her fist, staring at him
STARE_END = _L['12']['end'] + 0.15               # the stare holds through the pause and her last line
SIT = (DROP - 0.15, DROP + 0.65)     # sinks back into the chair as the note goes in the bin


def _move(a, b, u):
    via = VIA.get((a, b))
    if not via:
        return (a, b, u)
    return (a, via, 2 * u) if u < 0.5 else (via, b, 2 * u - 1)


def _ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def _arm_mix(a, b, u):
    """A move between two arm keys; a key may itself be part way between two poses (p0, p1, share)."""
    if isinstance(b, tuple) and not isinstance(a, tuple) and a == b[0]:
        return (b[0], b[1], b[2] * u)
    if isinstance(a, tuple) and not isinstance(b, tuple):
        if b == a[1]:
            return (a[0], a[1], a[2] + (1 - a[2]) * u)
        return a if u < 0.5 else _move(a[1], b, 2 * u - 1)
    return _move(a, b, u)


def _keys():
    """The lean's base keys (arrive time, degrees, seconds to get there) and the arm keys (arrive, left, right,
    seconds), from SCREEN_ROWS; the talking rock goes on top (_rock)."""
    import dwp_screen as W
    lean = [(0.0, SIT_UP, 0.0)]
    arms = [(0.0, 'lap', 'lap', 0.0)]
    rocks = []
    for r in SCREEN_ROWS:
        L = _L[r['line']]
        w = word_at(r['line'], r['lands']) if r.get('lands') else None
        if r.get('rock') and r.get('rise'):          # half risen over the desk: leaning in, the rock on top of it
            lean.append((RISE[1], RISE_LEAN, RISE[1] - RISE[0]))
            rocks.append((L['start'], L['end'], w, NOTE_ROCK))
            lean.append((TAKE - 0.05, TAKE_LEAN, 0.7))           # pushes it to her as she reaches
            arms.append((PICK_T, 'lap', 'pick', PICK_T - RISE[0]))   # the far hand to the note on the desk
        elif r.get('rock'):
            base = W.LEAN[6] - 6 if r.get('tip') == 6 else SIT_UP
            lean.append((L['start'], base, 0.5))
            stop = L['end']
            if r.get('freeze'):          # Sam, 4 Dec (animatic 3, note 3): "He sits up straight at 'wait', and then
                # a little forward at 'you have cookies?' Currently he leans back too far." His take has no "wait": it
                # is the silent beat between "damaged." and "You have cookies?" (no sound there, 32.4-33.2 s), so it
                # sits up straight in that beat, its pleading arms sinking a bit, then a little forward as it asks
                wds = _L[r['line']]['words']
                ask = next(i for i, wd in enumerate(wds) if i and wds[i - 1][2].endswith('.'))
                beat0, beat1 = wds[ask - 1][1], wds[ask][0]
                stop = beat0 + 0.1                       # the plea's rock ends with "damaged."
                lean.append((beat0 + 0.6 * (beat1 - beat0), UPRIGHT, 0.4))          # "wait": sits up straight
                arms.append((beat0 + 0.6 * (beat1 - beat0), ('plead', 'lap', ARMS_SINK), ('plead', 'lap', ARMS_SINK), 0.4))
                wf = word_at(r['line'], r['freeze'])
                lean.append((wf + 0.1, ASK_IN, 0.35))                                 # a little forward to ask
            rocks.append((L['start'], stop, w, W.LEAN[r['tip']] - base))
        elif r.get('tip'):
            lean.append((w, W.LEAN[r['tip']], 0.8))
        if r.get('arms') and w is not None:
            arms.append((w - 0.05, r['arms'][0], r['arms'][1], w - 0.05 - PICK_T if r.get('rise') else ARM_MOVE))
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
            lean.append((_L['9']['start'] + 0.6, SIT_UP, 0.6))
            arms.append((_L['9']['start'] + 0.6, 'lap', 'lap', 0.6))
    return sorted(lean), sorted(arms, key=lambda a: a[0]), rocks


def _rock(t, rocks):
    for a, b, w, amp in rocks:
        if a - 0.3 <= t <= b + 0.15:             # leans in just before the first word, so it lands ON it
            edge = _ease((t - a + 0.3) / 0.25) * _ease((b + 0.15 - t) / 0.25)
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
            arm = tuple(a if a == b else _arm_mix(a, b, u) for a, b in zip(arm, (al, ar)))
            break
        else:
            break
    up = _ease((t - RISE[0]) / (RISE[1] - RISE[0])) * (1 - _ease((t - SIT[0]) / (SIT[1] - SIT[0])))
    return dict(lean=round(v + _rock(t, rocks), 3), arms=arm, rise=round(up, 3), twist=round(RISE_TWIST * up, 2))


# ---- head life for the preflight (rule 74): the coach's head moves on her own voice (_coach_face, used in coach_sp);
# the screen has no head or face, its lid tips on its voice (the talking rock, screen_state), so its tilt is that lean
class _ScreenTip:
    def at_time(self, t):
        return screen_state(t)['lean'], 0.0


HEAD_LIFE = {'coach': _CoachHead(_coach_face()['life']), 'screen': _ScreenTip()}

# the coach's acting rows, measured by coachcheck (actcheck cannot see her hands: they sit at the frame's bottom edge)
COACH_ROWS = [
    dict(line='1', kind='mouse', why='eyes on her monitor, hand on the mouse, flat'),
    dict(line='3a', kind='type', why='starts typing on "Alright"'),
    dict(line='3b', kind='type', why='typing, bored list'),
    dict(line='5', kind='type', why='typing, talks over him'),
    dict(line='7', kind='type', why='typing, no mime, same pace'),
    dict(line='1', kind='look', lands='disabled', why='a glance at him on "disabled"'),
    dict(line='3a', kind='look', lands='questions', why='a glance at him on "questions"'),
    dict(line='7', kind='look', lands='reach', why='a glance at him on "reach"'),
    dict(line='9', kind='stare', lands='alright', why='stops typing and stares at him for the verdict, firm nod on "alright"'),
    dict(kind='blink', why='she blinks now and then'),
    dict(line='11', kind='take', why='takes the note, sits back, looks at him, crumples it, throws it hard in the bin',
         talks=False),
    dict(kind='stare', span=(DROP, _L['12']['start']), why='the pause: stares hard at him (Sam, 3 Dec)', talks=False),
    dict(line='12', kind='stare', why='stares hard at him through her last line, types only after (Sam, 3 Dec)'),
]


SCREEN_SCALE = 1.5     # Sam, 3 Dec: "increase the size of the screen character ... every aspect of him ... by another
#                        50%" (it may go slightly over the desk, never through it); his chair grows with him, so his
#                        feet stay on the floor and his seat stays under him. In the wide two-shot only for now: in
#                        his own shots (single, close-up: cameras locked) 1.5 put his hands out of the picture, so
#                        they keep the approved size until Sam answers (chat 7 question)
SCALE_IN = {'two'}


def screen_rig(cam, t):
    """The screen's Rig and its picture camera for this shot camera at t (drawing and the check use this one)."""
    import dwp_screen as W
    fl, k = cam.project((PL.SCREEN_AT[0], 0.0, PL.SCREEN_AT[1]))
    a = math.radians(PL.SCREEN_FACING)
    yaw = cam.yaw_of((PL.SCREEN_AT[0], 0.0, PL.SCREEN_AT[1]), (math.sin(a), math.cos(a)))
    kk = k * U * (SCREEN_SCALE if getattr(cam, 'name', 'two') in SCALE_IN else 1.0)
    oy = fl[1] - (W.LAP + W.SEAT_H - W.BOT) * kk
    st = screen_state(t)
    rig = W.Rig(yaw, st['lean'], st['arms'][0], pose_r=st['arms'][1], seated=True, rise=st['rise'],
                twist=st['twist'])
    c = W.Cam(fl[0], oy, kk)
    import dwpd_note as N
    N.set_pick(rig, c, cam, t)
    return rig, c


def _screen(img, cam, t):
    rig, c = screen_rig(cam, t)
    rig.draw(img, c)


class _quiet:
    """Helper drawings (measuring where a hand lands, the same figure without its hand) are not frames of the film:
    the hand check must not read them."""
    def __enter__(self):
        import handcheck as H
        self.H, self.was = H, H.ACTIVE[0]
        H.ACTIVE[0] = False

    def __exit__(self, *a):
        self.H.ACTIVE[0] = self.was


NO_HOOK = 'Sam, 3 Dec: this film runs without a Hook Text, as an experiment; Y 3 Dec to skip the plan check'
OTHER = 'R'                 # her other hand: on the keys, it joins the scrunch (Sam, 4 Dec: both hands)
HAND = 'L'                  # her taking hand: her left (chat 11: the bin moved to her left so the drop is seen)


def _hand_px(cam, x, y, kk, sp, yaw, j, side=None):
    side = side or HAND
    """Where the drawn hand's centre lands in the picture (the way views.hands_onto reads it)."""
    import body as B_
    import views as V
    seen = []
    inner = B_.gesture_hand

    def spy(p, el, wr, shp, skin, *a, **k):
        d = (wr[0] - el[0], wr[1] - el[1])
        n = math.hypot(*d) or 1.0
        cx, cy = p.cam.P(wr[0] + d[0] / n * 12, wr[1] + d[1] / n * 12)
        seen.append((cx / B_.SS, cy / B_.SS))
        return inner(p, el, wr, shp, skin, *a, **k)
    j1 = dict(j, hand={**j.get('hand', {}), **{o: 'none' for o in 'LR' if o != side}}, mid=[], pre=[])
    B_.gesture_hand = spy
    try:
        with _quiet():
            V.person(Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)), _S['B'].Cam(1.0, 540, 960), x, y, kk, sp, 0.0, yaw, j1)
    finally:
        B_.gesture_hand = inner
    return seen[0] if seen else None


def _coach_pose(cam, t):
    """Her figure, joints and place at t; from just before "thank" to the drop her right hand is taken to the sheet
    (the reach, the pinch, the carry to the bin, back to the keys), landed on the picture points of dwpd_note."""
    import numpy as np
    import views as V
    import dwpd_note as N
    s = _setup()
    sp, j = coach_j(t)
    sp = coach_sp(sp, t)
    fl, k = cam.project((PL.COACH_AT[0], 0.0, PL.COACH_AT[1]))
    kk = k * U
    a = math.radians(PL.COACH_FACING)
    yaw = cam.yaw_of((PL.COACH_AT[0], 0.0, PL.COACH_AT[1]), (math.sin(a), math.cos(a)))
    x, y = fl[0], fl[1] - 928 * kk
    tgt, w = N.reach(cam, t)
    if tgt is not None and w > 0.0:
        rest = _hand_px(cam, x, y, kk, sp, yaw, j)
        want = np.array(rest) * (1 - w) + np.array(tgt) * w
        want = want + np.array([0.0, -N.ARC * math.sin(math.pi * w)]) * (1.0 if t < TAKE else 0.0)
        gripping = TAKE - 0.05 <= t <= DROP
        hands = {HAND: tuple(want)}
        two = N.two_hands(cam, t)            # the scrunch takes both hands (Sam, 4 Dec): her other one joins it
        if two is not None:
            rest2 = np.array(_hand_px(cam, x, y, kk, sp, yaw, j, OTHER))
            lift = np.array([0.0, -0.5 * N.ARC * math.sin(math.pi * two[2])]) * (t < CRUMPLE_T[0])
            hands[OTHER] = tuple(rest2 * (1 - two[2]) + two[1] * two[2] + lift)
        if CRUMPLE_T[0] <= t <= CRUMPLE_T[1]:
            import grips
            for f in grips.hands_faults('scrunch', [sd for sd in hands if sd == HAND or two[2] >= 0.99]):
                print(f'dwpd {t:.2f} s: {f}', file=sys.stderr)
        keep_mid = j['mid']
        j['mid'] = []
        with _quiet():
          _S['miss'] = V.hands_onto(s['B'].Cam(1.0, 540, 960), x, y, kk, sp, yaw, j, hands,
                     pole=(0.35, 1.0, -0.25), shape='fist' if gripping else 'palm', rounds=4)[1]
        j['mid'] = keep_mid
        if two is not None and two[2] > 0.0:
            j['over'] = {OTHER}
        # her taking arm is her near arm (towards us) the whole time it is on the sheet: always drawn over her body and
        # head (the picture check, 3 Dec: rising to reach, it was drawn under her head for two drawings)
        j['over'] = {sd for sd in 'LR' if j['wr' + sd][2] > j['sh' + sd][2] + 40} | {HAND} | j.get('over', set())
    return sp, j, x, y, kk, yaw


PIECE_FIX = {}               # {line n: {piece index: seconds}} only where a take needs it


def caption_at(t):
    """Rule 62: captions 3-5 words a piece, each on its syllable (finish.py draws them in the kit's style)."""
    import subtitles as SUB
    return SUB.caption_at(LINES, t, PIECE_FIX)


def take_measure():
    """For coachcheck: how far her hand carries the note in the two-shot (pixels, take to drop) and the hold at each end."""
    import dwpd_note as N
    cam = cam_of('two')
    (a, w1), (b, w2) = N.reach(cam, TAKE), N.reach(cam, DROP)
    return float(math.hypot(*(a - b))), w1, w2


def _coach(img, cam, t, after_body, pose=None, no_hand=False):
    import views as V
    s = _setup()
    sp, j, x, y, kk, yaw = pose or _coach_pose(cam, t)
    if no_hand:
        import dwpd_note as N
        two = N.two_hands(cam, t)            # her other hand goes over the sheet only while it is on it (else it is
        gone = {HAND: 'none', **({OTHER: 'none'} if two is not None and two[2] > 0.0 else {})}   # on the keys, behind the desk)
        j = dict(j, hand={**j.get('hand', {}), **gone})
    j['mid'] = list(j.get('mid', [])) + [lambda p, j2, view: after_body()]
    return V.person(img, s['B'].Cam(1.0, 540, 960), x, y, kk, sp, t, yaw, j)


BIN_LAST = {'two'}          # cameras that see the bin nearer than her chair (measured: bin 383 dots a metre, chair 333)


def frame_image(t):
    """The picture at film time t, in the shot the film is in then (for posecheck.look)."""
    return frame(SHOT_CAM[shot_at(t)], t)


def frame(name='two', t=0.0):
    import sets as S
    import dwpd_set as D
    _setup()['B'].SS = 1     # this film draws on a 1080 x 1920 canvas itself: a full-size render sets SS 2, which pushed
    #                          the set's clips and masks off the picture (the room and coach vanished: 4 Dec, first full-size final)
    cam = cam_of(name)
    img = Image.new('RGBA', (1080, 1920), (230, 230, 226, 255))
    D.room(img, cam)
    D.divider(img, cam)
    if name not in BIN_LAST:
        S.draw_parts(img, cam, D.bin_parts(), cover_name='bin')

    import dwpd_note as N
    pose = _coach_pose(cam, t)                    # her first: the sheet and the ball are drawn from where her fist really is
    N.ACTUAL[0], N.ACTUAL[1] = t, _hand_px(cam, pose[2], pose[3], pose[4], pose[0], pose[5], pose[1])
    rig, rc = screen_rig(cam, t)
    where, quad = N.state(t, rig, rc, cam)
    lw = max(1.5, 2.6 * rc.k * 1.4)

    def put_note():
        layer = Image.new('RGBA', img.size, (0, 0, 0, 0))
        if where == 'ball':
            if DROP - N.WHIP <= t <= DROP + N.FLIGHT:                 # the whip and the flight: speed lines behind it
                N.draw_streak(layer, quad[0], quad[1], N.ball_at(cam, t - 1.0 / FPS)[0], lw=lw)
            N.draw_ball(layer, quad[0], quad[1], lw=lw)
        elif where == 'crumple':
            N.draw_crumple(layer, quad[0], quad[1], quad[2], lw=lw)
        else:
            N.draw_px(layer, quad, lw=lw)
        if N.CLIP[0] is not None:                                  # in the bin: hidden below its near rim
            from PIL import ImageDraw
            ImageDraw.Draw(layer).rectangle([N.CLIP[1] - 110, int(N.CLIP[0]), N.CLIP[1] + 110, img.height], fill=(0, 0, 0, 0))
        img.alpha_composite(layer)

    def desk():
        D.draw_desk(img, cam)
        D.on_desk(img, cam)
        if where == 'desk':
            N.draw_px(img, quad, lw=lw)
    if where == 'hook':
        rig.between = lambda p: N.draw_px(img, quad, lw=lw)
    hands = TAKE - N.REACH_IN <= t <= DROP + N.BACK_AT + N.BACK_FOR      # her hand is on the sheet's business
    before = img.copy() if hands else None
    _coach(img, cam, t, desk, pose)
    if hands:
        # her hand goes OVER the sheet: its pixels are what a drawing without the hand lacks
        from PIL import ImageChops
        withhand = img.copy()
        without = before
        with _quiet():
            _coach(without, cam, t, desk, pose, no_hand=True)
        mask = ImageChops.difference(withhand.convert('RGB'), without.convert('RGB')).convert('L').point(
            lambda v: 255 if v > 8 else 0)
    rig.draw(img, rc)
    if where in ('free', 'crumple', 'ball'):
        put_note()
    if hands:
        img.paste(withhand, (0, 0), mask)
    # the bin stands nearer the camera than her chair (Sam, 3 Dec: "This bin is clipping through the bottom of the
    # chair"): drawn after her, so her chair's feet go behind it, never over it (BIN_LAST: the cameras that see it so)
    if name in BIN_LAST:
        S.draw_parts(img, cam, D.bin_parts(), cover_name='bin')
    return img.convert('RGB')


def still(name='two', t=0.0):
    """A frame as Sam sees it while we build: the house paper look on the whole frame (rule S7, Sam 3 Dec)."""
    import house_look
    return house_look.for_sam(frame(name, t))


def picture(t):
    """the board and the critique ask a film for its frame by this name: the shot's own camera (SHOT_CAM)"""
    return frame(SHOT_CAM[shot_at(t)], t)


# ---- the sound (chat 7): Sam's voices, and his typing sound under the screen's answers (Sam, 3 Dec: "Typing sound
# effect for when Screen is giving his answers"), below the voice, cut to each line, never under the coach. Not under
# line 2: the coach begins typing at line 3 (brief row 12), and a typing sound while her hand rests on the mouse would
# have no cause in the picture. Each answer takes a different stretch of his file, so it never repeats audibly.
TYPING = os.path.join(SOUNDS, 'typing.mp3')
TYPING_UNDER = {'4': 0.3, '6': 4.0, '8': 0.3, '10': 4.0}      # line: where in Sam's file its stretch starts (s)
TYPING_LUFS = -37.0         # the voices are levelled to -20: the typing sits well below every word
TYPING_LAG = 0.25           # she types what he says, a beat behind his first word
CRUNCH = os.path.join(SOUNDS, 'paper-crunch.mp3')    # Sam's, 3 Dec: "Paper scrunch and paper hitting inside of bin"
BIN_HIT = os.path.join(SOUNDS, 'bin-toss.mp3')
BIN_HIT_AT = 0.33           # the hit, seconds into his file (measured: its loudest moment)


def PAPER_FX(N):
    """(file, when in the film, from, to in the file, loudness): the scrunch under the crumple, the bin hit as the ball
    lands (DROP + its flight), a little before it so the file's own hit falls on the landing."""
    land = DROP + N.FLIGHT
    return [(CRUNCH, CRUMPLE_T[0] - 0.05, 1.05, 1.05 + (CRUMPLE_T[1] - CRUMPLE_T[0]) + 0.15, -27.0),
            (BIN_HIT, land - BIN_HIT_AT, 0.0, 1.18, -24.0)]
VOICE_OVER_BED_DB = 12.0


def soundtrack(stems=False):
    import numpy as np
    import audiokit as AK
    import takes as TK
    n = int(DUR * SR) + 1
    voice, fx = np.zeros(n), np.zeros(n)
    for ln in LINES:
        if ln['_voice'] is None:
            continue
        i = int(ln['start'] * SR)
        seg = ln['_voice'][:max(0, n - i)]
        voice[i:i + len(seg)] += seg
    if 'typing' not in _S:
        _S['typing'] = TK.read(TYPING)
    src = _S['typing']
    for k, off in TYPING_UNDER.items():
        L = _L[k]
        m = int((L['end'] - L['start'] - TYPING_LAG + 0.15) * SR)
        a = int(off * SR)
        seg = np.resize(src[a:], m) if len(src) - a < m else src[a:a + m].copy()
        f = int(0.04 * SR)
        seg[:f] *= np.linspace(0, 1, f)
        seg[-int(0.12 * SR):] *= np.linspace(1, 0, int(0.12 * SR))
        seg *= 10 ** ((TYPING_LUFS - AK.lufs(src[a:a + m])) / 20)
        i = int((L['start'] + TYPING_LAG) * SR)
        fx[i:i + len(seg)] += seg[:max(0, n - i)]
    import dwpd_note as N
    for path, at, a, b, lufs in PAPER_FX(N):                   # Sam's sounds, 3 Dec: the scrunch and the bin hit
        if path not in _S:
            _S[path] = TK.read(path)
        seg = _S[path][int(a * SR):int(b * SR)].copy()
        f = int(0.03 * SR)
        seg[:f] *= np.linspace(0, 1, f)
        seg[-int(0.08 * SR):] *= np.linspace(1, 0, int(0.08 * SR))
        seg *= 10 ** ((lufs - AK.lufs(seg)) / 20)
        i = int(at * SR)
        fx[i:i + len(seg)] += seg[:max(0, n - i)]
    mix, g = AK.master(voice + fx, n)
    return (mix, voice * g, fx * g) if stems else mix


def look_checks(every=None):
    """Build-stage looks (chat 8, Sam's two notes of 3 Dec: the hand check's seam and the legs' painted gap were
    never run while the shots were being built, only at pre-flight): every shot's middle frame (and `every` seconds
    if given) through the hand check (seams, caps, hands) and the bare legs' painted check. One line per fault."""
    import handcheck as H
    import solid_seat as SS
    H.install()
    ts = [(a + b) / 2 for _, a, b in SHOTS]
    if every:
        ts += [i * every for i in range(int(DUR / every) + 1)]
    ts += [47.57, 48.3, 49.3, 49.7, 50.9]               # the screen's widest arm in the two-shot (measured chat 9: nearest the left edge)
    out = []
    for t in sorted(set(round(x, 2) for x in ts)):
        H.begin()
        SS.PAINTED[0] = 0
        frame(SHOT_CAM[shot_at(t)], t)
        out += [f"{t:.2f} s shot {shot_at(t)}: {g['who'].split(' (')[0]} {g['side']}: {g['kind']}: {g['text']}"
                for g in H.end(t)]
        if 'screen' in SHOT_CAST[shot_at(t)]:
            out += [f'{t:.2f} s shot {shot_at(t)}: ' + x for x in SS.painted_faults()]
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['looks']:
        got = look_checks(float(a[1]) if len(a) > 1 else None)
        print('\n'.join(got) or 'looks: clean (hands, shoulders, legs) in every shot')
        raise SystemExit(1 if got else 0)
    if a[:1] == ['frame']:
        frame(a[2] if len(a) > 2 else 'two', float(a[3]) if len(a) > 3 else 0.0).save(a[1], quality=90)
    elif a[:1] == ['sound']:
        import filmkit
        print('\n'.join(filmkit.voice_over_bed(soundtrack, [ln for ln in LINES if not ln['draft']], SR, VOICE_OVER_BED_DB)) or
              'sound: the voice is well above the typing in every word')
    elif a[:2] == ['wav', a[1] if len(a) > 1 else '']:
        import audiokit as AK
        AK.write_wav(a[1], soundtrack())
    elif a[:1] == ['final']:          # clips, the animatic (--small) and the final: the engine, as every film does
        import audiokit as AK
        import film_engine as E
        small = '--small' in a
        E.render(FILM, a[1], size=(540, 960) if small else (1080, 1920), ss=1 if small else 2, fps=FPS, dur=DUR,
                 picture=picture, overlay=lambda img, t: img, shot_of=shot_at,
                 sound=soundtrack, write_wav=AK.write_wav,
                 set_ss=lambda v: setattr(_setup()['B'], 'SS', v), crf=26 if small else 20, reuse='--reuse' in a,
                 redo=tuple(a[a.index('--redo') + 1].split(',')) if '--redo' in a else (),
                 span=(float(a[a.index('--span') + 1]), float(a[a.index('--span') + 2])) if '--span' in a else None,
                 stamp=False if '--nostamp' in a else None)
    elif a[:1] != ['looks']:
        raise SystemExit(__doc__)
