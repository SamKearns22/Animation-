#!/usr/bin/env python3
"""MAP  world: the solid room (Sam, 8 Dec: "I don't know how to proceed without you having a reliable ability to see what
you've produced"; "I need this tool to be useful in all animating circumstances"). The movement monitor looked at flat
pictures; this reads the drawing's OWN measurements instead, as each frame is drawn, and checks them with plain
geometry. It knows no film: every film drawn with the places kit (rooms, shops, yards) and the people kit
(views.person) is measured with no setup.

  record ........ measure(film, t): draws frame t once with the recorders on (and cover's layers, for what shows):
                    plates  every flat 3D panel any places piece draws (Piece.poly3: walls, posts, door leaves, a
                            fridge's sides, back, canopy and shelves), in the CAMERA's metres (X across, Y up, Z away);
                            glass (places_shop._tint) marked see-through; the plan room's walls added as plates
                    people  each person's solids (clipcheck.person_solids: torso, head, arms, hands, legs) placed in the
                            room from where the kit drew them: depth from where the soles meet the floor, size from that
                    items   every product picture (places_shop._card): on a shelf (its slot) or in someone's hand / bag
                            (the nearest wrist), its screen box; shelf products also as upright solids in the room
  checks ........ THROUGH     a person's part, or a product, passes into a panel or another person (by more than TOL),
                              where the viewer can see it (R18, unseen(): a touch hidden behind a body or a solid
                              panel is counted on the RAN line, not listed)
                  SEEN        a person's part shows on screen although a solid panel stands between it and the lens
                  ITEMS       a hand holds two products at once; a product in a hand is still on the shelf too
                  LOOK        a hand reaches out while the face points well away from it (EYES degrees, LOOK_FOR s)
                  LAYER       where two people's parts cross on screen, the one further from the lens is drawn over
                              the nearer one (who is in front of whom; Sam, 8 Dec: "people and objects interacting,
                              layering over each other"; moves by numbers, rule 102). One body's own parts (an arm
                              over its own face) are not seen yet: the people kit paints a person as one layer
                  OWN         flat 2D people (24 Dec; Sam: "Santa's arm clips through his clothes -- why was that not 'seen'"):
                              somebody's arm inside their own chest where it shows, or an arm that lies across their body
                              and jumps from in front of it to behind it between two pictures (flatsolid.sunk, switch)
  flat people ... blocks_people.draw hands everybody over by itself (cover.flat_person -> flatsolid.solids): drawn places, true
                  depths. No room camera (a flat set): one is worked out from their distance and size. A set piece drawn by
                  hand inside cover.thing is a solid box from its own drawing, unless it is not box-shaped: then it is named
                  every check says RAN or DID NOT RUN (and why): a check that cannot see is never a pass
  report ........ check(film, t0, t1, fps): faults as runs ("45.08-45.33 s  THROUGH  robber handR into the product
                  fridge's post by 4 cm"), and a picture per fault (the frame, the place ringed) for Claude to look at

    python3 source/world.py FILM T0 T1 [--fps 12] [--out DIR]     measure, check, report, pictures
"""
import contextlib
import importlib
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

TOL = 0.005            # m: a part passing into a panel by less is a touch: skin meeting a surface (R19: the parts are
#                        their true drawn sizes, a hand its real thickness, so 0.5 cm; 1.5 cm before, for rough sizes)
FLOOR = 0.06           # m: level panels this low are floors and ground: feet stand on them
EYES = 70.0            # degrees: a face turned further than this from a hand reaching out is not looking at it (chat 14:
#                        50 flagged his door push, a hand out at his side; taking a thing is held to EYES_TAKE)
LOOK_FOR = 0.3         # s: ... for at least this long (a glance away mid-move is fine)
REACH_FWD = 0.45       # a hand out in front of the shoulder by this share of the arm's length is reaching
EYES_TAKE = 40.0       # degrees: as a hand closes on a thing, the face points within this of it (Sam, 8 Dec: "does
#                        not change where he is looking to adapt to that item's position": that take was 75). 40, not
#                        30: a head drawn in five turns (views.snap) lands up to 22 off by itself; tipped to the thing,
#                        within 40 reads as looking at it
PHONE_W = 270          # px: a 1080-wide film as a phone shows it in the feed
PHONE_NEED = 12        # dots at phone size that must change where a thing is taken, put, appears or vanishes
PHONE_PAD = 8          # dots round the thing's own box at phone size (the monitor's 34 record px)
CHANGE = 32            # 0-255: a colour step the eye sees at phone size
SETTLE = 0.6           # s: it must still be changed this long after
HELD_M = 0.16          # m: a product this close to a wrist (on screen, at the person's depth) is in that hand
PERSON_MIN = 0.03      # m: two people passing into each other by more than this
SEEN_GAP = 0.03        # m: what stands this close in front of a part's meeting point does not hide it (R18)
NECK_R = 0.07          # m: the neck (and a bun of hair) between head and body, for what hides what (R18)
SEEN_IN_FRONT = 0.12   # m: a panel hides a part only standing this far in front of it (R18 part 2: 0.25 lost
#                        two of the robber's real ones and cleared only two of the employee's)
COLLIDE_HITS = 1       # looks round a meeting place where the thing's paint covers the limb (R18 part 2: 2, and only
#                        the limb's middle, lost the robber's arm through the fridge door, a real fault)
FAR_SIDE = 0.2         # a meeting point whose skin faces away from the lens by more than this (cosine) is
#                        on the part's own far side: the part itself hides it (R18)
SEEN_SMALL = 0.5       # a panel narrower AND shorter than this share of a part's width hides none of it (R18:
#                        a 2 x 1 cm tray lip 'standing in front of' her hand)

REC = [None]


class _World:
    def __init__(self):
        self.plates, self.people, self.items = [], {}, []
        self.cam = None            # the places view's camera dict (up, horizon, lens, centre, at, facing)
        self.view = None
        self.glass = 0
        self.card_ctx = None       # ('shelf', piece, slot) while a shelf's product is drawn
        self.person = None         # who is being drawn now (the views tap)
        self.blind = []            # people that could not be placed in the room
        self.piece = None
        self.by_id = {}            # id(poly3's result) -> its plate (a pen drawing it marks it drawn, filled or not)


# ---------------------------------------------------------------------------------------------- recording
_SIDED = ('hip', 'foot', 'knee_pole', 'sh', 'el', 'wr')


def _build_solids(r):
    """Each person's solids from what the tap kept (clipcheck.person_solids at the true sizes, truesize.py), once the
    frame is drawn."""
    import clipcheck as C
    for P in r.people.values():
        args = P.get('solids')
        if not isinstance(args, tuple):
            continue
        who, j, cx, cd, yaw, sp, unit = args
        import views as V
        if V.drawn_snap(yaw)[1]:                  # facing left the drawing is the right-facing one flipped (views.person): his
            j = {k: ((-v[0],) + tuple(v[1:]) if isinstance(v, tuple) and len(v) == 3 and k[:-1] in _SIDED else v)      # 'L' arm is
                 for k, v in j.items()}           # then the near one. Unflipped, a hand plainly in front was called behind (Patriot Christmas, 23 Dec)
        keep = C.U
        C.U = unit
        try:
            P['solids'] = C.person_solids(who, j, cx, cd, yaw, sp)
        except Exception as e:
            P['solids'] = []
            r.blind.append((f'{who} (body)', f'{type(e).__name__}: {e}'))
        finally:
            C.U = keep


def _poly3(orig):
    def poly3(self, pts, near=0.08):
        r = REC[0]
        if r is not None and len(pts) >= 3:
            try:
                q = []
                for x, z, d in pts:
                    cx, cd = self.cam_xd(x, d)
                    q.append((cx, z, cd))
                ps = sys.modules.get('places_shop')
                pl = dict(owner=self.it.get('name') or self.it['kind'], kind=self.it['kind'],
                          pts=np.array(q, float), glass=r.glass > 0, drawn=False, opaque=False,
                          hole=bool(ps is not None and getattr(ps, 'HOLE', [0])[0] > 0))
                r.plates.append(pl)
            except Exception:
                pl = None
            res = orig(self, pts, near)
            if pl is not None and res:
                pl['_res'] = res                           # kept alive: its id names it when a pen draws it
                r.by_id[id(res)] = pl
            return res
        return orig(self, pts, near)
    return poly3


def _pen_poly(orig):
    def poly(self, pts, fill, *a, **k):
        r = REC[0]
        if r is not None:
            pl = r.by_id.get(id(pts))
            if pl is not None:
                pl['drawn'] = True
                pl['opaque'] = pl['opaque'] or fill is not None
        return orig(self, pts, fill, *a, **k)
    return poly


def _tint(orig):
    def tint(*a, **k):
        r = REC[0]
        if r is not None:
            r.glass += 1
        try:
            return orig(*a, **k)
        finally:
            if r is not None:
                r.glass -= 1
    return tint


def _product(orig):
    def product(p, F, kind_, u0, u1, v0, V, z, idx, gone=()):
        r = REC[0]
        if r is None:
            return orig(p, F, kind_, u0, u1, v0, V, z, idx, gone)
        keep = r.card_ctx
        pc = F.pc
        foot = []
        for dv in (0.14, 0.0):
            x, zz, d = F.W((u0 + u1) / 2, v0 + 0.05 + dv, z)
            cx, cd = pc.cam_xd(x, d)
            foot.append((idx + (7 if dv else 0), (cx, zz, cd), (idx + 1000 if dv else idx) in gone))
        r.card_ctx = ('shelf', pc.it.get('name') or pc.it['kind'], idx, foot, kind_)
        try:
            return orig(p, F, kind_, u0, u1, v0, V, z, idx, gone)
        finally:
            r.card_ctx = keep
    return product


def _card(orig):
    def card(p, kind_, X, Y, k, idx):
        r = REC[0]
        if r is None:
            return orig(p, kind_, X, Y, k, idx)
        import body as B
        pts = []
        po = p.poly

        def rec_poly(q, *a, **kw):
            pts.extend(q)
            return po(q, *a, **kw)
        p.poly = rec_poly
        try:
            out = orig(p, kind_, X, Y, k, idx)
        finally:
            del p.poly
        if pts:
            sc = [p.cam.P(*q) for q in pts]
            xs, ys = [s[0] / B.SS for s in sc], [s[1] / B.SS for s in sc]
            box = (min(xs), min(ys), max(xs), max(ys))
            ctx = r.card_ctx
            it = dict(kind=kind_, var=idx, box=box, n=len(r.items))
            if ctx is not None and ctx[0] == 'shelf':
                it.update(where='shelf', piece=ctx[1], slot=ctx[2])
                for var, foot, _ in ctx[3]:
                    if var == idx:
                        it['foot'] = foot
            elif r.person is not None:
                it.update(where='person', who=r.person['who'])
            else:
                it.update(where='loose')
            r.items.append(it)
        return out
    return card


def _flat(orig):
    """A flat 2D person (cover.flat_person, called by blocks_people.draw) stands in the room too."""
    def flat_person(img, who, d, G, lab, names, px, box, X, Y, ppm):
        r = REC[0]
        if r is not None:
            try:
                _flat_world(r, who, d, G, X, Y, ppm)
            except Exception as e:                       # never break a drawing
                r.blind.append((who, f'{type(e).__name__}: {e}'))
        return orig(img, who, d, G, lab, names, px, box, X, Y, ppm)
    return flat_person


