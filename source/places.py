#!/usr/bin/env python3
"""MAP  Places from a description (ranking item 5; overnight chat 5, 14 Nov). A place is a block of plain lines in
the film's places file, `story/FILM-places.txt`: its colours, then one block per view (a level camera on it, in
metres) listing every piece in it, back to front, each from the library (places_parts.py: walls, rails, doors,
windows, benches, desks, chairs, beds, booths, signs, notices, TVs, trees, lamp posts, facades), each placed in metres
(x across, depth from the lens, z up). The kit draws each view's back, middle and front layers (which layer comes
from the piece's depth against the view's people), and hands every piece's box to the checks (rule 83: SET_BOXES;
a piece reaching past both edges of the picture is a band, not a thing; repeats are numbered; two boxes overlap as
meant when one stands 0.2 m or more in front of the other, or one is `on` the other), and its list of things to
rule 3's benchmark. The library: places_parts.py (walls, the courtroom), places_outside.py (streets, fronts, the
gatehouse), places_rooms.py (rooms seen from inside, the van, the cell, phones, the TV room, a TV).
New films: one ## plan a place (or a ready room), its cameras as views; pieces placed in one camera's own metres are the
older way, kept for the films made with them.

THE LANGUAGE (one piece per line; params split by ', '; colours are 'R G B', a word from the place's colours,
'WORD * 0.88' (darker), or 'WORD / OTHER 0.4' (mixed 0.4 of the way to OTHER))
    # place: courtroom                 starts a place; its views follow
    colours: wall 226 214 194 | oak 204 166 116 | oak dark 170 130 86
    ## view: court_box (the witness box)   a camera on the place (the film's view name; in brackets, what a note
                                           calls it, for the page)
    camera: up 1.6, horizon 850, lens 1500       a level camera (verticals stay vertical): height in metres, the
                                                 horizon's screen row, the lens in pixels (centre 540 unless given)
                                                 `at X D, facing A`: stood anywhere on the plan; `tilt -12`: looking down 12 degrees
                                                 (+ is up; `horizon` is then the row the lens's middle looks at, 960). Pieces and
                                                 people keep their true places; people are drawn upright, never from above
    ## plan (the shop, every camera)   ONE plan shared by every view of the place: plan pieces only (plan kinds,
                                       in the plan's metres); each view draws them through its own camera
    people: judge 3.571, brand 2.5     where the view's people stand (metres from the lens): pieces nearer than all of
                                       them draw over them, between: the middle layer, the rest behind
    ready: office                      (under ## plan) a whole furnished room, or a street, from story/ready-places.txt, drawn true
                                       from every camera; `without: the plant; the bin` leaves pieces out. The shared furniture, each
                                       at its real size: the top of places_furniture.py; streets: places_street.py
    cameras: ready                     (after it) the ready room's own cameras as views too (house of commons: the twelve TV cameras)
    KIND: x -3.36 to 3.36, z 0 to 6.6, depth 6, step 0.48, seed 3 (the panelled wall)
          x, z: the front face's left to right and bottom to top (metres); depth: metres from the lens;
          at X Z: a point piece; look NAME: one of the kind's house looks (its trim); detail K: the trim at K of its
          usual size; on NAME: drawn on, or in front of, that piece of the view (their overlap is meant, rule 83);
          any other param is the kind's own (places_parts.KINDS lists them); (NAME) names it for the checks

    python3 source/places.py describe FILM            the film's places, as the page shows them

Map: parse 60 | colours 175 | the camera and layers 195 | draw (Piece) 245 | boxes for the checks 380 |
     the catalogue tile (picture) 490 | lines for the page 505 | main 525
"""
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)


class DescriptionError(ValueError):
    pass


# ---------------------------------------------------------------------------------------------- parse
NUM = r'-?\d+(?:\.\d+)?'


def _nums(s):
    if not re.fullmatch(rf'\s*{NUM}(\s+{NUM})*\s*', s):
        return None
    return tuple(float(v) for v in s.split())


