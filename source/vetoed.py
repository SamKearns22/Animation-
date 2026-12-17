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
# The script, word for word (brief rows 4, 6, 19). est: seconds until Sam's takes replace them (he records them).
LINES = [
    dict(n=1, audio='vetoed-1', who='aide', text='Sir, I have the Epstein Files Transparency Act', est=2.9),
    dict(n=2, audio='vetoed-2', who='aide', text='for you to sign into law.', est=1.5),
    dict(n=3, audio='vetoed-3', who='trump', text='Vetoed. I vetoed it.', est=1.8),
]
L = {ln['n']: ln for ln in LINES}

# The timeline (beat sheet order; Sam adds every sound himself, so each shot, chop, pour, strike and whoosh is a beat
# with a clear gap after it). Estimates: the voice takes move the line beats; the silent beats keep their lengths.
T = {}
T['open'], T['wide'] = 0.1, 0.45                  # the door swings open as he pushes it, on "Sir"
L[1]['start'] = 0.3
L[1]['end'] = L[1]['start'] + L[1]['est']
T['threshold'] = 1.7                              # he crosses into the room
T['cut2'] = L[1]['end'] + 0.05                    # the cut, line 2 straight on ("continuing seamlessly")
L[2]['start'] = T['cut2']
L[2]['end'] = L[2]['start'] + L[2]['est']
T['lay'] = L[2]['start'] + 0.6                    # the paper goes down on "sign"
T['back'] = L[2]['end'] + 0.05                    # he steps back to his mark, hands together
T['stare'] = T['back'] + 0.6                      # the silence, held too long
T['stand'] = T['stare'] + 3.0                     # Trump stands
T['draw'] = T['stand'] + 1.0                      # the pistol from inside his jacket
T['shot1'] = T['draw'] + 0.8                      # four measured shots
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
L[3]['start'] = T['fire'] + 2.2                   # they stare across the flames, then "Vetoed. I vetoed it."
L[3]['end'] = L[3]['start'] + L[3]['est']
DUR = L[3]['end'] + 1.2                           # held on the deadpan; then the CranbriJoos sign-off (finish.py)
BLACK_AT = DUR

SHOTS = [('door', 0.0, T['cut2']), ('desk', T['cut2'], DUR)]
SHOT_CAST = {'door': ['aide'], 'desk': ['trump', 'aide']}
LOOKS_AT = {'aide': 'trump', 'trump': 'aide'}     # Trump never looks away from the aide (brief rows 9, 13, 16)
# The cameras (pos, look, focal). 'door' is MidTerminal's opening camera unchanged (brief row 3). 'desk' is straight on
# at the Resolute desk (Sam, 17 Dec, 2), set back with a long lens so the aide (nearer) is not much bigger than Trump,
# the whole desk and the aide sit inside the app-safe area, Trump's way out on the left leaves frame just past the
# desk's end, and a raised axe (2.45 m) has headroom.
CAMS = {'door': MV.SHOT_CAMS['door'],
        'desk': ((0.45, 1.35, -2.0), (0.45, 1.25, 3.0), 1650)}
HOOK = None                                       # Sam's, when he gives it (never suggested)

# The blocking (metres, plan: x east = screen right in shot 2, z north = away from the desk camera).
DESK_FRONT = MS.DESK[1] - 0.455                   # the Resolute desk's front face (0.91 deep)
MARKS = dict(
    aide_enter=(1.5, 1.85),                       # shot 2's first frame: coming in from frame right, half in shot
    aide_lay=(0.62, 2.25),                        # at the desk's front, just right of Trump, to lay the paper down
    aide_mark=(1.0, 2.25),                        # his mark: before the desk, on the right, body square to the lens
    aide_reel=(1.05, 2.0),                        # one step back on the first shot (he shrinks further back later)
    aide_fear=(1.08, 1.9),                        # leaning away from the fire
    trump_seat=(MS.DESK_CHAIR[0], MS.DESK_CHAIR[1] - 0.05),
    trump_stand=(0.0, 3.45),                      # standing behind the desk, the chair pushed back
    trump_off=(-2.1, 3.45),                       # out of frame on the left (the frame's edge is about x -1.5 here)
)
PAPER = (0.02, 2.78, 0.216, 0.279, 4.0)           # the bill on the desk: centre x, z, width, depth (US letter), turn
DOOR_PATH = [(MS.wp(MV.DOOR_A, 0.0, -0.9)[0], MS.wp(MV.DOOR_A, 0.0, -0.9)[2]),   # the corridor
             (MS.wp(MV.DOOR_A, 0.0, 1.35)[0], MS.wp(MV.DOOR_A, 0.0, 1.35)[2]),   # straight in past the open leaf
             MARKS['aide_enter']]                                                # on towards the desk
WALK = 0.7                                        # metres a second: careful and proper (head and shoulders still in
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


def aide_item(t):
    sp = aide_sp(t)
    if shot_of(t) == 'door':
        d = max(0.0, 0.6 + WALK * (t - T['open']))       # at the leaf when it opens (he pushes it), then in
        return MV.trump_item(t, d, sp, pts=DOOR_PATH)        # MidTerminal's walk-in (any person; clipped to the doorway)
    x, z, moving = aide_at(t)

    def draw(im, c):
        j = None if moving else V.standing(sp)
        MS.put(im, c, sp, x, z, MS.to_cam(c, x, z), j, t)  # body square to the lens (South Park style; legible first)
    return (x, z, draw)


def trump_item(t):
    sp = trump_sp(t)
    how, (x, z) = trump_at(t)
    if how == 'seated':
        return (x, z - 0.25, lambda im, c: MS.put_seated(im, c, sp, x, z, 180.0, t))   # sorted at the seat's front
    return (x, z, lambda im, c: MS.put(im, c, sp, x, z, MS.to_cam(c, x, z), V.standing(sp), t))


def _scale(img):
    return img.size[0] / 1080.0


def paper_item(t):
    """The bill lying on the desk top in front of Trump (from the lay-down; the held paper is the moves stage's)."""
    cx, cz, w, dpt, turn = PAPER
    a = math.radians(turn)
    y = 0.766                                      # the desk top (0.76 m) plus a hair

    def corner(u, v):
        return (cx + u * math.cos(a) - v * math.sin(a), y, cz + u * math.sin(a) + v * math.cos(a))

    def draw(im, c):
        pts = [corner(-w / 2, -dpt / 2), corner(w / 2, -dpt / 2), corner(w / 2, dpt / 2), corner(-w / 2, dpt / 2)]
        MS.poly(im, c, pts, (250, 250, 246), INK, 1.6)
        for k in range(5):                         # the typed lines, seen as a few grey strokes
            v = -dpt / 2 + 0.05 + k * 0.035
            MS.lines(im, c, [corner(-w / 2 + 0.03, v), corner(w / 2 - 0.03 - (0.05 if k == 4 else 0), v)],
                     (150, 150, 150), 1.0)
    return (cx, cz - 0.3, draw)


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
        out.append(trump_item(t))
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
