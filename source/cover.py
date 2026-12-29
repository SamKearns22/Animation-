#!/usr/bin/env python3
"""cover: the clipping check fed by default (could-not-test, Sam's pick 1, 22 Nov). 3 of the last 4 films gave the
clipping check nothing to look at, so it printed COULD NOT TEST and Andy's, Pat's and Milburn's hands went through
their name cards unseen. Now the drawing itself is recorded: every piece the places painter paints is its own layer at
its own depth (the painter knows it), and every person drawn by the people kit (views.person) is split into body,
each arm and head, the arms at their REAL depth from the pose (shoulder, elbow, wrist), never a fixed reach guess.
Who is in front is then read from the real frame, so whatever order a film composites in, what Sam sees is judged.

MAP
  recording 60     REC: the frame being recorded; view(v) (the places view the painter is on), piece(img, p) (one
                   painted piece), person(img, who, depth) (a film's own person drawn at a known depth), the views tap
  analyse 200      faults(records, frame): a further thing drawn over a nearer one where they overlap on screen;
                   flat things (papers, folders, coasters, a table top) under anything resting on or above them allowed
  clipcheck 290    cover_faults(film, times): picture(t) recorded at each time; the faults, and what it could not see
                   (people drawn with no depth: COULD NOT TEST for that shot)
  nearest          with cover.nearest(img): (every new film's picture(t); satire_template) whatever is nearer the lens shows, dot by dot,
                   whatever order things are drawn in: cover.thing, cover.person, blocks_people.draw and sets.draw_parts all lay by distance
  flat people      flat_person(): blocks_people.draw hands over each part of a flat 2D person with its own distance (flatsolid.py)

A film with no places views gives its people's depth with `with cover.person(img, who, depth): draw...` and its own
set pieces with `with cover.thing(img, name, near, far, flat=False, bottom=None): draw...` (satire_template does).

    python3 source/cover.py FILM T [T ...]     the faults at those times, and the layers it saw
"""
import contextlib
import importlib
import os
import sys

import numpy as np
from PIL import Image, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

LENS = 1500.0           # px: the places kit's usual lens, for depth read from drawn size when no view is painted
ORDER_TOL = 0.05        # m: depths closer than this are side by side (clipcheck's ORDER_TOL)
REACH = 0.4              # m: a person's limbs reach this far in front of their recorded depth (a seat's edge
#                          under the knees is no fault; an angled piece only counts when nearer than that)
MIN_PX = 60             # px at 1080 x 1920: a further thing showing over a nearer one by fewer is noise (edges)
FLAT = {'papers', 'coaster', 'folder', 'table top', 'rug', 'mat', 'floor'}   # lie on a surface (plus any kind with `near`)
REST = 0.15             # m: how far below a surface a hand resting on it reaches on screen (a cartoon hand is big)
TORSO = 0.12            # m: a body's half depth
HAND = 0.045            # m: a hand's radius (clipcheck's hand sphere)
HELD_REACH = 0.12       # m: a flat held prop (a pistol, a paper) with no depth of its own reaches this far round its fist
TEXT_KINDS = ('name card', 'sign board', 'notice', 'can')    # pieces with words on them (the readable check)


# ---------------------------------------------------------------------------------------------- recording
class _Rec:
    def __init__(self, mode='cover'):
        self.mode = mode              # 'cover' (everything) or 'read' (only things with words, cheap)
        self.view = None              # the places view last painted this frame (its camera and its people's depths)
        self.items = []
        self.depths = {}              # who -> depth from the lens, given by the film (person())
        self.blind = set()            # people drawn with no depth known
        self.sized = set()            # people whose depth was read from their drawn size (no places view lists them)
        self.drawn = []               # every person drawn: who, screen box, scale, yaw, depth, view (kitinputs' survey)
        self.person = None            # the person being drawn (the views tap's state)


REC = [None]
OPEN = [0]          # records open now (a piece, a thing, a person): sets.draw_parts records its own parts only at 0
AUTO = 'unnamed piece'   # Right first time (Sam, 4 Dec: the bin the check could not see): a new film's own set
#                          piece drawn by sets.draw_parts with no cover_name is named here as COULD NOT TEST


def new_film(r=None):
    """Is a film being recorded (every film is a new one: one kit route, 20 Dec)?"""
    r = r or REC[0]
    return bool(getattr(r, 'film', None))


def recording():
    return REC[0] is not None


_FINISHED = []


def finished_before(film):
    """A film finished before the complex-move fixes (17 Dec; source/data/finished-before-1217.json, never added
    to): its checks keep their old measures. Every other film is strict: an unrecorded held prop and a depth guessed
    from drawn size on a film with 3D marks are COULD NOT TEST (complex-move fault 2)."""
    if not _FINISHED:
        import json
        d = json.load(open(os.path.join(HERE, 'data', 'finished-before-1217.json')))
        _FINISHED.append({n.replace('_', '-') for n in d['films'] + d['modules']})
    name = film if isinstance(film, str) else getattr(film, 'FILM', None) or getattr(film, '__name__', '')
    return str(name).replace('_', '-') in _FINISHED[0]


def at(who, depth):
    """The one-line way to give a person's TRUE distance from the lens (metres) for this frame, before drawing them
    (complex-move fault 2: Trump's depth read from his drawn size was 4.2 m, truly 6.4 m, so every 'desk over trump'
    line was a real blind spot called a false alarm). A film with 3D marks gives it for everyone not in a places view."""
    r = REC[0]
    if r is not None:
        r.depths[who] = float(depth)


def held_depth(draw, near, far=None):
    """Marks a held prop's draw function with its depth from the lens (metres), so the picture check records it as
    drawn (held3d.hold does this itself from the prop's points)."""
    draw.depth = (float(near), float(near if far is None else far))
    return draw


def begin(mode='cover'):
    if REC[0] is not None and getattr(REC[0], 'watch', False):
        import placed
        placed.stop()                         # a begin with no end before it: its watch is closed here
    REC[0] = _Rec(mode)
    import placed                             # the 3D-set tools' placings read as they draw (placed.py: a person's
    placed.start()                            # true floor point and camera, no film list needed)
    REC[0].watch = True
    import views
    views.TAP[0] = _tap if mode in ('cover', 'survey') else None
    if mode == 'cover' and _ORIG_ARM[0] is None:
        _ORIG_ARM[0] = views.arm
        views.arm = _arm
    return REC[0]


def end():
    r = REC[0]
    REC[0] = None
    if r is not None and getattr(r, 'watch', False):
        import placed
        placed.stop()
        r.watch = False
    try:
        import views
        views.TAP[0] = None
        if _ORIG_ARM[0] is not None:
            views.arm = _ORIG_ARM[0]
            _ORIG_ARM[0] = None
    except ImportError:
        pass
    return r


def view(v, cam=None):
    if REC[0] is not None:
        REC[0].view = v


def _diff(before, img):
    """(box, mask, pixels) of what changed between two images of one size; None if nothing did."""
    d = ImageChops.difference(img, before)
    bbs = [b.getbbox() for b in d.split()]
    bbs = [b for b in bbs if b]
    if not bbs:
        return None
    bb = (min(b[0] for b in bbs), min(b[1] for b in bbs), max(b[2] for b in bbs), max(b[3] for b in bbs))
    m = np.asarray(d.crop(bb)).max(-1) > 8
    if not m.any():
        return None
    return bb, m, np.asarray(img.crop(bb).convert('RGBA')).copy()


THROUGH = [False]           # set while people seen THROUGH an opening are drawn (places_site._beyond)


@contextlib.contextmanager
def through():
    """Whoever is drawn inside is seen through an opening (a doorway) and clipped to it by the painter: the wall and
    the opening's own frame are never a fault against them (Open Wounds chat 37: the corridor guests' false 'drawn
    over the panelling' lines buried the real ones, Sam's note 23.4); they are still judged against each other and
    against anyone drawn in the room."""
    was = THROUGH[0]
    THROUGH[0] = True
    try:
        yield
    finally:
        THROUGH[0] = was