def parse(text):
    """{'places': {name: {colours, views}}, 'views': {view: {place, camera, people, items}}}"""
    import places_parts as PP
    own = {k for k, v in PP.KINDS.items() if v.get('ground')}      # a new ground says so itself, @kind(..., ground=True): the desert was on neither list, and everybody on it "passed through" it (29 Dec)
    _ROOMS.update(own)
    _GROUND.update(own)
    places, views = {}, {}
    place = view = None
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.split('  #')[0].rstrip()
        if not line.strip():
            continue
        m = re.match(r'#\s*place:\s*(\S+)', line)
        if m:
            place = places.setdefault(m.group(1), {'colours': {}, 'views': []})
            view = None
            continue
        if re.match(r'##\s*plan\b', line):              # Coplifting chat 4 (7 Dec): ONE plan shared by every view
            if place is None:                           # of the place (plan kinds only, in the plan's metres): each
                raise DescriptionError(f'line {n}: a plan before any place')   # camera draws the same pieces, so
            view = place.setdefault('plan', {'place': place, 'camera': {}, 'people': {}, 'items': [],   # the two sides
                                             'name': '(plan)', 'refs': []})    # of a counter cannot drift apart
            continue
        m = re.match(r'##\s*view:\s*([^\s(]+(?: [^\s(]+)*)', line)
        if m:
            if place is None:
                raise DescriptionError(f'line {n}: a view before any place')
            view = views[m.group(1)] = {'place': place, 'camera': None, 'people': {}, 'items': [], 'name': m.group(1),
                                        'refs': []}
            place['views'].append(m.group(1))
            continue
        if line.lstrip().startswith('#'):
            continue
        m = re.match(r'\s*([a-z][a-z ]*?):\s*(.*)$', line)
        if not m:
            raise DescriptionError(f'line {n}: not "kind: params": {line.strip()}')
        key, val = m.group(1), m.group(2).strip()
        if place is None:
            raise DescriptionError(f'line {n}: "{key}" before any place')
        if key == 'colours':
            for part in val.split('|'):
                w = part.split()
                nums = [x for x in w if re.fullmatch(r'\d+', x)]
                if len(nums) != 3:
                    raise DescriptionError(f'line {n}: a colour needs a name and three numbers: {part.strip()}')
                place['colours'][' '.join(x for x in w if x not in nums)] = tuple(int(x) for x in nums)
            continue
        if view is None:
            raise DescriptionError(f'line {n}: "{key}" before any view')
        if key in ('camera', 'people') and view.get('name') == '(plan)':
            raise DescriptionError(f'line {n}: the shared plan has no {key}: give it to each view')
        if key == 'camera':
            cam = {}
            for part in val.split(','):
                k, _, v = part.strip().partition(' ')
                if k == 'at' and _nums(v) is not None and len(_nums(v)) == 2:   # Patriots 5 chat 7: a camera stood
                    cam['at'] = _nums(v)                   # anywhere on the plan (x, depth), facing any way (degrees,
                    continue                               # 0 the plan's +depth, 90 its +x): plan pieces turn with it
                if k not in ('up', 'horizon', 'lens', 'centre', 'facing', 'tilt') or _nums(v) is None:
                    raise DescriptionError(f'line {n}: camera takes up, horizon, lens, centre, at X D, facing A, tilt B: '
                                           f'{part.strip()}')
                cam[k] = float(v)
            if not {'up', 'horizon', 'lens'} <= set(cam):
                raise DescriptionError(f'line {n}: a camera needs up, horizon and lens')
            view['camera'] = cam
            continue
        if key == 'people':
            for part in val.split(','):
                w = part.split()
                if len(w) != 2 or _nums(w[1]) is None:
                    raise DescriptionError(f'line {n}: people are "who depth": {part.strip()}')
                view['people'][w[0]] = float(w[1])
            continue
        if key == 'ready':                               # places and props job, 24 Dec: a whole furnished room in one line
            if view.get('name') != '(plan)':
                raise DescriptionError(f'line {n}: "ready: {val}" goes under ## plan, so every camera sees the same room')
            its, cols = ready(val, n)
            place['ready'] = val
            view['items'] += its
            for c, rgb in cols.items():
                place['colours'].setdefault(c, rgb)
            continue
        if key == 'cameras':                             # `cameras: ready`: the ready room's own cameras, as this place's views
            if view.get('name') != '(plan)' or val != 'ready' or not place.get('ready'):
                raise DescriptionError(f'line {n}: `cameras: ready` goes under ## plan, after its `ready:` line')
            place['cameras'] = True
            continue
        if key == 'without':
            gone = [q.strip() for q in val.split(';') if q.strip()]
            lost = [q for q in gone if q not in {it['name'] for it in view['items']}]
            if lost:
                raise DescriptionError(f'line {n}: without {"; ".join(lost)}: the room has no piece of that name '
                                       f'(it has: {"; ".join(it["name"] for it in view["items"])})')
            view['items'] = view['items'][:0] + [it for it in view['items'] if it['name'] not in gone]
            continue
        if key == 'refs':
            view['refs'] = [r.strip() for r in val.split(',')]
            continue
        if key not in PP.KINDS:
            raise DescriptionError(f'line {n}: no piece called "{key}" in the library (places_parts.KINDS)')
        name = key
        mn = re.search(r'\(([^)]*)\)\s*$', val)
        if mn:
            name, val = mn.group(1).strip(), val[:mn.start()].strip()
        it = {'kind': key, 'name': name, 'line': n, 'raw': {}}
        names = sorted(GENERIC | set(PP.KINDS[key]['params']),
                       key=len, reverse=True)
        for part in [q.strip() for q in val.split(',') if q.strip()]:
            k = next((nm for nm in names if part == nm or part.startswith(nm + ' ')), part.partition(' ')[0])
            v = part[len(k):]
            if k in it['raw']:
                raise DescriptionError(f'line {n}: {k} given twice')
            it['raw'][k] = v.strip()
        _check(it, PP.KINDS[key], n)
        if view.get('name') == '(plan)' and not PP.KINDS[key].get('plan'):
            raise DescriptionError(f'line {n}: "{key}" is not a plan piece (it is placed in a camera\'s metres): '
                                   f'give it to one view, not the shared plan')
        view['items'].append(it)
    for pl in places.values():
        if pl.pop('cameras', None):
            for v, d in ready(pl['ready'], views=True).items():
                if v not in views:                       # (a view the film writes itself wins)
                    views[v] = dict(d, place=pl, items=[], people=dict(d['people']), ready=True)
                    pl['views'].append(v)
        pl.pop('ready', None)
    for pl in places.values():                         # the shared plan's pieces go first in each of its views
        if 'plan' in pl:                                # (a turned camera orders them by the lens anyway)
            for v in pl['views']:
                views[v]['items'][:0] = [dict(it, raw=dict(it['raw'])) for it in pl['plan']['items']]
    for v, d in views.items():
        if d['camera'] is None:
            raise DescriptionError(f'view {v}: no camera line')
        named = {it['name'] for it in d['items']}
        for it in d['items']:
            if 'on' in it['raw'] and it['raw']['on'] not in named:
                raise DescriptionError(f'line {it["line"]}: on "{it["raw"]["on"]}": no piece of that name in view {v}')
    return {'places': places, 'views': views}


READY = os.path.join(ROOT, 'story', 'ready-places.txt')      # the furnished rooms any film may ask for by name


def ready(name, n=0, views=False):
    """([pieces], colours) of a ready room: its plan in story/ready-places.txt (`ready: office` under a film's ## plan). views: its cameras instead."""
    if 'ready' not in _READY:
        with open(READY, encoding='utf-8') as f:
            _READY['ready'] = parse(f.read())
    if views:
        return {v: d for v, d in _READY['ready']['views'].items() if d['place'] is _READY['ready']['places'][name.replace(' ', '-')]}
    rooms = {k.replace('-', ' '): v for k, v in _READY['ready']['places'].items()}
    if name not in rooms:
        raise DescriptionError(f'line {n}: no ready room called "{name}" (there are: {", ".join(rooms)})')
    r = rooms[name]
    return [dict(it, raw=dict(it['raw']), line=n) for it in r['plan']['items']], r['colours']


_READY = {}
GENERIC = {'x', 'z', 'depth', 'at', 'detail', 'seed', 'look', 'layer', 'on'}   # words every piece takes
# on NAME: the piece is drawn on, or stands in front of, the piece called NAME in the same view (a window in a tower,
# a Bible on the ledge): their overlap is meant (rule 83). Checked: NAME must be a piece in that view.


def _check(it, kind, n):
    allowed = GENERIC | set(kind['params'])
    for k in it['raw']:
        if k not in allowed:
            raise DescriptionError(f'line {n}: {it["kind"]} takes no "{k}" (it takes: {", ".join(sorted(allowed))})')
    if 'look' in it['raw'] and it['raw']['look'] not in kind.get('looks', {}):
        raise DescriptionError(f'line {n}: {it["kind"]} has no look "{it["raw"]["look"]}" '
                               f'(it has: {", ".join(kind.get("looks", {})) or "none"})')
    if 'depth' not in it['raw'] and not kind.get('overall'):
        raise DescriptionError(f'line {n}: {it["kind"]} needs a depth (metres from the lens)')


