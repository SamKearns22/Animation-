#!/usr/bin/env python3
"""Vetoed (notes/vetoed.md, beats notes/vetoed-beats.md): a Republican aide brings Trump the Epstein Files
Transparency Act to sign; Trump, staring into the aide's eyes the whole time, shoots it, chops it and burns it with
the desk. Built from the satire template (guides/satire.md) the way MidTerminal was: the Oval Office in 3D
(midterminal_set), the door and walk-in (midterminal_moves), Trump (midterminal_cast), the aide (people kit,
story/vetoed-people.txt).

STAGE: the shot board (build chat 2, 17 Dec). Everything here is BLOCKING: where each person is and which way they
face at each beat, through the two locked cameras, so the board shows the real framing. No move is built yet (rule
11: the board comes before any move): people stand or sit in plain poses between marks; the held paper, pistol, axe,
bottle and match are the moves stage's (the props are practised in their side chat, notes/learn/vetoed-props/).
Trump is drawn face-on only (rule 38; his turned head is not built: Sam has been asked).

MAP
  LINES ............ the script, word for word; est seconds until Sam's takes replace them
  T ................ the timeline: every beat of the beat sheet, in seconds (estimates, from the voice later)
  SHOTS, CAMS ...... the two shots and their locked cameras: 'door' (MidTerminal's door camera), 'desk' (straight on)
  MARKS ............ the blocking: where the aide and Trump stand at each beat (metres, plan; x east, z north)
  aide_at() ........ the aide's floor point and facing at t (shot 1 along the door path, shot 2 between marks)
  trump_at() ....... Trump at t: seated, standing, out left and back (face-on always)
  paper_item() ..... the bill lying on the desk top in front of Trump (from the lay-down)
  fire_item() ...... the desk top burning (MidTerminal's flat flames) from T['fire']
  picture() ........ the frame WITHOUT captions (the board, stills, the checks read it)

    python3 source/vetoed.py stills OUT_DIR T [T ...]   stills at these times (seconds; the paper look for Sam)
    python3 source/vetoed.py shots                      the timeline in numbers
    python3 source/vetoed.py clip OUT.mp4 T0 T1         a stretch for Sam: frames at 12 a second with the paper look,
                                                        Sam's voice takes where they fall (gaps left for his sounds)
    python3 source/rough.py board vetoed OUT.jpg        the shot board
"""
import math
import os
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import burnham as B              # noqa: E402  people: flat shapes, black outlines
import body                      # noqa: E402
import midterminal_set as MS     # noqa: E402  the Oval Office in 3D
import midterminal_cast as MC    # noqa: E402  Trump
import midterminal_moves as MV   # noqa: E402  the door, the walk-in, flat flames
import people                    # noqa: E402  the aide (story/vetoed-people.txt)
import vetoed_props as VP        # noqa: E402  the axe, the bottle, the matchbox and match, the held bill
import views as V                # noqa: E402
from ed import INK               # noqa: E402

FPS = 12
MS.VISITOR_CHAIRS = ()           # board choice: the two wooden chairs in front of the desk are left out (they hid the
#                                  desk's front, where every action happens, and stood on the aide's path to it)

# =============================================== STORY =============================================================
NAME = 'vetoed'
HAS = {'people', 'rooms', 'voices', 'effects', 'props'}
TITLE = ()                                        # no title (CLAUDE.md)
WHO = ('aide', 'trump')
CAST = dict(people.install(people.load(NAME)), trump=MC.TRUMP)
# The script as Sam recorded it (17 Dec, his two takes: source/audio/vetoed-mr-president.m4a and vetoed-vetoed.m4a;
# heard by words.py). Sam's take says "Mr. President, ... Act here for you to sign into law": his own words, played as
# recorded. The take is one breath across the cut, so it is ONE line (the voice check reads a take per line): the cut
# falls in its pause after "Act" (take 4.51 s; brief row 6, "continuing seamlessly"). `take`: (from, to) seconds in the
# file; `at`: where the take's 0 sits on the film's clock. Speech-to-text hears "Act 2 here" (twice, also on the
# slice alone): written "two" until Sam says otherwise.
LINES = [
    dict(n=1, audio='vetoed-mr-president', who='aide',
         text='Mr. President, I have the Epstein Files Transparency Act two here for you to sign into law.',
         take=(0.0, 6.87)),
    dict(n=3, audio='vetoed-vetoed', who='trump', text='Vetoed. I vetoed it.', take=(0.0, 4.95)),
]
L = {ln['n']: ln for ln in LINES}
SPEECH = {'vetoed-mr-president': [(0.98, 1.56), (2.26, 4.42), (4.6, 6.51)],     # audiokit.pauses on Sam's takes
          'vetoed-vetoed': [(1.15, 1.68), (3.2, 3.86)]}
WORD = {'sign': 5.58, 'vetoed1': 1.15, 'I': 3.2}                               # words.py word starts (take seconds)

# The timeline (beat sheet order; Sam adds every sound effect himself, so each shot, chop, pour, strike and whoosh is
# a beat with a clear gap after it). The voice beats come from Sam's takes; the silent beats keep their lengths.
T = {}
AT1 = 0.3 - 0.98                                  # take 1's clock: "Mr. President" starts at 0.3 s, as he pushes the door
T['open'], T['wide'] = 0.1, 0.45                  # the door swings open as he pushes it, on "Mr. President"
L[1]['start'], L[1]['end'] = AT1 + 0.98, AT1 + 6.51
T['threshold'] = 1.7                              # he crosses into the room
T['cut2'] = AT1 + 4.51                            # the cut in the take's pause, line 2 straight on ("seamlessly")
T['lay'] = AT1 + WORD['sign']                     # the paper goes down on "sign"
T['back'] = L[1]['end'] + 0.05                    # he steps back to his mark, hands together
T['stare'] = T['back'] + 0.6                      # the silence, held too long
T['stand'] = T['stare'] + 3.0                     # Trump stands (moves.stand_up, STAND_S)
T['draw'] = T['stand'] + 1.3                      # the pistol from inside his jacket
T['shot1'] = T['draw'] + 1.0                      # four measured shots
T['shot2'], T['shot3'], T['shot4'] = T['shot1'] + 0.7, T['shot1'] + 1.4, T['shot1'] + 2.1
T['toss'] = T['shot4'] + 0.8                      # the pistol tossed away left
T['out1'] = T['toss'] + 0.4                       # he walks out left
T['gone1'] = T['out1'] + 1.2
T['in1'] = T['gone1'] + 0.8                       # back with the axe
T['mark1'] = T['in1'] + 1.2
T['chop1'] = T['mark1'] + 0.6                     # three heaving chops, looking up at the aide between them
T['chop2'], T['chop3'] = T['chop1'] + 1.4, T['chop1'] + 2.8
T['drop_axe'] = T['chop3'] + 1.0
T['out2'] = T['drop_axe'] + 0.4
T['gone2'] = T['out2'] + 1.2
T['in2'] = T['gone2'] + 0.8                       # back with the kerosene
T['mark2'] = T['in2'] + 1.2
T['pour'] = T['mark2'] + 0.4                      # poured over the paper and desk, eyes on the aide
T['matchbox'] = T['pour'] + 2.0
T['strike'] = T['matchbox'] + 0.6
T['fire'] = T['strike'] + 0.8                     # the match dropped: the desk goes up
AT3 = T['fire'] + 2.2 - WORD['vetoed1']           # they stare across the flames, then "Vetoed. I vetoed it."
L[3]['start'], L[3]['end'] = AT3 + 1.15, AT3 + 3.86
for _ln, _at in ((L[1], AT1), (L[3], AT3)):
    _ln['at'] = _at