def repaint_since(n, img, before):
    """Everything recorded since mark() n was then tinted on `img` (a night, a light over the whole layer; `before`: the
    same layer just before): carry the tint over to each record's own colours, so the check compares like with like
    (patriots5 chat 17: Danny's skin under the night matched the Patriot's untinted sleeve, and his arm hidden behind
    Danny's head was judged drawn over it). The tint is read per pixel as after / before (a difference where dark), so
    two overlapping things keep their own colours."""
    r = REC[0]
    if r is None:
        return
    a = np.asarray(img.convert('RGBA'))[..., :3].astype(np.float32)
    b = np.asarray(before.convert('RGBA'))[..., :3].astype(np.float32)
    for it in r.items[n:]:
        if it.get('size') != img.size:
            continue
        x0, y0, x1, y1 = it['box']
        A, Bf = a[y0:y1, x0:x1], b[y0:y1, x0:x1]
        old = it['px'][..., :3].astype(np.float32)
        ratio = np.clip(A / np.maximum(Bf, 1.0), 0.0, 2.0)
        new = np.where(Bf >= 12, old * ratio, old + (A - Bf))
        px = it['px'].copy()
        m = it['mask']
        px[..., :3][m] = np.clip(new, 0, 255).astype(np.uint8)[m]
        it['px'] = px


@contextlib.contextmanager
def unseen():
    """Whatever is drawn inside never reaches the picture (a scratch layer: a shadow's shape, a measuring pass), so it
    is not recorded (patriots5 chat 17: the Patriot drawn again for his moonlight shadow was judged as drawn over Danny's
    head; Coplifting chat 6: the acting kit's hidden figure that sizes a head move, counted as a person drawn over the
    cast). The views tap is paused too, and HIDDEN tells the hand check (Dumbsday animatic chat 2: the measuring figure
    of each nod was probed 27 times and read as hands over the whole line-up). This was two functions of one name; the
    second hid the first, so the tap was never paused."""
    import views
    was, tap = REC[0], views.TAP[0]
    REC[0], views.TAP[0] = None, None
    HIDDEN[0] += 1
    try:
        yield
    finally:
        REC[0], views.TAP[0] = was, tap
        HIDDEN[0] -= 1


HIDDEN = [0]                                  # inside unseen(): a drawing that never reaches the picture


def mark():
    """How many things are recorded so far (pass to clip_since after drawing through an opening)."""
    return len(REC[0].items) if REC[0] is not None else 0


def clip_since(n, mask):
    """Everything recorded since mark() n was later cut to `mask` (an L image or array the picture's size, 255 kept) by
    the painter: cut the record the same way, so the check judges what is really on screen (patriots5 chat 17: the
    Patriot's arm, clipped to the cell window, was judged as drawn over the room and Danny's head)."""
    r = REC[0]
    if r is None:
        return
    M = np.asarray(mask) > 127
    keep = []
    for it in r.items[n:]:
        x0, y0, x1, y1 = it['box']
        m = it['mask'] & M[y0:y1, x0:x1]
        if m.any():
            keep.append(dict(it, mask=m))
    r.items[n:] = keep


def place_since(n0, n1, deg, center, off, frame_size, out_size=None, deeper=0.0):
    """Things recorded (n0 to n1) on a sheet of their own that the painter then turned by deg about center and placed
    at off on the picture (the shoulder tower's men): turn and place the record the same way (patriots5 chat 17: the
    tower's men were judged on their own sheets, every box in the wrong place)."""
    r = REC[0]
    if r is None:
        return
    keep = []
    for it in r.items[n0:n1]:
        W, H = it['size']
        x0, y0, x1, y1 = it['box']
        m = Image.new('L', (W, H), 0)
        m.paste(Image.fromarray((it['mask'] * 255).astype(np.uint8)), (x0, y0))
        px = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        px.paste(Image.fromarray(it['px'].astype(np.uint8)), (x0, y0))
        m = m.rotate(deg, resample=Image.NEAREST, center=center)
        px = px.rotate(deg, resample=Image.NEAREST, center=center)
        world = Image.new('L', frame_size, 0)
        world.paste(m, off)
        wp = Image.new('RGBA', frame_size, (0, 0, 0, 0))
        wp.paste(px, off)
        if out_size is not None and out_size != frame_size:     # drawn large, then shrunk onto the picture
            world, wp = world.resize(out_size, Image.BILINEAR), wp.resize(out_size, Image.BILINEAR)
        bb = world.getbbox()
        if bb is None:
            continue
        keep.append(dict(it, box=bb, mask=np.asarray(world.crop(bb)) > 127, px=np.asarray(wp.crop(bb)).copy(),
                         rng=(it['rng'][0] + deeper, it['rng'][1] + deeper),   # deeper: m further than drawn (a far row)
                         k=1080.0 / (out_size or frame_size)[0], size=out_size or frame_size))
    r.items[n0:n1] = keep


def _add(img, rec, **kw):
    if rec is None:
        return
    kw.setdefault('through', THROUGH[0])
    bb, m, px = rec
    k = 1080.0 / img.size[0]                       # supersampled pictures: boxes kept at 1080 x 1920
    r = REC[0]
    r.seq = getattr(r, 'seq', 0) + 1               # the paint order (Coplifting chat 12: who was painted first)
    r.items.append(dict(kw, box=bb, mask=m, px=px, k=k, size=img.size, seq=(r.seq, r.seq)))


@contextlib.contextmanager
def piece(img, p):
    """One places piece painted onto img (places.painter calls this). A kind marked `laid` lays every dot by its own distance (the House of Commons): as one box round everybody it was nearer than all of them."""
    r = REC[0]
    if r is not None and r.mode == 'cover' and getattr(p, 'kind', {}).get('overall'):      # a light, a night or a wash over the whole picture is no thing anybody can stand behind: what is
        before = img.copy()                                                              # recorded so far takes its colours (25 Dec: a screen's light "passed through" a hand, and nobody in that dark room was really checked)
        OPEN[0] += 1
        try:
            yield
        finally:
            OPEN[0] -= 1
        repaint_since(0, img, before)
        return
    raw = p.it['raw']
    text = str(p.args.get('text') or '').strip()
    if r is None or p.d0 is None or p.kind.get('laid') or (r.mode in ('read', 'survey') and not (text and p.it['kind'] in TEXT_KINDS)):
        yield
        return
    before = img.copy()
    OPEN[0] += 1
    try:
        yield
    finally:
        OPEN[0] -= 1
    near = float(raw['near']) if 'near' in raw else p.d0
    flat = p.it['kind'] in FLAT or 'near' in raw
    box3 = None
    if getattr(p, 'turned', False) and p.d0 is not None:   # Patriot 5, 28 Nov (Sam: "Why is the prison on stilts"):
        d1 = p.d1 if p.d1 is not None else p.d0             # an angled camera's long wall spans every depth, so its
        if p.it['kind'] == 'grated window':                 # range never ordered it; keep the box and the lens instead
            d1 = p.d0 + float(p.args.get('deep', 0.45))
        cm = (r.view or {}).get('camera', {})
        box3 = dict(box=(p.x0, p.x1, p.z0, p.z1, min(p.d0, d1), max(p.d0, d1)), at=p.cam_at, f=p._f, r=p._r,
                    L=float(cm.get('lens', 1500.0)), hz=float(cm.get('horizon', 960.0)), c=540.0,
                    opening=p.it['kind'] in OPENINGS)
    rng = (min(near, p.d0), max(near, p.d1))
    if box3 is not None:                                    # chat 17: the lens's depths of its corners (a long wall
        try:                                                # seen side-on runs from near to far, never one depth)
            ds = [p.cam_d(x, d) for x in (p.x0, p.x1) for d in box3['box'][4:]]
            if p.cam_at[:2] != (0.0, 0.0) and max(ds) > 0.05:  # Coplifting chat 5: a lens moved onto the plan (at X D):
                rng = (max(0.05, min(ds)), max(ds))              # plan depths are not distances from it (the shop's
            else:                                                # wall slats read "1.00 m away" from camera B, 6 m off)
                rng = (min(min(ds), rng[0]), max(max(ds), rng[1]))   # (never narrower than the plan's own range)
        except Exception:
            pass
    _add(img, _diff(before, img), name=p.it.get('name') or p.it['kind'], owner=p.it.get('name') or p.it['kind'],
         rng=rng, flat=flat, surface=p.z1 if flat else None, bottom=p.z0,
         on=raw.get('on'), text=text, kind=p.it['kind'], box3=box3)


PAGE = [None]                  # the picture nearest() is open on: scratch layers of its size are none of its business
NEAR_TOL = 0.01                # m: nearest(): something no more than this behind what shows is laid over it (it touches)