def places_file(film):
    return os.path.join(ROOT, 'story', f'{film}-places.txt')


def load(film):
    with open(places_file(film), encoding='utf-8') as f:
        desc = parse(f.read())
    try:                                          # Right first time 3: a phone-size picture of a new or changed view
        import phonelook
        for v, text in phonelook.place_texts(film, desc).items():
            if desc['views'][v].get('ready'):          # a ready room's own camera, passed as it is: nothing new to look at
                continue
            phonelook.made(film, 'place', v, text)
    except Exception as e:                        # the picture is a help, never in the film's way
        print(f'phonelook: no picture ({e})', file=sys.stderr)
    return desc


# ---------------------------------------------------------------------------------------------- colours
def colour(s, words):
    from setparts import dk, mix
    s = s.strip()
    v = _nums(s)
    if v is not None:
        if len(v) != 3:
            raise DescriptionError(f'a colour is three numbers: {s}')
        return tuple(int(x) for x in v)
    m = re.fullmatch(r'(.+?)\s*\*\s*(' + NUM + ')', s)
    if m:
        return dk(colour(m.group(1), words), float(m.group(2)))
    m = re.fullmatch(r'(.+?)\s*/\s*(.+?)\s+(' + NUM + ')', s)
    if m:
        return mix(colour(m.group(1), words), colour(m.group(2), words), float(m.group(3)))
    if s in words:
        return words[s]
    import people
    if s in people.COLOURS:
        return people.COLOURS[s]
    raise DescriptionError(f'no colour called "{s}"')


# ---------------------------------------------------------------------------------------------- camera and layers
def level(view):
    from setparts import Level

    class Snapped(Level):
        """Points snapped to a millionth of a pixel: metres written to four places land exactly on the pixel
        the painter meant (float noise put an edge at 120.0000001 and moved a whole row)."""
        def p(self, x, d, z=0.0):
            X, Y = Level.p(self, x, d, z)
            return round(X, 6), round(Y, 6)
    c = view['camera']
    if c.get('tilt'):
        return LevelCam(c['up'], c['horizon'], c['lens'], c.get('centre', 540.0), c['tilt'])
    return Snapped(c['up'], c['horizon'], c['lens'], c.get('centre', 540.0))


def depth_of(it):
    d = it['raw'].get('depth')
    if d is None:
        return None
    r = _range(d)
    return r[0]


def layer_of(view, it):
    """back (behind everyone), mid (between the view's people), front (nearer than all of them); overall pieces
    (a light over the whole picture) and a piece's own `layer` line go where they say."""
    if 'layer' in it['raw']:
        return it['raw']['layer']
    d = depth_of(it)
    if d is None:
        return 'front'
    ds = list(view['people'].values())
    if not ds or d >= max(ds):
        return 'back'
    if d < min(ds):
        return 'front'
    return 'mid'


def _range(s):
    m = re.fullmatch(rf'\s*({NUM})\s+to\s+({NUM})\s*', s)
    if m:
        return float(m.group(1)), float(m.group(2))
    v = _nums(s)
    if v is None or len(v) != 1:
        raise DescriptionError(f'not a number or "A to B": {s}')
    return v[0], v[0]


