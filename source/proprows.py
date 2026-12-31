#!/usr/bin/env python3
"""MAP  proprows: EVERY THING A FILM DRAWS IS IN ITS LIST, put there by the tool that draws the film (Sam's go, 25 Dec 2026).

Why: Vetoed's pistol came out 1.8 times too big; the size and photo of a prop were looked at only when somebody had given it a row in the film's list (notes/FILM.md, "Plan extras"), and nobody notices a row that is
not there. A film made from its words knows what it draws, so film_plan puts the row in by itself, with the real size, whenever its stills, check or video are made, and says so (`DONE FOR YOU`).
`CANNOT TELL` is said only when nobody has told it what a thing is, or how big a real one is. It is never a fault and never stops anything.

WHAT IT SEES
  held(F) ....... what hands hold, the kit's chairs, a rope hauled on, a mug dropped in a fall: from the plan
  pieces(F) ..... every piece of every place a shot looks at, one row a kind (rooms, floors, skies and lights are not props)
  extras(F, g) .. the film's OWN drawing, extra(): each different thing it lays in is drawn at a few moments on a blank page and watched (Watch): which function drew it, and how big it came out in metres at its distance.
                  A function of the shared kit is known by name (KIT); one of the film's own is known when its name is a thing of sizes.SIZES (`def pistol`); any other gets a row with `?` to be answered
NOT SEEN  a thing that shows for a moment between those (a puff of dust) | a thing drawn by a function that also draws another | whether it LOOKS like the real thing (its photo and a look do that) | clothes and what is worn |
          its size, where extra() gives a wrong distance for it | things a crowd of the set holds up

THE ROW  | the mug | KNOWN prop, drawn in blocks_poses.mug | mug; 0.09 x 0.10 m | photo ...; put in by film_plan | drawn |      propsheet.plan_sizes reads it as any other row; a set piece says "set piece" (its photo and size are kept by places
  and physical already). To answer a `?`: write its kind (sizes.SIZES) and 1x, or `-` when it is no thing with a size (dust, light, a mark). Whatever a chat or Sam wrote in a row stays; the tool's own rows follow the film.

    python3 source/proprows.py FILM          what would be put in, and nothing written (FILM: head_shake, christmas_preach)
"""
import hashlib
import json
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MARK = 'put in by film_plan'
LIGHT = {'screen light', 'night', 'moonbeam', 'flicker', 'flood light', 'night behind', 'cloud', 'oval', 'sunlight'}           # light and weather: no size
ANY = {'hung stars', 'wall picture', 'wall sign', 'wall board', 'wall rail', 'blue fascia', 'picture band', 'rug', 'pot plant', 'terrace', 'shop row', 'street tree', 'oak bookcase', 'library gallery', 'library carpet'}      # real ones come in every size
# what a kit function draws, for a film's own extra(): (name, its kind in sizes.SIZES, its size when that is not to be read off the picture). None: no thing with a size (light, dust, a mark, a person: his size is blocks_people's)
KIT = {'arceus.draw': ('Arceus', 'arceus', None), 'blocks_haul.draw': ('the rope', 'hauling rope', 'RR'), 'blocks_haul.rope': ('the rope', 'hauling rope', 'RR'), 'arceus.noose': ('the rope', 'hauling rope', None), 'arceus.hitch': ('the rope', 'hauling rope', None), 'blocks_haul.marks': None, 'blocks_haul.spray': None,
       'blocks_haul.window': None, 'blocks_haul.own': None, 'blocks_flat.person': None, 'blocks_people.draw': None, 'blocks_flat.chair': ('the kit\'s chair', 'side chair', None),
       'cosmic.star': None, 'cosmic.circle': None, 'cosmic.hole': None, 'cosmic.snap': None, 'cosmic.loose': None, 'cosmic.spin': None, 'cosmic.night': None, 'kit.glow': None}
NO_INK = {'__init__', 'mask', 'P', 'S', 'thing'}                                                                    # the pen taken up, not a stroke
PENS = {'blocks_flat', 'blocks_body', 'body', 'kit', 'setparts', 'places_parts', 'camera', 'places', 'rustic'}       # a call of these is a stroke of the pen, not a thing, unless KIT names it