@contextlib.contextmanager
def nearest(img):
    """Clipping job, 24 Dec (Sam: "traditionally it's our most common problem"): inside this, the picture keeps a distance for every dot,
    so nothing further away can be painted over something nearer. sets.ZBUF holds, for each dot, the FURTHEST the thing showing there can be:
    a new thing gives way only where it is plainly behind; where the two overlap in depth the film's own order stands."""
    import sets
    if REC[0] is not None:
        REC[0].nearest = True
    was, sets.ZBUF[0] = sets.ZBUF[0], np.full((img.size[1], img.size[0]), np.inf, np.float32)
    was_page, PAGE[0] = PAGE[0], img
    was_shown, SHOWN[0] = SHOWN[0], []
    try:
        yield img
    finally:
        sets.ZBUF[0], PAGE[0], SHOWN[0] = was, was_page, was_shown


SHOWN = [None]                 # inside nearest(): [(name, metres, box, his own distances where he shows)], everybody drawn so far
TOUCH = [()]                   # whom the person being drawn has a hand on (or who has one on him): those two are laid dot by dot


def shown(name, d, bx, z, win):
    if SHOWN[0] is not None:
        SHOWN[0].append((name, d, bx, np.where(win, z, np.nan)))


def apart(name, d, bx, z, there, win):
    """Two people who do not touch go one in front of the other, whole, like cut-outs: by distance alone, somebody's swinging arm went into the chest of whoever he passed (rules into tools, 24 Dec)."""
    for who, e, b, q in SHOWN[0] or ():
        x0, y0, x1, y1 = max(b[0], bx[0]), max(b[1], bx[1]), min(b[2], bx[2]), min(b[3], bx[3])
        if who == name or who in TOUCH[0] or x1 <= x0 or y1 <= y0:
            continue
        me = np.s_[y0 - bx[1]:y1 - bx[1], x0 - bx[0]:x1 - bx[0]]
        his = z[me] == q[y0 - b[1]:y1 - b[1], x0 - b[0]:x1 - b[0]]
        win[me] = np.where(his, there[me] & (d <= e + 1e-6), win[me])
    return win


def depths_of(img):
    """The open picture's distance for every dot, or None (nearest() is not open, or this is a scratch layer)."""
    return sys.modules['sets'].ZBUF[0] if PAGE[0] is img else None


def _give_way(img, before, near, far):
    """What was just painted, put back where something plainly nearer was showing."""
    zb = depths_of(img)
    if zb is None:
        return
    import cv2
    df = ImageChops.difference(img.convert('RGB'), before.convert('RGB'))
    bb = df.getbbox()
    if bb is None:
        return
    ch = cv2.inRange(np.asarray(df.crop(bb)), (0, 0, 0), (0, 0, 0)) == 0
    z = zb[bb[1]:bb[3], bb[0]:bb[2]]
    lose = ch & (near > z + NEAR_TOL)
    if lose.any():
        a, b = np.asarray(img.crop(bb)).copy(), np.asarray(before.crop(bb))
        a[lose] = b[lose]
        img.paste(Image.fromarray(a, img.mode), bb[:2])
    z[ch & ~lose] = far


@contextlib.contextmanager
def thing(img, name, near, far=None, flat=False, bottom=None, surface=None, text='', laid=False):
    """A film's own set piece drawn by hand, at its depth (metres from the lens). laid: it lays its own dots by distance (sets.draw_parts)."""
    r = REC[0]
    if r is None or (r.mode in ('read', 'survey') and not text):
        if laid or depths_of(img) is None:
            yield
            return
        before = img.copy()
        yield
        _give_way(img, before, near, near if far is None else far)
        return
    before = img.copy()
    OPEN[0] += 1
    try:
        yield
    finally:
        OPEN[0] -= 1
    far = near if far is None else far
    _add(img, _diff(before, img), name=name, owner=name, rng=(near, far), flat=flat, surface=surface, bottom=bottom,
         on=None, text=text, kind='thing')
    if not laid:
        _give_way(img, before, near, far)


@contextlib.contextmanager
def person(img, who, depth, flat_person=True, touch=()):
    """A film's own person at `depth` m from the lens. Drawn by the people kit (views.person), the arms are split off
    at their real depth; drawn any other way (body.person), the whole person is one layer at that depth."""
    import fixtrace
    was_who, fixtrace.WHO[0] = fixtrace.WHO[0], who   # fixcheck.py: whose head each traced beard is
    was_now, NOW[0] = NOW[0], (who, float(depth))     # blocks_people.draw: who this is and how far, recording or not
    was_touch, TOUCH[0] = TOUCH[0], tuple(touch)
    try:
        yield from _person(img, who, depth, flat_person)
    finally:
        fixtrace.WHO[0], NOW[0], TOUCH[0] = was_who, was_now, was_touch


def _person(img, who, depth, flat_person):
    r = REC[0]
    if r is None or r.mode != 'cover':
        if r is not None:
            r.depths[who] = depth
        if r is not None or depths_of(img) is None:
            yield
            return
        before, was, ASIDE[0] = img.copy(), ASIDE[0], []
        try:
            yield
            if ASIDE[0]:
                _side_lay(img, before, depth, ASIDE[0])
        finally:
            ASIDE[0] = was
        return
    r.depths[who] = depth
    before = img.copy()
    n = len(r.items)
    old = getattr(r, 'alias', None)
    side, was_side = [], ASIDE[0]
    ASIDE[0] = side
    r.alias = who                                  # the people kit's tap records them under this name (Open Wounds
    OPEN[0] += 1
    try:                                           # chat 37: four guests shared the crowd name 'guest' and were
        yield                                      # merged into one, so guest against guest was never judged)
    finally:
        OPEN[0] -= 1
        r.alias, ASIDE[0] = old, was_side
    if side:                                       # a flat person drawn by the film's own route: each part at its own distance all the same
        _side_record(img, before, who, depth, side)
    if len(r.items) == n:                          # nothing tapped: drawn whole (not the people kit)
        _add(img, _diff(before, img), name=f'{who}', owner=who, rng=(depth - TORSO, depth + TORSO), flat=False,
             surface=None, bottom=None, on=None, text='', kind='person')


NOW = [None]                   # (who, metres from the lens): the cover.person being drawn


def flat_depth(who, X, Y):
    """(name, metres from the lens or None) for a flat person whose feet are at (X, Y) in 1080 x 1920 dots: the cover.person round them, cover.at,
    the places view's list, or the floor point a 3D set's camera put them on (placed.py). Never guessed from their size."""
    if NOW[0] is not None:
        return NOW[0]
    r = REC[0]
    if r is None:
        return who, None
    if who in r.depths:
        return who, float(r.depths[who])
    if r.view is not None and who in r.view.get('people', {}):
        return who, float(r.view['people'][who])
    import placed
    m = placed.match(X, Y)
    return who, (placed.chest_distance(*m) if m is not None else None)


def flat_person(img, who, d, G, lab, names, px, box, X, Y, ppm):
    """One flat 2D person (blocks_people.draw), a layer for each part at its own distance. lab: which part each dot of box shows; X, Y: where between
    their feet is, ppm: dots to a metre (both at 1080 x 1920). No distance: named, COULD NOT TEST, never passed in silence."""
    r = REC[0]
    if r is None or r.mode != 'cover':
        return
    r.drawn.append(dict(who=who, d=d, est=False, s=None, yaw=None, x=X, y=Y, view=r.view['name'] if r.view is not None else None,
                        box=None, k=1080.0 / img.size[0], seated=G.get('sat', 0) > .5))
    r.flat = True
    if d is None:
        r.blind.add(who)
        return
    import flatsolid
    R = flatsolid.bands(G, d)
    for i, nm in enumerate(names, 1):
        m = lab == i
        if m.any():
            _add(img, (box, m, px), name=f'{who} {nm}', owner=who, rng=R.get(nm, R['body']), flat=False, surface=None, bottom=None,
                 on=None, text='', kind='person')