def _flat_world(r, who, d, G, X, Y, ppm):
    import flatsolid, placed
    if d is None:
        r.blind.append((who, 'drawn with no distance from the lens: cover.person(img, who, metres), or depth='))
        return
    m = placed.match(X, Y)
    if m is not None and (not r.cam or r.cam.get('sets_cam')):
        lc, why = placed.level(m[0])
        if lc is None:
            r.blind.append((who, why))
            return
        r.cam = lc
    if not r.cam:                                         # a set drawn flat: the camera that sees this person so big at that distance
        r.cam = dict(horizon=960.0, lens=ppm * d, centre=540.0, up=(Y - 960.0) * d / (ppm * d), made=True)
    c = r.cam
    lens, cen = float(c['lens']), float(c.get('centre', 540.0))
    if m is not None and c.get('sets_cam'):
        X3, Y3, Z3 = placed.to_level(m[0], m[1])
        unit = ppm * d / lens
    else:
        unit = ppm * d / lens
        X3, Y3, Z3 = (X - cen) * d / lens, float(c['up']) - (Y - float(c['horizon'])) * d / lens, d
    place = lambda x, y, z: (X3 + x * unit, Y3 + y * unit, Z3 - z * unit)
    yaw = {'front': 0.0, 'right': 90.0, 'left': -90.0, 'back': 180.0}[G['view']]
    r.people[who] = dict(who=who, flat=True, yaw=yaw, face=dict(head_yaw=yaw), cd=Z3, cx=X3, unit=unit, lean=0.0, slack=None,
                         wrists={sd: (X + G['hand' + sd][0] * ppm, Y - G['hand' + sd][1] * ppm) for sd in 'LR'},
                         solids=flatsolid.solids(who, G, place), sunk=flatsolid.sunk(G), switch=flatsolid.switch(G))


BOXY = 0.80            # a hand-drawn set piece is a solid box when it fills this share of the box round it on screen
DEEPEST = 1.6          # m: ... and is no deeper than this (a floor or a side wall runs through the whole room)


def _thing_boxes(r, items):
    """Set pieces a film draws by hand (cover.thing) as solid boxes: their own drawing for width and height, their distances for depth. [names left out]"""
    out, parts = [], {it['owner'] for it in items if it.get('kind') == 'part'}
    c = r.cam
    if not c or 'tilt' in c or not any(P.get('flat') for P in r.people.values()):
        return out
    for it in items:
        if it.get('kind') != 'thing' or it.get('flat') or it['owner'] in parts:
            continue
        n, f = it['rng']
        if f - n > DEEPEST or it['mask'].mean() < BOXY:
            out.append(it['name'])
            continue
        k, b = it['k'], it['box']
        dm = max((n + f) / 2, .05)
        x = [(v * k - float(c.get('centre', 540.0))) * dm / float(c['lens']) for v in (b[0], b[2])]
        y = [float(c['up']) - (v * k - float(c['horizon'])) * dm / float(c['lens']) for v in (b[3], b[1])]
        q = lambda i, j, l: (x[i], y[j], (n, f)[l])
        faces = [[q(0, 0, 0), q(1, 0, 0), q(1, 1, 0), q(0, 1, 0)]]
        if f - n > .01:
            faces += [[q(0, 0, 1), q(1, 0, 1), q(1, 1, 1), q(0, 1, 1)], [q(0, 1, 0), q(1, 1, 0), q(1, 1, 1), q(0, 1, 1)], [q(0, 0, 0), q(1, 0, 0), q(1, 0, 1), q(0, 0, 1)],
                      [q(0, 0, 0), q(0, 0, 1), q(0, 1, 1), q(0, 1, 0)], [q(1, 0, 0), q(1, 0, 1), q(1, 1, 1), q(1, 1, 0)]]
        r.plates += [dict(owner=it['name'], kind='thing', glass=False, drawn=True, opaque=True, pts=np.array(F, float)) for F in faces]
    return out


FLAT_TOL = dict(hand=0.03, forearm=0.025, arm=0.03, body=0.06, head=0.04, thigh=0.045, shin=0.04, foot=9.0)   # m: a flat person's part this deep in a thing is through it (less: it rests on it)
FLAT_PERSON = 0.06     # m: ... or in somebody else


def _flat_part(items, who, part):
    """The layers that hold a part of a flat person."""
    sd = part[-1:] if part[-1:] in ('L', 'R') else ''
    nm = f'{who} arm{sd}' if part.startswith(('arm', 'forearm', 'hand')) else f'{who} legs' if part.startswith(('thigh', 'shin', 'foot')) else f'{who} {part}'
    return [it for it in items if it.get('name') == nm]


def _meets(A, Bs, xy, rad):
    """Do the drawings of two things come together near a place of the picture (1080 x 1920)? Then the viewer sees one go through the other."""
    def disc(its):
        n = int(2 * rad) + 1
        M = np.zeros((n, n), bool)
        ys, xs = np.mgrid[:n, :n]
        for it in its:
            k, b = it['k'], it['box']
            u, v = ((xs + xy[0] - rad) / k).astype(int) - b[0], ((ys + xy[1] - rad) / k).astype(int) - b[1]
            ok = (u >= 0) & (v >= 0) & (u < it['mask'].shape[1]) & (v < it['mask'].shape[0])
            M[ok] |= it['mask'][v[ok], u[ok]]
        return M
    a, b = disc(A), disc(Bs)
    if not a.any() or not b.any():
        return False
    g = b.copy()                                          # (their paint may only meet: each dot of the picture shows one of them)
    for i in (1, 2):
        g[i:] |= b[:-i]; g[:-i] |= b[i:]; g[:, i:] |= b[:, :-i]; g[:, :-i] |= b[:, i:]
    return int((a & g).sum()) >= 12


def _flat_real(r, items, who, part, thing, pen, at):
    """A flat person's part in a thing or in somebody: deep enough, and seen."""
    other = next((w for w in r.people if thing.startswith(w + "'s ")), None)
    if other is not None:
        q = thing[len(other) + 3:]
        if pen < FLAT_PERSON or part.startswith('hand') and q.startswith('hand') or 'foot' in part + q or 'shin' in part + q:
            return False                                  # hands meet; feet stand side by side
        Bs = _flat_part(items, other, q) if r.people[other].get('flat') else [it for it in items if it.get('owner') == other]
    else:
        if pen < FLAT_TOL.get(part.rstrip('LR'), .04):
            return False
        Bs = [it for it in items if thing.startswith(str(it.get('owner'))) and it.get('kind') != 'person']
    xy = _screen(r, at)
    if xy is None:
        return False
    s = next(x for x in r.people[who]['solids'] if x.part == part)
    return _meets(_flat_part(items, who, part), Bs, xy, max(14.0, 1.6 * s.r * float(r.cam['lens']) / max(float(at[2]), .05)))


def _view(orig):
    def view(v, cam=None):
        r = REC[0]
        if r is not None and v is not None:
            r.view = v.get('name')
            r.cam = c = dict(v.get('camera') or {})
            if cam is not None and c and (cam.z, cam.cx, cam.cy) != (1.0, 540.0, 960.0):     # the film's camera has moved in or across on that view: the same lens point, a longer lens
                z = float(cam.z)                                                           # (else everybody in a close-up counted as z times life size: a hanging arm "18 cm into" the man beside it, 24 Dec)
                c.update(lens=float(c['lens']) * z, horizon=(float(c['horizon']) - cam.cy) * z + 960.0, centre=(float(c.get('centre', 540.0)) - cam.cx) * z + 540.0)
        return orig(v, cam)
    return view


def _tap(orig):
    def tap(stage, img, **kw):
        r = REC[0]
        if r is not None:
            try:
                _tap_world(r, stage, img, kw)
            except Exception as e:                       # never break a drawing: the person goes on the blind list
                if r.person is not None:
                    r.blind.append((r.person.get('who'), f'{type(e).__name__}: {e}'))
                    r.person = None
        return orig(stage, img, **kw)
    return tap


def _tap_world(r, stage, img, kw):
    import body as B
    if stage == 'start':
        import cover
        sp = kw['sp']
        rc = cover.REC[0]
        who = (getattr(rc, 'alias', None) if rc is not None else None) or sp.get('cast') or sp.get('who') \
            or sp.get('name') or 'someone'
        r.person = dict(who=who)
        j = kw.get('j')
        c = r.cam
        staged3 = None
        import placed
        if j is not None and (not c or c.get('sets_cam')) and placed.new_film(getattr(rc, 'film', None)):
            #                                                  a 3D set's tool (sets.Cam) put them on a floor point:
            #                                                  that camera, levelled, and their true place in it
            m = placed.match(*placed.soles(kw))              # (placed.py; Sam, 17 Dec: no film list needed)
            if m is not None:
                lc, why = placed.level(m[0])
                if lc is None:
                    r.blind.append((who, why))
                    r.person = None
                    return
                r.cam = c = lc
                X3, _, Z3 = placed.to_level(m[0], m[1])
                staged3 = (X3, Z3)
        if j is None or not c:
            r.blind.append((who, 'no pose or no places camera'))
            r.person = None
            return
        cam = kw['cam']
        z = getattr(cam, 'z', 1.0)
        sx = (kw['x'] - cam.cx) * z + 540.0
        s = kw['s'] * z
        sole = (kw['y'] + 928.0 * kw['s'] - cam.cy) * z + 960.0
        up, hz, lens, cen = float(c['up']), float(c['horizon']), float(c['lens']), float(c.get('centre', 540.0))
        import views as V
        by_size = lens * V.M_PER_UNIT * float(sp.get('height', 1.75)) / 1.75 / s   # depth from the drawn size
        by_feet = up * lens / (sole - hz) if sole - hz > 4.0 and not j.get('seated') and 'tilt' not in c else None
        cd = by_feet if by_feet is not None else by_size  # the soles on the floor: depth from where they meet it
        cx = (sx - cen) * cd / lens
        staged = sp.get('_plan_at') or staged3                       # R19 (Sam's Y, 9 Dec: one set of numbers): a film that hands
        if staged is not None:                            # over its staging (camera metres across, away) is read as is
            by_feet = cd if by_feet is not None else None
            cx, cd = float(staged[0]), float(staged[1])
            by_size = cd
        unit = s * cd / lens                              # metres per person unit, as drawn
        sol = (who, dict(j), cx, cd, float(kw.get('yaw') or 0.0), dict(sp), unit)   # built after the frame (R19:
        #   the true sizes draw this person once off the picture, never in the middle of drawing them)
        r.person['slack'] = None if by_feet is None else by_feet - by_size
        L = kw['L']
        wr = {}
        for sd in 'LR':
            q = kw['j2'].get('wr' + sd)
            if q is not None:
                P = L.P(*q)
                wr[sd] = (P[0] / B.SS, P[1] / B.SS)
        r.person.update(solids=sol, yaw=float(kw.get('yaw') or 0.0), cd=cd, cx=cx, unit=unit, wrists=wr,
                        lean=float(j.get('lean', 0.0)), j=j)
        r.people[who] = r.person
    elif stage == 'head' and r.person is not None:
        r.person['face'] = kw.get('face') or {}
    elif stage == 'head_end':
        r.person = None