# ---------------------------------------------------------------------------------------------- draw
class Piece:
    """One placed piece: its kind's look, its metres turned into the kind's own drawing units (local px at the kind's
    REF pixels per metre) through the view's camera."""

    def __init__(self, view, it, words):
        import places_parts as PP
        self.view, self.it, self.words = view, it, words
        self.kind = PP.KINDS[it['kind']]
        __import__('propsheet').need_photo(it['kind'])   # Sam's Y (7 Dec): a new prop kind is drawn from its photo
        raw = it['raw']
        self.L = level(view)
        self.d0, self.d1 = _range(raw['depth']) if 'depth' in raw else (None, None)
        self.detail = float(raw.get('detail', 1.0))
        look = self.kind['looks'].get(raw.get('look'), {})
        self.ref = look.get('ref', self.kind['ref'])
        self.k = 1.0                                  # a piece with no trim (ref None) keeps the house's lines
        if self.d0 is not None and self.ref:
            self.k = self.L.ppm(self.d0 or .01) * self.detail / self.ref
            if abs(self.k - 1.0) < 1e-3:
                self.k = 1.0                          # within 0.1% of its drawn size: as drawn (no visible change)
        if 'at' in raw:
            ax, az = _nums(raw['at'])
            self.x0 = self.x1 = ax
            self.z0 = self.z1 = az
        else:
            self.x0, self.x1 = _range(raw['x']) if 'x' in raw else (0.0, 0.0)
            self.z0, self.z1 = _range(raw['z']) if 'z' in raw else (0.0, 0.0)
        if self.kind.get('size'):
            self._stand(raw)
        c = view['camera']
        # a turned camera (at X D, facing A): a kind marked plan=True is written in the PLAN's metres and turned into
        # the camera's here; every other piece stays in the camera's own frame. No turn: the plan is the camera's.
        # Chat 9: a plan kind takes this one true-depth path for EVERY camera, turned or not (a second, square-on
        # path drifted: shot 1's cot lacked its legs' inner sides and the pillow's end, which the lens does see).
        self.turned = bool(self.kind.get('plan'))
        ax, ad = c.get('at', (0.0, 0.0)) if self.turned else (0.0, 0.0)
        fa = math.radians(c.get('facing', 0.0)) if self.turned else 0.0
        self.cam_at = (ax, ad, c['up'])                # the lens on the plan: x, depth, height (m)
        self._f, self._r = (math.sin(fa), math.cos(fa)), (math.cos(fa), -math.sin(fa))
        if self.d0 is not None and (not self.turned or self.cam_d(self.x0, self.d0) > 0.05):
            self.ox, self.oy = self.L.p(*self.cam_xd(self.x0, self.d0), self.z1)
        else:
            self.ox, self.oy = 0.0, 0.0
        self.args = self._args()
        self._raw_seen = repr(sorted(self.it['raw'].items()))

    def _stand(self, raw):
        """A kind with a real size (places_furniture), placed by the middle of its foot and the way it faces: its box on the
        plan comes from that size, so the painter's order, the people and the checks all know where it really is. A wall
        piece's `depth` (or its x, on a side wall) is the wall itself; it stands out from it into the room."""
        if 'at' not in raw:
            raise DescriptionError(f'line {self.it["line"]}: {self.it["kind"]} is placed by its middle: at X Z, depth D')
        self.true = self.kind['sizes'](raw) if self.kind.get('sizes') else self.kind['size']            # sizes: a kind whose real size hangs on its words (a binder shut or open)
        self.real = tuple(float(raw.get(k, v)) for k, v in zip(('wide', 'deep', 'high'), self.true))
        way = raw.get('faces', 'us')
        if way not in FACES:
            raise DescriptionError(f'line {self.it["line"]}: faces {way}: say us, away, left or right')
        self.ang = math.radians(FACES[way] + float(raw.get('turn', 0)))
        self.mid = (self.x0, self.d0, self.z0)
        w, dp, h = self.real
        s, c = math.sin(self.ang), math.cos(self.ang)
        back = 0.0 if self.kind.get('wall') else dp / 2
        q = [(u * c + v * s, -u * s + v * c) for u in (-w / 2, w / 2) for v in (back - dp, back)]
        x, d = self.x0, self.d0
        self.x0, self.x1 = x + min(a for a, _ in q), x + max(a for a, _ in q)
        self.d0, self.d1 = d + min(b for _, b in q), d + max(b for _, b in q)
        self.z1 = self.z0 + h

    def fresh(self):
        """Coplifting chat 7 (Sam: the robber's bottle "suddenly appears in his hand ... not one of the objects
        before him"): paint_with keeps its pieces between frames, so a setting changed over time (a fridge's `gone`,
        a door's `open`) was never read again and the change silently did nothing. Re-read the settings when the
        piece's line changed since they were last read."""
        seen = repr(sorted(self.it['raw'].items()))
        if seen != self._raw_seen:
            keep = {k: self.args[k] for k in ('feed', 'through') if k in self.args}
            self.args, self._raw_seen = self._args(), seen
            self.args.update(keep)
        return self

    def cam_xd(self, x, d):
        """A plan point (x, depth) as the camera's (across, depth)."""
        if not self.turned:
            return x, d
        rx, rd = x - self.cam_at[0], d - self.cam_at[1]
        return rx * self._r[0] + rd * self._r[1], rx * self._f[0] + rd * self._f[1]

    def cam_d(self, x, d):
        return self.cam_xd(x, d)[1]

    def P(self, x, z, d=None):
        """A point in metres, in the piece's own drawing units (from its anchor, at its scale)."""
        cx, cd = self.cam_xd(x, self.d0 if d is None else d)
        X, Y = self.L.p(cx, cd, z)
        return (round((X - self.ox) / self.k, 6), round((Y - self.oy) / self.k, 6))

    def poly3(self, pts, near=0.08):
        """A flat polygon of plan points (x, z, d), cut where it passes behind the lens (camera depth < near), in
        the piece's own units; [] when none of it is in front."""
        q = [(self.cam_xd(x, d), z) for x, z, d in pts]
        out = []
        away = getattr(self.L, 'along', None)          # a tilted camera: how far along the lens, not across the floor
        far = lambda c, z: c[1] if away is None else away(c[1], z)                    # noqa: E731
        for i in range(len(q)):
            (a, za), (b, zb) = q[i], q[(i + 1) % len(q)]
            fa, fb = far(a, za), far(b, zb)
            ina, inb = fa >= near, fb >= near
            if ina:
                out.append((a[0], za, a[1]))
            if ina != inb:
                u = (near - fa) / (fb - fa)
                out.append((a[0] + (b[0] - a[0]) * u, za + (zb - za) * u, near if away is None else a[1] + (b[1] - a[1]) * u))
        res = []
        for cx, z, cd in out:
            X, Y = self.L.p(cx, cd, z)
            res.append((round((X - self.ox) / self.k, 6), round((Y - self.oy) / self.k, 6)))
        return res if len(res) >= 3 else []

    def sees(self, x, z, d, nx, nz, nd):
        """Whether the lens is on the outer side of a face through plan point (x, z, d) with outward normal
        (nx, nz, nd)."""
        cx, cd, cz = self.cam_at
        return (cx - x) * nx + (cz - z) * nz + (cd - d) * nd > 0

    def screen(self, X, Y):
        """A point on the screen (world px at zoom 1: the picture's edges, the canvas's corners) in own units."""
        return (round((X - self.ox) / self.k, 6), round((Y - self.oy) / self.k, 6))

    def M(self, m):
        """A length in metres at the piece's depth, in its own units."""
        return round(m * self.L.ppm(self.d0 or .01) / self.k, 6)

    def _args(self):
        kind, raw = self.kind, self.it['raw']
        a = dict(kind.get('defaults', {}))
        if 'look' in raw:
            a.update({k: v for k, v in kind['looks'][raw['look']].items() if k != 'ref'})
        for k, typ in kind['params'].items():
            if k not in raw:
                continue
            v = raw[k]
            try:
                if typ == 'c':
                    a[k] = colour(v, self.words)
                elif typ == 'm':
                    a[k] = self.M(float(v))
                elif typ == 'n':
                    a[k] = float(v)
                elif typ == 'pt':
                    xz = _nums(v)
                    a[k] = self.P(xz[0], xz[1], xz[2] if len(xz) > 2 else None)
                elif typ == 'pts':
                    a[k] = [self.P(*_nums(q)) for q in v.split(';')]
                elif typ == 'nums':
                    a[k] = _nums(v)
                elif typ == 's':
                    a[k] = v.strip('"')
                elif typ == 'r':
                    lo, hi = _range(v)
                    a[k] = (self.M(lo), self.M(hi))
                else:
                    raise DescriptionError(f'{k}: unknown param type {typ}')
            except (TypeError, ValueError) as e:
                raise DescriptionError(f'line {self.it["line"]}: {k} {v}: {e}')
        for k, v in list(a.items()):                  # colours named in the looks come from the place's colours
            if isinstance(v, str) and kind['params'].get(k) == 'c':
                a[k] = colour(v, self.words)
        a['seed'] = int(raw['seed']) if 'seed' in raw else a.get('seed', 0)
        a['w'] = round((self.x1 - self.x0) * self.L.ppm(self.d0 or .01) / self.k, 6) if self.d0 is not None else 0.0
        a['h'] = round((self.z1 - self.z0) * self.L.ppm(self.d0 or .01) / self.k, 6) if self.d0 is not None else 0.0
        a['ppm'] = round(self.L.ppm(self.d0 or .01) / self.k, 6) if self.d0 is not None else 1.0
        a['piece'] = self
        return a

    def draw(self, img, cam, t):
        import body as B
        lc = B.Local(cam, self.ox, self.oy, self.k)
        pen, fn = B.Pen(img, lc), self.kind['fn']
        pen.full = getattr(sys.modules.get(fn.__module__), 'LW', B.Pen.full)      # this module's own number for an outline (houseline.py)
        fn(pen, img, lc, self.args, t)

    def screen_box(self):
        """The front face's box on the screen (world px at zoom 1), for the checks."""
        if self.d0 is None:
            return None
        if 'box' in self.kind:                       # a kind that knows its own drawn extent (local units)
            bx0, by0, bx1, by1 = self.kind['box'](self.args)
            return (self.ox + bx0 * self.k, self.oy + by0 * self.k, self.ox + bx1 * self.k, self.oy + by1 * self.k)
        if self.d0 < .05 or self.turned and min(self.cam_d(x, self.d0) for x in (self.x0, self.x1)) < .05:      # level with the lens or behind it (the front wall of a ready room): not in the picture
            return None
        a, b = self.L.p(self.x0, self.d0, self.z1), self.L.p(self.x1, self.d0, self.z0)
        return (a[0], a[1], b[0], b[1])