def real(kind):
    """(wide, tall) of a real one, metres: sizes.SIZES, or a place piece's own real size; None when nobody has said."""
    import sizes
    if kind in sizes.SIZES:
        return sizes.SIZES[kind]
    import places_parts as PP
    s = PP.KINDS.get(kind, {}).get('size')
    return (s[0], s[2]) if s else None


def by_name(words):
    """The kind of sizes.SIZES (or of a hand) that a function is named after: `pistol`, `the_mug`; None for any other."""
    import physical
    import sizes
    q = re.sub(r'\d+$', '', re.sub(r'^(draw|the|a|my)_', '', words.lower())).replace('_', ' ').strip()
    return physical.REAL.get(q) or (q if q in sizes.SIZES and q not in ('person', 'child') else None)


# ------------------------------------------------------------------------------------------------ what the plan names
def held(F):
    import physical as PH
    import blocks_people as P
    out = {}

    def add(key, name, kind, size):
        out.setdefault(key, dict(key=key, name=name, kind=kind, size=size, set=False))
    fall = [m.group(1) for w in F.cast for k in F.moves[w] if k['kind'] == 'does' for m in re.finditer(r'drops (\w+)', k['what'])]
    for kind in dict.fromkeys([v['kind'] for w in F.cast for k in F.K[w]['holds'] for v in k['held'].values()] + fall + [q for w in F.cast for k in F.K[w]['plays'] for q in {'aeroplane': ['toymissile'], 'toys big': ['toymissile', 'toyjet'], 'toys near': ['toymissile', 'toyjet'], 'medal': ['medal']}.get(k['what'], ())]):
        if kind in P.FL.HELD:
            fn = P.FL.HELD[kind]
            add(f'{fn.__module__}.{fn.__name__}', f'the {kind} held', PH.REAL.get(kind, kind), PH.held_true(F, kind))
    if any(k['kind'] == 'does' and k['what'].startswith('haul') for w in F.cast for k in F.moves[w]):
        import blocks_haul
        add('blocks_haul.draw', 'the rope', 'hauling rope', (1., 2 * blocks_haul.RR))
        out['blocks_haul.draw']['thick'] = True
    if F.seats_at:
        add('blocks_flat.chair', "the kit's chair", 'side chair', (.47, max(c['h'] for c in F.seats_at) + .46))        # blocks_flat.chair: its own metres
    return list(out.values())


def pieces(F):
    import physical as PH
    import sizes
    kinds, seen = {}, set()
    for view in dict.fromkeys(s['view'] for s in F.D['shots']):
        for p in F.pieces(view):
            k, fn = p.it['kind'], p.kind['fn']
            if (view, id(p.it)) in seen or p.kind.get('band') or k in LIGHT or k in PH._ROOM or k in ('floor', 'carpet', 'ceiling', 'plan'):
                continue
            seen.add((view, id(p.it)))
            q = kinds.setdefault(f'{fn.__module__}.{fn.__name__}', dict(kind=k, items={}))
            size = getattr(p, 'real', None)
            size = (size[0], size[2]) if size else (p.x1 - p.x0, p.z1 - p.z0) if 'x' in p.it['raw'] and 'z' in p.it['raw'] else None
            want = (1.05, .43) if k == 'table' and size and size[1] < .6 else (p.true[0], p.true[2]) if p.kind.get('sizes') else real(k)                    # a coffee table is a real table too (physical.sized)
            off = bool(size and want and k not in ANY and not p.kind.get('wall') and any(not 1 - sizes.TOL <= a / b <= 1 + sizes.TOL for a, b in zip(size, want)))
            q['items'][p.it['name']] = (size, off)
    return [dict(key=key, name=(next(iter(q['items'])) if len(q['items']) == 1 else f'{q["kind"]}, {len(q["items"])} of them'), kind=q['kind'], set=True, any=q['kind'] in ANY,
                 size=next(iter(q['items'].values()))[0] if len(q['items']) == 1 else None, off=[(n, s) for n, (s, o) in q['items'].items() if o]) for key, q in kinds.items()]


# ------------------------------------------------------------------------------------------------ the film's own drawing
def own_files(g):
    """The film's own drawing files: its module and every source file that begins with its name."""
    n = os.path.splitext(os.path.basename(g['__file__']))[0]
    return {os.path.join(HERE, f) for f in os.listdir(HERE) if f.endswith('.py') and (f == n + '.py' or f.startswith(n + '_'))} | {os.path.abspath(g['__file__'])}