@contextlib.contextmanager
def recording():
    """The recorders on (with cover's layers) for one drawing; yields the record."""
    import places
    import places_shop as S
    import cover
    import body as B
    saved = [(B.Pen, 'poly', B.Pen.poly), (places.Piece, 'poly3', places.Piece.poly3), (S, '_tint', S._tint), (S, '_product', S._product),
             (S, '_card', S._card), (cover, 'view', cover.view), (cover, '_tap', cover._tap), (cover, 'flat_person', cover.flat_person)]
    places.Piece.poly3 = _poly3(places.Piece.poly3)
    B.Pen.poly = _pen_poly(B.Pen.poly)
    S._tint, S._product, S._card = _tint(S._tint), _product(S._product), _card(S._card)
    cover.view, cover._tap = _view(cover.view), _tap(cover._tap)
    cover.flat_person = _flat(cover.flat_person)
    _patch_view_users(cover.view)
    import sets as _sets, placed
    _dp0 = _sets.draw_parts
    _dp1 = _draw_parts(_dp0)
    for m in list(sys.modules.values()):            # the modules that took `from sets import draw_parts` too
        if m is not None and getattr(m, 'draw_parts', None) is _dp0:
            saved.append((m, 'draw_parts', _dp0))
            m.draw_parts = _dp1
    placed.start()
    REC[0] = _World()
    try:
        yield REC[0]
    finally:
        REC[0] = None
        placed.stop()
        for obj, name, fn in saved:
            setattr(obj, name, fn)
        _patch_view_users(cover.view)


_PARTS_DEPTH = [0]


def _draw_parts(orig):
    """A 3D set's pieces (sets.draw_parts: midterminal_set's desk, chairs, credenza ...) as plates in the camera's
    level metres, named as the clipping check names them (placed.py: no film list needed)."""
    def draw_parts(img, cam, parts, p=None, cover_name=None, cover_flat=False, per_pixel=False):
        r = REC[0]
        import cover as _cv
        rc = _cv.REC[0]
        if r is not None and _PARTS_DEPTH[0] == 0:
            try:
                import placed
                if not placed.new_film(getattr(rc, 'film', None)):
                    raise StopIteration           # a finished film keeps its old reading
                lc, why = placed.level(cam)
                if lc is not None and (not r.cam or r.cam.get('sets_cam')):
                    r.cam = lc
                    owner = cover_name or 'unnamed piece'
                    for part in parts:
                        for f in part:
                            if len(f.pts) >= 3:
                                r.plates.append(dict(owner=owner, kind=owner, glass=False, drawn=True, opaque=True,
                                                     pts=np.array([placed.to_level(cam, q) for q in f.pts], float)))
            except Exception:
                pass
        _PARTS_DEPTH[0] += 1
        try:
            return orig(img, cam, parts, p, cover_name, cover_flat, per_pixel)
        finally:
            _PARTS_DEPTH[0] -= 1
    return draw_parts


def _patch_view_users(fn):
    """Modules that took `from cover import view` keep their own name: point them at fn (none do today; cheap)."""
    for m in list(sys.modules.values()):
        if m is not None and getattr(m, '__name__', '').startswith('places') and getattr(m, 'view', None) is not None \
                and getattr(getattr(m, 'view'), '__module__', '') in ('cover', __name__):
            m.view = fn


def _room_walls(r, film):
    """The plan room's walls (its `plan room:` line: x, depth and z ranges) as plates, in the camera's metres."""
    try:
        D = film._setup()['D']
        cam = D['views'][r.view]['camera']
    except Exception:
        return
    room = None
    for v in D['views'].values():
        for it in v['items']:
            if it['kind'] == 'plan room':
                room = it['raw']
    if room is None:
        return
    import places
    x0, x1 = places._range(room['x'])
    z0, z1 = places._range(room.get('z', '0 to 3'))
    d0, d1 = places._range(room['depth'])
    ax, ad = cam.get('at', (0.0, 0.0))
    fa = math.radians(cam.get('facing', 0.0))

    def C(x, z, d):
        rx, rd = x - ax, d - ad
        return (rx * math.cos(fa) - rd * math.sin(fa), z, rx * math.sin(fa) + rd * math.cos(fa))
    walls = {'left wall': [(x0, z0, d0), (x0, z0, d1), (x0, z1, d1), (x0, z1, d0)],
             'right wall': [(x1, z0, d0), (x1, z0, d1), (x1, z1, d1), (x1, z1, d0)],
             'back wall': [(x0, z0, d1), (x1, z0, d1), (x1, z1, d1), (x0, z1, d1)]}
    for nm, pts in walls.items():
        if nm.split()[0] in str(room) or True:
            r.plates.append(dict(owner=f'the room\'s {nm}', kind='wall', pts=np.array([C(*p) for p in pts]),
                                 glass=False, drawn=True, opaque=True))


def measure(film, t):
    """(record, frame RGB array, cover's layer items) for film time t."""
    import cover
    pic = cover.picture_fn(film)
    with recording() as r:
        cover.begin('cover').film = getattr(film, 'FILM', film.__name__).replace('_', '-')
        cover.OPEN[0] = 0
        try:
            im = pic(t)
        finally:
            rc = cover.end()
    _room_walls(r, film)
    _build_solids(r)
    r.unmeasured = _thing_boxes(r, rc.items)
    # a person drawn before the places view starts (a sizing or face-box pass off the picture) is not in the room:
    # only someone never placed in the room this frame is blind (chat 14: both officers were listed blind so)
    r.blind = sorted({(w, y) for w, y in r.blind if w not in r.people})
    return r, np.asarray(im.convert('RGB')), rc.items


# ---------------------------------------------------------------------------------------------- geometry
def _plane(P):
    c = P.mean(0)
    n = np.cross(P[1] - P[0], P[2] - P[0])
    if np.linalg.norm(n) < 1e-9 and len(P) > 3:
        n = np.cross(P[2] - P[0], P[3] - P[0])
    nn = np.linalg.norm(n)
    return c, (n / nn if nn > 1e-9 else None)


def _inside(P, n, q):
    """Is q (on the plane) inside the convex-or-not polygon P (crossing count in the plane's own 2D frame)."""
    a = P[1] - P[0]
    a = a / (np.linalg.norm(a) or 1.0)
    b = np.cross(n, a)
    pts = [((p - P[0]) @ a, (p - P[0]) @ b) for p in P]
    x, y = (q - P[0]) @ a, (q - P[0]) @ b
    inside = False
    for i in range(len(pts)):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % len(pts)]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / ((y2 - y1) or 1e-12) + x1:
            inside = not inside
    return inside


def _pt_seg(p, a, b):
    d = b - a
    L = d @ d
    u = 0.0 if L < 1e-12 else max(0.0, min(1.0, (p - a) @ d / L))
    return np.linalg.norm(p - (a + d * u))


def seg_poly(a, b, P, c=None, n=None):
    """The shortest distance from segment a-b to polygon P (0 when the segment passes through it)."""
    if n is None:
        c, n = _plane(P)
    if n is None:
        return 9.0
    da, db = (a - c) @ n, (b - c) @ n
    if da * db < 0:                                   # it crosses the plane: where?
        q = a + (b - a) * (da / (da - db))
        if _inside(P, n, q):
            return 0.0
    best = 9.0
    for u in np.linspace(0, 1, 7):
        p = a + (b - a) * u
        dp = (p - c) @ n
        q = p - n * dp
        if _inside(P, n, q):
            best = min(best, abs(dp))
        else:
            for i in range(len(P)):
                best = min(best, _pt_seg(p, P[i], P[(i + 1) % len(P)]))
    return best


def _bbox(P):
    return P.min(0), P.max(0)


# ---------------------------------------------------------------------------------------------- checks
def _what(pl):
    """A panel in plain words: its shape and height ("an upright 4 cm wide, 0.2-1.8 m up")."""
    P = pl['pts']
    lo, hi = P.min(0), P.max(0)
    w = max(hi[0] - lo[0], hi[2] - lo[2])
    h = hi[1] - lo[1]
    glass = ' (glass)' if pl.get('glass') or not pl.get('opaque') else ''
    if h < 0.01:
        return f"'s level panel at {lo[1]:.2f} m{glass}"
    if w < 0.12:
        return f"'s upright {w * 100:.0f} cm wide, {lo[1]:.2f}-{hi[1]:.2f} m up{glass}"
    return f"'s panel {w:.2f} m wide, {lo[1]:.2f}-{hi[1]:.2f} m up{glass}"


def _is_floor(pl):
    P = pl['pts']
    return (P[:, 1].max() - P[:, 1].min()) < 0.01 and P[:, 1].max() < FLOOR


def _near(pl, lo, hi, pad):
    a, b = pl['_bb']
    return (a <= hi + pad).all() and (b >= lo - pad).all()


def _prep(r):
    if not getattr(r, '_prepped', False):            # a panel worked out but never drawn (a mask's outline) is not there
        r.plates = [pl for pl in r.plates if pl.get('drawn') or pl.get('glass')]
        r.holes = [pl for pl in r.plates if pl.get('hole')]   # R19: an opening (places_shop.HOLE) is not a solid:
        r.plates = [pl for pl in r.plates if not pl.get('hole')]   # it cuts its own piece's panels
        r._prepped = True
    for pl in r.plates + getattr(r, 'holes', []):
        if '_bb' not in pl:
            pl['_bb'] = _bbox(pl['pts'])
            pl['_cn'] = _plane(pl['pts'])


def _in_hole(r, pl, q, near=0.02):
    """Is point q (on or by panel pl) inside an opening of pl's own piece (R19: an oven's doorway)?"""
    for h in getattr(r, 'holes', ()):
        if h['owner'] != pl['owner']:
            continue
        c, n = h['_cn']
        if n is not None and abs((q - c) @ n) < near and _inside(h['pts'], n, q - n * ((q - c) @ n)):
            return True
    return False


def through(r):
    """[(who, part, thing, how deep m)]: a person's part (or a shelf product) passing into a panel or another person."""
    _prep(r)
    out = []
    for who, P in r.people.items():
        for s in P.get('solids', []):
            lo, hi = np.minimum(s.a, s.b), np.maximum(s.a, s.b)
            best = {}
            for pl in r.plates:
                if not _near(pl, lo, hi, s.r) or _is_floor(pl):
                    continue
                c, n = pl['_cn']
                pen = s.r - seg_poly(s.a, s.b, pl['pts'], c, n)
                if pen > TOL and r.holes and _in_hole(r, pl, _meet(s, pl)):
                    continue                               # reaching in through the piece's own opening
                if pen > TOL and pen > best.get(pl['owner'], (0, None))[0]:
                    best[pl['owner']] = (pen, pl)
            for owner, (pen, pl) in best.items():
                out.append((who, s.part, owner + _what(pl), round(pen, 3), _meet(s, pl)))
    import clipcheck as C
    names = sorted(r.people)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            for sa in r.people[a].get('solids', []):
                for sb in r.people[b].get('solids', []):
                    o = C.overlap(sa, sb)
                    if o > PERSON_MIN:
                        out.append((a, sa.part, f'{b}\'s {sb.part}', round(o, 3), (sa.centre + sb.centre) / 2))
    for it in r.items:                                     # a product standing inside its own fixture
        if it.get('where') != 'shelf' or 'foot' not in it:
            continue
        cx, z, cd = it['foot']
        h = (it['box'][3] - it['box'][1]) * cd / float(r.cam['lens'])
        a, b = np.array((cx, z + 0.012, cd)), np.array((cx, z + h, cd))
        for pl in r.plates:
            if pl['owner'] != it['piece'] or not _near(pl, np.minimum(a, b), np.maximum(a, b), 0.02):
                continue
            c, n = pl['_cn']
            if n is not None and abs(n[1]) > 0.95 and abs(pl['pts'][:, 1].mean() - z) < 0.02:
                continue                                   # the shelf it stands on
            if seg_poly(a, b, pl['pts'], c, n) == 0.0:
                out.append((f"the {it['kind']}s on their shelf", "tops", pl['owner'] + _what(pl),
                            round(z + h - min(pl['pts'][:, 1].max(), max(z, pl['pts'][:, 1].min())), 3),
                            (a + b) / 2))
                break
    return out