FACES = {'us': 0, 'left': 90, 'away': 180, 'right': 270}     # which way a piece's front looks -> the way whoever faces it looks


def pieces(desc, view):
    v = desc['views'][view]
    return [Piece(v, it, v['place']['colours']) for it in v['items']]


def _box3(p):
    """A turned piece's box on the plan (x0, x1, z0, z1, d0, d1); None if it has no depth."""
    if p.d0 is None:
        return None
    d1 = p.d1 if p.d1 is not None else p.d0
    if p.it['kind'] == 'grated window':
        d1 = p.d0 + float(p.args.get('deep', 0.45))
    if p.kind.get('band'):                       # a band of water rises and falls: whatever floats beside it is parted from it by distance, never by height (Patriots 2, 25 Dec)
        return (min(p.x0, p.x1), max(p.x0, p.x1), min(p.z0, p.z1), max(p.z0, p.z1) + 1.5, min(p.d0, d1), max(p.d0, d1))
    if p.it['kind'] == 'ceiling dome':          # Coplifting, Sam 18 Dec: a dome hangs BELOW the ceiling; its box sat at
        r = float(p.args.get('r', 0.08))        # the ceiling's own height, so the tile joints (at 2.998) were painted
        return (p.x0 - r, p.x0 + r, p.z0 - r, p.z0 - 0.003, p.d0 - r, p.d0 + r)   # over it from below
    return (min(p.x0, p.x1), max(p.x0, p.x1), min(p.z0, p.z1), max(p.z0, p.z1), min(p.d0, d1), max(p.d0, d1))


def _behind(a, b, o):
    """+1 when box a is further from the lens o (x, z, d) than box b along a plane that parts them (a painted first),
    -1 the other way, 0 when no plane parts them (one inside the other: a window in its wall) or the planes disagree
    (then they cannot overlap on screen)."""
    votes = set()
    for k in range(3):
        a0, a1, b0, b1 = a[2 * k], a[2 * k + 1], b[2 * k], b[2 * k + 1]
        if a1 <= b0 + 1e-3:                      # a below b on this axis: a lens on b's side of the gap sees b
            if o[k] > b0 - 1e-3:                 # in front; a lens inside the gap sees them apart (no vote)
                votes.add(1)
            elif o[k] < a1 + 1e-3:
                votes.add(-1)
            else:
                return 0                         # Coplifting chat 5: the lens inside the gap: every ray to a goes one
        elif b1 <= a0 + 1e-3:                    # way, every ray to b the other, so they never overlap on screen and
            if o[k] > a0 - 1e-3:                 # must not vote on another axis (a chair -> ceiling dome -> side wall
                votes.add(-1)                    # chain painted the seating wall over the chairs in camera B)
            elif o[k] < b1 + 1e-3:
                votes.add(1)
            else:
                return 0
    return votes.pop() if len(votes) == 1 else 0


def _dark_between(order):
    """A `night behind` (a kind with dims=True) sinks what is further from the lens than itself, and nothing nearer: it is laid between the two, whatever the order of pieces that never
    touch each other came out as (the desk he sat at went dark with the wall: Patriots 2, 25 Dec). order: [('piece', p) or ('actor', draw)] far to near; people always come after it."""
    for q in [q for q in order if q[0] == 'piece' and q[1].kind.get('dims')]:
        far = lambda p: p.cam_d(.5 * (p.x0 + p.x1), .5 * (p.d0 + p.d1))                      # noqa: E731
        back = [o for o in order if o[0] == 'piece' and o is not q and o[1].d0 is not None and (o[1].it['kind'] in _ROOMS or far(o[1]) > far(q[1]))]
        ids = {id(o[1]) for o in back} | {id(q[1])}
        order = back + [q] + [o for o in order if id(o[1]) not in ids]
    return order


