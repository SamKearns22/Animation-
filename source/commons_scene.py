#!/usr/bin/env python3
"""MAP  The House of Commons test scene (Sam, 21 Dec, note 23: "keep going until you have a test animatic of all our
camera angles characters and scenes"): one silent scene through all twelve cameras, every character (plan, "The test
scene"). Mouths move on the real words of 17 Dec (Hansard); no voice.

  SHOTS ........ the fourteen shots: (camera, seconds, what happens); start(i) when each begins on the scene's clock
  plate(i) ..... a shot's still background, drawn once and kept: the room, the Table and every seated MP, with a
                 depth (m along the lens) for every pixel, so anyone drawn later is hidden by whatever is nearer
                 (benches, the Table, other MPs) from ANY camera. MPs heads turned to whoever speaks in that shot.
  BoxSpeaker ... the PM or the Opposition leader at their despatch box (commons_box / commons_pmq's way, for either
                 side and any camera): palms landed on the drawn box, reading, looking up, a gesture, mouths on words
  actors(g) .... who moves at scene time g, each drawn on its own layer and laid in by depth (compose)
  frame(g) ..... one drawing of the scene; animatic(OUT): every shot, 12 drawings a second, PROGRESS lines

    python3 source/commons_scene.py still OUT.jpg SHOT [T]     (T: seconds into that shot)
    python3 source/commons_scene.py plates                     (draw and keep every shot's plate)
    python3 source/commons_scene.py animatic OUT.mp4 [SHOTS]
    python3 source/commons_scene.py captioned CLEAN.mp4 OUT.mp4
    python3 source/commons_scene.py all OUT.mp4                (everything above in order: about 15 minutes)
"""
import copy
import math
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import commons_set as CS                                                               # noqa: E402
import commons_crowd as CC                                                             # noqa: E402
import sets as S                                                                       # noqa: E402
from sets import draw_parts, FLAT                                                     # noqa: E402

W, H = 1080, 1920
FPS = 12
DATA = os.path.join(HERE, 'data', 'commons_scene')
TOL = 0.06            # m: an actor wins a pixel when no more than this behind what the plate holds there

GOV, OPP = -1, 1
BOX_STAND = 1.38      # m from the middle: each leader stands up against the Table at their box (commons_box.STAND)
CHAIR = (0.0, CS.SPEC['chair_z'])

# (camera, seconds, who speaks (heads turn to them), what happens)
SHOTS = [
    (2, 3.0, 'pm', 'the whole chamber full, every head on the PM at the box'),
    (5, 3.0, 'speaker', 'the Speaker looks up from his papers: "The Prime Minister."'),
    (1, 3.0, 'pm', 'the big opening from the Speaker\'s end: the PM at the box, the packed government benches'),
    (3, 6.4, 'pm', 'the PM reads, looks up: "...not trickle down, but power up."'),
    (6, 3.0, 'pm', 'the government front bench, low and wide: the PM at the box, his ministers listening'),
    (9, 3.0, 'pm', 'along the government bench: his hand swept across at the Opposition'),
    (8, 3.0, 'kb', 'high corner: the Opposition leader now at her box, the PM sat down'),
    (4, 5.0, 'kb', 'the Opposition leader: "Hope is just a vibe. You cannot run a country on vibes."'),
    (7, 3.0, 'kb', 'her front bench from the government side: "...Tax for Britain."'),
    (10, 2.5, 'pm', 'the PM from low at the side, seated, heckling: "Point scoring!"'),
    (5, 4.0, 'speaker', 'the Speaker stands, hand out: "Order. When I stand up, you sit down, please."'),
    (11, 3.0, 'leader', 'a party leader standing on his bench beyond the gangway'),
    (12, 3.0, 'backbencher', 'a backbencher standing with a question'),
    (2, 3.0, 'speaker', 'the whole chamber again'),
]


def start(i):
    return sum(s[1] for s in SHOTS[:i])


def secs():
    return start(len(SHOTS))


def shot_at(g):
    for i in range(len(SHOTS)):
        if g < start(i + 1):
            return i
    return len(SHOTS) - 1


T_KB_UP = start(6)          # the cut to camera 8: the PM has sat down, she is at her box
T_KB_DOWN = start(9)        # the cut to the PM heckling: she has sat down (the Speaker stands next)


# ------------------------------------------------------------------------------------------------ who sits where
def _front(side):
    return sorted([p for p in CC.seats() if p[0] == side and p[1] == 0], key=lambda p: p[4])


def named_seats():
    """{seat: cast name}: the leaders' own front-bench places nearest their boxes, their front benches beside them as
    the 17 Dec stills show (plan, build chat 2 (a); Sam's note 2: Haigh in red, Trott in purple)."""
    out = {}
    for side, lead, door, spk in ((GOV, 'burnham', ['healey'], ['haigh', 'rayner', 'mahmood', 'powell']),
                                  (OPP, 'badenoch', ['trott'], ['burghart'])):
        row = _front(side)
        i = min(range(len(row)), key=lambda k: abs(row[k][4] - CS.SPEC['box_z']))
        out[row[i]] = lead
        for k, n in enumerate(door):
            out[row[i - 1 - k]] = n
        for k, n in enumerate(spk):
            out[row[i + 1 + k]] = n
    return out


def seat_of(name):
    return next(p for p, n in named_seats().items() if n == name)


LEADER_SEAT = (OPP, 0, None, None, -4.4)      # beyond the gangway, Opposition side, front row (camera 11)
BACKBENCHER_SEAT = (GOV, 2, None, None, 2.0)  # government side, third row, where camera 12 looks


def _seat_near(spec):
    side, k, _, _, z = spec
    return min((p for p in CC.seats() if p[0] == side and p[1] == k), key=lambda p: abs(p[4] - z))


def standing_mps():
    return {'leader': _seat_near(LEADER_SEAT), 'backbencher': _seat_near(BACKBENCHER_SEAT)}


def focus(who):
    """(x, z) of whoever speaks: heads turn there."""
    if who == 'pm':
        return (GOV * BOX_STAND, CS.SPEC['box_z'])
    if who == 'kb':
        return (OPP * BOX_STAND, CS.SPEC['box_z'])
    if who == 'speaker':
        return (CHAIR[0], CHAIR[1] - 0.3)
    p = standing_mps()[who]
    return (p[2], p[4])