def _meet(s, pl):
    """Where part s (a person's solid) meets panel pl, in the room (R18: the report rings it and unseen() looks
    there). A part whose middle line passes through the panel: that crossing point. Otherwise the skin point that
    presses on the panel: the nearest point of its middle line, moved its own radius towards the panel."""
    c, n = pl['_cn']
    if n is None:
        return (s.a + s.b) / 2
    a, b = s.a, s.b
    da, db = (a - c) @ n, (b - c) @ n
    if da * db < 0:
        q = a + (b - a) * (da / (da - db))
        if _inside(pl['pts'], n, q):
            return q
    best = None
    for u in (np.linspace(0, 1, 9) if not np.allclose(a, b) else (0.0,)):
        p = a + (b - a) * u
        dp = (p - c) @ n
        q = p - n * dp
        if _inside(pl['pts'], n, q):
            d, w = abs(dp), q
        else:
            d, w = 9.0, None
            P = pl['pts']
            for i in range(len(P)):
                e0, e1 = P[i], P[(i + 1) % len(P)]
                t = np.clip((p - e0) @ (e1 - e0) / max(1e-9, (e1 - e0) @ (e1 - e0)), 0, 1)
                x = e0 + (e1 - e0) * t
                if np.linalg.norm(p - x) < d:
                    d, w = float(np.linalg.norm(p - x)), x
        if best is None or d < best[0]:
            best = (d, p, w)
    d, p, w = best
    if w is None or d < 1e-6:
        return p
    return p + (w - p) / d * min(s.r, d)


def _far_side(s, at, eye, pl=None):
    """Is the place where part s meets a panel (room point `at`) on the part's own far side, so the part itself hides
    it from the lens? A skin point (the part rests on the panel): its skin faces away from the lens. A part passing
    right through the panel (`at` on its middle line): the ring where its skin meets the panel's plane (pl) faces
    away all round, that is every point of that ring lies behind the part itself (R18: her body under the oven's
    front edge, her back to us)."""
    import clipcheck as C
    ab = s.b - s.a
    k = float(np.clip((at - s.a) @ ab / max(1e-9, ab @ ab), 0, 1)) if ab @ ab > 1e-12 else 0.0
    out_ = at - (s.a + ab * k)
    v = at - eye
    if np.linalg.norm(out_) > s.r * 0.5:                        # a skin point
        return out_ @ v / (np.linalg.norm(out_) * np.linalg.norm(v)) > FAR_SIDE
    if pl is None:
        return False
    c, n = pl['_cn']
    u = np.cross(n, (1.0, 0.0, 0.0) if abs(n[0]) < 0.9 else (0.0, 1.0, 0.0))
    u /= np.linalg.norm(u)
    w = np.cross(n, u)
    ring = [at + (u * math.cos(a) + w * math.sin(a)) * s.r * 0.98 for a in np.linspace(0, 2 * math.pi, 12, False)]
    ring = [q for q in ring if _inside(pl['pts'], n, q)]
    if not ring:
        return False
    for q in ring:
        d = q - eye
        L = float(np.linalg.norm(d))
        if C._seg_seg(eye, eye + d * (1 - 0.015 / L), s.a, s.b) >= s.r * 0.97:
            return False                                       # this bit of the ring is in the open: seen
    return True


def unseen(r, frame, items, who, part, at, thing=''):
    """R18 (Sam, 8 Dec: the ~145 hand touches on Coplifting were false; chat 15: "if the viewer can't see it, it's
    fine"): why the place where `who`'s `part` meets `thing` (room point `at`, from _meet) cannot be seen, or '' when
    it can. Hidden: off the picture; on the part's own far side (a hand pressing the oven door with its back to us);
    behind any other solid of a person (her own back, another person) or a solid drawn panel (glass hides nothing);
    or the person's paint not showing there. The thing being gone into never counts as hiding it: an arm vanishing
    into a shelf is the fault itself (the robber's grabs, Sam 8 Dec: "He clips through the fridge right hand door")."""
    import clipcheck as C
    xy = _screen(r, at)
    if xy is None or not (0 <= xy[0] < frame.shape[1] and 0 <= xy[1] < frame.shape[0]):
        return 'off the picture'
    eye = np.array((0.0, float(r.cam['up']), 0.0))
    v = at - eye
    dist = float(np.linalg.norm(v))
    if dist < 0.2:
        return ''
    stop = eye + v * (1 - min(0.9, (SEEN_GAP + 0.05) / dist))  # the line of sight, clear of the part round it
    entered = thing.split("'s ")[0] if thing else None
    pl_ = next((q for q in r.plates if q['owner'] == entered and q['_cn'][1] is not None
                and seg_poly(at, at, q['pts'], *q['_cn']) < 0.005), None)
    for ow, P in r.people.items():
        sol = list(P.get('solids', []))
        hd = next((x for x in sol if x.part == 'head'), None)
        bd = next((x for x in sol if x.part == 'body'), None)
        if hd is not None and bd is not None:                  # the neck and hair between them (no solid of its own)
            top = bd.a if bd.a[1] > bd.b[1] else bd.b
            sol.append(C.capsule(ow, 'neck', hd.a, top, NECK_R))
        for s in sol:
            if ow == who and s.part == part:
                if _far_side(s, at, eye, pl_):
                    return f"on the far side of {who}'s {part}"
                continue
            if C._seg_seg(eye, stop, s.a, s.b) < s.r:
                return f"behind {ow}'s {'own ' if ow == who else ''}{s.part}"
    for pl in r.plates:
        if not pl.get('opaque') or pl.get('glass') or _is_floor(pl):
            continue
        if pl['owner'] == entered and _near(pl, at, at, 0.15):
            continue                                           # the thing it goes into, right there
        c, n = pl['_cn']
        if n is None:
            continue
        da, db = (eye - c) @ n, (stop - c) @ n
        if da * db >= 0:
            continue
        q = eye + (stop - eye) * (da / (da - db))
        if _inside(pl['pts'], n, q) and not _in_hole(r, pl, q):
            return f"behind {pl['owner']}{_what(pl)}"
    if not _shows(items, frame, who, xy) and not (entered and _shows(items, frame, entered, xy, piece=True)):
        return 'not drawn there (something else covers it)'
    me = next((x for x in r.people[who].get('solids', []) if x.part == part), None)
    if entered and me is not None and not _collides(r, frame, items, who, me, at, entered):
        return 'drawn in front of it: no collision shows'
    return ''


LIMB_RING = 1.5        # R19 part 2: the drawn limb's own dots looked at lie within this many limb widths of the meeting
#                        place on screen
LIMB_EDGE = 1          # px (layer scale): the limb's own outline dots left out (soft edges blend with what is behind)
LIMB_HITS = 3          # ... and the thing's paint must cover at least this many of them
LIMB_SHARE = 0.08      # ... and at least this share of them (a stray dot where the outline meets glass is no collision)


def _limb_layers(items, who, part):
    """R19 part 2: the layers the people kit recorded for this part, each drawn alone (cover._arm: each arm with its
    hand is its own layer; the head its own; legs and torso the body). [] when the part has no layer of its own."""
    side = part[-1] if part[-1:] in ('L', 'R') and part.startswith(('arm', 'forearm', 'hand')) else None
    name = f'{who} arm{side}' if side else (f'{who} head' if part == 'head' else f'{who} body')
    return [it for it in items if it.get('owner') == who and it.get('kind') == 'person' and it.get('name') == name
            and 'mask' in it]


def limb_dots(r, items, who, s, at):
    """R19 part 2 (Sam, 9 Dec: the four touches "are all false positives"): the screen points (1080 x 1920) where the
    drawing put this part, near the meeting place: the dots of its own layer, drawn alone, so they are known even
    where something was painted over them later. None when the part has no layer of its own."""
    lays = _limb_layers(items, who, s.part)
    if not lays:
        return None
    c = _screen(r, at)
    if c is None:
        return []
    rad = max(6.0, LIMB_RING * 2 * s.r * float(r.cam['lens']) / max(float(at[2]), 0.05))
    out = []
    for it in lays:
        k, b, m = it['k'], it['box'], it['mask']
        if LIMB_EDGE:
            e = m.copy()
            e[1:] &= m[:-1]; e[:-1] &= m[1:]; e[:, 1:] &= m[:, :-1]; e[:, :-1] &= m[:, 1:]
            m = e
        ys, xs = np.nonzero(m)
        X, Y = (xs + b[0] + 0.5) * k, (ys + b[1] + 0.5) * k
        near = (X - c[0]) ** 2 + (Y - c[1]) ** 2 <= rad * rad
        out += list(zip(X[near], Y[near]))
    if len(out) > 400:
        out = [out[i] for i in np.linspace(0, len(out) - 1, 400).astype(int)]
    return out


def on_top(items, frame, xy):
    """R19 part 2: the layer painted on top at screen point xy: the last one recorded whose own dots cover it and
    whose colour is the frame's there (cover records layers in painting order; a body's record has the arms painted
    after it cut out, so a far arm drawn first is under the body). None when no layer explains the dot."""
    x, y = xy
    if not (0 <= x < frame.shape[1] and 0 <= y < frame.shape[0]):
        return None
    pix = frame[int(y), int(x)].astype(int)
    for it in reversed(items):
        if 'mask' not in it:
            continue
        k, b = it['k'], it['box']
        X, Y = int(x / k), int(y / k)
        if b[0] <= X < b[2] and b[1] <= Y < b[3] and it['mask'][Y - b[1], X - b[0]] \
                and np.abs(it['px'][Y - b[1], X - b[0]][:3].astype(int) - pix).max() <= 40:
            return it
    return None


def _limb_shows(r, items, frame, who, s, xy):
    """R19 part 2 (Coplifting's 7 SEEN lines, all false: an officer's dark beard matched the robber's sleeve behind
    him; the employee's navy back matched her own forearm under it): does the part ITSELF show, not merely some paint
    of this person's colour? Its own drawn dots round its middle (limb_dots) with its own layer on top (on_top)."""
    dots = limb_dots(r, items, who, s, s.centre)
    if dots is None:
        return _shows(items, frame, who, xy)
    own = {id(it) for it in _limb_layers(items, who, s.part)}
    n = sum(1 for d in dots if id(on_top(items, frame, d)) in own)
    return n >= LIMB_HITS and n >= LIMB_SHARE * len(dots)