def turned_order(ps, actors=()):
    """Patriot 5, 28 Nov (Sam: "Why is the prison on stilts", note 17): on an angled camera a piece's plan depth says
    nothing about its distance from the lens, so a hand order in the set file was the only fix. Shared since chat 14:
    the turned pieces with a depth are put far to near by the planes that part their boxes (the lens on one side of a
    plane sees what is on that side in front); boxes no plane parts (a window in its wall, a room round its contents)
    keep the file's order. [(key, piece)] in painting order, the keys camera depths falling far to near, so a film's
    actors slot in by their own depth. Pieces not turned, or with no depth, are not passed in."""
    # actors (Coplifting chat 5): [(plan box, tag)] sorted WITH the pieces by the same tests (a person is a box too);
    # then the answer is [('piece', p) or ('actor', tag)] in painting order.
    n = len(ps) + len(actors)
    if not ps:
        return []
    o = None
    boxes = [_box3(p) for p in ps] + [b for b, _ in actors]
    kinds = [p.it['kind'] for p in ps] + ['actor'] * len(actors)
    o = (ps[0].cam_at[0], ps[0].cam_at[2], ps[0].cam_at[1])          # x, z (height), d: the boxes' own axes
    dist = [ps[0].cam_d(0.5 * (b[0] + b[1]), 0.5 * (b[4] + b[5])) for i, b in enumerate(boxes)]
    after = [set() for _ in range(n)]                                  # i -> pieces painted after i
    need = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            s = _behind(boxes[i], boxes[j], o)
            ri, rj = kinds[i] in _ROOMS, kinds[j] in _ROOMS
            if ri != rj and (kinds[i if ri else j] in _GROUND or _inside(boxes[j] if ri else boxes[i], boxes[i] if ri else boxes[j])):
                s = 1 if ri else -1                    # Coplifting chat 4: a room before what stands in it (a sign
            oi, oj = kinds[i] in _OPENINGS, kinds[j] in _OPENINGS
            if oi != oj and not _apart(boxes[i], boxes[j], 0.01):
                s = 1 if oj else -1                                    # an opening over the wall it is cut in
            fi, fj = kinds[i] in _LAID, kinds[j] in _LAID
            if fi != fj and not ri and not rj and not _apart(boxes[i], boxes[j], 0.02):
                s = 1 if fi else -1                                    # a rug before whatever stands on it
            if s == 0 and not ri and not rj and 'size' in PK(ps, i) and 'size' in PK(ps, j):
                s = _nudged(boxes[i], boxes[j], o)                     # a chair tucked a little under its desk: parted by
            if s == 0 and not ri and not rj:                           # the plane they overlap least across
                if _apart(boxes[i], boxes[j]):
                    continue                                           # parted, but neither can cover the other
            a, b = (i, j) if s >= 0 else (j, i)                        # no plane: the file's order
            if b not in after[a]:
                after[a].add(b)
                need[b] += 1
    out, left = [], set(range(n))
    while left:
        ready = [i for i in left if need[i] == 0]
        i = min(ready) if ready else max(left, key=lambda q: dist[q])  # a loop of three (rare): the furthest first
        left.discard(i)
        for b in after[i]:
            need[b] -= 1
        out.append(i)
    if actors:
        return [('piece', ps[i]) if i < len(ps) else ('actor', actors[i - len(ps)][1]) for i in out]
    # Coplifting chat 5: a piece round the lens (the room, a floor or ceiling, a side wall running past it) or wholly
    # behind it has no distance an actor can stand in front of or behind: it keeps the key so far. Before, the shop's
    # room (its middle 0.3 m from camera A) made every later piece "nearer" than the manager, painting her over.
    def near_far(b):
        ds = [ps[0].cam_d(x, d) for x in (b[0], b[1]) for d in (b[4], b[5])]
        return min(ds), max(ds)
    keys, k = [], float('inf')
    for i in out:
        lo, hi = near_far(boxes[i])
        if hi > 0.05 and not (lo <= 0.3 and ps[i].it['kind'] in _ROOMS | _SURFACES):
            k = min(k, dist[i])
        keys.append(k)
    return [(keys[q], ps[i]) for q, i in enumerate(out)]


def PK(ps, i):
    """The kind of piece i (nothing for a person, who comes after the pieces)."""
    return ps[i].kind if i < len(ps) else {}


def _nudged(a, b, o, most=.3):
    """_behind for two pieces of furniture that overlap a little on the plan (under `most` m on some axis across the floor)."""
    k = min((0, 2), key=lambda k: min(a[2 * k + 1], b[2 * k + 1]) - max(a[2 * k], b[2 * k]))
    over = min(a[2 * k + 1], b[2 * k + 1]) - max(a[2 * k], b[2 * k])
    if not 0 <= over <= most:
        return 0
    a, b = list(a), list(b)
    m = (min(a[2 * k + 1], b[2 * k + 1]) + max(a[2 * k], b[2 * k])) / 2
    lo, hi = (a, b) if a[2 * k] + a[2 * k + 1] < b[2 * k] + b[2 * k + 1] else (b, a)
    lo[2 * k + 1] = hi[2 * k] = m
    return _behind(a, b, o)


_ROOMS = {'ambulance', 'plan room', 'room', 'dressed room', 'street', 'commons chamber', 'full benches'}
_GROUND = {'street', 'commons chamber', 'full benches'}                                                               # the outdoors itself, sky to kerb: before everything, houses beside it too
_LAID = {'rug', 'sunlight'}                                                        # laid flat on the floor under the furniture
_SURFACES = {'floor tiles', 'slats', 'floor', 'carpet', 'ceiling'}     # laid across a room: the lens can stand over them


def _inside(a, b, tol=1e-3):
    """Whether box a lies within box b (touching its faces counts)."""
    return all(a[2 * k] >= b[2 * k] - tol and a[2 * k + 1] <= b[2 * k + 1] + tol for k in range(3))


_OPENINGS = {'grated window', 'window', 'barred window', 'street window', 'arched window', 'door', 'double doors'}


def _apart(a, b, gap=-1e-3):
    """Whether two boxes are parted on some axis by more than `gap` m (default: touching counts as parted)."""
    return any(b[2 * k] - a[2 * k + 1] > gap or a[2 * k] - b[2 * k + 1] > gap for k in range(3))


LENS_ORDER = [True]        # kit tests switch it off to remake the old plan-depth order (Sam's "stilts" still)


def _reorder(ps):
    """ps with its turned, depth-given pieces put in turned_order, each in one of the slots they held; the others
    keep their places."""
    slots = [k for k, p in enumerate(ps) if p.turned and p.d0 is not None]
    if len(slots) < 2 or not LENS_ORDER[0]:
        return ps
    order = [p for _, p in turned_order([ps[k] for k in slots])]
    out = list(ps)
    for k, p in zip(slots, order):
        out[k] = p
    return out


def painter(desc, view, layer):
    v = desc['views'][view]
    chosen = [p for p in pieces(desc, view) if layer_of(v, p.it) == layer]
    if 'facing' in v['camera']:
        chosen = _reorder(chosen)                    # chat 14: an angled camera's pieces by the lens
    if not chosen:
        return None

    def paint(img, cam, t=0.0, feed=None):
        import cover                                  # could-not-test (22 Nov): each piece handed to the checks as
        cover.view(v, cam)                                 # its own layer at its own depth (nothing when not recording)
        for p in chosen:
            p.args['feed'] = feed                     # a TV's picture, passed in by the film (its `tv` view)
            with cover.piece(img, p):
                p.draw(img, cam, t)
    return paint


_SORTED = {}