def _cleaned():
    """Sam's takes through the SHARED cleaner (takes.clean: hum and hiss out, cut to the speech, tone matched,
    levelled, faded; registered for the voice check). Each line's `start` is where its cleaned voice begins on the
    film's clock (the file's own seconds keep their place: the cleaner reports what it cut from the start), `_voice`
    the voice itself: the film plays and the voice check reads the same thing."""
    import takes as TK
    voices, cut = TK.clean('vetoed-', {1: ['mr-president'], 3: ['vetoed']})
    for n, name in ((1, 'mr-president'), (3, 'vetoed')):
        ln = L[n]
        ln['_voice'], ln['_cut'] = voices[n], cut[(n, name)]
        ln['start'] = ln['at'] + ln['_cut']
        ln['end'] = ln['start'] + len(voices[n]) / TK.SR


_cleaned()
# The lips (the usual way: words.py heard each take; words.track gives each word's mouth shapes inside its own time).
# Fitted to where the voice is really loud (audiokit.pauses, SPEECH): speech-to-text put "Mr." over the quiet start
# of the file (0.0-1.1 s) and heard Trump's "Vetoed" as "V -dode", so those words are set from the script.
HEARD = {
    'aide': [(0.98, 1.2, 'Mr.'), (1.2, 1.58, 'President,'), (2.26, 2.32, 'I'), (2.32, 2.46, 'have'), (2.46, 2.58, 'the'),
             (2.58, 2.98, 'Epstein'), (2.98, 3.42, 'Files'), (3.42, 3.98, 'Transparency'), (3.98, 4.42, 'Act'),
             (4.6, 4.8, 'two'), (4.8, 5.12, 'here'), (5.12, 5.34, 'for'), (5.34, 5.46, 'you'), (5.46, 5.58, 'to'),
             (5.58, 5.84, 'sign'), (5.84, 6.12, 'into'), (6.12, 6.45, 'law.')],
    'trump': [(1.15, 1.68, 'Vetoed.'), (3.2, 3.32, 'I'), (3.32, 3.62, 'vetoed'), (3.62, 3.86, 'it.')]}
DUR = L[3]['end'] + 1.2                           # held on the deadpan; then the CranbriJoos sign-off (finish.py)
BLACK_AT = DUR

SHOTS = [('door', 0.0, T['cut2']), ('desk', T['cut2'], DUR)]
import mouths                    # noqa: E402  lip sync (the shared mouth shapes)
mouths.install(B)
import words as _WD              # noqa: E402
TRACK = {'aide': sorted(_WD.track([(a + AT1, b + AT1, w) for a, b, w in HEARD['aide']])),
         'trump': sorted(_WD.track([(a + AT3, b + AT3, w) for a, b, w in HEARD['trump']]))}


def mouth(who, t):
    shape = mouths.at(TRACK[who], t)
    return 'rest' if shape == 'rest' else 'v:' + shape
SHOT_CAST = {'door': ['aide'], 'desk': ['trump', 'aide']}
LOOKS_AT = {'aide': 'trump', 'trump': 'aide'}     # Trump never looks away from the aide (brief rows 9, 13, 16)
# The cameras (pos, look, focal). 'door' is MidTerminal's opening camera unchanged (brief row 3). 'desk' is straight on
# at the Resolute desk (Sam, 17 Dec, 2). Board 2 (Sam, 17 Dec: "zoom into the Trump-Aide scene more ... we feel a bit
# far away"): further back with a longer lens, so the two fill the width; the desk's ends sit at the frame's edges,
# Trump steps out past its left end, the raised axe keeps headroom; true sizes (desk 1.83 x 0.76 m, Trump 1.90 m, the
# aide 1.80 m): the aide only looks taller for standing 1.1 m nearer the lens.
CAMS = {'door': MV.SHOT_CAMS['door'],
        'desk': ((0.3, 1.38, -3.0), (0.3, 1.22, 3.0), 2500)}
BOARD_BEATS = {'desk': [   # each moment of the long desk shot on the board (Sam, 17 Dec: the pistol, axe, kerosene)
    ('paper down', T['lay'] + 0.25), ('the stare', T['stare'] + 1.5), ('shot 1', T['shot1'] + 0.02),
    ('shots 2-4', T['shot3'] + 0.3), ('out left', T['gone1'] + 0.3), ('axe in', T['in1'] + 0.9),
    ('chop: up', T['chop1'] - 0.4), ('chop: bite', T['chop1'] + 0.2), ('between chops', T['chop2'] + 0.7),
    ('kerosene in', T['in2'] + 1.0), ('the pour', T['pour'] + 1.0), ('the match', T['strike'] + 0.3),
    ('the desk goes up', T['fire'] + 0.7), ('"Vetoed."', L[3]['start'] + 0.3)]}
HOOK = None                                       # Sam's, when he gives it (never suggested)

# The blocking (metres, plan: x east = screen right in shot 2, z north = away from the desk camera).
DESK_FRONT = MS.DESK[1] - 0.455                   # the Resolute desk's front face (0.91 deep)
MARKS = dict(
    aide_enter=(1.12, 2.0),                       # shot 2's first frame: coming in from frame right, half in shot
    aide_lay=(0.62, 2.36),                        # at the desk's front, just right of Trump, to lay the paper down
    aide_mark=(0.8, 2.3),                         # his mark: before the desk, on the right, body square to the lens
    aide_reel=(0.86, 2.08),                       # one step back on the first shot (he shrinks further back later)
    aide_fear=(0.9, 1.98),                        # leaning away from the fire
    trump_seat=(MS.DESK_CHAIR[0], MS.DESK_CHAIR[1] - 0.05),
    trump_stand=(0.0, 3.45),                      # standing behind the desk, the chair pushed back
    trump_off=(-1.75, 3.45),                      # out of frame on the left (the frame's edge is about x -1.1 here)
)
PAPER = (0.1, 2.68, 0.216, 0.279, 4.0)            # the bill on the desk: centre x, z, width, depth (US letter), turn
DOOR_PATH = [(MS.wp(MV.DOOR_A, 0.0, -0.9)[0], MS.wp(MV.DOOR_A, 0.0, -0.9)[2]),   # the corridor
             (MS.wp(MV.DOOR_A, 0.0, 1.35)[0], MS.wp(MV.DOOR_A, 0.0, 1.35)[2]),   # straight in past the open leaf
             MARKS['aide_enter']]                                                # on towards the desk