def empty_seats(i):
    """Seats with nobody on them in shot i (their people are standing, or drawn moving)."""
    g = start(i)
    out = set()
    if g < T_KB_UP:
        out.add(seat_of('burnham'))           # he is at the box
    elif g < T_KB_DOWN:
        out.add(seat_of('badenoch'))          # she is at hers
    if SHOTS[i][0] == 10:
        out.add(seat_of('burnham'))           # he is drawn moving (heckling)
    who = SHOTS[i][2]
    if who in ('leader', 'backbencher'):
        out.add(standing_mps()[who])
    return out


# ------------------------------------------------------------------------------------------------ plates
_CAST = {}


def cast():
    """Every seated person's spec: the named cast and the crowd (story/commons-people.txt), installed once."""
    if _CAST:
        return _CAST
    import people
    import commons_cast as CCa
    mps = people.crowds('commons')['mps']
    order = sorted(CC.seats(), key=lambda q: (q[4], q[1], q[0]))
    crowd = {p: CC.mp(mps, i) for p, i in CC.seating(order).items()}
    posed = {p: CC.pose_for(i) for i, p in enumerate(order)}
    names = named_seats()
    named = CCa.cast('A', who=tuple(sorted(set(names.values()))))
    for p, n in names.items():
        crowd[p] = named[n]
        posed[p] = 'upright' if n in ('burnham', 'badenoch') else posed[p]
    long_ = lambda q: crowd[q].get('kit_face', {}).get('hair') in CC.WOMEN
    for p in standing_mps().values():                    # long hair straight behind a standing MP's bare head read as
        b = min((q for q in order if q[0] == p[0] and q[1] == p[1] + 1), key=lambda q: abs(q[4] - p[4]))   # his own:
        if long_(b):       # they swap places with the nearest man in their row
            m = min((q for q in order if q[0] == b[0] and q[1] == b[1] and q not in names and
                     not long_(q)), key=lambda q: abs(q[4] - b[4]))
            crowd[b], crowd[m] = crowd[m], crowd[b]
    posed[seat_of('healey')] = 'chin on hand'            # Healey listens chin on hand (plan, section 2)
    people.install({**{'mp%d' % i: crowd[p] for i, p in enumerate(order)}, **named})
    _CAST.update(crowd=crowd, posed=posed, named=named, order=order)
    return _CAST


# Each shot's framing in the tall picture (the TV stills are wide: their lens solved on real people frames the wrong
# thing in a vertical crop, build chat 15). From the real camera's place, aimed at who the shot is about, the lens
# set so FRAME_H metres at them fill the picture's height. None: the TV camera as solved (the wide room shots).
P_ = CS.PEOPLE
FRAMING = {
    1: (None, (-1.38, 1.05 * P_, 0.705), 5.0),                     # the big opening: the PM among the packed benches
    3: 'pmq',                                                     # commons_pmq.cam (Sam's box test v4 framing)
    5: (None, (0.0, 1.45, 7.65), 1.5),                            # the Speaker in his chair, waist up over the desk
    6: (None, (-1.9, 0.85, 0.52), 2.8),                           # the government front bench, low across the Table
    8: (None, (0.0, 0.7, 0.9), 5.6),                              # both boxes and front benches from the high corner
    9: 'box',                                                     # commons_box.cam (the side-on test's framing)
    4: 'pmq4',                                                    # camera 3's framing mirrored onto her box
    7: (None, (1.6, 0.95, 0.9), 2.7),                             # her and her front bench, three-quarter
    10: ((-1.6, 0.85, -1.9), (-2.4, 0.95, 0.705), 1.5),           # the PM seated, from low on the floor at the side
    11: (None, 'leader', 2.3),                                    # the party leader standing on his bench
    12: (None, 'backbencher', 2.3),                               # the backbencher standing
}
STANDING_FRAME = {5: 2.0}      # the Speaker standing: a taller frame (shot 11)


def shot_cam(i):
    """Shot i's camera. The three framed as Sam's passed box test v4 (cameras 3, 9 and 4) size the box speaker as
    that test did (neck to floor on screen: cm.span); every other, high cameras too, by distance."""
    cm = _shot_cam(i)
    cm.span = isinstance(FRAMING.get(SHOTS[i][0]), str)
    return cm


def _shot_cam(i):
    from sets import Cam
    n, _, who, _ = SHOTS[i]
    fr = FRAMING.get(n)
    if fr is None or (n == 2):
        return CS.film_cam(n)
    if fr == 'pmq':
        import commons_pmq as PQ
        return PQ.cam()
    if fr == 'box':
        import commons_box as K
        return K.cam()
    if fr == 'pmq4':
        import commons_pmq as PQ
        c3 = PQ.cam()
        x, y, z, _, _, _ = CS.CAMS[4]
        return Cam((x, PQ.CAM_Y * P_, z), (BOX_STAND, PQ.AIM_Y * P_, CS.SPEC['box_z']), c3.focal)
    pos, at, fh = fr
    if pos is None:
        pos = tuple(CS.CAMS[n][:3])
    if isinstance(at, str):
        p = standing_mps()[at]
        at = (p[2] - p[0] * 0.25, p[3] + 1.0 * P_, p[4])
    if n == 5 and i == 10:
        fh = STANDING_FRAME[5]
        at = (at[0], 1.35, at[2] - 0.2)
    return Cam(pos, at, 1920.0 * math.dist(pos, at) / fh)


def cam_of(n):
    return CS.film_cam(n)


def _zdraw(cm, parts):
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    S.ZBUF[0] = np.full((H, W), np.inf, np.float32)
    try:
        draw_parts(img, cm, parts, per_pixel=True)
        z = S.ZBUF[0]
    finally:
        S.ZBUF[0] = None
    return np.asarray(img).copy(), z


def _room_parts():
    return (CS.shell_parts() + CS.bench_rows() + CS.bench_end_posts() + CS.bench_papers() + CS.speaker_parts() +
            CS.gallery_dressing())


def _over(rgb, a, src, m):
    """src (RGBA) laid over rgb where mask m, by its own alpha."""
    k = (src[..., 3:4].astype(np.float32) / 255.0) * m[..., None]
    rgb[:] = (src[..., :3] * k + rgb * (1 - k)).astype(np.uint8)


LAP = 0.6             # m: how much nearer the lens the seat under someone may be and still not hide their lap