def _page(fr):
    """The picture a function was handed: (its dots as an array, dots of it to one of the picture's), or None."""
    from PIL import Image, ImageDraw
    import numpy as np
    c = fr.f_code
    for n in c.co_varnames[:c.co_argcount]:
        v = fr.f_locals.get(n)
        if isinstance(v, ImageDraw.ImageDraw):
            v = v._image
        if isinstance(v, Image.Image):
            return lambda v=v: np.array(v.convert('RGB')), 1.
        if isinstance(getattr(v, 'im', None), np.ndarray) and hasattr(v, 'px'):
            return lambda v=v: v.im.copy(), float(getattr(v, 'ss', 1))
    return None


class Watch:
    """While a film's own thing is drawn: every function that put a dot on the page, by name, with the box it filled. A film function that only asks the kit for things is not one itself; one that uses the pen is."""
    def __init__(self, own, hands):
        self.own, self.hands, self.open, self.hits, self.docs, self.first = own, hands, {}, {}, {}, None

    def __call__(self, fr, ev, arg):
        if ev == 'call':
            c, up = fr.f_code, fr.f_back.f_code if fr.f_back else None
            f = c.co_filename
            mine, asked = f in self.own, up is not None and up.co_filename in self.own
            mod = os.path.basename(f)[:-3]
            hand = self.hands.get((f, c.co_firstlineno))
            if asked and not mine and (mod in PENS or os.sep + 'PIL' + os.sep in f) and f'{mod}.{c.co_name}' not in KIT and not hand:
                if c.co_name in NO_INK or c.co_qualname in ('Sheet.poly', 'Sheet.disc', 'Sheet.tube') or not _page(fr) or f.endswith('Image.py'):
                    return
                q = fr.f_back                                                              # the pen: whoever of the film's own holds it is drawing
                while q is not None and q.f_code.co_filename in self.own:
                    if q in self.open:
                        self.open[q][4] = True
                        break
                    q = q.f_back
                return
            if not (mine or hand or asked and f.startswith(HERE)):
                return
            pg = _page(fr)
            if pg:
                name = [q for q in c.co_qualname.split('.') if q[0] != '<'][-1] if mine else c.co_name            # a nameless one goes by the function it is written in
                self.first = f'{mod}.{name}' if mine else self.first
                self.open[fr] = [hand or f'{mod}.{name}', pg, pg[0](), (fr.f_globals.get(c.co_name).__doc__ or '') if callable(fr.f_globals.get(c.co_name)) else '', not mine]
        elif ev == 'return' and fr in self.open:
            name, pg, was, doc, pen = self.open.pop(fr)
            if not pen:
                return
            import numpy as np
            now = pg[0]()
            if now.shape != was.shape:
                return
            ys, xs = np.nonzero((now != was).any(-1))
            if len(xs):
                h, w = now.shape[:2]
                edge = xs.min() < 2 or ys.min() < 2 or xs.max() > w - 3 or ys.max() > h - 3
                self.hits.setdefault(name, []).append(((np.ptp(xs) + 1) / pg[1], (np.ptp(ys) + 1) / pg[1], bool(edge)))
                self.docs[name] = ' '.join(doc.split())


def _sort(fn, own, deep=4):
    """What makes one laid-in thing another than the next: the film's functions behind it and the names it was given."""
    out, seen = [], set()

    def go(v, d):
        if id(v) in seen or d < 0:
            return
        seen.add(id(v))
        if callable(v) and hasattr(v, '__code__'):
            out.append((os.path.basename(v.__code__.co_filename), v.__code__.co_firstlineno))
            for q in [c.cell_contents for c in v.__closure__ or () if _full(c)] + list(v.__defaults__ or ()):
                go(q, d - 1)
        elif isinstance(v, str) and len(v) < 40:
            out.append(v)
        elif callable(v):
            out.append(getattr(v, '__qualname__', type(v).__name__))
            for q in getattr(v, 'args', ()) if hasattr(v, 'func') else ():
                go(q, d - 1)
    go(fn, deep)
    return tuple(out)


def _full(c):
    try:
        c.cell_contents
        return True
    except ValueError:
        return False


