#!/usr/bin/env python3
"""MAP  seenchecks: checks that look at a film's DRAWN pictures the way Sam does, for ANY film (moved out of
Disgraced's own code, chat 4, 29 Nov: the handover's "move to shared" rule). Pre-flight runs run(film) for every
film; each check runs only when the film gives what it needs, and says nothing otherwise.

  eyelines(film) ....... rule 43 on every quarter second: needs film.frame_at(t) logging filmkit.eyeline(..., aim,
                         drawn) and film.LOOK_AWAY [(who, t0, t1, why)] (Sam 29 Nov: "make sure that Huw is actually
                         looking at the person he's interacting with"; filmkit now measures turned faces' pupils)
  rooms(film) .......... ONE room seen by several cameras: needs film.ROOM_SHIFT {view: metres} (a single's x = the
                         wide's x - shift) and film.frame(view) (the empty room); also every view's biggest plain patch
                         (BLANK_MAX) and no rug drawn as an upright band (Sam 29 Nov: "too much blank wall and floor",
                         "the bookcase isn't lined up", "it looks like a vertical block that they're standing on")
  closed_mouths(film) .. each turned face's CLOSED mouth in each shot (turnhead.mouth_seen_faults): needs film.SHOTS
                         [(view, t0, t1)] and film.frame_at (Sam 29 Nov: "specifically the mouths when they're closed
                         ... The lips just seem a bit long")
  armrests(film) ....... resting hands not over the chair arm's very end: needs film.SEAT_POSE (a sitting-kit pose
                         name) and film.FILM's people (Sam 29 Nov: "pink balls beside the armrest")
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

BLANK_MAX = 0.20     # no one plain patch over this share of any view (Disgraced's old wide: 29%; fixed 14%)
WIDE = 'two'         # the view the singles are measured against (its back wall at WALL metres)
WALL = 5.2
LEVEL_KINDS = ('prison bed', 'cot along wall', 'bench', 'moulded seat', 'shelf', 'table top', 'pool table', 'witness box')


def run(film):
    return eyelines(film) + rooms(film) + closed_mouths(film) + armrests(film)


def untested(film, name):
    """Right first time (Sam, 4 Dec: checks that stay silent when a film isn't set up for them should stop and say
    "couldn't check"): for a NEW film (films before 4 Dec, people.BEFORE_ONE_LINE, keep the old silence), a COULD NOT
    TEST line for each check above that applies to the film but was not given what it needs. Pre-flight treats these
    as a stop (excused only by the notes' Exceptions, with Sam's Y). Applies:
      eyelines ...... two or more people in the cast: needs LOOK_AWAY (an empty list if no one looks away) and frame_at
      closed_mouths . anyone in the cast: needs SHOTS [(view, t0, t1)] and frame_at
      rooms ......... the places file draws two or more views: needs ROOM_SHIFT ({} when the views are different
                      places, said so in the film's own code)
      light ......... a place in the places file is drawn in two or more views: needs PLACE_VIEWS ({place: {view: fn}};
                      {} only when no place is seen twice, said so in the film's own code) (lightcheck)
      level ......... the places file has a piece with a long straight top edge (LEVEL_KINDS: a bed, bench, shelf,
                      table top ...): needs LEVEL_PIECES (the names to judge; [] only when none is seen side on or from
                      the front, said so in the film's own code) (levelcheck)
    Not covered: armrests (nothing yet says a film's chair has arms; it stays silent without SEAT_POSE)."""
    import people
    film_name = (name or '').replace('_', '-')
    if not film_name or film_name in people.BEFORE_ONE_LINE:
        return []
    try:
        cast = people.load(film_name)
    except Exception:
        cast = {}
    out, has = [], lambda a: hasattr(film, a)
    if len(cast) >= 2 and not (has('LOOK_AWAY') and has('frame_at')):
        out.append('seenchecks: COULD NOT TEST: eyelines (rule 43: everyone looks at the person they talk to): the film '
                   'gives no LOOK_AWAY (a list, empty if no one looks away) or no frame_at(t)')
    if cast and not (has('SHOTS') and has('frame_at')):
        out.append('seenchecks: COULD NOT TEST: closed mouths on turned faces (Sam 29 Nov): the film gives no SHOTS '
                   '[(view, t0, t1)] or no frame_at(t)')
    try:
        import places as PL
        views = PL.load(film_name).get('views', {})
    except Exception:
        views = {}
    try:
        pl = PL.load(film_name).get('places', {})
    except Exception:
        pl = {}
    seen_twice = [p for p, d in pl.items() if len(d.get('views', [])) >= 2]
    if seen_twice and not has('PLACE_VIEWS'):
        out.append(f'seenchecks: COULD NOT TEST: one light in a place (Patriot 5 notes 44, 47: "make 1 the main style and '
                   f'apply consistency"): {", ".join(seen_twice)} {"is" if len(seen_twice) == 1 else "are"} drawn in more than one view but the film gives no '
                   'PLACE_VIEWS ({place: {view: picture of the empty place}}; {} if no place is seen twice)')
    edges = sorted({it.get('name') or it['kind'] for v in views.values() for it in v.get('items', [])
                    if it.get('kind') in LEVEL_KINDS})
    if edges and not has('LEVEL_PIECES'):
        out.append(f'seenchecks: COULD NOT TEST: straight edges read level (Patriot 5 note 23: "the line of the bed ... is '
                   f'not on the same level on left and right"): the places have {", ".join(edges[:4])}'
                   f'{" ..." if len(edges) > 4 else ""} but the film gives no LEVEL_PIECES (the names to judge; [] if none '
                   'is seen side on or from the front)')
    if len(views) >= 2 and not has('ROOM_SHIFT'):
        out.append(f'seenchecks: COULD NOT TEST: one room in {len(views)} views (Sam 29 Nov: "the bookcase isn\'t lined '
                   'up"; too much blank wall): the film gives no ROOM_SHIFT ({view: metres}; {} if the views are '
                   'different places)')
    return out


def eyelines(film, step=0.25):
    if not hasattr(film, 'LOOK_AWAY') or not hasattr(film, 'frame_at'):
        return []
    import filmkit
    filmkit.EYES.clear()
    for i in range(int(film.DUR / step)):
        film.frame_at(i * step)
    return filmkit.check_eyelines(allow=film.LOOK_AWAY)


def _x(it):
    a, _, b = it['raw']['x'].partition(' to ')
    return float(a), float(b)


def plain_patch(img):
    """The biggest patch of one flat colour, as a share of the picture (colours within a few levels count as one)."""
    import numpy as np
    import cv2
    a = np.asarray(img.convert('RGB').resize((270, 480))).astype(int) // 6
    key = a[..., 0] * 10000 + a[..., 1] * 100 + a[..., 2]
    big = 0
    for k in np.unique(key):
        n, _, st, _ = cv2.connectedComponentsWithStats((key == k).astype(np.uint8), 4)
        if n > 1:
            big = max(big, int(st[1:, cv2.CC_STAT_AREA].max()))
    return big / (270 * 480)


def rooms(film, D=None):
    if not hasattr(film, 'ROOM_SHIFT'):
        return []
    import places as PL
    D = D or PL.load(film.FILM)
    out = []
    wide = {it['name']: it for it in D['views'][WIDE]['items'] if it.get('name') and 'x' in it['raw']}
    for view, shift in film.ROOM_SHIFT.items():
        for it in D['views'][view]['items']:
            w = wide.get(it.get('name'))
            if not w or 'x' not in it['raw'] or abs(float(w['raw']['depth']) - WALL) > 0.2:
                continue                                    # the back wall's own pieces only
            (a, b), (c, d) = _x(it), _x(w)
            if d - c >= 6.0:
                continue                                    # a band past both edges (wall, dado, cornice): no place
            if abs(a + shift - c) > 0.05 or abs(b + shift - d) > 0.05:
                out.append(f'ROOM: {it["name"]} in the {view} single at room x {a + shift:.2f} to {b + shift:.2f}, '
                           f'in the wide at {c:.2f} to {d:.2f} (one room: Sam 29 Nov)')
    for view in D['views']:
        out += [f'ROOM: {it["name"]} in {view} is an upright band (carpet): a rug lies flat (table top at z 0; Sam '
                f'29 Nov)' for it in D['views'][view]['items'] if it['kind'] == 'carpet']
        share = plain_patch(film.frame(view))
        if share > BLANK_MAX:
            out.append(f'ROOM: the {view} view has one plain patch of {share:.0%} of the picture (over {BLANK_MAX:.0%}: '
                       f'"too much blank wall and floor", Sam 29 Nov)')
    return out


def closed_mouths(film):
    """Each turned face, mouth closed, drawn with and without its mouth at each shot's middle."""
    if not hasattr(film, 'SHOTS') or not hasattr(film, 'frame_at'):
        return []
    import numpy as np
    import turnhead as TH
    real = TH.mouth
    out = []
    for view, a, b in film.SHOTS:
        t = (a + b) / 2
        names = []
        TH.mouth = lambda p, f, L, sp, lip_c, rest: (names.append(sp.get('name', '')), real(p, f, L, sp, lip_c, rest))[1]
        try:
            film.frame_at(t)
        finally:
            TH.mouth = real
        for name in dict.fromkeys(names):
            def closed(p, f, L, sp, lip_c, rest, _n=name, _draw=True):
                if sp.get('name', '') != _n:
                    return real(p, f, L, sp, lip_c, rest)
                if _draw:
                    rest()
                return False
            try:
                TH.mouth = closed
                with_m = np.asarray(film.frame_at(t))
                TH.mouth = lambda *a, **k: closed(*a, _draw=False, **k)
                without = np.asarray(film.frame_at(t))
            finally:
                TH.mouth = real
            faults, _ = TH.mouth_seen_faults(with_m, without)
            who = name.split(' (')[0]
            out += [f'MOUTH: {who} in {view} at {t:.1f} s: {f} (rule 30, Sam 29 Nov)' for f in faults]
    return out


def armrests(film):
    if not hasattr(film, 'SEAT_POSE'):
        return []
    import people
    import sitting as C
    build, where = C.POSES[film.SEAT_POSE]
    seat = C.seat_for(where)
    seat = seat() if callable(seat) else seat
    return [f'HANDS: {w}: {f}' for w, sp in people.load(film.FILM).items()
            for f in C.armrest_end_faults(seat, build(sp, seat))]