def own_seat(cm, side, k):
    """Depth of the leather seat of one bench row (inf elsewhere). A sitter's hips sink into the cushion, which the
    drawn bench does not do: seen along the bench, its flat top cut through their laps (21 Dec). Where the plate
    shows their own seat, a sitter within LAP of it is drawn over it."""
    return _zdraw(cm, CS.bench_rows({(side, k)}, seats=True))[1]


def _hidden(d, z, seat):
    """Where someone at depth d is hidden: the plate (z) nearer than them, but never by the seat they sit on."""
    with np.errstate(invalid="ignore"):                       # (inf - inf where neither draws anything)
        lap = np.isfinite(seat) & (np.abs(z - seat) < 0.02) & (d <= z + LAP)
    return (d > z + TOL) & ~lap


def _knee(p, f):
    s, k, x, yp, z = p
    return (x - s * 0.40 * f, yp + CS.SPEC['seat_h'], z)


BAR_STAND = [(-1.72, -8.02, 0, 18), (-1.18, -8.10, 0, -8), (-0.62, -8.04, 0, 12), (-0.10, -8.12, 0, -15), (0.46, -8.02, 0, 6),
             (1.02, -8.10, 0, -12), (-2.00, -7.60, 1, 22), (-1.50, -7.66, 0, 10), (-0.86, -7.58, 0, 24), (-0.34, -7.68, 1, -10),
             (0.18, -7.60, 0, 14), (0.80, -7.66, 1, -20), (1.34, -7.58, 0, -6)]
#            (x, z, papers in hand, turned so many degrees): two loose ranks shoulder to shoulder, as they crowd in


def _alike(a, b):
    """Two crowd MPs who read as the same person: the same haircut in the same colour on the same skin."""
    k = [((q.get('kit_face') or {}).get('hair'), tuple(q.get('hair_c', ())), tuple(q['skin'])) for q in (a, b)]
    return k[0] == k[1] or (k[0][0] == k[1][0] and k[0][0] in ('bob', 'bald', 'receding', 'long') and k[0][2] == k[1][2])


def door_end_people(cm, rgb, z, znt, spk):
    """The MPs at the Bar end, as the broadcast shows it on 17 Dec (still 115100): both rows of the cross benches full
    and a group standing at the Bar before the doors. Far ones first; each hidden by whatever is nearer."""
    import views as V
    import gown
    C, S_ = cast(), CS.SPEC
    pool = [C['crowd'][p] for p in C['order'] if p[0] == OPP and p[1] >= 3]     # (out of this camera's sight)
    who = []
    for k, (yp, z1) in enumerate(CS.CROSS):
        zs = z1 - 0.04 - CC.HIP_IN
        for s in (-1, 1):
            for q in np.arange(CS.CROSS_X + 0.30, S_['wall_x'] - 0.3, CC.PITCH):
                who.append(('sit', s * float(q), yp, zs))
    who += [('stand', x, 0.0, zz, pap, deg) for x, zz, pap, deg in BAR_STAND]
    who.sort(key=lambda w: w[3])
    given = []
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for n, w in enumerate(who):
        sp = max(pool, key=lambda q: min([4 * (w[3] - ow[3]) ** 2 + (w[1] - ow[1]) ** 2 for ow, oq in given
                                          if _alike(q, oq)] or [99.0]))   # nobody near his own double
        given.append((w, sp))
        kind, x, yp, zz = w[:4]
        if cm.depth((x, 1.0, zz)) < 2.0:
            continue
        if kind == 'sit':
            CC.put_on_bench(lay, cm, sp, x, yp, zz, 0.0, pose=('upright', 'arms folded', 'reading')[n % 3], speaker=spk)
            d = cm.depth((x, yp + S_['seat_h'], zz + 0.26))
        else:
            X, Y, sc, yaw = place_standing(sp, cm, x, 0.0, zz, w[5])
            j = V.standing(sp)
            if w[4]:
                gown.hold_papers(j, sp, 1.0, 1.0)
            h = math.radians(CC.head_turn(x, zz, w[5], spk))
            V.person(lay, FLAT, X, Y, sc, dict(sp, full=True, pose='custom'), 0.0, yaw, j,
                     head_yaw=cm.yaw_of((x, 0.0, zz), (math.sin(h), math.cos(h))))
            d = cm.depth((x, 1.0, zz))
        bb = lay.getbbox()
        if not bb:
            continue
        a = np.asarray(lay.crop(bb)).copy()
        lay.paste((0, 0, 0, 0), bb)
        x0, y0, x1, y1 = bb
        m = (a[..., 3] > 0) & (d <= z[y0:y1, x0:x1] + TOL)
        _over(rgb[y0:y1, x0:x1], None, a, m)
        solid = m & (a[..., 3] > 128)
        z[y0:y1, x0:x1][solid] = d
        znt[y0:y1, x0:x1][solid] = d


def build_plate(i):
    """Shot i's still background: rgb, depth z (everything), znt (depth ignoring the Table: a box speaker's hands lie
    on the Table, the kit's middle layer puts it between his body and arms), and the Table alone (rgb, z)."""
    import views as V
    CS.B.SS = 1
    S.B.SS = 1
    n, _, who, _ = SHOTS[i]
    cm = shot_cam(i)
    room, rz = _zdraw(cm, _room_parts())
    tab, tz = _zdraw(cm, CS.table_parts())
    rgb = np.full((H, W, 3), 255, np.uint8)
    _over(rgb, None, room, room[..., 3] > 0)
    is_tab = (tab[..., 3] > 0) & (tz < rz)
    _over(rgb, None, tab, is_tab)
    z = np.minimum(rz, np.where(tab[..., 3] > 0, tz, np.inf)).astype(np.float32)
    znt = rz.copy()
    zroom = z.copy()
    C = cast()
    skip = empty_seats(i)
    spk = focus(who)
    st = [p for p in C['order'] if p not in skip and not CC.near_camera(p, cm)]
    if n == 1:                                           # the one camera that looks at the Bar end
        door_end_people(cm, rgb, z, znt, spk)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    f0 = CS.PEOPLE
    for k in range(4, -1, -1):
        for side in (-1, 1):
            row = sorted([p for p in st if p[0] == side and p[1] == k],
                         key=lambda p: -math.dist((p[2], p[3] + 1.0, p[4]), cm.pos))
            seat = own_seat(cm, side, k) if row else None
            for p in row:
                sp = C['crowd'][p]
                X = cm.project((p[2], p[3] + 1.0, p[4]))[0][0]
                pose = C['posed'][p]
                eyes = dict(lid4=0.5, look=0.0) if 'reading' in pose else {}
                CC.put_on_bench(lay, cm, dict(sp, **eyes), p[2], p[3], p[4], 90.0 if side < 0 else -90.0,
                                pose=pose, speaker=spk)
                bb = lay.getbbox()
                if not bb:
                    continue
                a = np.asarray(lay.crop(bb)).copy()
                lay.paste((0, 0, 0, 0), bb)
                d = cm.depth(_knee(p, sp.get('height', 1.75) / 1.75 * f0))
                x0, y0, x1, y1 = bb
                m = (a[..., 3] > 0) & ~_hidden(d, zroom[y0:y1, x0:x1], seat[y0:y1, x0:x1])
                sub = rgb[y0:y1, x0:x1]
                _over(sub, None, a, m)
                solid = m & (a[..., 3] > 128)
                z[y0:y1, x0:x1][solid] = d
                znt[y0:y1, x0:x1][solid] = d
            if k > 0:                                    # the bench in front hides this row's legs (commons_crowd.full)
                only = {(side, k - 1)}
                b, bz = _zdraw(cm, CS.bench_rows(only) + CS.bench_end_posts(only))
                m = b[..., 3] > 0
                _over(rgb, None, b, m)
                z[m] = bz[m]
                znt[m] = bz[m]
    return dict(rgb=rgb, z=z, znt=znt, tab=tab, tz=tz)