def _limb_over(r, items, frame, who, s, owners):
    """R19 part 2 (Coplifting 11.5 s: the robber's arm, by the numbers behind the fridge's end post, is drawn BESIDE
    it, not over it; 15.05 s: the employee's hand beside the tray's rim): does the picture paint the part's own dots on
    top of the thing's own paint (both layers there, the part's on top) in at least LIMB_HITS places? None when the
    part has no layer of its own (then the old one-dot look decides)."""
    dots = limb_dots(r, items, who, s, s.centre)
    if dots is None:
        return None
    own = {id(it) for it in _limb_layers(items, who, s.part)}
    under = [it for it in items if it.get('owner') in owners and it.get('kind') != 'person' and 'mask' in it]
    n = 0
    for d in dots:
        if id(on_top(items, frame, d)) not in own:
            continue
        for it in under:
            k, b = it['k'], it['box']
            X, Y = int(d[0] / k), int(d[1] / k)
            if b[0] <= X < b[2] and b[1] <= Y < b[3] and it['mask'][Y - b[1], X - b[0]]:
                n += 1
                break
    return n >= LIMB_HITS


def _collides(r, frame, items, who, s, at, entered):
    """R19 part 2: the part's own drawn dots near the meeting place (limb_dots); a collision shows where the thing's
    paint covers enough of them (the limb vanishes into it). R18 part 2's looks round the part's solid shape stay only
    for a part with no layer of its own: the solid is a little off the drawn limb, so its side looks landed beside the
    drawn hand, on the glass, and listed hands resting in front of it (Coplifting's 21 lines)."""
    dots = limb_dots(r, items, who, s, at)
    if dots is None:
        return _collides_solid(r, frame, items, who, s, at, entered)
    hits = sum(1 for xy in dots if _shows(items, frame, entered, xy, piece=True) and not _shows(items, frame, who, xy))
    return hits >= LIMB_HITS and hits >= LIMB_SHARE * len(dots)


def _collides_solid(r, frame, items, who, s, at, entered):
    """R18 part 2 (Sam, 9 Dec: "a character moving in front of an object ... That's not the same as a clipping issue,
    whereby those two things collide"): does the PICTURE show part s going into `entered` at the meeting place `at`?
    Yes when, round that place, the thing's paint covers some of the part (the limb vanishes into it); no when the
    part is drawn wholly in front of it there."""
    eye = np.array((0.0, float(r.cam['up']), 0.0))
    ab = s.b - s.a
    L = float(np.linalg.norm(ab))
    k = float(np.clip((at - s.a) @ ab / (L * L), 0, 1)) if L > 1e-6 else 0.0
    v = at - eye
    v = v / (np.linalg.norm(v) or 1.0)
    side = np.cross(v, ab / L) if L > 1e-6 else np.cross(v, (0.0, 1.0, 0.0))
    side = side / (np.linalg.norm(side) or 1.0)
    span = (s.r * 1.5 / L) if L > 1e-6 else 0.0
    hits = 0
    for kk in np.linspace(max(0.0, k - span), min(1.0, k + span), 5):
        c = s.a + ab * kk
        for w in (-0.7, -0.35, 0.0, 0.35, 0.7):
            xy = _screen(r, c + side * s.r * w)
            if xy is None or not (0 <= xy[0] < frame.shape[1] and 0 <= xy[1] < frame.shape[0]):
                continue
            if _shows(items, frame, entered, xy, piece=True) and not _shows(items, frame, who, xy):
                hits += 1
    return hits >= COLLIDE_HITS


def _screen(r, p):
    import placed
    return placed.level_screen(r.cam, p)          # a tilted camera's tilt too (placed.level, Dumbsday 18 Dec)


def _shows(items, frame, who, xy, piece=False):
    """Does the finished frame show this person's own paint at screen point xy (1080 x 1920)? (piece=True: who is a
    places piece's owner name, and the question is whether ITS paint explains the pixel.)"""
    x, y = xy
    if not (0 <= x < frame.shape[1] and 0 <= y < frame.shape[0]):
        return False
    pix = frame[int(y), int(x)].astype(int)
    for it in items:
        if it.get('owner') != who or (it.get('kind') == 'person') == piece:
            continue
        k = it['k']
        X, Y = int(x / k), int(y / k)
        b = it['box']
        if b[0] <= X < b[2] and b[1] <= Y < b[3] and it['mask'][Y - b[1], X - b[0]]:
            px = it['px'][Y - b[1], X - b[0]][:3].astype(int)
            if np.abs(px - pix).max() <= 40:
                return True
    return False


def seen_through(r, frame, items):
    """[(who, part, thing)]: a part that shows on screen although a solid (not glass) panel is between it and the lens."""
    _prep(r)
    out = []
    eye = np.array((0.0, float(r.cam['up']), 0.0))
    for who, P in r.people.items():
        for s in P.get('solids', []):
            if s.part.startswith(('foot', 'shin')):
                continue
            p = s.centre
            xy = _screen(r, p)
            if xy is None or not _limb_shows(r, items, frame, who, s, xy):
                continue
            hit, cross = set(), []
            for pl in r.plates:
                if not pl['opaque'] or pl['glass'] or _is_floor(pl) or pl['owner'] in hit:
                    continue
                lo, hi = np.minimum(eye, p), np.maximum(eye, p)
                if not _near(pl, lo, hi, 0.0):
                    continue
                c, n = pl['_cn']
                if n is None:
                    continue
                if seg_poly(s.a, s.b, pl['pts'], c, n) < s.r:
                    continue                               # R18 part 2: what it rests on: drawn in front is fine
                da, db = (eye - c) @ n, (p - c) @ n
                if da * db >= 0:
                    continue
                u = da / (da - db)
                if u > 0.97 or (1 - u) * np.linalg.norm(p - eye) < SEEN_IN_FRONT:
                    continue                               # at the part itself (a hand on a surface)
                lo_, hi_ = pl['_bb']
                if max(hi_[0] - lo_[0], hi_[2] - lo_[2]) < 2 * s.r * SEEN_SMALL and hi_[1] - lo_[1] < 2 * s.r * SEEN_SMALL:
                    continue                               # R18: a tray lip or a button cannot hide a hand
                if _inside(pl['pts'], n, eye + (p - eye) * u) and not _in_hole(r, pl, eye + (p - eye) * u):
                    hit.add(pl['owner'])
                    cross.append(pl)
            # the paint of ANY solid thing between him and the lens there explains the dot (a dark hoodie behind a
            # dark door frame: the eye sees the frame, not him; Coplifting chat 15: two posts stood in front of the
            # robber outside, and the dot was the OTHER post's paint, so only asking the one tested was fooled)
            if cross and _limb_over(r, items, frame, who, s, {q['owner'] for q in cross}) is False:
                continue                                   # R19 part 2: the picture shows the part beside it, not over it
            if cross and not any(_shows(items, frame, o, xy, piece=True) for o in {q['owner'] for q in cross}):
                out += [(who, s.part, pl['owner'] + _what(pl), xy) for pl in {q['owner']: q for q in cross}.values()]
    return out


def item_faults(r):
    """[(what, who, detail)]: two products in one hand; a product in a hand that is still on its shelf."""
    out = []
    shelf = {(it['kind'], it['var']) for it in r.items if it.get('where') == 'shelf'}
    for who, P in r.people.items():
        held = {}
        lens = float(r.cam['lens'])
        for it in r.items:
            if it.get('where') != 'person' or it.get('who') != who:
                continue
            bx = ((it['box'][0] + it['box'][2]) / 2, (it['box'][1] + it['box'][3]) / 2)
            near = HELD_M * lens / P['cd']
            for sd, w in P.get('wrists', {}).items():
                if math.hypot(bx[0] - w[0], bx[1] - w[1]) < near:
                    held.setdefault(sd, []).append(it)
                    break
        for sd, its in held.items():
            if len(its) > 1:
                out.append(('two at once', who, f"hand{sd} holds {len(its)} {its[0]['kind']}s drawn over each other"))
            for it in its:
                if (it['kind'], it['var']) in shelf:
                    out.append(('still on the shelf', who, f"the {it['kind']} in hand{sd} is still drawn on the shelf"))
    return out


def gaze(P):
    """(the head's centre, the unit way the face points) in the camera's metres, from the head as DRAWN: its own turn
    (the face's head_yaw, not the body's), the trunk's lean, the nod (views' NOD_DEG a unit), the tip and the eyes'
    own look up or down past the head (Coplifting chat 16: the kit holds the head's tip, the eyes do the rest)."""
    sol = {s.part: s for s in P.get('solids', [])}
    if 'head' not in sol:
        return None
    import views as views_c
    f = P.get('face') or {}
    hy = float(f['head_yaw']) if 'head_yaw' in f else float(P['yaw'])
    deg, left = views_c.snap(hy)                       # the head is DRAWN in five turns (front, three-quarter, side,
    yaw = math.radians(-deg if left else deg)          # three-quarter back, back): the turn a viewer sees is the drawn one
    pitch = math.radians(P.get('lean', 0.0) + views_c.NOD_DEG * float(f.get('nod', 0.0)) + float(f.get('tip', 0.0))
                         + float(f.get('eye_pitch', 0.0)))   # the eyes look past the head's tip (views_d.neck_nod)
    g = np.array((math.sin(yaw) * math.cos(pitch), -math.sin(pitch), -math.cos(yaw) * math.cos(pitch)))
    return sol['head'].a, g


def angle_to(P, pt):
    """Degrees between the way the face points and the point pt (None: no head)."""
    hg = gaze(P)
    if hg is None:
        return None
    v = np.asarray(pt, float) - hg[0]
    return math.degrees(math.acos(max(-1.0, min(1.0, (hg[1] @ v) / (np.linalg.norm(v) or 1.0)))))


def hand_at(P, sd):
    for s in P.get('solids', []):
        if s.part == 'hand' + sd:
            return s.a
    return None


def looking(r):
    """{who: (angle between the face's way and the reaching hand, side)} for a person reaching this frame. Reaching
    (chat 14: 'the arm 82% straight' ran on 6 frames of 80): the hand is out in front of the body by more than
    REACH_FWD of the arm's length, and above the hips."""
    out = {}
    for who, P in r.people.items():
        sol = {s.part: s for s in P.get('solids', [])}
        if 'head' not in sol:
            continue
        a = math.radians(P['yaw'])
        fwd = np.array((math.sin(a), 0.0, -math.cos(a)))
        best = None
        for sd in 'LR':
            if 'arm' + sd not in sol or 'hand' + sd not in sol:
                continue
            sh, el, wr = sol['arm' + sd].a, sol['arm' + sd].b, sol['forearm' + sd].b
            full = np.linalg.norm(el - sh) + np.linalg.norm(wr - el)
            if full < 1e-6 or (wr - sh) @ fwd < REACH_FWD * full or wr[1] < sh[1] - 0.45:
                continue                                    # not reaching (or a hand hanging low by the hips)
            ang = angle_to(P, wr)
            if ang is not None and (best is None or ang > best[0]):
                best = (round(ang, 1), sd)
        if best:
            out[who] = best
    return out