WALK = 0.6                                        # metres a second: careful and proper (head and shoulders still in
#                                                   shot at the cut; faster, he reaches the lens and his head is cut)


def shot_of(t):
    return next((s[0] for s in SHOTS if s[1] <= t < s[2]), SHOTS[-1][0])


def cam_for(t):
    pos, look, focal = CAMS[shot_of(t)]
    return MS.S.Cam(pos, look, focal=focal)


def _ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def _between(t, keys):
    """A plan point eased between (time, (x, z)) keys."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            k = _ease((t - t0) / (t1 - t0)) if t1 > t0 else 1.0
            return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
    return keys[-1][1]


def aide_at(t):
    """(x, z, walking) for the aide: shot 1 along the door path from just behind the door; shot 2 between marks."""
    if shot_of(t) == 'door':
        return None
    lay_arrive = T['lay'] - 0.15
    keys = [(T['cut2'], MARKS['aide_enter']), (lay_arrive, MARKS['aide_lay']), (T['back'] + 0.05, MARKS['aide_lay']),
            (T['back'] + 0.6, MARKS['aide_mark']), (T['shot1'], MARKS['aide_mark']),
            (T['shot1'] + 0.3, MARKS['aide_reel']), (T['fire'], MARKS['aide_reel']),
            (T['fire'] + 0.4, MARKS['aide_fear'])]
    x, z = _between(t, keys)
    moving = T['cut2'] <= t < lay_arrive or T['back'] + 0.05 <= t < T['back'] + 0.6
    return x, z, moving


def trump_at(t):
    """('seated' | 'standing', x, z): seated until he stands; out left and back twice (face-on always: rule 38)."""
    if t < T['stand']:
        return 'seated', MARKS['trump_seat']
    if t < T['stand'] + STAND_S:                       # rising: the hips travel from the seat to his standing mark
        import moves
        u = (t - T['stand']) / STAND_S
        lift = 0.0 if u < 0.18 else moves.ease((u - 0.18) / 0.73)
        (ax, az), (bx, bz) = MARKS['trump_seat'], MARKS['trump_stand']
        return 'rising', (ax + (bx - ax) * lift, az + (bz - az) * lift)
    st, off = MARKS['trump_stand'], MARKS['trump_off']
    keys = [(T['stand'] + STAND_S, st), (T['out1'], st), (T['gone1'], off), (T['in1'], off), (T['mark1'], st),
            (T['out2'], st), (T['gone2'], off), (T['in2'], off), (T['mark2'], st)]
    return 'standing', _between(t, keys)


def aide_sp(t):
    sp = dict(CAST['aide'], name='aide', mouth=mouth('aide', t))
    s = shot_of(t)
    sp['look'] = 0.0 if s == 'door' else -0.8     # shot 2: eyes on Trump (our left), body square to us (Sam, 17 Dec)
    if s == 'desk' and t >= T['stand']:            # his eyes follow Trump out to the left and back (beat sheet)
        tx = trump_at(t)[1][0]
        sp['look'] = -0.8 - 0.2 * min(1.0, max(0.0, -tx / 1.2))
    return sp


def trump_sp(t):
    return dict(CAST['trump'], look=0.8, crease=True, mouth=mouth('trump', t), name='trump')   # eyes on the aide


def _hold_paper(j, sp):
    """Both hands in front at the waist, the bill held flat between them, its face to us."""
    for side, sg in (('L', -1), ('R', 1)):
        V.arm_to(j, side, (sg * 62, 330, 150), 'down', 'fist')
    j['props'] = [VP.held_paper(sp.get('height', 1.75) / 1.75)]
    j['grip'] = {'L', 'R'}                             # the fists over the paper's edges
    return j


def _track(t, keys):
    """(target, pole, shape) at t from timed hand keys [(time, target, pole, shape)]: held before the first and after
    the last, eased between (moves by numbers, rule 102: every hand's path is these numbers, never a drawn guess).
    Poles are mixed as vectors (views.POLES), so the elbow swings round smoothly instead of flipping."""
    def vec(p):
        return V.POLES[p] if isinstance(p, str) else p
    if t <= keys[0][0]:
        return keys[0][1], vec(keys[0][2]), keys[0][3]
    for (t0, a, pa, sa), (t1, b, pb, sb) in zip(keys, keys[1:]):
        if t < t1:
            k = _ease((t - t0) / max(1e-6, t1 - t0))
            mix = tuple(u + (v - u) * k for u, v in zip(a, b))
            pole = tuple(u + (v - u) * k for u, v in zip(vec(pa), vec(pb)))
            return mix, pole, (sa if k < 0.5 else sb)
    return keys[-1][1], vec(keys[-1][2]), keys[-1][3]


def _put_track(j, side, t, keys):
    tg, pole, shape = _track(t, keys)
    V.arm_to(j, side, tg, pole, shape)
    return tg


def _blip(t, at, rise=0.05, fall=0.3):
    """0..1: a jolt arriving `rise` s after `at` and easing away over `fall` s (a flinch, a recoil)."""
    d = t - at
    if d < 0 or d > rise + fall:
        return 0.0
    return _ease(d / rise) if d < rise else 1.0 - _ease((d - rise) / fall)


# The aide's hands in shot 2 (his own units: x his right = our right, y down from the neck, z forward).
AIDE_CARRY = 62, 330, 150                          # the bill held flat at the waist, in both hands
AIDE_LAY = 22, 300, 330                            # both hands at arm's length on the desk's near edge
AIDE_TOGETHER = 8, 350, 110                        # hands together in front, polite


def _aide_keys(t):
    """The lay-down by numbers: he arrives turning to the desk (0.3 s), reaches the bill down (0.45 s, leaning in),
    lets go on "sign" (T['lay']: the bill is the desk's from then), draws his hands back (0.3 s), turns square to us and
    steps back to his mark (0.6 s), hands together."""
    la = T['lay'] - 0.15
    lay, back = T['lay'], T['back']
    k = {}
    for side, sg in (('L', -1), ('R', 1)):
        cx, cy, cz = AIDE_CARRY
        lx, ly, lz = AIDE_LAY
        tx, ty, tz = AIDE_TOGETHER
        k[side] = [(la - 0.3, (sg * cx, cy, cz), 'down', 'fist'),
                   (lay - 0.05, (sg * lx, ly, lz), 'down', 'fist'),
                   (lay + 0.05, (sg * (lx + 6), ly - 6, lz), 'down', 'palm'),
                   (lay + 0.4, (sg * (tx + 30), ty, tz + 40), 'down', 'fist'),
                   (back + 0.6, (sg * tx, ty, tz), 'down', 'fist')]
    return k


def aide_pose(t, sp, x, z):
    """(joints, facing) for the aide in shot 2, moved between the board's key poses by numbers: carrying the bill in,
    turning to the desk and laying it down, hands back, square to us and back to his mark, hands together; a jolt
    back on the first shot and a flinch on each of the others (Sam adds the bangs); leaning away from the fire.
    facing: None = square to the lens, or (share, degrees) = that share of the way turned to `degrees`."""
    import moves
    la, lay, back = T['lay'] - 0.15, T['lay'], T['back']
    walking = T['cut2'] <= t < la or back + 0.05 <= t < back + 0.6 or T['shot1'] <= t < T['shot1'] + 0.3
    j = moves.gait(sp, t, 'brisk') if walking else V.standing(sp)
    turn = _ease((t - (la - 0.3)) / 0.3) * (1.0 - _ease((t - (back - 0.25)) / 0.3))   # to the desk and back again
    reach = _ease((t - (la - 0.3)) / (lay - la + 0.25)) * (1.0 - _ease((t - lay - 0.05) / 0.35))
    j['lean'] = 18.0 * reach                           # leaning in over the desk's edge with the reach
    if t < back + 0.6:
        keys = _aide_keys(t)
        for side in ('L', 'R'):
            _put_track(j, side, t, keys[side])
        if t < lay:
            j['props'] = [VP.held_paper(sp.get('height', 1.75) / 1.75)]
            j['grip'] = {'L', 'R'}                     # the fists over the paper's edges
        return j, ((turn, -78.0) if turn > 0.01 else None)
    # On his mark: hands together; the jolt back on the first shot, a flinch on each shot and chop after it.
    jolt = _ease((t - T['shot1']) / 0.2) if t >= T['shot1'] else 0.0
    fl = max([_blip(t, T[f'shot{i}'], 0.05, 0.3) for i in (2, 3, 4)] +
             [_blip(t, T[f'chop{i}'], 0.06, 0.35) for i in (1, 2, 3)])
    fire = _ease((t - T['fire']) / 0.4) if t >= T['fire'] else 0.0
    j['lean'] = -6.0 * jolt - 3.0 * fl - 5.0 * fire
    j['bob'] = 8.0 * fl                                # a small duck on each flinch
    for side, sg in (('L', -1), ('R', 1)):
        tx, ty, tz = AIDE_TOGETHER
        hx, hy, hz = sg * (tx + (102 + 30 * fl) * jolt), ty - (90 + 25 * fl) * jolt, tz + (20 + 40 * fl) * jolt
        V.arm_to(j, side, (hx, hy, hz), 'down', 'fist')
    return j, None


def aide_item(t):
    sp = aide_sp(t)
    if shot_of(t) == 'door':
        d = max(0.0, 0.6 + WALK * (t - T['open']))       # at the leaf when it opens (he pushes it), then in
        return MV.trump_item(t, d, sp, pts=DOOR_PATH,      # MidTerminal's walk-in (any person; clipped to the doorway)
                             arms=lambda jj, c, x, z: _hold_paper(jj, sp))
    x, z, moving = aide_at(t)
    j, facing = aide_pose(t, sp, x, z)

    def draw(im, c):
        f = MS.to_cam(c, x, z)                         # square to the lens, or part-way turned to the desk
        if facing is not None:
            f = f + (facing[1] - f) * facing[0]
        MS.put(im, c, sp, x, z, f, j, t)
    return (x, z, draw)


# Trump's acts at the desk, each a pose by beat (Sam, 17 Dec, board 2: the pistol, the axe and the kerosene drawn).
# Hand targets are in his own units (x his right, y down from the neck, z forward; 1 unit = 1.65 mm for his 1.90 m):
# the desk top is 0.76 m up (y 468) and its front edge 0.9 m before him (z 550).
def _chop_phase(t):
    """'raised' | 'bite' | 'low' within the chops: each heave wound up overhead 0.9 s before, biting from the beat."""
    for c in (T['chop1'], T['chop2'], T['chop3']):
        if c - 0.9 <= t < c - 0.12:
            return 'raised'
        if c - 0.12 <= t < c + 0.55:
            return 'bite'
    return 'low'


def _shot_flash(t):
    return any(0.0 <= t - T[f'shot{i}'] < 0.09 for i in (1, 2, 3, 4))


STAND_S = 1.2                                     # s: moves.stand_up, brisk (the kit's 1.6-2 s is an old man's)
# His gun hand's path (his units, as drawn facing us: x+ is OUR RIGHT for this rig (checked on frames: a target at
# x 320 put the hand by the aide), y down from the neck, z forward; the desk
# top is y 468, its front edge z 550): from his side into the jacket at the breast, out and down at the bill, a kick
# up and back on each shot (recoil), a short wind out and a backhand flick across his chest, letting go towards our
# left (he walks out that way next).
TR_REST = (166, 470, 40)                          # where moves.stand_up leaves his hands
GUN_LAPEL = (-40, 150, 70)                        # inside the jacket, left breast
GUN_AIM = (60, 270, 300)                          # arm down at the bill (board 2's key pose)
GUN_KICK = (70, 212, 262)                         # the recoil: muzzle up, hand up and back
GUN_WIND = (130, 210, 260)
GUN_FLING = (-110, 160, 320)
AIM3, KICK3 = (-0.2, 0.75, 0.6), (-0.2, 0.3, 0.9)
WALK_HAND = (168, 445, 20)                        # about where the gait's swinging hand starts


def _gun_keys():
    d, toss = T['draw'], T['toss']
    keys = [(d, TR_REST, 'back', 'fist'), (d + 0.35, GUN_LAPEL, 'down', 'fist'), (d + 0.5, GUN_LAPEL, 'down', 'fist'),
            (d + 0.9, GUN_AIM, 'out', 'fist')]
    for i in (1, 2, 3, 4):
        sh = T[f'shot{i}']
        keys += [(sh, GUN_AIM, 'out', 'fist'), (sh + 0.05, GUN_KICK, 'out', 'fist'), (sh + 0.3, GUN_AIM, 'out', 'fist')]
    keys += [(toss - 0.3, GUN_AIM, 'out', 'fist'), (toss - 0.08, GUN_WIND, 'down', 'fist'),
             (toss + 0.1, GUN_FLING, 'down', 'fist'), (T['out1'], WALK_HAND, 'down', 'fist')]
    return keys


def _recoil(t):
    return max(_blip(t, T[f'shot{i}'], 0.05, 0.25) for i in (1, 2, 3, 4))


def trump_pose(t, sp, walking):
    """(joints, forward): his body for the beat at t; forward = hands reach out over the desk top (drawn over it)."""
    import moves
    import prepper_cast as PC
    f = sp.get('height', 1.75) / 1.75
    if T['stand'] <= t < T['stand'] + STAND_S:                           # rising from the chair
        j = moves.stand_up(sp, (t - T['stand']) / STAND_S)
        j['lean'] *= 0.35                  # seen face-on the kit's 35 degree lean reads as ducking under the desk
        j['props'] = []
        return j, False
    j = moves.gait(sp, t, 'brisk') if walking else V.standing(sp)
    j['props'] = []
    fwd = False
    if T['draw'] <= t < T['out1']:                                       # the pistol: drawn, four shots, tossed
        if not walking:
            V.arm_to(j, 'L', (-166, 470, 40), 'back', 'fist')
        _put_track(j, 'R', t, _gun_keys())
        r = _recoil(t)
        j['lean'] = 4.0 * _ease((t - T['draw'] - 0.5) / 0.4) * (1 - _ease((t - T['toss']) / 0.2)) - 3.0 * r
        if T['draw'] + 0.4 <= t < T['toss']:                             # in his hand from inside the jacket
            aim = None if t < T['draw'] + 0.8 else tuple(a + (b - a) * r for a, b in zip(AIM3, KICK3))
            j['props'] = [PC.glock('R', 1.0 if _shot_flash(t) else 0.0, aim, size=PROP_K['gun'])]
        fwd = T['draw'] + 0.6 <= t < T['toss'] + 0.1
    elif T['in1'] <= t < T['out2']:                                      # the axe (stand-in: AXE_KEYS)
        return _axe_standin(t, j, f, walking)
    elif T['in2'] <= t < T['fire'] + 0.6:                                # the kerosene, then the match
        j, fwd = _fuel_and_match(t, j, f)
        return j, fwd
    j['grip'] = {sd for sd in ('L', 'R') if j['props'] and j.get('hand', {}).get(sd) == 'fist'
                 and (sd == 'R' or T['in1'] <= t < T['drop_axe'] or T['matchbox'] <= t < T['fire'])}
    return j, fwd


# The axe, STAND-IN until the practice chat's swing (notes/learn/vetoed-props/axe.py) is callable: board 2's three
# key poses (Sam saw them) blended by numbers. Each heave: wound up slowly (0.55 s) to overhead, a wobble at the top,
# down in 0.12 s to bite on the beat, stuck for 0.25 s, pulled out to low, a breath with his eyes on the aide, again.
AXE_POSES = {   # (R hand, L hand, axe aim): his units, x+ OUR RIGHT
    'low': ((70, 300, 140), (-30, 380, 120), (0.5, -0.8, 0.2)),
    'raised': ((-110, 40, 170), (-160, -90, 120), (-0.15, -0.95, -0.15)),   # fists at his screen-left shoulder, axe upright by his head (practice chat's passing pose: an arm over the head hid the fists)
    'bite': ((40, 260, 300), (-10, 300, 270), (-0.12, 0.3, 0.95)),   # face-on the reach barely shows: the tilt puts the blade on the desk top by the bill (frames 17 Dec)
    'drop': ((150, 520, 120), (60, 520, 110), (0.6, 0.6, 0.3)),         # let go behind the desk (below its top)
}


def _axe_keys():
    k = [(T['mark1'], 'low')]
    for i in (1, 2, 3):
        c = T[f'chop{i}']
        k += [(c - 0.85, 'low'), (c - 0.3, 'raised'), (c - 0.12, 'raised'), (c, 'bite'), (c + 0.25, 'bite'),
              (c + 0.55, 'low')]
    k += [(T['drop_axe'] - 0.2, 'low'), (T['drop_axe'] + 0.1, 'drop')]
    return sorted(k)


def _axe_standin(t, j, f, walking):
    keys = _axe_keys()
    if walking or t < keys[0][0]:
        R, L, aim = AXE_POSES['low']
        V.arm_to(j, 'R', R, 'down', 'fist')
        V.arm_to(j, 'L', L, 'down', 'fist')
        j['props'], j['grip'] = [VP.axe(aim, f)], {'L', 'R'}
        return j, False
    rk = [(tt, AXE_POSES[n][0], 'out' if n != 'drop' else 'down', 'fist') for tt, n in keys]
    lk = [(tt, AXE_POSES[n][1], 'out' if n != 'drop' else 'down', 'fist') for tt, n in keys]
    ak = [(tt, AXE_POSES[n][2], 'down', 'fist') for tt, n in keys]
    if t >= T['drop_axe'] + 0.1:                       # empty hands back to his sides before he walks out
        rk += [(T['out2'], HAND_REST, 'down', 'fist')]
        lk += [(T['out2'], L_REST, 'down', 'fist')]
    _put_track(j, 'R', t, rk)
    _put_track(j, 'L', t, lk)
    aim = _track(t, ak)[0]
    up = any(T[f'chop{i}'] - 0.85 <= t < T[f'chop{i}'] - 0.12 for i in (1, 2, 3))
    j['lean'] = -5.0 if up else (10.0 * max(_blip(t, T[f'chop{i}'], 0.08, 0.4) for i in (1, 2, 3)))
    j['bob'] = 5.0 * math.sin(t * 2 * math.pi / 1.1) ** 2      # out of breath
    if t < T['drop_axe'] + 0.08:
        j['props'], j['grip'] = [VP.axe(aim, f)], {'L', 'R'}
    else:
        j['props'], j['grip'] = [], set()
    fwd = any(T[f'chop{i}'] - 0.1 <= t < T[f'chop{i}'] + 0.5 for i in (1, 2, 3))
    return j, fwd


# The kerosene and the match by numbers (rule 102; his units, x+ OUR RIGHT, y down from the neck, z forward; desk top
# y 468, front edge z 550). Every hand key and prop change is a row here; the props follow the hands.
CARRY_BOTTLE = (150, 360, 120)                    # walking in, the bottle low at his side (board 2)
POUR = (40, 250, 330)                             # arm out over the bill, the bottle tipped (board 2)
STOW = (160, 540, 40)                             # set down out of sight behind the desk (below its top)
HAND_REST = (176, 444, 20)                        # V.standing's hand, where the move ends
POCKET = (-120, 400, 60)                          # his left hand at the jacket pocket: the matchbox comes out
BOX_UP = (-170, 200, 200)                         # chest high, apart (board 2)
AT_BOX = (-140, 196, 212)                         # the match taken from / struck on the box's strip
MATCH_UP = (120, 170, 240)                        # the lit match held up, clear of his face (board 2)
OVER_BILL = (40, 270, 330)                        # held out over the wet bill, then let go
L_REST = (-176, 444, 20)
DROP_FALL = 0.3                                   # s: the match falls 0.42 m from his hand to the desk top


def _fuel_keys():
    pr, mb, st, fi = T['pour'], T['matchbox'], T['strike'], T['fire']
    R = [(T['mark2'], CARRY_BOTTLE, 'down', 'fist'), (pr, POUR, 'out', 'fist'), (mb - 0.35, POUR, 'out', 'fist'),
         (mb - 0.05, STOW, 'down', 'fist'), (mb + 0.3, AT_BOX, 'down', 'fist'), (st - 0.12, AT_BOX, 'down', 'fist'),
         (st + 0.08, MATCH_UP, 'down', 'fist'), (fi - DROP_FALL - 0.3, MATCH_UP, 'down', 'fist'),
         (fi - DROP_FALL, OVER_BILL, 'out', 'fist'), (fi + 0.6, HAND_REST, 'down', 'fist')]
    L = [(mb - 0.4, L_REST, 'down', 'fist'), (mb - 0.1, POCKET, 'down', 'fist'), (mb + 0.25, BOX_UP, 'down', 'fist'),
         (fi, BOX_UP, 'down', 'fist'), (fi + 0.6, L_REST, 'down', 'fist')]
    return R, L


def _fuel_and_match(t, j, f):
    """(joints, forward) from T['in2'] to T['fire'] + 0.6: walks in with the bottle; arm out and the bottle tipped
    (0.4 s) over the bill; poured until 0.6 s before the matchbox, righted, and set down behind the desk; the left hand
    takes the matchbox from his pocket; the right takes a match from it, strikes it across the strip on the beat
    T['strike'] (lit from then), holds it up, reaches it out over the bill and lets go DROP_FALL before T['fire'],
    when it lands; then both hands down. Eyes on the aide throughout (trump_sp)."""
    pr, mb, st, fi = T['pour'], T['matchbox'], T['strike'], T['fire']
    walking = t < T['mark2']
    R, L = _fuel_keys()
    if not walking:
        _put_track(j, 'R', t, R)
    else:
        V.arm_to(j, 'R', CARRY_BOTTLE, 'down', 'fist')
    if t >= mb - 0.4:
        _put_track(j, 'L', t, L)
    fb, fm = f / PROP_K['bottle'], f / PROP_K['match']
    props, grip = [], set()
    if t < mb - 0.05:                                  # the bottle (hidden behind the desk as it is set down)
        tilt = -115.0 * _ease((t - pr) / 0.4) * (1 - _ease((t - (mb - 0.6)) / 0.25)) if t >= pr else 0.0
        props.append(VP.bottle(tilt, fb, REC))
        grip.add('R')
    if mb <= t < fi + 0.4:                             # the matchbox, in the left hand from the pocket
        props.append(VP.matchbox(fm))
        grip.add('L')
    if mb + 0.3 <= t < fi - DROP_FALL:                 # the match, taken from the box, struck on the beat
        props.append(VP.match(t >= st, fm, t))
        grip.add('R')
    j['props'], j['grip'] = props, grip
    j['lean'] = 4.0 * (_ease((t - (pr - 0.4)) / 0.4) * (1 - _ease((t - (mb - 0.35)) / 0.3)) +
                       _ease((t - (fi - DROP_FALL - 0.3)) / 0.3) * (1 - _ease((t - fi) / 0.5)))
    fwd = (pr - 0.2 <= t < mb - 0.3) or (fi - DROP_FALL - 0.2 <= t < fi + 0.3)
    return j, fwd


def falling_match_item(t):
    """The lit match let go over the bill: it drops from his hand to the desk top (under gravity, DROP_FALL s), and
    lands where the fire starts (cause and effect)."""
    f = CAST['trump'].get('height', 1.75) / 1.75
    m = V.M_PER_UNIT * f
    x0, z0 = MARKS['trump_stand']
    hx, hy, hz = OVER_BILL
    p0 = (x0 + hx * m, 928 * m - hy * m, z0 - hz * m)
    u = min(DROP_FALL, t - (T['fire'] - DROP_FALL))
    y = max(0.77, p0[1] - 0.5 * ((p0[1] - 0.77) * 2 / DROP_FALL ** 2) * u * u)
    pos = (p0[0], y, p0[2])

    def draw(im, c):
        k = _scale(im)
        (cx, cy), _ = c.project(pos)
        (ex, _), _ = c.project((pos[0] + 0.1, pos[1], pos[2]))
        ppm = abs(ex - cx) * 10.0 * k * PROP_K['match']
        x, y0 = cx * k, cy * k
        L = 0.05 * ppm
        d = ImageDraw.Draw(im)
        a = math.radians(70 * u / DROP_FALL)                         # tipping over as it falls
        tip = (x + math.sin(a) * L, y0 - math.cos(a) * L)
        d.line([(x, y0), tip], fill=INK, width=max(2, int(4 * k)))
        d.line([(x, y0), tip], fill=VP.MATCH, width=max(1, int(2 * k)))
        r = 0.014 * ppm
        d.ellipse((tip[0] - r, tip[1] - 2.4 * r, tip[0] + r, tip[1] + 0.4 * r), fill=VP.FLAME, outline=INK)
    return (pos[0], MS.DESK[1] - 0.04, draw)


PROP_K = dict(gun=1.8, bottle=1.5, match=2.2)   # the small props drawn bigger than life so they read on a phone at
#                                                 this distance (as prepper_cast.glock's `size` for a far figure)
REC = {}                                          # where the bottle's mouth was drawn this frame (for the stream)


def _layer(im, c, sp, x, z, j, t):
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0))
    MS.put(lay, c, sp, x, z, MS.to_cam(c, x, z), j, t)
    return lay


def trump_items(t, cm):
    """Trump as set items: his body (behind the desk) and, when his hands reach out over the desk top, his arms,
    hands and props drawn again just nearer than the desk (Huang-derful's trump_arms_item way: the pixels that change
    when only the sleeves' and skin's colours change, and the props', below the desk's back edge on screen)."""
    import numpy as np
    from PIL import ImageFilter
    sp = trump_sp(t)
    how, (x, z) = trump_at(t)
    if how == 'seated':
        return [(x, z - 0.25, lambda im, c: MS.put_seated(im, c, sp, x, z, 180.0, t))]   # sorted at the seat's front
    if how == 'rising':
        j, _ = trump_pose(t, sp, False)
        return [(x, z - 0.25, lambda im, c: MS.put(im, c, sp, x, z, 180.0, j, t))]
    st = MARKS['trump_stand']
    walking = math.dist((x, z), st) > 0.02
    j, fwd = trump_pose(t, sp, walking)
    cache = {}

    def body(im, c):
        cache['a'] = _layer(im, c, sp, x, z, j, t)
        im.alpha_composite(cache['a'])
    out = [(x, z, body)]
    if fwd:
        def arms(im, c):
            a = cache['a']
            k = dict(sp, sleeve=(255, 0, 255), skin=(0, 255, 255))
            bare = dict(j, props=[])
            A = np.asarray(a).astype(int)
            Bk = np.asarray(_layer(im, c, k, x, z, j, t)).astype(int)
            Cn = np.asarray(_layer(im, c, sp, x, z, bare, t)).astype(int)
            m = ((np.abs(A[..., :3] - Bk[..., :3]).sum(-1) > 24) | (np.abs(A - Cn).sum(-1) > 24)) & (A[..., 3] > 0)
            top = c.project((0.0, 0.76, MS.DESK[1] + 0.455))[0][1] * im.size[0] / 1080.0
            m[:int(top), :] = False                     # above the desk's back edge he is already right
            mk = Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5))
            mk = np.asarray(mk) > 0
            mk[:int(top), :] = False
            lay = a.copy()
            lay.putalpha(Image.fromarray((mk & (A[..., 3] > 0)).astype('uint8') * 255))
            im.alpha_composite(lay)
        out.append((0.0, MS.DESK[1] - 0.03, arms))
    if T['pour'] + 0.3 <= t < T['matchbox'] - 0.55:
        out.append((0.0, MS.DESK[1] - 0.06, stream))
    return out


def stream(im, c):
    """The kerosene falling from the bottle's mouth onto the desk top, and the wet patch spreading under it."""
    if 'mouth' not in REC:
        return
    k = im.size[0] / 1080.0
    mx, my = REC['mouth']
    (_, yd), _ = c.project((0.0, 0.762, PAPER[1] + 0.05))
    d = ImageDraw.Draw(im)
    pts = [(mx - 4, my), (mx + 4, my), (mx + 3, yd), (mx - 3, yd)]
    d.polygon([(px * k, py * k) for px, py in pts], fill=VP.FUEL + (255,), outline=INK + (255,))
    d.ellipse(((mx - 70) * k, (yd - 9) * k, (mx + 70) * k, (yd + 9) * k), fill=(150, 104, 60, 150))


def _scale(img):
    return img.size[0] / 1080.0


HOLES = [(-0.04, -0.05), (0.03, -0.02), (-0.01, 0.04), (0.045, 0.06)]   # where the four shots land (paper's own m)


def paper_item(t):
    """The bill on the desk top in front of Trump from the lay-down, and what each act leaves (rule 5, cause and
    effect): a hole per shot; split into pieces by the chops, a gash in the desk top under each; the wet patch of the
    kerosene from the pour (it stays)."""
    cx, cz, w, dpt, turn = PAPER
    a = math.radians(turn)
    y = 0.766                                      # the desk top (0.76 m) plus a hair
    shots = sum(t >= T[f'shot{i}'] for i in (1, 2, 3, 4))
    chops = sum(t >= T[f'chop{i}'] for i in (1, 2, 3))
    wet = _ease((t - T['pour'] - 0.3) / 1.4) if t >= T['pour'] + 0.3 else 0.0

    def P(u, v, dx=0.0, dz=0.0):
        return (cx + dx + u * math.cos(a) - v * math.sin(a), y, cz + dz + u * math.sin(a) + v * math.cos(a))

    def draw(im, c):
        if wet > 0:                                # the wet patch, darker wood, spreading from under the bill
            r = 0.12 + 0.3 * wet
            MS.poly(im, c, [(cx + r * math.cos(k * 0.5) * (1 + 0.15 * math.sin(k * 1.7)), 0.7615,
                             cz + 0.6 * r * math.sin(k * 0.5)) for k in range(13)], (78, 44, 22), None, 0)
        for i in range(chops):                     # a gash in the desk top per chop
            gx = cx - 0.08 + 0.08 * i
            MS.lines(im, c, [(gx - 0.09, 0.7625, cz - 0.03 + 0.02 * i), (gx + 0.09, 0.7625, cz + 0.01 + 0.02 * i)],
                     (40, 22, 12), 4.0)
        cuts = [-w / 2] + [(-0.035, 0.03)[i] for i in range(min(chops, 2))] + [w / 2]
        cuts = sorted(cuts)
        for k, (u0, u1) in enumerate(zip(cuts, cuts[1:])):     # each piece of the bill, pushed apart by the chops
            dx, dz = (k - (len(cuts) - 2) / 2) * 0.035 * min(chops, 2), 0.012 * (k % 2) * chops
            g = 0.004 if chops else 0.0
            pts = [P(u0 + g, -dpt / 2, dx, dz), P(u1 - g, -dpt / 2, dx, dz), P(u1 - g, dpt / 2, dx, dz),
                   P(u0 + g, dpt / 2, dx, dz)]
            MS.poly(im, c, pts, (236, 232, 214) if wet > 0.3 else (250, 250, 246), INK, 1.6)
            for r in range(5):                     # the typed lines, seen as a few grey strokes
                v = -dpt / 2 + 0.05 + r * 0.035
                MS.lines(im, c, [P(max(u0, -w / 2 + 0.03), v, dx, dz), P(min(u1, w / 2 - 0.03), v, dx, dz)],
                         (150, 150, 150), 1.0)
        for i, (hu, hv) in enumerate(HOLES[:shots]):   # the bullet holes, black with a torn pale ring
            q = P(hu, hv)
            MS.poly(im, c, [(q[0] + 0.012 * math.cos(k), y + 0.0005, q[2] + 0.012 * math.sin(k))
                            for k in [n * 0.8 for n in range(8)]], (20, 18, 16), None, 0)
    return (cx, MS.DESK[1] - 0.015, draw)           # over the desk, under his reaching hands


def fire_item(t):
    """The desk top burning (MidTerminal's flat flames on the desk's top front edge): it catches where the match
    landed (on the wet bill) and runs out along the kerosene to the whole top in 1.2 s, the flames rising as it goes."""
    g = _ease((t - T['fire']) / 1.2)
    f = CAST['trump'].get('height', 1.75) / 1.75
    mx = MARKS['trump_stand'][0] + OVER_BILL[0] * V.M_PER_UNIT * f      # where the match landed

    def draw(im, c):
        k = _scale(im)
        cxw = mx + (0.0 - mx) * g
        half = 0.08 + (0.85 - 0.08) * g
        (xl, yl), _ = c.project((cxw - half, 0.76, DESK_FRONT + 0.15))
        (xr, yr), _ = c.project((cxw + half, 0.76, DESK_FRONT + 0.15))
        (_, yt), _ = c.project((0.0, 0.76 + 0.5, DESK_FRONT + 0.15))
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0))
        MV.flames(ImageDraw.Draw(lay), (xl + xr) / 2 * k, (yl + yr) / 2 * k, (xr - xl) * k,
                  (yl - yt) * k * (0.3 + 0.7 * g), t, 11, n=max(2, int(round(9 * (0.25 + 0.75 * g)))), lw=3.0 * k)
        im.alpha_composite(lay)
    return (0.0, DESK_FRONT - 0.05, draw)