_PLATE = {}


def plate(i):
    """Shot i's plate, from memory (the last one used), the saved file, or drawn now."""
    if i not in _PLATE:
        _PLATE.clear()
        _PLATE[i] = _plate(i)
    return _PLATE[i]


def _plate(i):
    os.makedirs(DATA, exist_ok=True)
    fn = os.path.join(DATA, 'plate%02d.npz' % i)
    if os.path.exists(fn):
        d = np.load(fn)
        return {k: d[k] for k in d.files}
    P = build_plate(i)
    np.savez_compressed(fn, **{k: (v.astype(np.float16) if v.dtype == np.float32 else v) for k, v in P.items()})
    return P


# ------------------------------------------------------------------------------------------------ the box speakers
def _sm(t, a, b):
    import moves
    return moves.ease(min(1.0, max(0.0, (t - a) / (b - a))))


def words(text, t0, pace=1.0):
    out, t = [], t0
    for w in text.split():
        d = (0.10 + 0.058 * len(w.strip('.,!?'))) * pace
        out.append((t, t + d * 0.88, w))
        t += d + (0.25 if w[-1] in '.!?' else 0.0)
    return out


def fd_(facing):
    return (math.sin(math.radians(facing)), math.cos(math.radians(facing)))


def place_standing(sp, cm, x, yfloor, z, facing):
    """(foot x, neck y, scale, yaw) standing at (x, z) on a floor yfloor m up (commons_box.place's way)."""
    import views as V
    f = sp.get('height', 1.75) / 1.75 * CS.PEOPLE
    (Xf, Yf), _ = cm.project((x, yfloor, z))
    _, k = cm.project((x, yfloor + 0.9 * f, z))      # px a metre at the body's middle: true size from the distance
    if getattr(cm, 'span', False):
        (_, Yn), _ = cm.project((x, yfloor + 928 * V.M_PER_UNIT * f, z))
        s = max(1e-3, (Yf - Yn) / 928.0)
        return Xf, Yf - 928 * s, s, cm.yaw_of((x, yfloor, z), fd_(facing))
    s = k * V.M_PER_UNIT * f                        # (sized by the neck-to-floor span on screen, a high camera's
    #                                                 downward look shrank a standing MP below his seated neighbours)
    return Xf, Yf - 928 * s, s, cm.yaw_of((x, yfloor, z), fd_(facing))