def snapshot(r, frame, items):
    """What the item checks need from one frame, kept small: who holds what in which hand (with its box and the hand's
    point), every shelf and loose product's box, each person's head and gaze, the people's paint at phone size."""
    held = {}
    lens = float(r.cam['lens']) if r.cam else 1000.0
    for it in r.items:
        if it.get('where') != 'person':
            continue
        P = r.people.get(it.get('who'))
        if P is None:
            continue
        bx = ((it['box'][0] + it['box'][2]) / 2, (it['box'][1] + it['box'][3]) / 2)
        near = HELD_M * lens / P['cd']
        sd = min(P.get('wrists', {}).items(), key=lambda kv: math.hypot(bx[0] - kv[1][0], bx[1] - kv[1][1]),
                 default=(None, None))[0]
        if sd is not None and math.hypot(bx[0] - P['wrists'][sd][0], bx[1] - P['wrists'][sd][1]) >= near:
            sd = 'bag'                                     # in his keeping but not at a hand: a bag, a pocket
        held[(it['who'], it['kind'], it['var'])] = dict(hand=sd, box=it['box'], kind=it['kind'])
    placed = {}
    for it in r.items:
        if it.get('where') in ('shelf', 'loose'):
            placed[(it.get('piece'), it.get('slot'), it['kind'], it['var'])] = it['box']
    heads = {}
    for who, P in r.people.items():               # only what gaze() and hand_at() read (a pose holds drawing code)
        heads[who] = dict(P={k: P[k] for k in ('solids', 'yaw', 'face', 'lean') if k in P})
    return dict(held=held, placed=placed, heads=heads, ppl=_people_phone(items, frame.shape), frame=_phone(frame),
                k=PHONE_W / frame.shape[1], cam=repr(sorted((r.cam or {}).items())))


def _people_phone(items, shape):
    """Where any person's paint is, at phone size (a 1080 film seen PHONE_W wide): a mask."""
    from PIL import Image
    h, w = shape[:2]
    m = np.zeros((h, w), bool)
    for it in items:
        if it.get('kind') != 'person' or 'mask' not in it:
            continue
        k, b = it['k'], it['box']
        mk = it['mask']
        big = np.asarray(Image.fromarray((mk * 255).astype('uint8')).resize(
            (max(1, int(round(mk.shape[1] * k))), max(1, int(round(mk.shape[0] * k)))), Image.NEAREST)) > 0
        x0, y0 = int(round(b[0] * k)), int(round(b[1] * k))
        x1, y1 = min(w, x0 + big.shape[1]), min(h, y0 + big.shape[0])
        if x1 > x0 and y1 > y0:
            m[y0:y1, x0:x1] |= big[:y1 - y0, :x1 - x0]
    return _phone(m.astype('uint8') * 255) > 0


def _phone(a):
    from PIL import Image
    im = Image.fromarray(a)
    ph = PHONE_W / im.size[0]
    return np.asarray(im.resize((PHONE_W, int(round(im.size[1] * ph))), Image.BOX), np.int16)


def events(snaps):
    """Every take, put, appear and vanish in the span, from the item record (no film lists its grabs): [dict(t, does,
    who, hand, kind, box (where it came from or went, screen px), at (the frame's time))]."""
    out = []
    ts = sorted(snaps)
    for t_prev, t in zip(ts, ts[1:]):
        a, b = snaps[t_prev], snaps[t]
        if a.get('cam') != b.get('cam'):          # a cut to another camera: everything changes, nothing happened
            continue                              # (Coplifting chat 15: a sandwich taken while the other camera was
            #                                       on screen read as 'taken looking away' on the cut back)
        gone = {k: v for k, v in a['placed'].items() if k not in b['placed']}
        new = {k: v for k, v in b['placed'].items() if k not in a['placed']}
        took = [k for k in b['held'] if k not in a['held'] and b['held'][k]['hand'] != 'bag']
        put = [k for k in a['held'] if a['held'][k]['hand'] != 'bag' and
               (k not in b['held'] or b['held'][k]['hand'] == 'bag')]
        used = set()
        for k in took:
            who, kind, var = k
            src = [g for g in gone if g[2] == kind and g not in used]
            hb = b['held'][k]['box']
            hc = ((hb[0] + hb[2]) / 2, (hb[1] + hb[3]) / 2)
            box = None
            if src:
                g = min(src, key=lambda g: math.hypot((gone[g][0] + gone[g][2]) / 2 - hc[0],
                                                      (gone[g][1] + gone[g][3]) / 2 - hc[1]))
                used.add(g)
                box = gone[g]
            out.append(dict(t=t, does='takes', who=who, hand=b['held'][k]['hand'], kind=kind, box=box or hb,
                            from_shelf=box is not None, prev=t_prev))
        for k in put:
            who, kind, var = k
            out.append(dict(t=t, does='puts', who=who, hand=a['held'][k]['hand'], kind=kind, box=a['held'][k]['box'],
                            prev=t_prev))
        for g, bx in gone.items():
            if g not in used:
                out.append(dict(t=t, does='vanishes', who=None, hand=None, kind=g[2], box=bx, prev=t_prev))
        for g, bx in new.items():
            out.append(dict(t=t, does='appears', who=None, hand=None, kind=g[2], box=bx, prev=t_prev))
    return out


def phone_change(snaps, ev, fps):
    """How many dots change at phone size where the event happens (clear of anyone), from a beat before it to
    SETTLE s after: the thing must visibly go or come, and stay so."""
    ts = sorted(snaps)
    t_a = ev['prev']
    t_b = min(ts, key=lambda q: abs(q - (ev['t'] + SETTLE)))
    A, B = snaps[t_a]['frame'], snaps[t_b]['frame']
    k = snaps[t_a]['k']
    x0, y0, x1, y1 = ev['box']
    pad = PHONE_PAD
    bx = (max(0, int(x0 * k) - pad), max(0, int(y0 * k) - pad), int(math.ceil(x1 * k)) + pad,
          int(math.ceil(y1 * k)) + pad)
    win = np.zeros(A.shape[:2], bool)
    win[bx[1]:bx[3], bx[0]:bx[2]] = True
    ppl = snaps[t_a]['ppl'] | snaps[t_b]['ppl']
    diff = np.abs(A - B).max(-1) > CHANGE
    if ev['does'] == 'puts':                       # into a bag he carries: his own paint moves there anyway, so the
        return int((bx[2] - bx[0] - 2 * pad) * (bx[3] - bx[1] - 2 * pad)), 0   # thing itself must be big enough to see
    return int((diff & win & ~ppl).sum()), int((win & ppl).sum())


# ---------------------------------------------------------------------------------------------- the run
def _runs(rows, dt):
    """[(t0, t1, key, worst, t_at_worst, extra, frames)] from per-frame rows (t, key, value, extra): runs of one key."""
    by = {}
    for t, key, val, extra in rows:
        by.setdefault(key, {})
        if t not in by[key] or (isinstance(val, (int, float)) and val > by[key][t][0]):
            by[key][t] = (val, extra)
    res = []
    for key, d in by.items():
        ts = sorted(d)
        run = [ts[0]]
        for t in ts[1:] + [None]:
            if t is not None and t - run[-1] <= dt * 1.5:
                run.append(t)
                continue
            tw = max(run, key=lambda q: d[q][0] if isinstance(d[q][0], (int, float)) else 0)
            res.append((run[0], run[-1], key, d[tw][0], tw, d[tw][1], len(run)))
            if t is not None:
                run = [t]
    return sorted(res, key=lambda q: (q[0], str(q[2])))


LAYER_GAP = 0.15       # m: two parts this much apart in depth have a clear front and back (closer: no call)


def _seg_dist(p, a, b):
    ab = b - a
    u = 0.0 if not ab.any() else float(np.clip((p - a) @ ab / (ab @ ab), 0.0, 1.0))
    return float(np.linalg.norm(p - (a + ab * u)))


FLAT_ORDER = 60        # dots of a nearer flat part that a further one covers


def _flat_order(frame, items, a, b):
    """[(far who, far part, near who, near part, xy)] for two flat people: dots drawn for a part plainly nearer the lens where the picture shows the further one's paint."""
    A, B = ([it for it in items if it.get('owner') == w and it.get('kind') == 'person' and it.get('rng')] for w in (a, b))
    out, z = [], frame.shape[1] / 1080.0
    for p in A:
        for q in B:
            n, f = (p, q) if p['rng'][1] < q['rng'][0] else (q, p) if q['rng'][1] < p['rng'][0] else (None, None)
            if n is None or n['k'] != f['k']:
                continue
            x0, y0, x1, y1 = max(n['box'][0], f['box'][0]), max(n['box'][1], f['box'][1]), min(n['box'][2], f['box'][2]), min(n['box'][3], f['box'][3])
            if x1 <= x0 or y1 <= y0:
                continue
            cut = lambda it, w: it[w][y0 - it['box'][1]:y1 - it['box'][1], x0 - it['box'][0]:x1 - it['box'][0]]
            ys, xs = np.nonzero(cut(n, 'mask') & cut(f, 'mask'))
            if len(ys) < FLAT_ORDER:
                continue
            k = n['k'] * z
            show = frame[np.minimum(((ys + y0 + .5) * k).astype(int), frame.shape[0] - 1), np.minimum(((xs + x0 + .5) * k).astype(int), frame.shape[1] - 1)].astype(int)
            off = lambda it: np.abs(cut(it, 'px')[ys, xs][:, :3].astype(int) - show).max(1)
            bad = (off(f) <= 12) & (off(n) > 40)
            if bad.sum() >= FLAT_ORDER:
                fw, nw = (b, a) if n is p else (a, b)
                out.append((fw, f['name'][len(fw) + 1:], nw, n['name'][len(nw) + 1:], (float((xs[bad].mean() + x0) * n['k']), float((ys[bad].mean() + y0) * n['k']))))
    return out


def layered(r, frame, items):
    """[(far who, far part, near who, near part, xy)]: rule 102 (who is in front of whom). Where a part of one
    person lies on screen over a part of another, and the two stand clearly apart in depth (LAYER_GAP), the nearer
    one's paint must be what shows at the nearer part's middle. A fault is the further one's paint showing there and
    the nearer one's not (when both or neither match, the colours cannot tell: no call)."""
    out, seen = [], set()
    names = sorted(r.people)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if r.people[a].get('flat') and r.people[b].get('flat'):      # both have their own drawn dots and distances: judged on those, not on stand-in limbs
                out += _flat_order(frame, items, a, b)
                continue
            for sa in r.people[a].get('solids', []):
                for sb in r.people[b].get('solids', []):
                    if sa.part.startswith(('foot', 'shin')) or sb.part.startswith(('foot', 'shin')):
                        continue
                    (nw, ns), (fw, fs) = ((a, sa), (b, sb)) if sa.centre[2] < sb.centre[2] else ((b, sb), (a, sa))
                    if fs.centre[2] - ns.centre[2] < LAYER_GAP or (fw, fs.part, nw, ns.part) in seen:
                        continue
                    xy, fa, fb = _screen(r, ns.centre), _screen(r, fs.a), _screen(r, fs.b)
                    if xy is None or fa is None or fb is None:
                        continue
                    rad = fs.r * float(r.cam['lens']) / max(fs.centre[2], 0.05)
                    if _seg_dist(np.array(xy), np.array(fa), np.array(fb)) > rad * 0.8:
                        continue                           # they do not cross on screen there
                    dots = limb_dots(r, items, nw, ns, ns.centre)    # where the drawing really put the nearer part (the
                    if dots:                                          # solid's middle can sit off its drawn limb: a false call)
                        mid = np.mean(np.array(dots, float)[:, :2], 0)       # (a bent arm's middle is in its crook, off the arm: the drawn dot nearest it; Dumbsday's Steve and Gambit, 24 Dec)
                        xy = tuple(float(v) for v in min(dots, key=lambda d: (d[0] - mid[0]) ** 2 + (d[1] - mid[1]) ** 2)[:2])
                    if _shows(items, frame, fw, xy) and not _shows(items, frame, nw, xy):
                        seen.add((fw, fs.part, nw, ns.part))
                        out.append((fw, fs.part, nw, ns.part, xy))
    return out