def flying_gun_item(t):
    """The pistol after the toss (T['toss']): let go mid-fling from about where his right hand is, it flies up and out
    to our left, spinning, under gravity, and leaves the frame in about 0.3 s (cause and effect: the hand flings, the
    gun goes the way the hand went)."""
    import prepper_cast as PC
    u = t - T['toss']
    f = CAST['trump'].get('height', 1.75) / 1.75
    m = V.M_PER_UNIT * f
    x0, z0 = MARKS['trump_stand']
    p0 = (x0 - 20 * m, 928 * m - 180 * m, z0 - 300 * m)         # his hand at the release, crossing his chest
    v = (-3.4, 2.4, -0.3)
    pos = (p0[0] + v[0] * u, p0[1] + v[1] * u - 4.9 * u * u, p0[2] + v[2] * u)
    spin = -0.3 - 14.0 * u                                        # radians: turning over as it flies

    def draw(im, c):
        k = _scale(im)
        (cx, cy), _ = c.project(pos)
        (ex, _), _ = c.project((pos[0] + 0.1, pos[1], pos[2]))
        ppm = abs(ex - cx) * 10.0 * k * PROP_K['gun']               # frame pixels per metre of gun
        cs, sn = math.cos(spin), math.sin(spin)
        P = lambda a, b: (cx * k + (a * cs - b * sn) * ppm, cy * k + (a * sn + b * cs) * ppm)   # noqa: E731
        d = ImageDraw.Draw(im)
        lw = max(2, int(2.2 * k))
        for shape in ([(-0.095, 0.0), (0.03, 0.0), (0.0, 0.11), (-0.06, 0.11)],         # the grip
                      [(-0.1, -0.035), (0.09, -0.035), (0.09, 0.0), (-0.1, 0.0)]):        # the slide
            q = [P(a, b) for a, b in shape]
            d.polygon(q, fill=PC.GUN)
            d.line(q + [q[0]], fill=INK, width=lw)
    return (pos[0], pos[2] - 0.6, draw)