def _tap(stage, img, **kw):
    """views.person's tap: start, mid (the body drawn so far), head/head_end. Each arm is recorded by _arm (drawn
    alone on a clear layer as well), wherever views.person draws it (behind the body, in the lap, over the desk)."""
    r = REC[0]
    if r is None:
        return
    if stage == 'start':
        sp = kw['sp']
        who = getattr(r, 'alias', None) or sp.get('cast') or sp.get('who') or sp.get('name') or 'someone'   # cast: a person drawn from another's description (patriots5 chat 17: seven crew men all recorded as 'patriot')
        d = None
        if who in r.depths:
            d = r.depths[who]
        elif r.view is not None and who in r.view.get('people', {}):
            d = float(r.view['people'][who])
        mu = float(sp['height']) * 0.84 / 928.0 if sp.get('height') else None
        if mu is None:
            import views as V
            mu = V.M_PER_UNIT
        est = False
        import placed
        if d is None and kw.get('s') and placed.new_film(getattr(r, 'film', None)):   # a 3D set's tool put them on
            m = placed.match(*placed.soles(kw))   # a floor point: their true distance from that camera (placed.py;
            if m is not None:                     # Vetoed's Trump read 3.8 m by size, truly 6.4 m; finished films keep
                #                                   their old reading)
                d = placed.chest_distance(*m)
        if d is None and kw.get('s'):          # named-lines change 3: no places view lists them, so their depth is
            lens = float(r.view['camera']['lens']) if r.view is not None else LENS   # read from their drawn size (a
            d, est = lens * mu / float(kw['s']), True          # level camera: pixels per metre = lens / depth)
            r.sized.add(who)
            if getattr(r, 'strict', False) and getattr(r, 'marks3d', False):   # complex-move fault 2: a film with
                r.blind.add(f'{who} (distance guessed from drawn size)')        # 3D marks knows the true distance
        r.person = dict(who=who, d=d, mu=mu, depth=kw['depth'], snap=img.copy(), snap0=img.copy(), arms=[], body=None)
        r.drawn.append(dict(who=who, d=d, est=est, s=kw.get('s'), yaw=kw.get('yaw'), x=kw.get('x'), y=kw.get('y'),
                            view=r.view['name'] if r.view is not None else None, box=None, k=1080.0 / img.size[0],
                            seated=bool(sp.get('seated'))))
        if d is None:
            r.blind.add(who)
        return
    P = r.person
    if stage in ('prop', 'prop_end'):
        _held(r, stage, img, kw)
        return
    if stage == 'head_end' and P is not None and r.drawn and r.drawn[-1]['who'] == P['who']:
        bb = ImageChops.difference(img.convert('RGB'), P['snap0'].convert('RGB')).getbbox()   # (RGBA: alpha only)
        k = r.drawn[-1]['k']
        r.drawn[-1]['box'] = tuple(int(v * k) for v in bb) if bb else None
    if r.mode == 'survey':
        if stage == 'head_end':
            r.person = None
        return
    if P is None or P['d'] is None:
        return
    who, d = P['who'], P['d']
    if stage == 'mid' and P['body'] is None:
        P['body'] = _diff(P['snap'], img)
    elif stage == 'head':
        P['snap'] = img.copy()
        P['face'] = kw.get('face')               # the face's settings (views_d.face_settings): actcheck reads them
    elif stage == 'head_end':
        if P['body'] is not None:              # the body, less whatever an arm painted (an arm drawn behind it)
            bb, m, px = P['body']
            m = m.copy()
            for abb, am in P['arms']:
                x0, y0 = max(bb[0], abb[0]), max(bb[1], abb[1])
                x1, y1 = min(bb[2], abb[2]), min(bb[3], abb[3])
                if x1 > x0 and y1 > y0:
                    m[y0 - bb[1]:y1 - bb[1], x0 - bb[0]:x1 - bb[0]] &= ~am[y0 - abb[1]:y1 - abb[1], x0 - abb[0]:x1 - abb[0]]
            _add(img, (bb, m, px), name=f'{who} body', owner=who, rng=(d - TORSO, d + TORSO), flat=False,
                 surface=None, bottom=None, on=None, text='', kind='person')
        _add(img, _diff(P['snap'], img), name=f'{who} head', owner=who, rng=(d - 0.1, d + 0.1), flat=False,
             surface=None, bottom=None, on=None, text='', kind='person', face=P.get('face'))
        r.person = None


def _held(r, stage, img, kw):
    """A held prop (views_d draws it between his arms and his head): recorded at its own depth (draw.depth, which
    held3d.hold sets from its points), or by a cover.thing inside its draw; on a strict film a flat prop in his hands
    at his gripping wrists' real depth (the pose's, as his arms are), HELD_REACH round them. Otherwise, on a strict
    film, COULD NOT TEST (complex-move fault 2: the axe was drawn by the film's own function, never recorded)."""
    P = r.person
    if r.mode != 'cover' or P is None:
        return
    if stage == 'prop':
        P['prop_snap'], P['prop_n'] = img.copy(), len(r.items)
        return
    draw, snap = kw.get('draw'), P.pop('prop_snap', None)
    n = P.pop('prop_n', len(r.items))
    if snap is None:
        return
    dep = getattr(draw, 'depth', None)
    name = getattr(draw, 'cover_name', None) or getattr(draw, '__name__', 'prop')
    if dep is not None:                           # its own owner: judged against him like anything else (his head
        _add(img, _diff(snap, img), name=f'{P["who"]} held {name}', owner=f'{P["who"]} held {name}',   # over it)
             rng=tuple(dep), flat=False, surface=None, bottom=None, on=None, text='', kind='thing')
    elif len(r.items) > n:
        return                                    # the prop recorded itself (cover.thing in its draw)
    elif getattr(r, 'strict', False) and kw.get('grip') and P.get('d') is not None and P.get('depth'):
        ds = [P['d'] - P['depth']['wr' + sd] * P['mu'] for sd in kw['grip'] if 'wr' + sd in P['depth']]
        if ds:                                    # a flat prop in his hands: at his gripping hands' real depth (the
            _add(img, _diff(snap, img), name=f'{P["who"]} held {name}',      # pose's wrists), a hand's size round it
                 owner=f'{P["who"]} held {name}', rng=(min(ds) - HELD_REACH, max(ds) + HELD_REACH), flat=False,
                 surface=None, bottom=None, on=None, text='', kind='thing')
    elif getattr(r, 'strict', False) and getattr(draw, 'held', False):
        r.blind.add(f'{P["who"]}\'s held prop "{name}" (no depth: held3d.hold(points=...) or cover.held_depth)')


_ORIG_ARM = [None]


def _arm(p, j2, side, sp, *a, **k):
    """views.arm while recording: the arm drawn alone on a clear layer too, so its own pixels are known even where
    it repaints what was there; recorded at its real depth (shoulder, elbow and wrist from the pose)."""
    r = REC[0]
    P = r.person if r is not None else None
    if P is not None and P['d'] is not None:
        lay = Image.new('RGBA', p.img.size, (0, 0, 0, 0))
        try:
            _ORIG_ARM[0](type(p)(lay, p.cam), j2, side, sp, *a, **k)
            bb = lay.getbbox()
        except Exception:
            bb = None
        if bb:
            px = np.asarray(lay.crop(bb)).copy()
            m = px[..., 3] > 0
            d, mu = P['d'], P['mu']
            ds = [d - P['depth'][q + side] * mu for q in ('sh', 'el', 'wr')]
            bottom = None
            if r.view is not None:
                c = r.view['camera']           # the arm's lowest point as a height above the floor (level camera)
                ymax = bb[1] + int(np.nonzero(m.any(1))[0].max())
                bottom = c['up'] - (ymax - c['horizon']) * ds[2] / c['lens']
            if P['body'] is not None:         # patriots5 chat 18: only an arm painted after the body (over it) is cut
                P['arms'].append((bb, m))     # from it; a far arm drawn behind is covered by it (Gaz's life jacket over
                                              # his far arm was left to the arm, so Dean's orange 'showed' over it)
            _add(p.img, (bb, m, px), name=f'{P["who"]} arm{side}', owner=P['who'], rng=(min(ds) - HAND, max(ds)),
                 flat=False, surface=None, bottom=bottom, on=None, text='', kind='person')
    return _ORIG_ARM[0](p, j2, side, sp, *a, **k)


# ---------------------------------------------------------------------------------------------- analyse
def _merge(items):
    """The same thing recorded twice in a frame (a layer painted again) becomes one, its masks joined."""
    out = {}
    for it in items:
        k = it['name']
        if k not in out:
            out[k] = it
            continue
        a = out[k]
        x0, y0 = min(a['box'][0], it['box'][0]), min(a['box'][1], it['box'][1])
        x1, y1 = max(a['box'][2], it['box'][2]), max(a['box'][3], it['box'][3])
        m = np.zeros((y1 - y0, x1 - x0), bool)
        px = np.zeros((y1 - y0, x1 - x0, 4), np.uint8)
        for b in (a, it):
            bx, by = b['box'][0] - x0, b['box'][1] - y0
            sl = (slice(by, by + b['mask'].shape[0]), slice(bx, bx + b['mask'].shape[1]))
            px[sl][b['mask']] = b['px'][b['mask']]
            m[sl] |= b['mask']
        sq = [b['seq'] for b in (a, it) if b.get('seq')]
        out[k] = dict(a, box=(x0, y0, x1, y1), mask=m, px=px, on=a.get('on') or it.get('on'),            # (the arm drawn again on top is the one that says what it rests on)
                      seq=(min(q[0] for q in sq), max(q[1] for q in sq)) if sq else None)
    return list(out.values())