CHECKS = ('THROUGH', 'SEEN', 'ITEMS', 'LOOK', 'SIZE', 'LAYER', 'OWN')


def _frame(args):
    """One frame measured and checked (a worker: everything it returns is small and plain)."""
    film_name, t = args
    film = sys.modules.get(film_name) or importlib.import_module(film_name)
    _one_size()                                     # a worker started afresh draws at the room's size too
    r, fr, items = measure(film, t)
    res = dict(t=t, blind=list(r.blind), rows={c: [] for c in CHECKS}, ran={c: 0 for c in CHECKS}, snap=None)
    if r.cam is None:
        return res
    rows, ran = res['rows'], res['ran']
    res['snap'] = snapshot(r, fr, items)
    if r.people:
        ran['THROUGH'] = ran['SEEN'] = 1
        res['slack'] = {w: P['slack'] for w, P in r.people.items() if P.get('slack') is not None}
        res['unmeasured'] = list(getattr(r, 'unmeasured', ()))
        for w, P in r.people.items():
            if P.get('flat'):
                ran['OWN'] = 1
                res.setdefault('switch', {})[w] = P['switch']
                for part, deep in P['sunk']:
                    rows['OWN'].append((t, (w, part, 'sunk'), deep, P['wrists'][part[-1]]))
        for who, part, thing, pen, at in through(r):
            if r.people.get(who, {}).get('flat') or any(P.get('flat') and thing.startswith(w + "'s ") for w, P in r.people.items()):
                if _flat_real(r, items, who, part, thing, pen, at):
                    rows['THROUGH'].append((t, (who, part, thing), pen, _screen(r, at)))
                continue
            if who in r.people and unseen(r, fr, items, who, part, at, thing):
                res['hidden'] = res.get('hidden', 0) + 1       # R18: a touch the viewer cannot see is not listed
                continue
            rows['THROUGH'].append((t, (who, part, thing), pen, _screen(r, at)))
        for who, part, thing, xy in seen_through(r, fr, items):
            rows['SEEN'].append((t, (who, part, thing), 1, xy))
        if len(r.people) > 1:
            ran['LAYER'] = 1
            for fw, fp, nw, np_, xy in layered(r, fr, items):
                rows['LAYER'].append((t, (fw, fp, nw, np_), 1, xy))
        for who, (ang, sd) in looking(r).items():
            ran['LOOK'] += 1
            if ang > EYES:
                hand = hand_at(r.people[who], sd)
                rows['LOOK'].append((t, (who, sd, 'reach'), ang, _screen(r, hand) if hand is not None else None))
    if any(it.get('where') == 'person' for it in r.items):
        ran['ITEMS'] = 1
        for what, who, detail in item_faults(r):
            rows['ITEMS'].append((t, (what, who, detail), 1, None))
    return res


def check(film, t0, t1, fps=12, out=None, log=print, times=None, pool=True):
    """Measure every frame of t0..t1 at fps (or the given times) and check it. Returns (lines, ran) and writes report
    + pictures to out. Frames are measured side by side (one worker per processor) when there are many. A film
    finished before 17 Dec keeps the old THROUGH measure (no DEEP: clipcheck.deep, complex-move fault 3)."""
    import clipcheck as _C
    keep = _C.DEEP[0]
    _C.DEEP[0] = not _C.finished_before(film)
    ss = _one_size()
    try:
        return _check(film, t0, t1, fps, out, log, times, pool)
    finally:
        _C.DEEP[0] = keep
        for m, v in ss.items():
            sys.modules[m].SS = v


def _one_size():
    """Draw at the size the room measures in (1080 x 1920: body.SS = burnham.SS = 1), as the render's own check does
    (clipstamp.check sets it before the room runs). Dumbsday, 19 Dec: run on its own (world.py FILM T0 T1) the film drew
    at the kit's default double size (2160 x 3840) while every screen point stayed in 1080 x 1920, so the pixel checks
    (SEEN, LAYER, hidden touches) read the wrong pixels and the ringed pictures cropped the wrong corner (empty
    ground): the standalone run and the render's check disagreed. Returns the old sizes, to put back."""
    import body
    old = {}
    for m in ('body', 'burnham'):
        if m == 'burnham':
            try:
                import burnham  # noqa: F401
            except Exception:
                continue
        old[m] = sys.modules[m].SS
        sys.modules[m].SS = 1
    del body
    return old


def _frame_kept(a):
    import quickrender
    return quickrender.kept_check('room', a, _frame, lambda q: not q['blind'] and not any(q['rows'].values()))


def _check(film, t0, t1, fps=12, out=None, log=print, times=None, pool=True):
    if times is None:
        n = int(round((t1 - t0) * fps)) + 1
        times = [round(t0 + i / fps, 4) for i in range(n)]
    times = sorted(times)
    name = film.__name__
    args = [(name, t) for t in times]
    if pool and len(args) > 4:
        from multiprocessing import Pool
        with Pool(os.cpu_count()) as p:
            res = p.map(_frame_kept, args, chunksize=2)
    else:
        res = [_frame_kept(a) for a in args]
    rows = {c: [] for c in CHECKS}
    ran = {c: 0 for c in CHECKS}
    blind, snaps = set(), {}
    hidden = 0
    slack = {}
    for q in res:
        hidden += q.get('hidden', 0)
        for w, v in q.get('slack', {}).items():
            slack.setdefault(w, []).append(v)
        blind |= {tuple(b) for b in q['blind']}
        for c in CHECKS:
            rows[c] += q['rows'][c]
            ran[c] += q['ran'][c]
        if q['snap'] is not None:
            snaps[q['t']] = q['snap']
    evs = events(snaps)
    ts = sorted(snaps)
    import clipcheck as C
    for q0, q1 in zip(res, res[1:]):                # an arm across his own body that changes side of it between two pictures went through him
        if q1['t'] - q0['t'] > SWITCH_DT or C._shot(film, q0['t']) != C._shot(film, q1['t']):
            continue
        for w, a in q0.get('switch', {}).items():
            for sd, side in q1.get('switch', {}).get(w, {}).items():
                if sd in a and a[sd] != side:
                    rows['OWN'].append((q1['t'], (w, 'arm' + sd, f'{a[sd]} to {side}'), 1, None))
    unmeasured = sorted({x for q in res for x in q.get('unmeasured', ())})
    for ev in evs:                                  # every take: the face turns to the thing as the hand closes on it
        ran['SIZE'] += 1
        dots, hid = phone_change(snaps, ev, fps)
        if dots < PHONE_NEED:
            word = {'takes': 'takes', 'puts': 'puts away', 'appears': 'appears:', 'vanishes': 'vanishes:'}[ev['does']]
            who = f"{ev['who']} " if ev['who'] else ''
            rows['SIZE'].append((ev['t'], (who + word, ev['kind'], dots, hid), 1,
                                 ((ev['box'][0] + ev['box'][2]) / 2, (ev['box'][1] + ev['box'][3]) / 2)))
        if ev['does'] != 'takes' or ev['hand'] in (None, 'bag'):
            continue
        ran['LOOK'] += 1
        win = [q for q in ts if ev['t'] - 0.25 <= q <= ev['t']]
        angs = []
        for q in win:
            P = snaps[q]['heads'].get(ev['who'], {}).get('P')
            hp = hand_at(P, ev['hand']) if P else None
            if hp is not None:
                a = angle_to(P, hp)
                if a is not None:
                    angs.append(a)
        if angs and min(angs) > EYES_TAKE:
            rows['LOOK'].append((ev['t'], (ev['who'], ev['hand'], 'take', ev['kind'], ev['t']), round(min(angs), 1),
                                 ((ev['box'][0] + ev['box'][2]) / 2, (ev['box'][1] + ev['box'][3]) / 2)))
    dt = float(np.median(np.diff(times))) if len(times) > 1 else 1.0 / fps
    lines = []
    for chk in CHECKS:
        for a, b, key, worst, tw, xy, cnt in _runs(rows[chk], dt):
            if chk == 'LOOK' and key[2] == 'reach' and b - a + dt < LOOK_FOR:
                continue
            if chk == 'THROUGH':
                who, part, thing = key
                txt = f'{who} {part} into {thing} by {worst * 100:.0f} cm (worst at {tw:.2f} s)'
            elif chk == 'SEEN':
                who, part, thing = key
                txt = f'{who} {part} shows though {thing} stands between it and the camera'
            elif chk == 'ITEMS':
                txt = f'{key[1]}: {key[2]}'
            elif chk == 'OWN':
                txt = (f'{key[0]} {key[1]} is {worst * 100:.0f} cm inside their own chest (worst at {tw:.2f} s)' if key[2] == 'sunk' else
                       f'{key[0]} {key[1]} lies across their own body and jumps from {key[2]} it: it went through them')
            elif chk == 'LAYER':
                txt = f'{key[0]} {key[1]} is drawn over {key[2]} {key[3]}, who stands nearer the camera'
            elif chk == 'SIZE':
                txt = (f'{key[0]} a {key[1]}, but at phone size the place hardly changes ({key[2]} dots, {PHONE_NEED} '
                       f'needed; {key[3]} dots of it hidden by people)')
            elif key[2] == 'take':
                txt = (f'{key[0]} takes a {key[3]} with hand{key[1]} while his face points {worst:.0f} degrees away '
                       f'from it ({EYES_TAKE:.0f} at most)')
            else:
                txt = f'{key[0]} reaches with hand{key[1]} while his face points {worst:.0f} degrees away from it'
            lines.append(dict(t0=a, t1=b, check=chk, text=txt, at=tw, xy=xy))
    ran_lines = []
    for chk in CHECKS:
        k = ran[chk]
        unit = 'events' if chk == 'SIZE' else 'frames'
        if k:
            ran_lines.append(f'{chk}: RAN on {k} {unit}' + ('' if chk == 'SIZE' else f' of {len(times)}')
                             + (f'; {hidden} touches hidden from the lens not listed (behind a body or a solid panel)'
                                if chk == 'THROUGH' and hidden else ''))
        else:
            why = {'ITEMS': 'nobody carries a product in this span',
                   'LOOK': 'nobody reaches or takes anything in this span',
                   'SIZE': 'nothing is taken, put, appears or vanishes in this span',
                   'LAYER': 'fewer than two people placed in the room',
                   'OWN': 'no flat 2D person placed in the room'}.get(
                chk, 'no person could be placed in the room')
            ran_lines.append(f'{chk}: DID NOT RUN ({why})')
    if unmeasured:
        ran_lines.append(f'THROUGH, left out: {", ".join(unmeasured)} (not box-shaped as drawn, or deeper than {DEEPEST} m: only who is in front is judged there)')
    for who, why in sorted(blind):
        ran_lines.append(f'BLIND: {who} could not be placed in the room ({why})')
    for who, v in sorted(slack.items()):                # R19: where each stands, by the feet and by the drawn size
        v = np.abs(v)
        ran_lines.append(f'DEPTH: {who} placed by the feet (or the staging); the other agrees within {np.median(v) * 100:.0f} cm '
                         f'(worst {v.max() * 100:.0f} cm, {len(v)} frames)')
    if out:
        os.makedirs(out, exist_ok=True)
        for f in os.listdir(out):
            if f.startswith('world-') and f.endswith('.jpg'):
                os.remove(os.path.join(out, f))
        _pictures(lines, film, out)
        with open(os.path.join(out, 'report.txt'), 'w') as f:
            f.write(f'The solid room: {getattr(film, "FILM", film.__name__)} {t0:.2f}-{t1:.2f} s, {len(times)} frames '
                    f'at {fps} a second\n')
            for ln in ran_lines:
                f.write('  ' + ln + '\n')
            for i, ln in enumerate(lines, 1):
                f.write(f"  {ln['t0']:.2f}-{ln['t1']:.2f} s  {ln['check']:8s} {ln['text']}  [world-{i:02d}.jpg]\n")
            if not lines:
                f.write('  nothing found\n')
        with open(os.path.join(out, 'events.json'), 'w') as f:
            json.dump([{k: v for k, v in e.items()} for e in evs], f, indent=0, default=float)
    return lines, ran_lines