def people_at(t):
    s = shot_of(t)
    out = []
    if s == 'door':
        out += MV.door_items(MV.door_curve(t, T['open'], T['wide'], 1e9))
    out.append(aide_item(t))
    if s == 'desk':
        out += trump_items(t, cam_for(t))
        if t >= T['lay']:
            out.append(paper_item(t))
        if T['toss'] <= t < T['toss'] + 0.6:
            out.append(flying_gun_item(t))
        if T['fire'] - DROP_FALL <= t < T['fire'] + 0.15:
            out.append(falling_match_item(t))
        if t >= T['fire']:
            out.append(fire_item(t))
    return out


def picture(t):
    """The frame WITHOUT captions (they go on last, so wording notes never re-render a picture)."""
    if t >= BLACK_AT:
        return Image.new('RGBA', (1080 * B.SS, 1920 * B.SS), (0, 0, 0, 255))
    img = Image.new('RGBA', (1080 * B.SS, 1920 * B.SS), (0, 0, 0, 255))
    MS.render(img, cam_for(t), people_at(t))
    return img


def frame_image(t):
    """The frame as shown (captions join it at the animatic stage, from Sam's takes)."""
    return picture(t)


def still(t):
    """A still for Sam: the paper look on the whole frame (rule S7)."""
    import house_look
    return house_look.for_sam(picture(t).convert('RGB'))