class BoxSpeaker:
    """A leader at their despatch box. side GOV or OPP. script: dict of timed beats on the scene clock:
    'box' (t0, t1): standing at the box between these times; 'up' [(t0, t1)]: looking up from the page;
    'lean' [(t0, t1)]: weight onto the box; 'palms' [t]: the passed palms-up gesture from t; 'point' [(t0, t1)] and
    'sweep' [(t0, t1)]: his right hand (the kit's 'L') raised with one finger / swept out across the floor;
    'words': [(t0, t1, word)]; 'smile' [(t0, t1)]."""

    def __init__(self, name, side, script):
        self.name, self.side, self.k = name, side, script
        self.stand = (side * BOX_STAND, CS.SPEC['box_z'])
        self.facing = 90.0 if side == GOV else -90.0
        self._life = None
        self._landed = {}

    def sp(self):
        return cast()['named'][self.name]

    def on(self, g):
        a, b = self.k['box']
        return a <= g < b

    def _setup(self):
        if self._life is not None:
            return
        import words as WD
        import figure as F
        import headlife as HL
        self.track = sorted(WD.track(self.k['words'])) if self.k['words'] else []
        self.blinks = F.blinks(len(self.name) + 3, 0.3, secs() + 2, talking=True)
        n = int((secs() + 2) * HL.FPS) + 1
        env = np.zeros(n)
        for a, b, _ in self.k['words']:
            i0, i1 = int(a * HL.FPS), min(n - 1, int(b * HL.FPS))
            env[i0:i1 + 1] = 0.6 + 0.4 * np.abs(np.sin(np.arange(i0, i1 + 1)))
        self._life = HL.HeadLife(env, 0.0)

    def _share(self, key, g):
        return max([_sm(g, a, a + 0.5) * (1 - _sm(g, b - 0.5, b)) for a, b in self.k.get(key, [])] or [0.0])

    def hands_px(self, cm):
        """His palms on the box's top at his own edge, either side of his papers: the kit's 'L' on his right."""
        Sp = CS.SPEC
        cx = self.side * (Sp['table_w'] / 2 - 0.34)
        edge = cx + self.side * Sp['box_w'] / 2 - self.side * 0.06
        y = Sp['table_h'] + Sp['box_h'] + 0.02
        f = math.radians(self.facing)
        rx, rz = math.cos(f), -math.sin(f)           # his right, in the plan
        zc = self.stand[1]
        right = (edge + rx * 0.15, y, zc + rz * 0.15)
        left = (edge - rx * 0.15, y, zc - rz * 0.15)
        return {'L': cm.project(right)[0], 'R': cm.project(left)[0]}

    def draw(self, cm, g):
        """(RGBA layer, depth, the Table between body and arms: True)"""
        import views as V
        import actingset as AS
        import mouths
        import figure as F
        import gown
        self._setup()
        sp = self.sp()
        x, y, s, yaw = place_standing(sp, cm, self.stand[0], 0.0, self.stand[1], self.facing)
        up = self._share('up', g)
        lean = self._share('lean', g)
        j = V.standing(sp)
        j['lean'] = 8.0 + 10.0 * lean                     # over the box; his weight onto it (Sam's photo 4)
        j['nod'] = 12.0 * (1 - up)
        # (the search for the palms' place draws him half a dozen times: done once per camera and lean, then kept)
        nod, j['nod'] = j['nod'], 0.0                     # (his bowed head moves neither hand)
        key = (tuple(cm.pos), round(cm.focal), round(j['lean'], 3))
        if key not in self._landed:
            if len(self._landed) > 50:
                self._landed.clear()
            self._landed[key] = V.hands_onto(FLAT, x, y, s, dict(sp, full=True, pose='custom'), yaw, j,
                                             self.hands_px(cm), shape='palm', rounds=4)[0]
        j = copy.deepcopy(self._landed[key])
        j['nod'] = nod
        face = {}
        sw = sp.get('shoulders', 150)
        for t0 in self.k.get('palms', []):
            gp = AS.gesture('palms up')
            if 0.0 <= g - t0 <= gp[1]:
                face = AS.apply(j, sp, gp, g - t0, scale=s)
                kk = _share_keys(gp[4]['R'], g - t0)
                if kk > 0:
                    for sd, sg in (('L', -1.0), ('R', 1.0)):
                        el, wr = np.array(j['el' + sd], float), np.array(j['wr' + sd], float)
                        here = wr + (wr - el) / (np.linalg.norm(wr - el) or 1.0) * F.HAND['palm']
                        V.arm_to(j, sd, tuple(here + (np.array((sg * (sw - 20.0), 90.0, 260.0)) - here) * kk),
                                 'down', 'palm')
                    j['over'] = {'L', 'R'}
        kp, ks = self._share('point', g), self._share('sweep', g)
        k = max(kp, ks)
        if k > 0:
            el, wr = np.array(j['elL'], float), np.array(j['wrL'], float)
            rest = wr + (wr - el) / (np.linalg.norm(wr - el) or 1.0) * F.HAND['palm']
            finger = (-(sw + 25.0), -25.0, 150.0)      # beside the face, the forearm upright: straight in front of the
            #                                            shoulder the forearm hid behind the hand and read as a stump
            sweep = (-(sw + 60.0), 90.0, 290.0)
            goal = sweep if ks >= kp else finger
            V.arm_to(j, 'L', tuple(rest + (np.array(goal) - rest) * k), 'down', 'point' if kp > ks else 'palm')
            j['over'] = j.get('over', set()) | {'L'}
        roll, nod = self._life.at_time(g)
        j['head_roll'] = j.get('head_roll', 0.0) + roll
        j['nod'] = j.get('nod', 0.0) + nod
        shape = mouths.at(self.track, g) if self.track else 'rest'
        spt = dict(sp)                      # his glasses stay put when he looks up (Sam, 21 Dec: "slipping up and down")
        spt = dict(spt, mouth='rest' if shape == 'rest' else 'v:' + shape, blink=F.blinking(g, self.blinks),
                   look=0.0, lid4=0.5 * (1 - up))
        sm = self._share('smile', g)
        if sm > 0:
            for kk, v in AS.feeling('smug', 'clear').items():
                if kk in ('smirk', 'corners', 'squint'):
                    spt[kk] = spt.get(kk, 0.0) + v * sm
        spt.update({kk: v for kk, v in face.items() if kk != 'look'})
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        mid = {}
        j['mid'] = [lambda p, j2, view: mid['f'](p.img)]
        d = cm.depth((self.stand[0], 1.0 * CS.PEOPLE, self.stand[1]))
        return lay, j, spt, (x, y, s, yaw), d, mid


# ------------------------------------------------------------------------------------------------ the Speaker
T_SPK_UP = start(1) + 0.3          # he looks up from his papers to call the PM
T_SPK_STAND = start(10) + 0.3      # he stands ("Order") 0.3 s into shot 11
T_SPK_REWIND = start(9) + 0.5      # (off screen) his clock taken back to the identical seated reading pose