def paint_with(img, desc, view, cam, t, actors, layers=('back', 'mid'), feed=None, beyond=None):
    """A view's pieces in `layers` and the film's actors painted together, far to near (Open Wounds, 24 Nov: a man on
    a scaffold lift goes between its inner and outer frames, a wolf on the dirt behind the skip). actors: [(depth m,
    draw(img))]; a piece is at its `depth` (the near end of a range); equal depths keep the file's order, pieces first.
    Pieces with no depth, or an explicit `layer`, keep their layer's place (painted after, as painter() does).
    beyond: [draw(img)] for whoever is seen THROUGH an opening (Open Wounds chat 12: guests in the corridor behind the
    double doors): a piece with a space beyond (double doors) calls them after that space and before its own frame
    and leaves, so the leaves swinging into the room pass in front of them (rule 5). They clip to the opening."""
    import cover
    v = desc['views'][view]
    key = (id(desc), view, tuple(layers), LENS_ORDER[0])
    if key not in _SORTED:
        ps = [p for p in pieces(desc, view) if layer_of(v, p.it) in layers]
        turned = [p for p in ps if p.turned and p.d0 is not None and not p.kind.get('overall')]       # (a light over the whole picture is laid last, over the people too, wherever its lamp stands: Patriots 2, 24 Dec) chat 14: an angled camera's pieces go by
        if 'facing' in v['camera'] and len(turned) > 1 and LENS_ORDER[0]:                  # the lens (turned_order), layer line or not
            ids = {id(p) for p in turned}
            _SORTED[key] = ([(depth_of(p.it), p) for p in ps if id(p) not in ids and depth_of(p.it) is not None
                             and 'layer' not in p.it['raw']] + turned_order(turned),
                            [p for p in ps if id(p) not in ids and (depth_of(p.it) is None or 'layer' in p.it['raw'])])
        else:
            _SORTED[key] = ([(depth_of(p.it), p) for p in ps if depth_of(p.it) is not None and 'layer' not in p.it['raw']],
                            [p for p in ps if depth_of(p.it) is None or 'layer' in p.it['raw']])
    deep, rest = _SORTED[key]
    todo = [(d, 0, k, ('piece', p)) for k, (d, p) in enumerate(deep)]
    if actors and all(getattr(p, 'turned', False) for _, p in deep) and 'facing' in v['camera']:
        order = _slot_actors(deep, actors)            # Coplifting chat 5: a turned camera's people slotted in by count
    else:
        todo += [(a[0], 1, k, ('actor', a[1])) for k, a in enumerate(actors)]
        order = [q[3] for q in sorted(todo, key=lambda q: (-q[0], q[1], q[2]))]
    order = _dark_between(order)
    cover.view(v, cam)
    order = _kept_back(img, key, cam, order) if feed is None and beyond is None and cover.REC[0] is None else order
    for what, it in order:
        if what == 'piece':
            it.fresh()
            it.args['feed'] = feed
            it.args['through'] = beyond
            with cover.piece(img, it):
                it.draw(img, cam, t)
        else:
            it(img)
    for p in rest:
        p.fresh()
        p.args['feed'] = feed
        p.args['through'] = beyond                    # chat 8: a window on its own layer still shows who is beyond
        with cover.piece(img, p):
            p.draw(img, cam, t)


_STILL = {'asked': None, 'pages': {}}      # the set behind everybody, as last drawn: (what it was drawn from) -> its picture


def _still(kind):
    """Whether a kind can never change with time: its drawing never reads `t` (nor a TV's `feed`, nor who is `through` it)."""
    if 'still' not in kind:
        c = kind['fn'].__code__
        lazy = {'t', 'feed', 'through'}
        import dis
        read = [i.argval for i in dis.get_instructions(c) if 'LOAD' in i.opname]                      # Python 3.13 loads two names in one step and gives them as a pair: read as one word, `t` was missed, and the fireworks stood
        reads = {q for v in read for q in (v if isinstance(v, tuple) else (v,)) if isinstance(q, str)} | {q for q in c.co_consts if isinstance(q, str)}      # still in the sky as soon as the camera did (Auld Lang Syne, 31 Dec)
        kind['still'] = not c.co_freevars and not (reads | set(c.co_cellvars)) & lazy
    return kind['still']


def _kept_back(img, key, cam, order):
    """Places and props job, 24 Dec: the pieces behind the first person are drawn once for as long as the camera stands still, then laid down as a picture (a talking shot drew its
    whole room again for every mouth). Returns what is left to draw. Only pieces that cannot move, on an empty page; the settings of each piece are part of what is compared."""
    n = 0
    while n < len(order) and order[n][0] == 'piece' and _still(order[n][1].kind):
        n += 1
    if n < 2 or any(a != b for a, b in (img.getextrema() if len(img.getbands()) > 1 else [img.getextrema()])):
        return order
    now = (key, cam.z, cam.cx, cam.cy, img.size, img.mode, img.getpixel((0, 0)), tuple(repr(sorted(p.it['raw'].items())) for _, p in order[:n]))
    if now in _STILL['pages']:
        img.paste(_STILL['pages'][now])
        return order[n:]
    if _STILL['asked'] != now:                       # a moving camera asks for a new one each time: kept only when asked for twice
        _STILL['asked'] = now
        return order
    for _, p in order[:n]:
        p.fresh()
        p.draw(img, cam, 0.0)
    if len(_STILL['pages']) > 3:
        _STILL['pages'].clear()
    _STILL['pages'][now] = img.copy()
    return order[n:]


def _slot_actors(deep, actors):
    """Coplifting chat 5: a turned camera's people painted in among its pieces. Actors given a plan box, (depth,
    draw, (x0, x1, z0, z1, d0, d1)), are sorted WITH the pieces (turned_order: a person is a box, ordered by the same
    plane test). An actor with no box goes where the fewest pieces are wrongly placed by depth (a running depth key
    had put the back wall over the manager)."""
    ps = [p for _, p in deep]
    boxed = [(a[2], (a[0], a[1])) for a in actors if len(a) > 2]
    order = turned_order(ps, boxed) if boxed else [('piece', p) for p in ps]
    order = [('actor', a[1]) if w == 'actor' else (w, a) for w, a in order]

    def span(p):
        b = _box3(p)
        ds = [p.cam_d(x, d) for x in (b[0], b[1]) for d in (b[4], b[5])]
        return min(ds), max(ds)
    for a in sorted(actors, key=lambda a: -a[0]):            # far to near among themselves (a rope 8 m off was laid over the King at 4.5: Christmas Preach, 25 Dec)
        if len(a) > 2:
            continue
        d, fn = a[0], a[1]
        sp = [span(it) if w == 'piece' else (0.0, 0.0) for w, it in order]
        wrong = lambda i: (sum(1 for lo, hi in sp[:i] if 0.05 < hi < d - 0.02)        # noqa: E731
                           + sum(1 for lo, hi in sp[i:] if lo > d + 0.02))
        i = min(range(len(order) + 1), key=lambda i: (wrong(i), -i))
        order.insert(i, ('actor', fn))
    return order

def install(desc, film_sets):
    """The film's BACK, MID and FRONT tables (the painters it calls) filled from the description."""
    for view in desc['views']:
        for layer, table in (('back', film_sets.BACK), ('mid', film_sets.MID), ('front', film_sets.FRONT)):
            fn = painter(desc, view, layer)
            if fn is not None:
                table[view] = fn
            else:
                table.pop(view, None)


# ---------------------------------------------------------------------------------------------- boxes for the checks
EDGE = (0, 1080)    # a piece reaching past both edges of the picture is a band (a wall, a rail, a floor): not a thing
                    # (was: wider than 80% of the frame, which dropped the judge's bench and the witness box, chat 5d)