def painted_first(far, near):
    """Two people, the further one painted wholly before any of the nearer one: paint order alone keeps the nearer one
    on top, so a colour mismatch there is the record's own edge (an arm recorded alone on a clear layer is a pixel or
    two off the arm painted in the body), not a fault (Coplifting chat 12: officer 1's black arm, drawn last, judged
    covered by officer 2's yellow vest along its edge)."""
    if far.get('kind') != 'person' or near.get('kind') != 'person':
        return False
    fs, ns = far.get('seq'), near.get('seq')
    return bool(fs and ns and fs[1] < ns[0])


def _over(a, b, frame, others=()):
    """Pixels where b shows over a in the frame (and a over b): only pixels where their colours differ count."""
    x0, y0 = max(a['box'][0], b['box'][0]), max(a['box'][1], b['box'][1])
    x1, y1 = min(a['box'][2], b['box'][2]), min(a['box'][3], b['box'][3])
    if x1 <= x0 or y1 <= y0:
        return 0, 0

    def cut(r):
        sx, sy = x0 - r['box'][0], y0 - r['box'][1]
        return (r['mask'][sy:sy + y1 - y0, sx:sx + x1 - x0],
                r['px'][sy:sy + y1 - y0, sx:sx + x1 - x0].astype(np.int16))
    ma, pa = cut(a)
    mb, pb = cut(b)
    both = ma & mb & (pa[..., 3] > 245) & (pb[..., 3] > 245)
    if both.sum() < MIN_PX:
        return 0, 0
    f = frame[y0:y1, x0:x1, :3].astype(np.int16)
    da = np.abs(f - pa[..., :3]).max(-1)
    db = np.abs(f - pb[..., :3]).max(-1)
    differ = np.abs(pa[..., :3] - pb[..., :3]).max(-1) > 40
    b_top = both & differ & (db <= 6) & (da > 40)      # the frame shows b's own colour exactly (nothing else on top)
    a_top = both & differ & (da <= 6) & (db > 40)
    if b_top.sum() >= MIN_PX:                          # a pixel a third thing also explains (Andy's white shirt over
        for o in others:                               # the white marble) is nobody's proof
            ox0, oy0 = max(x0, o['box'][0]), max(y0, o['box'][1])
            ox1, oy1 = min(x1, o['box'][2]), min(y1, o['box'][3])
            if ox1 <= ox0 or oy1 <= oy0:
                continue
            sx, sy = ox0 - o['box'][0], oy0 - o['box'][1]
            om = o['mask'][sy:sy + oy1 - oy0, sx:sx + ox1 - ox0]
            op = o['px'][sy:sy + oy1 - oy0, sx:sx + ox1 - ox0, :3].astype(np.int16)
            same = om & (np.abs(frame[oy0:oy1, ox0:ox1, :3].astype(np.int16) - op).max(-1) <= 6)
            b_top[oy0 - y0:oy1 - y0, ox0 - x0:ox1 - x0] &= ~same
    b_top = _solid(b_top)
    if b_top.sum() >= MIN_PX and others:               # and a patch whose surround is a nearer thing's own flat paint of that same colour is that thing: laid over the same colour it changed no dot
        import cv2                                     # there, so its layer has a hole (a grey boat over a grey shadow in the sea: 25 Dec)
        num, lab = cv2.connectedComponents(b_top.astype(np.uint8))
        for c in range(1, min(num, 40)):
            m = (lab == c).astype(np.uint8)
            col = np.median(f[m > 0], 0)
            ring = (cv2.dilate(m, np.ones((19, 19), np.uint8)) > 0) & (cv2.dilate(m, np.ones((7, 7), np.uint8)) == 0) & (np.abs(f - col).max(-1) <= 6)
            if ring.sum() < 20:
                continue
            for o in others:
                if o.get('seq', (0,))[0] < max(q.get('seq', (0,))[0] for q in (a, b)):
                    continue
                ox0, oy0 = max(x0, o['box'][0]), max(y0, o['box'][1])
                ox1, oy1 = min(x1, o['box'][2]), min(y1, o['box'][3])
                if ox1 <= ox0 or oy1 <= oy0:
                    continue
                R = ring[oy0 - y0:oy1 - y0, ox0 - x0:ox1 - x0]
                om = o['mask'][oy0 - o['box'][1]:oy1 - o['box'][1], ox0 - o['box'][0]:ox1 - o['box'][0]]
                op = o['px'][oy0 - o['box'][1]:oy1 - o['box'][1], ox0 - o['box'][0]:ox1 - o['box'][0], :3].astype(np.int16)
                if (R & om & (np.abs(op - col).max(-1) <= 6)).sum() > .5 * ring.sum():
                    b_top[m > 0] = False
                    break
    # outlines and soft edges (1-2 px, the same ink on everything)
    return int(b_top.sum()), int(a_top.sum())        # prove nothing: only a patch of b's own colour counts


def _solid(m, n=2):
    """m eroded by n pixels: what is left of a mask once thin lines and edges are taken off."""
    for _ in range(n):
        e = m.copy()
        e[1:] &= m[:-1]
        e[:-1] &= m[1:]
        e[:, 1:] &= m[:, :-1]
        e[:, :-1] &= m[:, 1:]
        m = e
    return m


def _excused(near, far):
    """A flat thing lying on a surface (papers, a folder) under something resting on or above that surface: the
    camera looks down on the surface, so what sits on it covers it (Milburn's hands on his papers: no fault)."""
    if far.get('through') and near.get('kind') != 'person' and not near.get('through'):
        return True                                  # seen through a doorway: the painter clips them to it
    if near.get('through') and far.get('kind') != 'person' and not far.get('through'):
        return True                                  # the same the other way round (Coplifting chat 12: the robber
                                                     # outside, read as nearer than the shop front he is seen through)
    if near['flat'] and far.get('bottom') is not None and near.get('surface') is not None:
        return far['bottom'] >= near['surface'] - REST   # a resting hand's lowest drawn edge dips below the top
    on = lambda q: q['on'] if isinstance(q.get('on'), tuple) else (q.get('on'),) if q.get('on') else ()      # noqa: E731
    if far['name'] in on(near) or near['name'] in on(far):
        return True
    return False


ROOMS = {'ambulance', 'plan room', 'room', 'dressed room', 'street'}      # as places._ROOMS: the ready rooms were missing, and everybody in one "passed through" it (24 Dec)


def _ground(k):
    """The set's own ground, sky to feet (@kind(..., ground=True)): everything stands on it, nothing can pass through it by being nearer."""
    import places_parts as PP
    return bool(PP.KINDS.get(k, {}).get('ground'))


OPENINGS = {'grated window', 'window', 'barred window', 'street window', 'arched window', 'door', 'double doors'}
# Coplifting chat 5: glass-fronted pieces a person stands behind and shows through (the bake cases' clear sliding doors
# read as the person "drawn over" the case). Their painting order against people is set by places.turned_order's
# boxes, the same plane test as every piece, so only the see-through is excused here.
GLAZED = {'display counter', 'holding oven', 'chiller'}


def _hit(b3, X, Y):
    """How far along the lens's line through screen point (X, Y) (1080 x 1920 px) it first meets this piece's box
    (camera depth, m); None if it misses."""
    x0, x1, z0, z1, d0, d1 = b3['box']
    ax, ad, up = b3['at']
    ux, uz = (X - b3['c']) / b3['L'], -(Y - b3['hz']) / b3['L']
    o = (ax, up, ad)
    v = (b3['f'][0] + ux * b3['r'][0], uz, b3['f'][1] + ux * b3['r'][1])   # plan x, z, depth per metre of camera depth
    lo, hi = 0.05, 1e9
    for k, (a, b) in enumerate(((x0, x1), (z0, z1), (d0, d1))):
        a, b = min(a, b) - 0.005, max(a, b) + 0.005
        if abs(v[k]) < 1e-9:
            if not a <= o[k] <= b:
                return None
            continue
        t1, t2 = (a - o[k]) / v[k], (b - o[k]) / v[k]
        lo, hi = max(lo, min(t1, t2)), min(hi, max(t1, t2))
        if lo > hi:
            return None
    return lo