class Speaker:
    """The Speaker in his chair (gown.chair_moves: the gown test's passed moves, the cloth worked out once over the
    whole scene), placed in the room's chair through any camera. His moves' clock tau(g): reading; looking up to call
    the PM (shot 2); back down; standing for "Order" with his hand out, then the flat hand (shot 11); sitting again.
    Each jump in that clock falls where the two poses are the same (seated, reading), so the cloth never jumps."""
    name = 'speaker'

    def __init__(self):
        self._ok = False
        self.words = (words("The Prime Minister.", T_SPK_UP + 0.6) +
                      words("Order. When I stand up, you sit down, please.", T_SPK_STAND + 0.7, pace=0.9))

    def tau(self, g):
        if g < T_SPK_UP:
            return 1.5
        if g < T_SPK_UP + 0.8:
            return 1.5 + (g - T_SPK_UP)              # 1.5 -> 2.3: his head comes up
        if g < T_SPK_UP + 2.6:
            return 2.3
        if g < T_SPK_UP + 2.6 + 0.6:
            return 9.0 + (g - T_SPK_UP - 2.6)         # 9.0 -> 9.6: back down to the papers (the same seated pose)
        if g < T_SPK_REWIND:
            return 9.8
        if g < T_SPK_STAND:
            return 1.5 + (g - T_SPK_REWIND) * 0.9 / (T_SPK_STAND - T_SPK_REWIND)   # reading -> looking up
        return min(9.8, 2.4 + (g - T_SPK_STAND))

    def setup(self):
        if self._ok:
            return
        import pickle
        import gown as GW
        import figure as F
        import words as WD
        import sitting as ST
        import cloth as CL
        import people_parts as PPt
        V = PPt.V
        self.sp = GW._speaker()
        self.pose, _, self.seat = GW.chair_moves(self.sp)
        self.j0, box_frame = GW.seated(self.sp, seat=self.seat)
        self.track = sorted(WD.track(self.words))
        self.blinks = F.blinks(11, 0.3, secs() + 2, talking=True)
        fn = os.path.join(DATA, 'speaker_gown.pkl')
        self.cloths = GW.gown(ST.realize(self.sp, self.seat, ST.stand_up(self.sp, self.seat, 1.0)))
        self.hide0 = box_frame(0.0).hide
        if os.path.exists(fn):
            with open(fn, 'rb') as fh:
                self.sims = pickle.load(fh)
        else:
            self.sims = self._simulate(box_frame)
            os.makedirs(DATA, exist_ok=True)
            with open(fn, 'wb') as fh:
                pickle.dump(self.sims, fh)
        self._ok = True

    def _simulate(self, box_frame, yaw=0.0):
        """gown.chair_test's cloth run (he puts it on standing, sits, settles 2.5 s), then the whole scene."""
        import gown as GW
        import cloth as CL
        import sitting as ST
        import numpy as np
        sp, seat = self.sp, self.seat
        boxes0 = box_frame(yaw).boxes
        bob0 = self.j0['bob']

        def moved(bxs, j, back=0.0):
            return [((c[0], c[1] + (bob0 - j['bob']), c[2] - j.get('dz', 0.0) - back), h) for c, h in bxs]

        def frame_of(j, back=0.0):
            f = CL.Frame.facing(0.0, (GW.ST_FLOOR() - j['bob']) * CL.K, -j.get('dz', 0.0) * CL.K, yaw,
                                moved(boxes0, j, back))
            f.hide = moved(self.hide0, j, back)
            return f
        stand_j = ST.realize(sp, seat, ST.stand_up(sp, seat, 1.0))
        DOWN = ST.DUR['sit_down']
        PRE = 2.0 + DOWN + 2.5
        cache = {}

        def at(t):
            key = round(t, 4)
            if key not in cache:
                if t < 0:
                    u = t + PRE
                    if u < 2.0:
                        j, back = stand_j, 500.0 * (1 - ST.ease(min(1.0, max(0.0, (u - 0.8) / 1.0))))
                    elif u < 2.0 + DOWN:
                        j, back = ST.realize(sp, seat, ST.sit_down(sp, seat, (u - 2.0) / DOWN)), 0.0
                    else:
                        j, back = self.j0, 0.0
                    cache[key] = (frame_of(j, back), j)
                else:
                    j = self.pose(self.tau(t))[0]
                    cache[key] = (frame_of(j), j)
            return cache[key]
        sims = {}
        for cl in self.cloths:
            fr, jj = at(-PRE)
            cl.start(fr, jj)
            cl.run(lambda t: (fr, jj, np.zeros(3)), -PRE - 2.0, -PRE, keep=False)
            cl.log.clear()
            cl.run(at, -PRE, 0.0, keep=False)
            cl.log.clear()
            cl.still_log.clear()
            sims[cl.name] = [(e[0], np.asarray(e[1], float)) for e in cl.run(at, 0.0, secs())]
            for f in CL.faults(cl):
                print('cloth:', f, flush=True)
        return sims

    def depth(self, cm):
        return cm.depth((0.0, 1.0, CHAIR[1] - 0.05))

    def place(self, cm):
        import views as V
        f = self.sp.get('height', 1.75) / 1.75 * CS.PEOPLE
        hip = (0.0, 0.80 - 0.02, CHAIR[1] + 0.31)
        (Xh, Yh), _ = cm.project(hip)
        _, k = cm.project((0.0, 0.80 + 0.3 * f, CHAIR[1] + 0.31))
        sc = k * V.M_PER_UNIT * f
        yaw = cm.yaw_of((0.0, 0.3, CHAIR[1]), (0.0, -1.0))
        return Xh, Yh - (V.HIP_Y + self.j0['bob']) * sc, sc, yaw

    def in_view(self, cm):
        """Could any of him be in the picture? (he sits in his chair the whole scene: most cameras miss him)"""
        if self.depth(cm) < 0.3:
            return False
        self.setup()
        x, y, s, _ = self.place(cm)
        return x + 600 * s > 0 and x - 600 * s < W and y - 500 * s < H and y + 1100 * s > 0

    def draw_into(self, lay, cm, g):
        import gown as GW
        import cloth as CL
        import mouths
        import figure as F
        import views as V
        self.setup()
        j, spt = self.pose(self.tau(g))
        x, y, s, yaw = self.place(cm)
        sim = self.sims[self.cloths[0].name]
        k = min(len(sim) - 1, int(round(g * 24)))
        view_deg, _ = V.drawn_snap(yaw)
        GW.splits(self.cloths, j, view_deg)
        pts = [(cl, self.sims[cl.name][k][1]) for cl in self.cloths]
        shape = mouths.at(self.track, g)
        spt = dict(spt, mouth='rest' if shape == 'rest' else 'v:' + shape, blink=F.blinking(g, self.blinks))
        bob0 = self.j0['bob']
        hide = [((c[0], c[1] + (bob0 - j['bob']), c[2] - j.get('dz', 0.0)), h) for c, h in self.hide0]
        CL.person(lay, FLAT, x, y, s, spt, g, yaw, j, pts, hide=hide)


# ------------------------------------------------------------------------------------------------ MPs who move
class SeatedTalker:
    """Someone on their bench who talks (the PM heckling from his seat): the crowd's seated pose (commons_crowd),
    the head turned to `to`, the mouth on the words, blinks."""

    def __init__(self, name, seat_name, span, text, t0, to):
        self.name, self.seat_name, self.span, self.to = name, seat_name, span, to
        self.words = words(text, t0)
        self._track = self._seat = None

    def on(self, g):
        return self.span[0] <= g < self.span[1]

    def spec(self):
        return cast()['named'][self.name]

    def own_seat(self, cm):
        if self._seat is None:                               # (he talks in one shot only: one camera)
            self._seat = own_seat(cm, *seat_of(self.seat_name)[:2])
        return self._seat

    def depth(self, cm):
        p = seat_of(self.seat_name)
        return cm.depth(_knee(p, CS.PEOPLE))

    def draw_into(self, lay, cm, g):
        import words as WD
        import mouths
        import figure as F
        if self._track is None:
            self._track = sorted(WD.track(self.words))
            self._blinks = F.blinks(5, 0.3, secs() + 2, talking=True)
        p = seat_of(self.seat_name)
        shape = mouths.at(self._track, g)
        sp = dict(self.spec(), mouth='rest' if shape == 'rest' else 'v:' + shape, blink=F.blinking(g, self._blinks))
        CC.put_on_bench(lay, cm, sp, p[2], p[3], p[4], 90.0 if p[0] < 0 else -90.0, t=g, pose='upright',
                        speaker=focus(self.to))