def set_boxes(desc, offsets=None):
    """Rule 83's boxes from the pieces themselves (no hand-made list): (VIEW NAME, screen box), each view laid
    `offsets[view]` px to the right so views never overlap; and the meant overlaps (one stands in front of the other
    by 0.2 m or more, or one hangs on the other: the same depth and named in `on`)."""
    boxes, depth, own, on = [], {}, {}, {}
    for i, view in enumerate(desc['views']):
        off = (offsets or {}).get(view, 4000 * (i + 1))
        things = [(p, p.screen_box()) for p in pieces(desc, view)]
        things = [(p, b) for p, b in things if b is not None and not p.kind.get('band')
                  and not (b[0] <= EDGE[0] and b[2] >= EDGE[1])]
        count, seen = {}, {}
        for p, _ in things:
            count[p.it['name']] = count.get(p.it['name'], 0) + 1
        for p, b in things:                          # repeats are numbered in drawing order: 'a tree 1', 'a tree 2'
            nm = p.it['name']
            if count[nm] > 1:
                seen[nm] = seen.get(nm, 0) + 1
                nm = f'{nm} {seen[nm]}'
            nm = f'{view} {nm}'
            boxes.append((nm, (b[0] + off, b[1], b[2] + off, b[3])))
            depth[nm], own[nm], on[nm] = p.d0, p.it['name'], p.it['raw'].get('on')
    meant = []
    for i, (a, ba) in enumerate(boxes):
        for b, bb in boxes[i + 1:]:
            if a.split()[0] != b.split()[0]:
                continue
            if abs(depth[a] - depth[b]) >= 0.2:
                meant.append((a, b, f'{a} stands {abs(depth[a] - depth[b]):.1f} m from {b} (their depths)'))
            elif on[a] == own[b] or on[b] == own[a]:
                meant.append((a, b, f'{a} and {b}: one is on the other (its "on")'))
    return boxes, meant


# ---------------------------------------------------------------------------------------------- the catalogue tile
def picture(view, film='blessed'):
    """One view painted by the kit alone from the film's places file (no cast, no film code): every layer far to near
    through the engine's camera at zoom 1 (the catalogue's tile; rough.py's place tile). Tool audit chat 4 (3 Dec):
    until then it painted through the finished film's own sets file (Blessed's), so a film with no code had none."""
    import body as B
    desc = load(film)
    img = B.canvas((0, 0, 0))
    paint_with(img, desc, view, B.Cam(1.0), 0.0, [], layers=('back', 'mid', 'front'))
    return img


# ---------------------------------------------------------------------------------------------- lines for the page
def lines(film):
    """The places file for the page: (line number, 'VIEW: KIND (NAME)') for every piece, so a note on a place finds
    its line (page.py find) and the chat opens that one line, not the file (a note changes a line, not the set's code)."""
    p = places_file(film)
    if not os.path.exists(p):
        return []
    out, view = [], ''
    for n, raw in enumerate(open(p, encoding='utf-8'), 1):
        ln = raw.split('  #')[0].strip()
        if re.match(r'##\s*plan\b', ln):
            view = 'plan'
            continue
        m = re.match(r'##\s*view:\s*([^\s(]+(?: [^\s(]+)*)\s*(?:\(([^)]*)\))?', ln)
        if m:
            view = m.group(1) + (f' ({m.group(2)})' if m.group(2) else '')
            continue
        if not ln or ln.startswith('#') or not view:
            continue
        m = re.match(r'([a-z][a-z ]*?):\s*(.*?)(?:\(([^)]*)\))?$', ln)
        if m and m.group(1) not in ('camera', 'people', 'refs', 'colours'):
            kind, name = m.group(1), m.group(3) or m.group(1)
            out.append((n, f'{view}: {name}' if kind.split()[-1] in name else f'{view}: {kind} ({name})'))
    return out


def main(argv):
    cmd = argv[0]
    if cmd == 'describe':
        print('\n'.join(f'{n}: {s}' for n, s in lines(argv[1])))
    else:
        raise SystemExit(__doc__)


# ---------------------------------------------------------------------------------------------- the level camera
CHEST = 1.0          # m over their own floor: where a person's size and place are taken from when the camera looks up or down


class LevelCam:
    """A level camera: height `up` m, horizon row, lens px; x across, d forward from the lens, z up (metres).
    (Lifted from milburn_sets into the places kit, 24 Nov, so new films need not load a finished film's file.)
    tilt (House of Commons, 24 Dec): degrees the lens looks up (+) or down (-); `horizon` is then the row its middle looks at. d stays the distance across the
    floor: along one line of sight whatever is further across the floor is further along the lens too, so everything that compares distances is right as it is."""
    def __init__(self, up, horizon, lens, centre=540.0, tilt=0.0):
        import math as m                                    # (this class is read by files that load only it)
        self.up, self.hz, self.L, self.c, self.tilt = up, horizon, lens, centre, tilt
        self.cb, self.sb = m.cos(m.radians(tilt)), m.sin(m.radians(tilt))
        if tilt:                                            # the names the painters know (setparts.Level)
            self.h, self.f, self.cx = up, lens, centre

    def along(self, d, z):
        """How far along the lens a place d away across the floor and z up is."""
        return d if not self.tilt else d * self.cb + (z - self.up) * self.sb

    def p(self, x, d, z=0.0):
        if not self.tilt:
            return self.c + x * self.L / d, self.hz - (z - self.up) * self.L / d
        a = d * self.cb + (z - self.up) * self.sb
        return self.c + x * self.L / a, self.hz - ((z - self.up) * self.cb - d * self.sb) * self.L / a

    def ppm(self, d, up=0.0):
        """Dots to a metre at d, for somebody whose feet are `up`."""
        return self.L / d if not self.tilt else self.L / max(.05, self.along(d, up + CHEST))

    def foot(self, x, d, up, hang=CHEST):
        """Where an upright drawing of somebody has its feet: hung from a place `hang` m up their body (the chest; the seat, for a sitter), so that part is exactly where the camera sees it."""
        if not self.tilt:
            return self.p(x, d, up)
        X, Y = self.p(x, d, up + hang)
        return X, Y + hang * self.ppm(d, up)

    @classmethod
    def of(cls, desc, view):
        """The camera a places file gives a view (its `camera:` line)."""
        v = desc['views'][view]['camera']
        return cls(v['up'], v['horizon'], v['lens'], v.get('centre', 540.0), v.get('tilt', 0.0))   # chat 13b: a moved centre kept


if __name__ == '__main__':
    main(sys.argv[1:])