def look(F, g):
    """{function: dict(size, edge, shots, doc)} of what the film's extra() draws. Each different thing is drawn at two moments of its life, four when it lasts."""
    import body as B
    import blocks_flat as FL
    import numpy as np
    own = own_files(g)
    hands = {(f.__code__.co_filename, f.__code__.co_firstlineno): f'{f.__module__}.{f.__name__}' for f in FL.HELD.values() if hasattr(f, '__code__')}
    life = {}
    for s in F.D['shots']:
        n = max(2, int((s['t1'] - s['t0']) * 8))
        for i in range(n):
            t = s['t0'] + (i + .5) / n * (s['t1'] - s['t0'])
            for j, e in enumerate(g['extra'](t)):
                life.setdefault((s['name'], _sort(e[1], own)), []).append((t, j))
    out, was = {}, B.SS
    B.SS = 1
    try:
        for (shot, _), at in life.items():
            for t, j in dict.fromkeys(at[(2 * i + 1) * len(at) // (2 * n)] for n in [4 if len(at) > 16 else 2] for i in range(n)):
                d, fn = list(g['extra'](t))[j][:2]
                s, W = F.shot(t), Watch(own, hands)
                k = F.level(s['view'])[0].ppm(max(.05, float(d)), 0.) * F.camera(s, t)[0]
                img, old = B.canvas((250, 3, 247)), sys.getprofile()
                blank = np.array(img.convert('RGB'))
                sys.setprofile(W)
                try:
                    fn(img)
                finally:
                    sys.setprofile(old)
                if not W.hits and W.first:                                          # drawn some way nobody can be watched at (dots put in by hand): the whole of it, by the film's innermost function
                    ys, xs = np.nonzero((np.array(img.convert('RGB')) != blank).any(-1))
                    if len(xs):
                        W.hits[W.first], W.docs[W.first] = [(np.ptp(xs) + 1, np.ptp(ys) + 1, False)], ''
                for name, boxes in W.hits.items():
                    a, b, edge = max(boxes, key=lambda q: q[0] * q[1])
                    q = out.setdefault(name, dict(size=(0, 0), edge=False, shots=[], doc=W.docs[name]))
                    if a * b / k / k > q['size'][0] * q['size'][1]:
                        q.update(size=(round(float(a / k), 3), round(float(b / k), 3)), edge=edge)
                    if shot not in q['shots']:
                        q['shots'].append(shot)
    finally:
        B.SS = was
    return out


def extras(F, g):
    if not g.get('extra'):
        return []
    h = hashlib.sha1(repr([(s['name'], s['view'], s['t0'], s['t1']) for s in F.D['shots']]).encode())
    for f in sorted(own_files(g)) + [__file__]:
        h.update(open(f, 'rb').read())
    keep = os.path.join(tempfile.gettempdir(), 'prop-rows', f'{F.name}-{h.hexdigest()[:16]}.json')                # looked at once for each state of the film's own code
    try:
        found = json.load(open(keep, encoding='utf-8'))
    except (OSError, ValueError):
        found = look(F, g)
        os.makedirs(os.path.dirname(keep), exist_ok=True)
        json.dump(found, open(keep, 'w', encoding='utf-8'))
    out = {}
    import physical as PH
    import blocks_flat as FL
    hands = {f'{f.__module__}.{f.__name__}': k for k, f in FL.HELD.items()}
    for key, q in found.items():
        name, kind, size, sure, thick = None, None, tuple(q['size']), True, False
        if key in hands:
            name, kind, size = f'the {hands[key]} held', PH.REAL.get(hands[key], hands[key]), PH.held_true(F, hands[key])
        elif key in KIT:
            if KIT[key] is None:
                continue
            name, kind, setting = KIT[key]
            if setting:
                size, thick = (1., 2 * getattr(sys.modules[key.split('.')[0]], setting)), True
        else:
            kind, name = by_name(key.split('.')[1]), key.split('.')[1].replace('_', ' ')
            name, sure = f"{name} (the film's own drawing)", False
        if any(r['name'] == name for r in out.values()):
            continue
        out[key] = dict(key=key, name=name, kind=kind, size=size, set=False, edge=q['edge'], doc=q['doc'], own=not sure, thick=thick, shots=q['shots'])
    return list(out.values())


# ------------------------------------------------------------------------------------------------ the film's list
def _m(s):
    return f'{s[0]:.2f} x {s[1]:.2f} m' if min(s) >= .1 else f'{s[0]:.3f} x {s[1]:.3f} m'


def row(r):
    """The five cells of a thing's row."""
    import propsheet as PS
    know = real(r['kind']) if r['kind'] else None
    if r['set']:
        size = '-' if r['any'] else f'{r["kind"]}; ' + (', '.join(f'{_m(s)} ({n})' for n, s in r['off']) if r['off'] else '1x') if know else f'{r["kind"]}; ? ' + (_m(r['size']) if r['size'] else '')
        cell, ph = 'set piece', PS.photos(r['kind'])
    else:
        size = f'{r["kind"]}; {round(r["size"][1] / know[1], 2):g}x' if know and r.get('thick') else f'{r["kind"]}; {_m(r["size"])}' if know else f'? about {_m(r["size"])}'
        ph = PS.photos(r['kind'] or '') or PS.photos(r['key'].split('.')[1]) or PS.photos(r['name'])
        cell = ('NOT KNOWN YET' if not know else 'NEW prop' if r.get('own') else 'KNOWN prop')
    return [r['name'], f'{cell}, drawn in {r["key"]}', size.strip(), (f'shot {", ".join(map(str, r["shots"]))}; ' if r.get('shots') else '') + (f'photo {ph[0]}' if ph else 'no photo on file') + f'; {MARK}', 'drawn']


def _has(cells, r):
    """Whether a row of the list is about this thing: it names the function that draws it, or the thing itself."""
    line = ' '.join(cells[:3])
    if r['key'] in line:
        return True
    if len(cells) > 3 and MARK in cells[3]:                                     # the tool's own rows go by the function alone (a film can have two things called the monitor)
        return False
    first = lambda q: re.sub(r'^(the|a|an) ', '', re.sub(r'[^a-z0-9 ]+', ' ', q.lower()).strip()).strip()                         # noqa: E731
    names = {first(q) for q in (r['name'].replace(' held', '').split(' (')[0], r['kind'] or '') if q}
    return first(re.sub(r'\(.*', '', cells[0])) in names or first(cells[2].split(';')[0] if len(cells) > 2 else '') in names - {''}


def settle(F, g=None, write=True, show=False):
    """Every thing the film draws has its row in notes/FILM.md; [lines to say]. Nothing is written for a film with no such table, or with write off."""
    import propsheet as PS
    say = []
    try:
        extra = extras(F, g or {})
    except Exception as e:                                                      # a film's own drawing that will not draw says so itself when it is drawn; this must never stop it
        extra = []
        say.append(f'CANNOT TELL: the film\'s own drawing (extra) could not be looked at for its things: {type(e).__name__}: {e}')
    found = {}
    for r in held(F) + extra + pieces(F):
        found.setdefault(r['key'], r)
    path = PS.PLAN_AT.get(F.name) or os.path.join(ROOT, 'notes', F.name.replace('_', '-') + '.md')
    text = open(path, encoding='utf-8').read().split('\n') if os.path.isfile(path) else []
    at, rows = table(text)
    if at is None:
        write = False
    new, lines, used = [], {i: PS._cells(text[i]) for i in rows}, set()
    for r in found.values():
        want = row(r)
        i = next((i for i in rows if _has(lines[i], r)), None)
        if i is None:
            new.append((r, want))
            continue
        used.add(i)
        old = lines[i]
        if len(old) > 3 and MARK in old[3] and 'Sam' not in old[2] and not (want[2].startswith('?') and not old[2].startswith('?')) and old[:4] != want[:4]:
            lines[i] = want                                                    # the tool's own row follows the film; a row somebody has answered stays
    gone = [i for i in rows if i not in used and len(lines[i]) > 3 and MARK in lines[i][3] and not any(e.startswith('CANNOT TELL') for e in say)]
    if write:
        out = list(text)
        for i in rows:
            out[i] = None if i in gone or not any(lines[i]) and (new or used) else out[i] if lines[i] == PS._cells(text[i]) else '| ' + ' | '.join(lines[i]) + ' |'
        out[at + 1:at + 1 + len(rows)] = [q for q in out[at + 1:at + 1 + len(rows)] if q is not None] + ['| ' + ' | '.join(w) + ' |' for _, w in new]
        if out != text:
            open(path + '.new', 'w', encoding='utf-8').write('\n'.join(out))
            os.replace(path + '.new', path)
        PS._CACHE.clear()
    if show:
        say += ['  | ' + ' | '.join(w) + ' |' for _, w in new]
    if new and at is None and not show:
        say.append(f'NO LIST: {len(new)} things are drawn, and notes/{os.path.basename(path)} has no "Plan extras" table to put them in (notes/_template.md); to see them: python3 source/proprows.py {F.name}')
    elif new:
        hand, sets = [r['name'] for r, _ in new if not r['set']], [r['name'] for r, _ in new if r['set']]
        say.append(('DONE FOR YOU: ' if write else 'WOULD BE PUT IN: ') + f'{len(new)} thing{"s" * (len(new) > 1)} drawn with no row in the film\'s list'
                   + (f' (notes/{os.path.basename(path)}, "Plan extras")' if at is not None else ' (it has no "Plan extras" table)') + (': put in, with the real sizes' if write else '')
                   + '. ' + '; '.join(q for q in (', '.join(hand), f'{len(sets)} of the set: ' + ', '.join(sets) if sets else '') if q))
    import blocks_flat as FL
    hands = {f'{f.__module__}.{f.__name__}' for f in FL.HELD.values()}
    bare = [r['name'] for r in found.values() if r['key'] in hands and 'no photo on file' in row(r)[3]]
    if bare:
        say.append(f'NO PHOTO: {", ".join(bare)}: this film needs one now (Sam, 26 Dec: "wait for screenplay that needs them"): find a real photo, put it in references/props.txt under its kind, and set our drawing beside it')
    for r in found.values():
        i = next((i for i in rows if _has(lines[i], r)), None)
        size = lines[i][2] if i is not None and len(lines[i]) > 2 else row(r)[2]
        if '?' in size:
            say.append(f'CANNOT TELL: {r["name"]}{", shot " + ", ".join(map(str, r["shots"])) if r.get("shots") else ""}: drawn in {r["key"]}' + (f' ("{r["doc"][:80]}")' if r.get('doc') else '') + (f', {"at least" if r.get("edge") else "about"} {_m(r["size"])} as drawn' if r['size'] else '')
                       + ('; nobody has said how big a real one is' if r['kind'] else '; nobody has said what it is')
                       + '. In its row put its kind (add it to sizes.SIZES when it is not there) and 1x, or - when it is no thing with a size (dust, light, a mark)')
        elif not r['set'] and r['kind'] and 'Sam' not in size and (q := off(r)):
            say.append(f'CANNOT TELL whether it is meant: {r["name"]} {q}')
    return say


def off(r):
    """Words when a thing of the hand or of the film's own is drawn far from its real size (sizes.TOL), by its longest side: it may be turned, never longer than itself."""
    import sizes
    w = real(r['kind'])
    if not w or not r['size']:
        return None
    k = r['size'][1] / w[1] if r.get('thick') else max(r['size']) / max(w)                      # a rope: how thick, not how long
    if k > 1 + sizes.TOL or k < 1 - sizes.TOL and not r.get('edge'):
        return f'is drawn {_m(r["size"])}, {k:.1f} times a real {r["kind"]} ({_m(w)})' + ('; known by its name only' if r.get('own') else '')
    return None


def agreed(film):
    """The rows of the film's list that carry Sam's own words, found in his saved messages (propsheet.sam_said): physical.size_faults leaves the things they name alone."""
    import propsheet as PS
    path = PS.PLAN_AT.get(film) or os.path.join(ROOT, 'notes', film.replace('_', '-') + '.md')
    text = open(path, encoding='utf-8').read().split('\n') if os.path.isfile(path) else []
    return ' '.join(text[i] for i in table(text)[1] for m in [PS._SAMSAID.search(text[i])] if m and PS.sam_said(m.group(1)))


def table(text):
    """(the line under the head of the film's list, [its rows' lines]); (None, []) when the notes have none."""
    import propsheet as PS
    for i, ln in enumerate(text):
        if ln.lstrip().startswith('|') and any(PS._SZCOL.search(c) for c in PS._cells(ln)) and any(PS._KN.search(c) for c in PS._cells(ln)):
            rows = []
            for j in range(i + 2, len(text)):
                if not text[j].lstrip().startswith('|'):
                    break
                rows.append(j)
            return i + 1, rows
    return None, []


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    import importlib
    import body
    body.SS = 1
    M = importlib.import_module(sys.argv[1].replace('-', '_'))
    print('\n'.join(settle(M.FROM_PLAN, vars(M), write=False, show=True)) or 'every thing it draws has its row')