def _turned_faults(items):
    """Angled cameras: where a later-painted piece covers an earlier one, the lens's line through those pixels is
    followed to both pieces' boxes; the later one further away there is a fault (a drainpipe in front of a wall painted
    under it, leaving only its feet: Sam's "stilts"). An opening (a window) over its own wall is never one."""
    out = []
    t3 = [(n, it) for n, it in enumerate(items) if it.get('box3')]
    for i, (na, a) in enumerate(t3):
        for nb, b in t3[i + 1:]:
            early, late = (a, b) if na < nb else (b, a)
            if late.get('kind') in ROOMS or early.get('kind') in ROOMS or _ground(late.get('kind')) or _ground(early.get('kind')):
                continue                             # a room holds what is in it: its box is no single surface
            if late['box3']['opening'] or early['box3']['opening']:
                continue
            on = late.get('on') or ()
            if early['name'] in (on if isinstance(on, tuple) else (on,)):
                continue                             # its place says it stands on that one (`on NAME`: a street tree on the front grass of a row of homes, whose box begins at the kerb: 29 Dec)
            lb, eb = late['box3']['box'], early['box3']['box']
            if abs(lb[2] - eb[3]) < 0.01 or abs(eb[2] - lb[3]) < 0.01:
                continue                             # one rests on the other (a coping on its wall, a roof on its
                #                                      cabin): the seam where they meet is no fault
            (ex0, ey0, ex1, ey1), (lx0, ly0, lx1, ly1) = early['box'], late['box']
            x0, y0, x1, y1 = max(ex0, lx0), max(ey0, ly0), min(ex1, lx1), min(ey1, ly1)
            if x1 <= x0 or y1 <= y0:
                continue
            em = early['mask'][y0 - ey0:y1 - ey0, x0 - ex0:x1 - ex0]
            lm = late['mask'][y0 - ly0:y1 - ly0, x0 - lx0:x1 - lx0]
            ys, xs = np.nonzero(em & lm)
            if len(ys) * early['k'] ** 2 < MIN_PX:
                continue
            pick = np.linspace(0, len(ys) - 1, min(60, len(ys))).astype(int)
            bad = 0
            for q in pick:
                X, Y = (xs[q] + x0) * early['k'], (ys[q] + y0) * early['k']
                te, tl = _hit(early['box3'], X, Y), _hit(late['box3'], X, Y)
                if te is not None and tl is not None and tl > te + ORDER_TOL:
                    bad += 1
            n = int(len(ys) * bad / len(pick) * early['k'] ** 2)
            if bad > len(pick) // 2 and n >= MIN_PX:
                out.append((late, early, n))
    return out


def ND_dilate(m):
    from scipy import ndimage
    return ndimage.binary_dilation(m, iterations=6)


def _ray_over(pc, ot, frame, holes=()):
    """Pixels where `ot` (someone, at their depth range) shows over the angled piece `pc` although the lens's line
    there meets the piece nearer than them (a man drawn over the part of a side-on wall in front of him)."""
    x0, y0 = max(pc['box'][0], ot['box'][0]), max(pc['box'][1], ot['box'][1])
    x1, y1 = min(pc['box'][2], ot['box'][2]), min(pc['box'][3], ot['box'][3])
    if x1 <= x0 or y1 <= y0:
        return 0

    def cut(r):
        sx, sy = x0 - r['box'][0], y0 - r['box'][1]
        return (r['mask'][sy:sy + y1 - y0, sx:sx + x1 - x0],
                r['px'][sy:sy + y1 - y0, sx:sx + x1 - x0].astype(np.int16))
    mp, pp = cut(pc)
    mo, po = cut(ot)
    f = frame[y0:y1, x0:x1, :3].astype(np.int16)
    shows = mp & mo & (po[..., 3] > 245) & (np.abs(f - po[..., :3]).max(-1) <= 6) & \
        (np.abs(pp[..., :3] - po[..., :3]).max(-1) > 40)
    for h in holes:                                   # seen through a window or door: the wall's hole, not the wall
        hx0, hy0 = max(x0, h['box'][0]), max(y0, h['box'][1])
        hx1, hy1 = min(x1, h['box'][2]), min(y1, h['box'][3])
        if hx1 > hx0 and hy1 > hy0:
            hm = ND_dilate(h['mask'][hy0 - h['box'][1]:hy1 - h['box'][1], hx0 - h['box'][0]:hx1 - h['box'][0]])
            shows[hy0 - y0:hy1 - y0, hx0 - x0:hx1 - x0] &= ~hm
    shows = _solid(shows)                             # as _over: outlines are the same ink on everything and prove nothing (his hidden shoes and a reporter's outline: First Strike, 28 Dec)
    ys, xs = np.nonzero(shows)
    if len(ys) * pc['k'] ** 2 < MIN_PX:
        return 0
    pick = np.linspace(0, len(ys) - 1, min(60, len(ys))).astype(int)
    bad = 0
    for q in pick:
        d = _hit(pc['box3'], (xs[q] + x0) * pc['k'], (ys[q] + y0) * pc['k'])
        if d is not None and d + REACH < ot['rng'][0]:
            bad += 1
    return int(len(ys) * bad / len(pick) * pc['k'] ** 2) if bad > len(pick) // 2 else 0


PART_TOL = 0.03        # m: a part shown over another counts only where the other is nearer than this along the lens


def part_faults(parts, frame):
    """Huang-derful note 55 (the visitor chairs: a seat painted over its own back, a leg over its seat, never seen,
    because the check judged a whole piece as one layer and only one piece against another). Every part of a set
    piece (sets.draw_parts records each with its depth per pixel): where the frame shows part b's own colour but part
    a, which also covers that pixel, is nearer there along the lens, b is drawn over a. Inside one piece and between
    pieces alike. [(further, nearer, px)]."""
    out = []
    for i, a in enumerate(parts):
        for b in parts[i + 1:]:
            x0, y0 = max(a['box'][0], b['box'][0]), max(a['box'][1], b['box'][1])
            x1, y1 = min(a['box'][2], b['box'][2]), min(a['box'][3], b['box'][3])
            if x1 <= x0 or y1 <= y0:
                continue

            def cut(r):
                sx, sy = x0 - r['box'][0], y0 - r['box'][1]
                return (r['mask'][sy:sy + y1 - y0, sx:sx + x1 - x0],
                        r['px'][sy:sy + y1 - y0, sx:sx + x1 - x0, :3].astype(np.int16),
                        r['zmap'][sy:sy + y1 - y0, sx:sx + x1 - x0])
            ma, pa, za = cut(a)
            mb, pb, zb = cut(b)
            both = ma & mb
            if both.sum() < MIN_PX:
                continue
            f = frame[y0:y1, x0:x1, :3].astype(np.int16)
            differ = np.abs(pa - pb).max(-1) > 40
            shows_a = both & differ & (np.abs(f - pa).max(-1) <= 6)
            shows_b = both & differ & (np.abs(f - pb).max(-1) <= 6)
            b_wrong = shows_b & (za < zb - PART_TOL)
            a_wrong = shows_a & (zb < za - PART_TOL)
            for further, nearer, m, zn in ((b, a, b_wrong, za), (a, b, a_wrong, zb)):
                if m.sum() < MIN_PX:
                    continue
                for o in parts:                       # a pixel a third part explains (the chair's own back, the same
                    if o is a or o is b:              # wood as its leg, nearer than both) is nobody's proof
                        continue
                    ox0, oy0 = max(x0, o['box'][0]), max(y0, o['box'][1])
                    ox1, oy1 = min(x1, o['box'][2]), min(y1, o['box'][3])
                    if ox1 <= ox0 or oy1 <= oy0:
                        continue
                    sx, sy = ox0 - o['box'][0], oy0 - o['box'][1]
                    om = o['mask'][sy:sy + oy1 - oy0, sx:sx + ox1 - ox0]
                    op = o['px'][sy:sy + oy1 - oy0, sx:sx + ox1 - ox0, :3].astype(np.int16)
                    oz = o['zmap'][sy:sy + oy1 - oy0, sx:sx + ox1 - ox0]
                    sub = (slice(oy0 - y0, oy1 - y0), slice(ox0 - x0, ox1 - x0))
                    same = om & (np.abs(f[sub] - op).max(-1) <= 6) & ~(oz > zn[sub] + PART_TOL)
                    m[sub] &= ~same
                m = _solid(m)
                n = int(m.sum())
                if n >= MIN_PX:
                    out.append((further, nearer, n))
    return out