SWITCH_DT = 0.13       # s: two pictures this close are one move


def _pictures(lines, film, out):
    from PIL import Image, ImageDraw
    import cover
    pic, drawn = cover.picture_fn(film), {}
    for i, ln in enumerate(lines, 1):
        if ln['at'] not in drawn:
            drawn[ln['at']] = pic(ln['at']).convert('RGB')
        im = drawn[ln['at']].copy()
        d = ImageDraw.Draw(im)
        if ln['xy']:
            x, y = ln['xy']
            d.ellipse((x - 40, y - 40, x + 40, y + 40), outline=(255, 0, 255), width=6)
            box = (max(0, int(x) - 300), max(0, int(y) - 400), min(1080, int(x) + 300), min(1920, int(y) + 400))
            im = im.crop(box)
        im.convert('RGB').save(os.path.join(out, f'world-{i:02d}.jpg'), quality=85)


# ---------------------------------------------------------------------------------------------- routes
BODY_R = 0.32          # m: a walking person's half-width with arms swinging and a bag at the side, for routes
STEP_GRID = 0.05       # m: the route planner's grid


def floor_plan(D, below=1.9):
    """[(name, x0, x1, d0, d1)]: every piece of the plan a walking body could hit (anything starting below `below` m),
    as its footprint on the floor; the plan room's walls and a shop front's wall either side of its door as thin
    strips. From the places file itself (every film drawn with the places kit), so no film lists its own."""
    import places
    seen, out = set(), []
    for v in D['views'].values():
        for it in v['items']:
            raw, kind_ = it.get('raw') or {}, it['kind']
            key = (kind_, tuple(sorted(raw.items())))
            if key in seen or 'x' not in raw or 'depth' not in raw or kind_ in ('floor tiles', 'logo'):
                continue
            seen.add(key)
            x0, x1 = places._range(raw['x'])
            d0, d1 = places._range(raw['depth'])
            z0 = places._range(raw.get('z', '0'))[0]
            name = it.get('name') or kind_
            if kind_ == 'plan room':
                for wall, box in (('left', (x0, x0, d0, d1)), ('right', (x1, x1, d0, d1)), ('back', (x0, x1, d1, d1))):
                    if raw.get(wall) == 'wall':
                        out.append((f'the room\'s {wall} wall', *box))
                continue
            if z0 >= below:
                continue
            if 'door' in raw:                           # a wall with a door: the wall either side of the opening
                a, b = (float(q) for q in raw['door'].split()[:2])
                out += [(name, x0, a, d0, d1), (name, b, x1, d0, d1)]
                continue
            out.append((name, x0, x1, d0, d1))
    return out


def doors(D):
    """[(x0, x1, depth)]: every door opening in the plan (a wall piece with `door a b` at one depth)."""
    import places
    out = []
    for v in D['views'].values():
        for it in v['items']:
            raw = it.get('raw') or {}
            if 'door' in raw and 'depth' in raw:
                d0, d1 = places._range(raw['depth'])
                a, b = (float(q) for q in raw['door'].split()[:2])
                if abs(d1 - d0) < 1e-6 and (a, b, d0) not in out:
                    out.append((a, b, d0))
    return out


DOOR_RUN = 0.45        # m: a doorway is walked through square and through its middle, from this far either side


def route(D, start, goal, r=BODY_R, grid=STEP_GRID):
    """As _route, but a doorway on the way is passed through its middle, square to the wall (people do; and a body
    carrying a bag on one side then clears both posts): the walk is planned to the door's middle point this side,
    straight through, and on from the far side."""
    for a, b, d in doors(D):
        if (start[1] - d) * (goal[1] - d) < 0:
            m, sgn = (a + b) / 2, (1.0 if start[1] > d else -1.0)
            p0, p1 = (m, d + sgn * DOOR_RUN), (m, d - sgn * DOOR_RUN)
            return _route(D, start, p0, r, grid)[:-1] + [p0, p1] + _route(D, p1, goal, r, grid)[1:]
    return _route(D, start, goal, r, grid)


def _route(D, start, goal, r=BODY_R, grid=STEP_GRID):
    """The shortest walk on the floor from start to goal (plan points (x, depth)) keeping r clear of every piece of the
    plan (floor_plan): a grid search, then pulled straight between corners. A start or goal inside the clearance (he
    stands close to a counter) is left by the straightest way out. Returns [(x, depth), ...] or raises ValueError when
    no way exists (say so to Sam; never walk through)."""
    import heapq
    obs = floor_plan(D)
    xs = [o[1] for o in obs] + [o[2] for o in obs] + [start[0], goal[0]]
    ds = [o[3] for o in obs] + [o[4] for o in obs] + [start[1], goal[1]]
    X0, D0 = min(xs) - 1.0, min(ds) - 1.0
    nx, nd = int((max(xs) + 1.0 - X0) / grid) + 1, int((max(ds) + 1.0 - D0) / grid) + 1
    gx, gd = np.meshgrid(X0 + np.arange(nx) * grid, D0 + np.arange(nd) * grid, indexing='ij')
    clear = np.full((nx, nd), 9.0)
    for _, x0, x1, d0, d1 in obs:
        dx = np.maximum(np.maximum(x0 - gx, gx - x1), 0.0)
        dd = np.maximum(np.maximum(d0 - gd, gd - d1), 0.0)
        clear = np.minimum(clear, np.hypot(dx, dd))
    cell = lambda p: (int(round((p[0] - X0) / grid)), int(round((p[1] - D0) / grid)))
    s, g = cell(start), cell(goal)
    free = clear >= r

    def ok(a, b):                                       # a step from cell a to b: free, or climbing out of the tight
        return free[b] or clear[b] > clear[a] + 1e-9    # spot round the start or goal
    dist, prev, pq = {s: 0.0}, {}, [(0.0, 0.0, s)]
    while pq:
        _, c, a = heapq.heappop(pq)
        if a == g:
            break
        if c > dist[a] + 1e-9:
            continue
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                b = (a[0] + di, a[1] + dj)
                if (di or dj) and 0 <= b[0] < nx and 0 <= b[1] < nd and (ok(a, b) or b == g):
                    nc = c + math.hypot(di, dj) * grid + (0.0 if free[b] else grid * 4)
                    if nc < dist.get(b, 1e18):
                        dist[b], prev[b] = nc, a
                        heapq.heappush(pq, (nc + math.hypot(b[0] - g[0], b[1] - g[1]) * grid, nc, b))
    if g not in dist:
        raise ValueError(f'no way on foot from {start} to {goal} keeping {r} m clear of the plan')
    path = [g]
    while path[-1] != s:
        path.append(prev[path[-1]])
    path.reverse()

    def line_free(a, b):
        n = max(abs(b[0] - a[0]), abs(b[1] - a[1])) * 2 + 1
        for u in np.linspace(0, 1, int(n)):
            q = (int(round(a[0] + (b[0] - a[0]) * u)), int(round(a[1] + (b[1] - a[1]) * u)))
            if not free[q] and q not in (s, g) and clear[q] < min(clear[a], clear[b]) - 1e-9 or \
                    (not free[q] and free[a] and free[b]):
                return False
        return True
    pts, i = [path[0]], 0
    while i < len(path) - 1:
        j = len(path) - 1
        while j > i + 1 and not line_free(path[i], path[j]):
            j -= 1
        pts.append(path[j])
        i = j
    out = [tuple(start)] + [(round(X0 + a * grid, 3), round(D0 + b * grid, 3)) for a, b in pts[1:-1]] + [tuple(goal)]
    return out


def route_clearance(D, pts, r=BODY_R):
    """[(point, the piece it comes too near, how near m)] along a walk (every 5 cm): a check on any hand-made route."""
    obs = floor_plan(D)
    bad = []
    for (xa, da), (xb, db) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(xb - xa, db - da) / 0.05))
        for u in np.linspace(0, 1, n + 1):
            x, d = xa + (xb - xa) * u, da + (db - da) * u
            for nm, x0, x1, d0, d1 in obs:
                c = math.hypot(max(x0 - x, x - x1, 0.0), max(d0 - d, d - d1, 0.0))
                if c < r - 0.02:
                    bad.append(((round(x, 2), round(d, 2)), nm, round(c, 2)))
    return bad


def stamp_lines(film, times, out=None):
    """For a clip stamp or pre-flight: (faults, untested, ran) on those frames. faults stop the send; untested (someone
    who could not be placed in the room) stops it too; ran says, per check, RAN or DID NOT RUN (the Checks line)."""
    times = sorted(float(t) for t in times)
    if not times:
        return [], [], ['solid room: DID NOT RUN (no frames)']
    lines, ran = check(film, times[0], times[-1], times=times, out=out)
    faults = [f"{ln['t0']:.2f}-{ln['t1']:.2f} s: solid room {ln['check']}: {ln['text']}" for ln in lines]
    untested = [f'solid room: COULD NOT TEST: {x[len("BLIND: "):]}' for x in ran if x.startswith('BLIND')]
    return faults, untested, [x for x in ran if not x.startswith('BLIND')]


def checks_line(ran):
    """The Checks line's solid-room part: each check, ran or did not run and why (Sam, 8 Dec: a check that cannot see
    is never a pass). ran: world's lines, from one span or several (a check ran if it ran in any)."""
    state = {}
    for x in ran:
        if ':' not in x:
            continue
        name, rest = (q.strip() for q in x.split(':', 1))
        if 'DID NOT RUN' in rest:
            state.setdefault(name, 'did not run ' + rest[rest.find('('):] if '(' in rest else 'did not run')
        else:
            state[name] = 'ran'
    return 'solid room: ' + (', '.join(f'{k} {v}' for k, v in state.items()) or 'did not run')


def main(argv):
    film_name, t0, t1 = argv[0], float(argv[1]), float(argv[2])
    fps = int(argv[argv.index('--fps') + 1]) if '--fps' in argv else 12
    out = argv[argv.index('--out') + 1] if '--out' in argv else os.path.join(
        HERE, 'data', 'world', film_name, f'{t0:.2f}-{t1:.2f}')
    film = importlib.import_module(film_name.replace('-', '_'))
    lines, ran = check(film, t0, t1, fps, out)
    print(open(os.path.join(out, 'report.txt')).read(), end='')


if __name__ == '__main__':
    main(sys.argv[1:])