class StandingMP:
    """A backbencher or party leader standing up at their own seat to speak: on their feet in front of the bench,
    a paper in one hand, the other hand making the point, mouth on the words (section 5: "standing to speak with a
    paper in one hand, the other hand making the point")."""

    def __init__(self, who, span, text, t0):
        self.who, self.span = who, span
        self.words = words(text, t0)
        self._track = None

    def on(self, g):
        return self.span[0] <= g < self.span[1]

    def seat(self):
        return standing_mps()[self.who]

    def spec(self):
        return cast()['crowd'][self.seat()]

    def where(self):
        s, k, x, yp, z = self.seat()
        return (x - s * 0.18, yp, z)

    def depth(self, cm):
        x, yp, z = self.where()
        return cm.depth((x, yp + 1.0 * CS.PEOPLE, z))

    def draw_into(self, lay, cm, g):
        import words as WD
        import mouths
        import figure as F
        import gown
        import views as V
        if self._track is None:
            self._track = sorted(WD.track(self.words))
            self._blinks = F.blinks(9, 0.3, secs() + 2, talking=True)
        s = self.seat()[0]
        x, yp, z = self.where()
        sp = self.spec()
        X, Y, sc, yaw = place_standing(sp, cm, x, yp, z, 90.0 if s < 0 else -90.0)
        j = V.standing(sp)
        a0 = self.span[0]
        k = _sm(g, a0 + 0.6, a0 + 1.1) * (1 - _sm(g, self.span[1] - 0.6, self.span[1]))
        gown.hold_papers(j, sp, 1.0, 1.0)                   # the paper in both hands, tilted up to read; one lets go
        #                                                     to make the point (the sheet stays tilted: turned flat
        #                                                     to his side it was edge-on to the camera, a black line)
        if k > 0:                                            # the other hand makes the point
            sw = sp.get('shoulders', 150)
            el, wr = np.array(j['elR'], float), np.array(j['wrR'], float)
            import figure as Fg
            rest = wr + (wr - el) / (np.linalg.norm(wr - el) or 1.0) * Fg.HAND['palm']
            V.arm_to(j, 'R', tuple(rest + (np.array((sw - 45.0, 165.0, 190.0)) - rest) * k), 'out', 'palm')
        hy = None
        h = math.radians(CC.head_turn(x, z, 90.0 if s < 0 else -90.0, focus('speaker')))
        hy = cm.yaw_of((x, yp, z), (math.sin(h), math.cos(h)))
        shape = mouths.at(self._track, g)
        spt = dict(sp, mouth='rest' if shape == 'rest' else 'v:' + shape, blink=F.blinking(g, self._blinks),
                   full=True, pose='custom')
        V.person(lay, FLAT, X, Y, sc, spt, g, yaw, j, head_yaw=hy)


def _share_keys(keys, t):
    import actingset as AS
    pts = [(tk, 0.0 if nm == 'rest' else 1.0) for tk, nm in keys]
    if t <= pts[0][0]:
        return pts[0][1]
    for (t0, a), (t1, b) in zip(pts, pts[1:]):
        if t < t1:
            return a + (b - a) * AS.ease((t - t0) / (t1 - t0))
    return pts[-1][1]


# ------------------------------------------------------------------------------------------------ the scene's people
def _pm():
    a = start(3)
    w = (words("Thank you, Mr Speaker.", start(2) + 0.6) +
         words("based on a different theory of change,", a + 0.9) +
         words("not trickle down, but power up.", a + 4.0) +
         words("It starts with the rewiring of the country.", start(4) + 0.3) +
         words("Those were the wrong choices.", start(5) + 0.3))
    return BoxSpeaker('burnham', GOV, dict(
        box=(0.0, T_KB_UP), words=w,
        up=[(start(0), start(0) + 2.5), (a + 3.3, a + 6.4), (start(4), start(4) + 1.6), (start(5) + 0.2, start(6))],
        lean=[(start(5), start(6))],
        palms=[a + 3.65], sweep=[(start(5) + 0.6, start(5) + 2.6)]))


def _kb():
    a = start(7)
    w = (words("Thank you, Mr Speaker.", start(6) + 1.2) +
         words("Hope is just a vibe.", a + 0.5) + words("You cannot run a country on vibes.", a + 2.2) +
         words("He should have called it Tax for Britain.", start(8) + 0.3))
    return BoxSpeaker('badenoch', OPP, dict(
        box=(T_KB_UP, T_KB_DOWN), words=w,
        up=[(start(6) + 0.8, start(6) + 3.0), (a + 1.6, a + 5.0), (start(8), T_KB_DOWN)],
        lean=[(a, a + 2.0)], point=[(a + 2.4, a + 4.4)], sweep=[(start(8) + 1.0, T_KB_DOWN)],
        smile=[(a + 1.6, a + 2.6), (start(8) + 1.8, T_KB_DOWN)]))


_ACT = {}
_KIT = []


def actors():
    if not _ACT:
        _ACT.update(pm=_pm(), kb=_kb(), speaker=Speaker(),
                    heckle=SeatedTalker('burnham', 'burnham', (start(9), start(10)), "Point scoring!",
                                        start(9) + 0.7, 'kb'),
                    leader=StandingMP('leader', (start(11) - 0.5, start(12)),
                                      "We cannot wait another decade.",
                                      start(11) + 0.3),
                    backbencher=StandingMP('backbencher', (start(12) - 0.5, start(13)),
                                           "Merry Christmas, Mr Speaker.", start(12) + 0.4))
    return _ACT


