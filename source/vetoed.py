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
# recorded. The take is one breath across the cut: line 1 plays the take up to its pause after "Act" (take 4.51 s),
# line 2 the rest. `take`: (file, from, to) seconds in the take; `at`: where the take's 0 sits on the film's clock.
LINES = [
    dict(n=1, audio='vetoed-mr-president', who='aide', text='Mr. President, I have the Epstein Files Transparency Act',
         take=(0.0, 4.51)),
    dict(n=2, audio='vetoed-mr-president', who='aide', text='here for you to sign into law.', take=(4.51, 6.87)),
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
L[1]['start'], L[1]['end'] = AT1 + 0.98, AT1 + 4.42
T['threshold'] = 1.7                              # he crosses into the room
T['cut2'] = AT1 + 4.51                            # the cut in the take's pause, line 2 straight on ("seamlessly")
L[2]['start'], L[2]['end'] = AT1 + 4.6, AT1 + 6.51
T['lay'] = AT1 + WORD['sign']                     # the paper goes down on "sign"
T['back'] = L[2]['end'] + 0.05                    # he steps back to his mark, hands together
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
for _ln, _at in ((L[1], AT1), (L[2], AT1), (L[3], AT3)):
    _ln['at'] = _at
DUR = L[3]['end'] + 1.2                           # held on the deadpan; then the CranbriJoos sign-off (finish.py)
BLACK_AT = DUR

SHOTS = [('door', 0.0, T['cut2']), ('desk', T['cut2'], DUR)]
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
    keys = [(T['cut2'], MARKS['aide_enter']), (lay_arrive, MARKS['aide_lay']), (T['back'], MARKS['aide_lay']),
            (T['back'] + 0.6, MARKS['aide_mark']), (T['shot1'], MARKS['aide_mark']),
            (T['shot1'] + 0.25, MARKS['aide_reel']), (T['fire'], MARKS['aide_reel']),
            (T['fire'] + 0.4, MARKS['aide_fear'])]
    x, z = _between(t, keys)
    moving = T['cut2'] <= t < lay_arrive or T['back'] <= t < T['back'] + 0.6
    return x, z, moving


def trump_at(t):
    """('seated' | 'standing', x, z): seated until he stands; out left and back twice (face-on always: rule 38)."""
    if t < T['stand']:
        return 'seated', MARKS['trump_seat']
    st, off = MARKS['trump_stand'], MARKS['trump_off']
    keys = [(T['stand'], st), (T['out1'], st), (T['gone1'], off), (T['in1'], off), (T['mark1'], st),
            (T['out2'], st), (T['gone2'], off), (T['in2'], off), (T['mark2'], st)]
    return 'standing', _between(t, keys)


def aide_sp(t):
    sp = dict(CAST['aide'], name='aide')
    s = shot_of(t)
    sp['look'] = 0.0 if s == 'door' else -0.8     # shot 2: eyes on Trump (our left), body square to us (Sam, 17 Dec)
    return sp


def trump_sp(t):
    return dict(CAST['trump'], look=0.8, crease=True, mouth='rest', name='trump')   # eyes on the aide (our right)


def _hold_paper(j, sp):
    """Both hands in front at the waist, the bill held flat between them, its face to us."""
    for side, sg in (('L', -1), ('R', 1)):
        V.arm_to(j, side, (sg * 62, 330, 150), 'down', 'fist')
    j['props'] = [VP.held_paper(sp.get('height', 1.75) / 1.75)]
    j['grip'] = {'L', 'R'}                             # the fists over the paper's edges
    return j


def aide_pose(t, sp, x, z):
    """(joints, facing) for the aide in shot 2 by beat: carrying the bill in, laying it down turned to the desk,
    hands together on his mark, a jolt back on the first shot, leaning away from the fire."""
    import moves
    lay_arrive = T['lay'] - 0.15
    if t < lay_arrive:
        return _hold_paper(moves.gait(sp, t, 'brisk'), sp), None
    if t < T['back']:                                  # turned to the desk, reaching the bill down onto it
        j = V.standing(sp)                             # side on to us (facing Trump), leaning in, the bill set down
        j['lean'] = 18.0                               # at arm's length on the desk's near edge
        V.arm_to(j, 'R', (40, 300, 330), 'down', 'palm')
        V.arm_to(j, 'L', (-40, 360, 60), 'down', 'fist')
        return j, -78.0
    if t < T['back'] + 0.6:
        j = moves.gait(sp, t, 'brisk')
        return j, None
    j = V.standing(sp)
    if t < T['shot1']:                                 # hands together in front, polite
        for side, sg in (('L', -1), ('R', 1)):
            V.arm_to(j, side, (sg * 8, 350, 110), 'down', 'fist')
        return j, None
    k = _ease((t - T['shot1']) / 0.2)                  # the jolt back: shoulders back, hands up from the sides
    j['lean'] = -6.0 * k - (5.0 * _ease((t - T['fire']) / 0.4) if t >= T['fire'] else 0.0)
    for side, sg in (('L', -1), ('R', 1)):
        V.arm_to(j, side, (sg * (110 + 30 * k), 330 - 90 * k, 90 + 40 * k), 'down', 'fist')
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
        MS.put(im, c, sp, x, z, MS.to_cam(c, x, z) if facing is None else facing, j, t)   # square to the lens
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


def trump_pose(t, sp, walking):
    """(joints, forward): his body for the beat at t; forward = hands reach out over the desk top (drawn over it)."""
    import moves
    import prepper_cast as PC
    f = sp.get('height', 1.75) / 1.75
    j = moves.gait(sp, t, 'brisk') if walking else V.standing(sp)
    j['props'] = []
    fwd = False
    if T['draw'] <= t < T['toss']:                                       # the pistol, arm down at the bill
        V.arm_to(j, 'R', (60, 270, 300), 'out', 'fist')
        j['props'] = [PC.glock('R', 1.0 if _shot_flash(t) else 0.0, (-0.2, 0.75, 0.6), size=PROP_K['gun'])]
        fwd = True
    elif T['in1'] <= t < T['drop_axe']:                                  # the axe
        ph = 'low' if t < T['mark1'] else _chop_phase(t)
        if ph == 'raised':
            V.arm_to(j, 'R', (22, -255, 10), 'out', 'fist')         # hands together above the middle of his head,
            V.arm_to(j, 'L', (-22, -228, 10), 'out', 'fist')         # the arms either side of it: his face stays clear
            j['props'] = [VP.axe((0.55, -0.75, -0.35), f)]         # (eyes up on the aide between chops)
        elif ph == 'bite':
            V.arm_to(j, 'R', (40, 300, 300), 'out', 'fist')
            V.arm_to(j, 'L', (-10, 340, 260), 'out', 'fist')
            j['props'] = [VP.axe((-0.12, 0.55, 0.85), f)]
            fwd = True
        else:
            V.arm_to(j, 'R', (70, 300, 140), 'down', 'fist')
            V.arm_to(j, 'L', (-30, 380, 120), 'down', 'fist')
            j['props'] = [VP.axe((0.5, -0.8, 0.2), f)]
    elif T['in2'] <= t < T['matchbox']:                                  # the kerosene
        if t < T['pour']:
            V.arm_to(j, 'R', (150, 360, 120), 'down', 'fist')
            j['props'] = [VP.bottle(0.0, f / PROP_K['bottle'], REC)]
        else:
            V.arm_to(j, 'R', (40, 250, 330), 'out', 'fist')
            tilt = -115.0 * _ease((t - T['pour']) / 0.4)         # tipped towards the bill (our right)
            j['props'] = [VP.bottle(tilt, f / PROP_K['bottle'], REC)]
            fwd = True
    elif T['matchbox'] <= t < T['fire']:                                 # the matchbox and the match
        V.arm_to(j, 'L', (-170, 200, 200), 'down', 'fist')          # chest high, apart: box in one hand, match in
        V.arm_to(j, 'R', (120, 170, 240), 'down', 'fist')         # the other, both clear of his face
        j['props'] = [VP.matchbox(f / PROP_K['match']), VP.match(t >= T['strike'], f / PROP_K['match'], t)]
        fwd = True
    j['grip'] = {sd for sd in ('L', 'R') if j['props'] and j.get('hand', {}).get(sd) == 'fist'
                 and (sd == 'R' or T['in1'] <= t < T['drop_axe'] or T['matchbox'] <= t < T['fire'])}
    return j, fwd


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
    if T['pour'] + 0.3 <= t < T['matchbox']:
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
    """The desk top burning (MidTerminal's flat flames, standing on the desk's top front edge), growing in 0.6 s."""
    grow = _ease((t - T['fire']) / 0.6)

    def draw(im, c):
        k = _scale(im)
        (xl, yl), _ = c.project((-0.85, 0.76, DESK_FRONT + 0.15))
        (xr, yr), _ = c.project((0.85, 0.76, DESK_FRONT + 0.15))
        (_, yt), _ = c.project((0.0, 0.76 + 0.5, DESK_FRONT + 0.15))
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0))
        MV.flames(ImageDraw.Draw(lay), (xl + xr) / 2 * k, (yl + yr) / 2 * k, (xr - xl) * k, (yl - yt) * k * grow,
                  t, 11, n=9, lw=3.0 * k)
        im.alpha_composite(lay)
    return (0.0, DESK_FRONT - 0.05, draw)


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


B.SS = body.SS = 1               # board, stills: frames at 1080 x 1920 (the render sets its own when it is built)

if __name__ == '__main__':
    main()