def faults(items, frame, allowed=lambda a, b: False):
    """[(further, nearer, px)]: a further thing drawn over a nearer one where they overlap on screen."""
    if frame.shape[1] != 1080 and items:
        pass
    parts = [it for it in items if it.get('kind') == 'part']
    items = [it for it in items if it.get('kind') != 'part']
    out = _turned_faults(items) + part_faults(parts, frame)
    items = _merge(items)
    holes = [o for o in items if o.get('box3') and o['box3']['opening']]
    for i, a in enumerate(items):
        for b in items[i + 1:]:
            if a['owner'] == b['owner'] or (a.get('box3') and b.get('box3')):
                continue
            if bool(a.get('box3')) != bool(b.get('box3')):      # chat 17: an angled piece against someone: its depth
                pc_, ot = (a, b) if a.get('box3') else (b, a)    # where they overlap, along the lens's line
                if ot.get('kind') == 'person' and not ot.get('through') and not (    # people in the open only
                        pc_['box3']['opening'] or pc_.get('kind') in ROOMS | GLAZED or _ground(pc_.get('kind')) or _excused(pc_, ot)
                        or allowed(pc_, ot)):
                    n = _ray_over(pc_, ot, frame, holes)
                    if n >= MIN_PX:
                        out.append((ot, pc_, n))
                        continue                             # (the depth ranges below judge the other way round)
            if a['rng'][1] + ORDER_TOL < b['rng'][0]:
                near, far = a, b
            elif b['rng'][1] + ORDER_TOL < a['rng'][0]:
                near, far = b, a
            else:
                continue                            # side by side in depth
            if _excused(near, far) or allowed(near, far) or painted_first(far, near):
                continue
            n, _ = _over(near, far, frame, [o for o in items if o is not near and o is not far])
            if n >= MIN_PX:
                out.append((far, near, n))
    return out


# ---------------------------------------------------------------------------------------------- clipcheck
class _Part:
    def __init__(self, it):
        self.owner = it['owner']
        self.part = it['name'].split(' ', 1)[1].replace(' ', '') if it['kind'] == 'person' and ' ' in it['name'] \
            else ''

    def __repr__(self):
        return f'{self.owner}.{self.part}' if self.part else self.owner


def picture_fn(film):
    for k in ('picture', 'frame_image'):
        if hasattr(film, k):
            return getattr(film, k)
    return None


def record(film, t):
    """(records, frame as an array, blind people) for film time t."""
    pic = picture_fn(film)
    r0 = begin('cover')
    r0.film = getattr(film, 'FILM', film.__name__).replace('_', '-')
    r0.strict = not finished_before(film) and not finished_before(r0.film)
    r0.marks3d = bool(getattr(film, 'MARKS', None) or getattr(film, 'CAMS', None))
    OPEN[0] = 0
    try:
        im = pic(t)
    finally:
        r = end()
    fr = np.asarray(im.convert('RGB'))
    if getattr(r, 'flat', False) and not getattr(r, 'nearest', False) and r.view is None:
        r.blind.add(NOT_NEAREST)
    return r.items, fr, r.blind


NOT_NEAREST, SIDE_DOOR = 'not laid by distance', 'side door: '


ASIDE = [None]                 # the flat people drawn by blocks_flat.person itself inside the open cover.person: [dict(S, G, lab, names)]
FITS = .70                     # a sheet's people are found in the picture when this much of what changed is them


def side_door(S, G):
    """A flat person drawn by blocks_flat.person itself (a crowd, a dance, a fight, a film's own sheet), not by blocks_people.draw (24 Dec: Dumbsday's flat
    people all came this way and both checks placed nobody). Inside a cover.person their parts are followed and found again in the picture (_found); outside
    one nobody knows how far they are, and the check says so. True: call side_done after."""
    if ASIDE[0] is not None:
        S.follow()
        return True
    if REC[0] is not None and hasattr(REC[0], 'blind'):
        REC[0].blind.add(SIDE_DOOR + str(G['who']))
    return False


def side_done(S, G):
    ASIDE[0][:] = [q for q in ASIDE[0] if q['G']['who'] != G['who'] or q['S'] is S]          # the same person drawn again (on black, then on white): once
    ASIDE[0].append(dict(S=S, G=G, lab=S.labels(), names=S.names))
    if not getattr(S, 'own', False):                               # (the rough line still needs them: blocks_flat.person)
        S.lab = None


def _found(img, before, side):
    """Where a sheet's people ended up in the picture: (box, what changed, its colours, [(G, their parts there, names, dots a metre, their own metres of a dot)]), or None.
    A sheet may be laid at its own size, trimmed at the picture's edge, or resized: the place where most of what changed is them."""
    import cv2
    got = _diff(before, img)
    if got is None or len({id(q['S']) for q in side}) != 1:
        return None
    box, m, px = got
    S, U = side[0]['S'], np.max([q['lab'] > 0 for q in side], 0)
    ys, xs = np.nonzero(U)
    if not len(ys):
        return None
    ux0, ux1, uy0, uy1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    W, H = img.size
    best = (0, None)
    for k in {1.0, (box[2] - box[0]) / (ux1 - ux0), (box[3] - box[1]) / (uy1 - uy0)}:
        V = U if k == 1 else cv2.resize(U.astype(np.uint8), None, fx=k, fy=k, interpolation=cv2.INTER_NEAREST) > 0
        for ox in {round(box[0] - ux0 * k), round(box[2] - ux1 * k)}:
            for oy in {round(box[1] - uy0 * k), round(box[3] - uy1 * k)}:
                M = np.float32([[1, 0, ox - box[0]], [0, 1, oy - box[1]]])
                q = cv2.warpAffine(V.astype(np.uint8), M, (m.shape[1], m.shape[0]), flags=cv2.INTER_NEAREST) > 0
                inside = V[max(0, -oy):max(0, H - oy), max(0, -ox):max(0, W - ox)].sum()
                hit = (q & m).sum() / max(1, m.sum() + inside - (q & m).sum())
                if hit > best[0]:
                    best = (hit, (k, ox, oy))
    if best[0] < FITS:
        return None
    k, ox, oy = best[1]
    ppm, (h, w) = S.px / S.ss, U.shape
    out = []
    for q in side:
        A = np.float32([[k, 0, ox - box[0]], [0, k, oy - box[1]]])
        lab = cv2.warpAffine(q['lab'], A, (m.shape[1], m.shape[0]), flags=cv2.INTER_NEAREST)
        lab[~m] = 0
        at = lambda xs, ys: np.stack([S.at[0] + ((xs + .5 + box[0] - ox) / k - w / 2) / ppm, S.at[1] - ((ys + .5 + box[1] - oy) / k - h / 2) / ppm], 1)
        feet = (ox + k * (w / 2 - S.at[0] * ppm), oy + k * (h / 2 + S.at[1] * ppm))
        out.append((q['G'], lab, q['names'], ppm * k, at, feet))
    return box, m, px, out


def _side_record(img, before, who, depth, side):
    got = _found(img, before, side)
    if got is None:
        for q in side:
            REC[0].blind.add(SIDE_DOOR + str(q['G']['who']))
        return
    box, m, px, P = got
    s = 1080.0 / img.size[0]
    rest = m.copy()
    for G, lab, names, ppm, at, feet in P:
        flat_person(img, who if len(P) == 1 else str(G['who']), depth, G, lab, names, px, box, feet[0] * s, feet[1] * s, ppm * s)
        rest &= lab == 0
    if rest.sum() > 400:                           # what the film drew with them (a cape of its own, sparks): theirs, at their distance
        _add(img, (box, rest, px), name=f'{who} and what they wear', owner=who, rng=(depth - TORSO, depth + TORSO), flat=False, surface=None, bottom=None, on=None, text='', kind='person')