# ------------------------------------------------------------------------------------------------ drawing
def compose(P, cm, g):
    """The plate with everyone who moves at g laid in, each hidden by whatever the plate holds nearer."""
    import views as V
    rgb = P['rgb'].copy()
    z = P['z'].astype(np.float32)
    znt = P['znt'].astype(np.float32)
    tab, tz = P['tab'], P['tz'].astype(np.float32)
    todo = []
    for a in actors().values():
        if isinstance(a, BoxSpeaker) and a.on(g):
            todo.append(a)
    todo.sort(key=lambda a: -cm.depth((a.stand[0], 1.0, a.stand[1])))
    for a in todo:
        lay, j, spt, (x, y, s, yaw), d, mid = a.draw(cm, g)
        tmask = (tab[..., 3] > 0) & (tz < d)                # the Table nearer than his body: between body and arms
        tl = np.zeros_like(tab)
        tl[tmask] = tab[tmask]
        tlay = Image.fromarray(tl, 'RGBA')
        mid['f'] = lambda im: im.alpha_composite(tlay)
        V.person(lay, FLAT, x, y, s, dict(spt, full=True, pose='custom'), g, yaw, j)
        A = np.asarray(lay)
        m = (A[..., 3] > 0) & (d <= znt + TOL)
        _over(rgb, None, A, m)
    others = [a for a in actors().values() if not isinstance(a, BoxSpeaker) and
              (a.in_view(cm) if isinstance(a, Speaker) else a.on(g))]
    others.sort(key=lambda a: -a.depth(cm))
    for a in others:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        a.draw_into(lay, cm, g)
        A = np.asarray(lay)
        m = (A[..., 3] > 0) & (a.depth(cm) <= z + TOL)
        if isinstance(a, SeatedTalker):                     # his lap lies on his seat, not behind its edge
            m = (A[..., 3] > 0) & ~_hidden(a.depth(cm), z, a.own_seat(cm))
        _over(rgb, None, A, m)
    return Image.fromarray(rgb, 'RGB')


_CAPS = []


def captions():
    """[(start, end, text)]: every spoken line in pieces of up to six words, broken at sentence ends, each timed by
    its own words (rule 62: captions on every animatic; the scene has no voice)."""
    if not _CAPS:
        for a in actors().values():
            ws = sorted(a.k['words'] if isinstance(a, BoxSpeaker) else a.words)
            piece = []
            for i, w in enumerate(ws):
                piece.append(w)
                nxt = ws[i + 1] if i + 1 < len(ws) else None
                left = 0                                  # words left in this sentence: never one word alone
                while nxt and i + left + 1 < len(ws) and w[2][-1] not in '.!?':
                    left += 1
                    if ws[i + left][2][-1] in '.!?,':              # (a clause of up to eight words stays whole: "...of change," broke before its last word)
                        break
                if nxt is None or w[2][-1] in '.!?' or nxt[0] - w[1] > 0.5 or len(piece) >= 6 and left > 2 or \
                        w[2][-1] == ',' and len(piece) >= 3 and left >= 2:
                    a0, b0 = piece[0][0], piece[-1][1]
                    end = max(b0 + 0.3, a0 + 0.9)
                    end = min(end, nxt[0]) if nxt else end
                    _CAPS.append((a0, min(end, max(b0, start(shot_at(a0) + 1))), ' '.join(q[2] for q in piece)))
                    piece = []
        _CAPS.sort()
    return _CAPS


def caption_at(t):
    return next((c for a, b, c in captions() if a <= t < b), None)


def frame(g):
    import people_parts as PP
    import mouths
    from satire_style import install_circle_hands
    if not _KIT:                       # its own flag: actors() may be made first (animatic), the kits still go in
        _KIT.append(1)
        mouths.install(PP.B)
        install_circle_hands(PP.B)
    CS.B.SS = 1
    S.B.SS = 1
    i = shot_at(g)
    return compose(plate(i), shot_cam(i), g)


def still(out, i, t=0.0):
    import house_look
    house_look.for_sam(frame(start(i) + t)).save(out, quality=90)
    return out


def _render(args):
    tmp, k = args
    import house_look
    house_look.for_sam(frame((k + 0.5) / FPS)).save('%s/f%04d.png' % (tmp, k))
    return k


def animatic(out, shots=None, workers=4, size='720:1280'):
    """Every shot (or only `shots`), 12 drawings a second, drawn by `workers` processes; PROGRESS lines (Sam, 20 Dec:
    renders must report). Consecutive drawings of a shot go to one worker, so its plate is loaded once."""
    import subprocess
    import tempfile
    import time
    from multiprocessing import Pool
    ks = [k for k in range(int(round(secs() * FPS))) if shots is None or shot_at((k + 0.5) / FPS) in shots]
    actors()['speaker'].setup()                      # his gown worked out once, before the workers split
    tmp = tempfile.mkdtemp()
    t0, told = time.time(), 0
    with Pool(workers) as pool:
        for n, k in enumerate(pool.imap_unordered(_render, [(tmp, k) for k in ks], chunksize=8), 1):
            p = 100 * n // len(ks)
            if p // 5 > told:
                told = p // 5
                print('PROGRESS %d%% (%d of %d drawings, %.0f s)' % (p, n, len(ks), time.time() - t0), flush=True)
    for n, k in enumerate(ks):
        os.rename('%s/f%04d.png' % (tmp, k), '%s/g%04d.png' % (tmp, n))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', tmp + '/g%04d.png', '-c:v',
                    'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-vf', 'scale=' + size, '-movflags', '+faststart',
                    out], check=True)
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['still']:
        print(still(a[1], int(a[2]), float(a[3]) if len(a) > 3 else 0.0))
    elif a[:1] == ['plates']:
        for i in ([int(v) for v in a[1].split(',')] if len(a) > 1 else range(len(SHOTS))):
            plate(i)
            print('plate', i, flush=True)
    elif a[:1] == ['animatic']:
        print(animatic(a[1], [int(v) for v in a[2].split(',')] if len(a) > 2 else None))
    elif a[:1] == ['captioned']:                          # CLEAN.mp4 OUT.mp4: the captions burned in, finish.py's way
        import finish
        finish.burn_subtitles(sys.modules['__main__'], a[1], a[2])
        print(a[2])
    elif a[:1] == ['all']:                                 # OUT.mp4: plates and gown where missing, the animatic, captions
        import subprocess
        todo = [i for i in range(len(SHOTS)) if not os.path.exists(os.path.join(DATA, 'plate%02d.npz' % i))]
        me = [sys.executable, os.path.abspath(__file__)]
        jobs = [subprocess.Popen(me + ['plates', ','.join(map(str, todo[k::4]))]) for k in range(4) if todo[k::4]]
        if any([p.wait() for p in jobs]):
            sys.exit('a background failed to draw')
        clean = os.path.join(DATA, 'clean.mp4')
        subprocess.run(me + ['animatic', clean], check=True)
        subprocess.run(me + ['captioned', clean, a[1]], check=True)