def _frame_job(a):
    t, path = a
    B.SS = body.SS = 1
    still(t).save(path, quality=92)
    return path


def voice_track(t0, t1):
    """Sam's cleaned takes (_cleaned) on the film's clock between t0 and t1. Nothing else: Sam adds every other sound
    himself."""
    import numpy as np
    import takes as TK
    sr = TK.SR
    out = np.zeros(int((t1 - t0) * sr) + 1)
    for ln in LINES:
        y = ln['_voice']
        i0 = int(round((ln['start'] - t0) * sr))
        lo, hi = max(0, i0), min(len(out), i0 + len(y))
        if hi > lo:
            out[lo:hi] += y[lo - i0:hi - i0]
    return out * min(1.0, 0.89 / max(1e-6, float(np.abs(out).max())))


def clip(path, t0, t1):
    import subprocess
    import tempfile
    from multiprocessing import Pool
    tmp = tempfile.mkdtemp(prefix='vetoed-clip-')
    jobs = [(t0 + i / FPS, os.path.join(tmp, f'f{i:04d}.jpg')) for i in range(int(round((t1 - t0) * FPS)))]
    with Pool(os.cpu_count() or 2) as pool:
        pool.map(_frame_job, jobs, chunksize=2)
    import audiokit as A
    wav = os.path.join(tmp, 'voice.wav')
    A.write_wav(wav, voice_track(t0, t1))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(tmp, 'f%04d.jpg'),
                    '-i', wav, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-r', '24',
                    '-c:a', 'aac', '-b:a', '160k', '-shortest', path], check=True)
    return path


def main():
    a = sys.argv[1:]
    if not a or a[0] == 'shots':
        for n, s0, s1 in SHOTS:
            print(f'{n:6s} {s0:6.2f} - {s1:6.2f}  ({s1 - s0:.2f} s)')
        for k, v in T.items():
            print(f'  {k:10s} {v:6.2f}  ({shot_of(v)})')
        for ln in LINES:
            print(f'  line {ln["n"]} {ln["start"]:6.2f} - {ln["end"]:6.2f}  {ln["who"]}: {ln["text"]}')
    elif a[0] == 'stills':
        B.SS = body.SS = 1
        os.makedirs(a[1], exist_ok=True)
        for t in map(float, a[2:]):
            p = os.path.join(a[1], f'{NAME}-{t:.2f}.jpg')
            still(t).save(p, quality=90)
            print(p)
    elif a[0] == 'clip':
        print(clip(a[1], float(a[2]), float(a[3])))


B.SS = body.SS = 1               # board, stills: frames at 1080 x 1920 (the render sets its own when it is built)

if __name__ == '__main__':
    main()