def _side_lay(img, before, depth, side):
    """nearest(): the film's own route laid by distance too, part by part; not found again in the picture: as one shape at its depth."""
    import flatsolid
    got = _found(img, before, side)
    if got is None:
        _give_way(img, before, depth - TORSO, depth + TORSO)
        return
    box, m, px, P = got
    near, far = np.full(m.shape, depth - flatsolid.BODY, np.float32), np.full(m.shape, depth + flatsolid.BODY, np.float32)
    for G, lab, names, ppm, at, feet in P:
        n, f = flatsolid.zmap(G, lab, names, at, depth)
        near[lab > 0], far[lab > 0] = n[lab > 0], f[lab > 0]
    z = depths_of(img)[box[1]:box[3], box[0]:box[2]]
    a, b = np.asarray(img.crop(box)).copy(), np.asarray(before.crop(box))
    ch = (a != b).any(-1)
    lose = ch & (near > z + NEAR_TOL)
    if lose.any():
        a[lose] = b[lose]
        img.paste(Image.fromarray(a, img.mode), box[:2])
    z[ch & ~lose] = far[ch & ~lose]


def survey_record(film, t):
    """kitinputs' survey: who is drawn at t (screen box, scale, yaw, depth), the places view painted, and every
    piece with words on it (its box): no layers kept, so it is cheap."""
    pic = picture_fn(film)
    begin('survey')
    try:
        im = pic(t)
    finally:
        r = end()
    v = r.view
    return dict(t=t, view=(v['name'], dict(v['camera'] or {}), dict(v.get('people') or {}), v.get('place'))
                if v is not None else None, people=[{k: x for k, x in d.items()} for d in r.drawn],
                texts=[(i['name'], i['box'], i['k']) for i in r.items if i.get('text')], size=im.size, image=im)


def _one(args):
    try:
        return _one_at(args)
    except Exception:       # name the time in the error: a pool worker's failure hides it (chat 17)
        import traceback
        raise RuntimeError(f'cover check failed at t={args[1]}:\n' + traceback.format_exc())


def _one_at(args):
    film_name, t = args
    film = sys.modules.get(film_name) or importlib.import_module(film_name)
    import clipcheck as C
    items, fr, blind = record(film, t)
    al = lambda a, b: C._allowed(film, _Part(a), _Part(b), t)
    return t, [(f['name'], f['rng'], n['name'], n['rng'], px) for f, n, px in faults(items, fr, al)], \
        sorted(blind), len(items)


def _one_kept(a):
    import quickrender
    return quickrender.kept_check('clip', a, _one, lambda r: r[3] and not r[1] and not r[2])


def _checkers():
    """How many frames can be checked at once: one a processor, but no more than the memory holds (each worker of a big film grows to about 3.7 GB; a worker the machine kills for memory
    leaves the check waiting for ever: Patriots 2, 25 Dec)."""
    try:
        free = next(int(ln.split()[1]) for ln in open('/proc/meminfo') if ln.startswith('MemAvailable')) / 1e6
    except (OSError, StopIteration):
        return os.cpu_count()
    return max(1, min(os.cpu_count(), int((free - 1.) / 3.9)))


def cover_faults(film, times, pool=True):
    """(faults, untested): the clipping check on the recorded drawing; untested names the shots where people were
    drawn with no depth (or nothing at all was recorded)."""
    import clipcheck as C
    args = [(film.__name__, t) for t in times]
    if pool and len(args) > 4:
        import film_engine
        with film_engine.Helpers(_checkers()) as p:
            res = list(p.map(_one_kept, args, chunksize=2))
    else:
        res = [_one_kept(a) for a in args]
    seen, out, blind, recorded = {}, [], {}, 0
    for t, fs, bl, n in res:
        recorded += n
        shot = C._shot(film, t)
        for fn, fr_, nn, nr, px in fs:
            k = (fn, nn)
            if k not in seen:
                seen[k] = [t, shot, fr_, nr, px, 0]
            seen[k][5] += 1
            seen[k][4] = max(seen[k][4], px)
        for w in bl:
            blind.setdefault(shot, set()).add(w)
    for (fn, nn), (t, shot, fr_, nr, px, cnt) in seen.items():
        out.append(f'{t:.2f} s (shot {shot}): {fn} ({fr_[0]:.2f} m away) is drawn over {nn} ({nr[1]:.2f} m, nearer): '
                   f'passes through it on screen ({cnt} of {len(times)} frames checked, up to {px} px)')
    untested = []
    if not recorded:
        untested.append('clipcheck: COULD NOT TEST: nothing the film draws was recorded (no places views, no people '
                        'kit, no cover.person / cover.thing): give each person and set piece its depth (cover.py)')
    for shot, who in sorted(blind.items()):
        pieces = sorted(w.split(': ', 1)[1] for w in who if w.startswith(AUTO + ': '))
        who = {w for w in who if not w.startswith(AUTO + ': ')}
        if NOT_NEAREST in who:                      # 24 Dec: no opt-in (Sam, 17 Dec): a new film whose picture is not open says so
            who.discard(NOT_NEAREST)
            untested.append(f'clipcheck: shot {shot} is not laid by distance, so a further thing can be painted over a nearer one: '
                            f'open the picture with cover.nearest(img) (satire_template.picture)')
        side = sorted(w[len(SIDE_DOOR):] for w in who if w.startswith(SIDE_DOOR))
        who = {w for w in who if not w.startswith(SIDE_DOOR)}
        if side:                                    # 24 Dec: every new way of drawing used to arrive unseen
            untested.append(f'clipcheck: COULD NOT TEST (shot {shot}): {len(side)} flat people ({", ".join(side[:4])}) drawn without blocks_people.draw, so nobody checked their own arms, '
                            f'or which of their parts is in front: look at them by eye, or draw them with blocks_people.draw')
        if pieces:                                  # Right first time (Sam, 4 Dec): an object the check cannot see
            untested.append(f'clipcheck: COULD NOT TEST (shot {shot}): there are set pieces the check cannot see, '
                            f'drawn with no name by {", ".join(pieces)}: give each sets.draw_parts call a cover_name '
                            f'(and cover_flat=True for a surface things rest on)')
        if not who:
            continue
        untested.append(f'clipcheck: COULD NOT TEST (shot {shot}): {", ".join(sorted(who))} drawn with no depth (no '
                        f'places view lists them): give the true distance, one line before drawing: '
                        f'cover.at(who, metres) (or cover.person(img, who, depth)); a held prop: held3d.hold(points=) '
                        f'or cover.held_depth(draw, near, far)')
    return out, untested


# ---------------------------------------------------------------------------------------------- readable


COVERED = 0.05              # a listed thing with 5% or more of its box under a caption or the Hook Text is a fault


def set_faults(film, view, t=0.0, desc=None):
    """The cover check on a set alone (Patriot 5, 28 Nov: set stills were never checked, only a film's frames): the
    view painted while recorded; [(further, nearer, px)]. python3 source/cover.py --set FILM VIEW"""
    import body as B
    import places as PL
    D = desc or PL.load(film)
    ss, B.SS = B.SS, 1
    img = Image.new('RGBA', (1080, 1920), (0, 0, 0, 255))
    begin()
    try:
        PL.paint_with(img, D, view, B.Cam(1.0, 540, 960), t, [], layers=('back', 'mid', 'front'))
    finally:
        rec = end()
        B.SS = ss
    return faults(rec.items, np.asarray(img))


if __name__ == '__main__' and len(sys.argv) > 3 and sys.argv[1] == '--set':
    import cover as _c              # the painter records into the imported module, not this __main__ copy
    fs = _c.set_faults(sys.argv[2], sys.argv[3])
    for far, near, n in fs:
        print(f"{far['name']} drawn over {near['name']}, which is in front of it ({n} px)")
    print('cover (set): ' + (f'{len(fs)} faults' if fs else 'no faults'))
    sys.exit(0)


if __name__ == '__main__':
    film = importlib.import_module(sys.argv[1])
    for _b in ('body', 'burnham'):
        if _b in sys.modules:
            sys.modules[_b].SS = 1
    import cover as _me                           # the painters import `cover`: record through that same copy
    for t in map(float, sys.argv[2:]):
        items, fr, blind = _me.record(film, t)
        print(f'{t:.2f} s: {len(items)} layers: ' + ', '.join(f'{i["name"]} {i["rng"][0]:.2f}-{i["rng"][1]:.2f}'
                                                             for i in _merge(items)))
        if blind:
            print('  no depth:', ', '.join(sorted(blind)))
        for f, n, px in _me.faults(items, fr):
            print(f'  FAULT: {f["name"]} ({f["rng"][0]:.2f} m) drawn over {n["name"]} ({n["rng"][1]:.2f} m): {px} px')

