#!/usr/bin/env python3
"""MAP  propsheet: every NEW prop kind is drawn from its own reference photo, and looked at alone, close up, from
every camera that sees it, beside that photo, before any picture goes to Sam (Sam's Y, Coplifting, 7 Dec: the shop
took seven rounds of notes on its bakes and fridge; asked how to get that accuracy first time, he said Y to this).

A prop kind is a piece kind of the places kit (places_parts.KINDS: `chiller`, `till`) or an item a kind draws many of
(`display counter / sausage roll`, `chiller / baguette`: the kind's `items` list). Kinds that stood before the rule
(references/props-before.txt, written once on 7 Dec) are free; every other kind:
  1. refuses to draw without its photo (places.Piece calls `need_photo`): a line in references/props.txt
         KIND: path; path               or     KIND / ITEM: path
  2. needs a sheet: the kind alone (no room, no other piece) drawn from each film camera that sees it, along the same
     line of sight but close up, beside the photo (notes/props/FILM/NAME.jpg), drawn from the code as it is now (a
     change to the kind's file makes the sheet old), and
  3. a look: the sheet opened and compared with the photo, in words (`looked`).
The send guard (humancheck.sendgate) advises (rule 93) on a picture of a film while any new kind in it lacks 1-3.
Wider reach (Sam's Y, 18 Dec): every "NEW prop" row of the film's plan (notes/FILM.md), wherever it is drawn; the
row names its drawing functions ("NEW prop, drawn in MODULE.function, ..."), and its sheet is the prop cut from the
film's own frames (each drawn with it and without it). Its photo line, sheet and look are as above.
Every prop's real size (Sam's Y, 18 Dec, Vetoed note 10, the pistol; NEW films: plans with the template's "real size;
drawn at" column): every prop row, NEW or KNOWN, gives its real size and drawn size; another size than life needs
Sam's own words in the row (found in his saved messages), and a KNOWN prop at another size is held like a new one.

    python3 source/propsheet.py status FILM            every new prop kind the film uses, and what it lacks
    python3 source/propsheet.py sheet FILM [NAME ...]  draw the sheets (all the film's new kinds when none named)
    python3 source/propsheet.py looked FILM NAME "what I saw, against the photo"
    python3 source/propsheet.py all FILM               the sheets of EVERY kind the film uses (old ones too: a look)

Map: names, photos 48 | the refusal 101 | which cameras see it 118 | the sheet 175 | props named in the plan 319 |
every prop's real size 385 | records, the gate 703 | main 783
"""
import hashlib
import inspect
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)
REGISTER = os.path.join(ROOT, 'references', 'props.txt')
BEFORE = os.path.join(ROOT, 'references', 'props-before.txt')
FONT = os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf')
SEP = ' / '


# ================================================================================================ names, photos
def _lines(path):
    if not os.path.exists(path):
        return []
    return [ln.split('  #')[0].strip() for ln in open(path, encoding='utf-8')
            if ln.strip() and not ln.lstrip().startswith('#')]


_CACHE = {}


def before():
    """The kinds (and kind / item names) that stood before the rule: free of it."""
    if 'before' not in _CACHE:
        _CACHE['before'] = set(_lines(BEFORE))
    return _CACHE['before']


def register():
    """{name: [photo paths]} from references/props.txt."""
    if 'reg' not in _CACHE:
        out = {}
        for ln in _lines(REGISTER):
            name, _, rest = ln.partition(':')
            out[name.strip()] = [q.strip() for q in rest.split(';') if q.strip()]
        _CACHE['reg'] = out
    return _CACHE['reg']


def photos(name):
    return [p for p in register().get(name, []) if os.path.exists(os.path.join(ROOT, p))]


def items_of(kind_name):
    import places_parts as PP
    k = PP.KINDS[kind_name]
    return list(k['items']()) if k.get('items') else []


def names_of(kind_name):
    """The kind and each of its items, as prop names."""
    return [kind_name] + [kind_name + SEP + i for i in items_of(kind_name)]


def is_new(name):
    return name not in before()


def all_names():
    import places_parts as PP
    return [n for k in sorted(PP.KINDS) for n in names_of(k)]


# ================================================================================================ the refusal
class NoPhoto(ValueError):
    pass


# BUILT-IN 100 | A new prop kind is not drawn without its own reference photo; before pictures go out it is looked at alone from every camera, and the send step advises if not. | test: prop_sheet_rule
def need_photo(kind_name):
    """places.Piece: a new kind (or a new item of it) is not drawn without its own reference photo."""
    if os.environ.get('PROPSHEET_OFF'):
        return
    lack = [n for n in names_of(kind_name) if is_new(n) and not photos(n)]
    if lack:
        raise NoPhoto('no reference photo for ' + ', '.join(f'"{n}"' for n in lack) +
                      ' (Sam\'s Y, 7 Dec: every new prop kind is drawn from its own photo): save one under '
                      'references/FILM/ and add a line "NAME: path" to references/props.txt')


# ================================================================================================ which cameras see it
def _film_desc(film):
    import places as PL
    with open(PL.places_file(film), encoding='utf-8') as f:
        return PL.parse(f.read())


def uses(film, desc=None):
    """{prop name: [(view, item)]} for every kind (and its items) the film's places draw."""
    desc = desc or _film_desc(film)
    out = {}
    for v, vd in desc['views'].items():
        for it in vd['items']:
            for n in names_of(it['kind']):
                out.setdefault(n, []).append((v, it))
    return out


def _focus(pc, item):
    """(x, z, d, width m) on the plan: what the close-up centres on."""
    if item:
        return pc.kind['focus'](pc.args, item)
    x0, x1, z0, z1 = pc.x0, pc.x1, pc.z0, pc.z1
    d0, d1 = pc.d0, (pc.d1 if pc.d1 is not None else pc.d0)
    return ((x0 + x1) / 2, (z0 + z1) / 2, (d0 + d1) / 2, max(x1 - x0, d1 - d0, z1 - z0, 0.15))


def _lens_dist(desc, view, it):
    import places as PL
    v = desc['views'][view]
    pc = PL.Piece(v, it, v['place']['colours'])
    if not pc.turned:
        return pc.d0 or 0.0
    fx, _, fd, _ = _focus(pc, None)
    return pc.cam_d(fx, fd)


def seen_from(desc, view, it):
    """Whether the view's camera sees any of the piece (a corner in front of the lens and inside the frame)."""
    import places as PL
    v = desc['views'][view]
    pc = PL.Piece(v, it, v['place']['colours'])
    if not pc.turned:
        return True                                    # a piece in the camera's own metres is in its view
    L = PL.level(v)
    d1 = pc.d1 if pc.d1 is not None else pc.d0
    XY = [L.p(*pc.cam_xd(x, d), z) for x in (pc.x0, pc.x1) for d in (pc.d0, d1) for z in (pc.z0, pc.z1) if pc.cam_xd(x, d)[1] > 0.2]
    if not XY:
        return False
    xs, ys = zip(*XY)                                  # its whole span against the frame (corners alone missed a hut, a
    return min(xs) <= 1130 and max(xs) >= -50 and min(ys) <= 1970 and max(ys) >= -50     # stage or a fence wider than the picture)


# ================================================================================================ the sheet
def _close_view(v, pc, item, fill=0.72):
    """The view's camera moved in along its line of sight to the prop (same height ratio, same angle onto it), lens
    and horizon set so the prop fills the middle of the frame. A camera in the view's own metres (not a plan piece)
    keeps its place: the sheet then shows its frame cut round the piece (said on the sheet)."""
    c = dict(v['camera'])
    fx, fz, fd, w = _focus(pc, item)
    ax, ad = c.get('at', (0.0, 0.0))
    up = c['up']
    rx, rd = fx - ax, fd - ad
    far = math.hypot(rx, rd)
    near = max(0.55, 1.5 * w)
    s = min(1.0, near / max(far, 1e-6))
    nx, nd = fx - rx * s, fd - rd * s
    nup = fz + (up - fz) * s
    dh = far * s
    lens = fill * 1080 * dh / w
    c.update({'at': (nx, nd), 'up': nup, 'facing': math.degrees(math.atan2(rx, rd)), 'lens': lens,
              'horizon': 960 + lens * (fz - nup) / dh, 'centre': 540.0})
    return c


def _paint_alone(desc, view, it, item, close=True):
    import places as PL
    import people_parts as PPa
    v = desc['views'][view]
    it2 = dict(it, raw=dict(it['raw']))
    if item:
        it2['raw']['only'] = item
    alone = dict(v, items=[it2], people={})
    pc = PL.Piece(v, it2, v['place']['colours'])
    if close and pc.turned:
        alone['camera'] = _close_view(v, pc, item)
    d2 = {'places': desc['places'], 'views': {view: alone}}
    ss, PPa.B.SS = PPa.B.SS, 1                         # the film's size; the kit is left as it was found
    try:                                               # (no people drawn: nothing else of the people kit is set)
        img = PPa.B.canvas((255, 255, 255))
        cam = PPa.B.Cam(1.0, 540, 960)
        PL._SORTED.clear()                             # (kept by view: the last kind's piece came out on this one's sheet)
        PL.paint_with(img, d2, view, cam, 0.0, [], layers=('back', 'mid', 'front'))
    finally:
        PPa.B.SS = ss
        PL._SORTED.clear()
    img = img.convert('RGB')
    if close and pc.turned:
        return img.crop((0, 420, 1080, 1500)), True
    bb = _ink_box(img)
    return (img.crop(bb) if bb else img), False


def _ink_box(img, pad=40):
    from PIL import ImageChops, Image
    diff = ImageChops.difference(img, Image.new('RGB', img.size, (255, 255, 255))).getbbox()
    if not diff:
        return None
    x0, y0, x1, y1 = diff
    side = max(x1 - x0, y1 - y0) + 2 * pad
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    return (int(cx - side / 2), int(cy - side / 2), int(cx + side / 2), int(cy + side / 2))


def _fit(img, size):
    from PIL import Image
    im = img.copy()
    k = size / max(im.width, im.height)
    im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
    out = Image.new('RGB', (size, size), (255, 255, 255))
    out.paste(im, ((size - im.width) // 2, (size - im.height) // 2))
    return out


def code_key(kind_name):
    """The kind's drawing code as it is now: a hash of the file that draws it (a change there makes a sheet old)."""
    import places_parts as PP
    src = inspect.getsourcefile(PP.KINDS[kind_name]['fn'])
    return hashlib.sha1(open(src, 'rb').read()).hexdigest()[:12]




def sheet(film, name, desc=None):
    """Draw NAME's sheet: its photo(s), then the prop alone from each camera that sees it. Returns the path."""
    from PIL import Image
    S = 640
    item = name.partition(SEP)[2]
    plan = name in plan_props(film)
    found = None
    if not plan:
        desc = desc or _film_desc(film)
        found = uses(film, desc).get(name)
        if not found:
            raise SystemExit(f'propsheet: {film} does not use "{name}"')
    panels = []
    for p in photos(name) or []:
        panels.append((_fit(Image.open(os.path.join(ROOT, p)).convert('RGB'), S), 'photo: ' + os.path.basename(p)))
    if not panels:
        panels.append((Image.new('RGB', (S, S), (250, 236, 236)),
                       'NO PHOTO (a line in references/props.txt)' if plan or is_new(name) else
                       'NO PHOTO (old kind: drawn as it stands)'))
    if plan:
        try:
            panels += [(_fit(pic, S), label) for pic, label in plan_panels(film, name)]
        except ValueError as e:
            raise SystemExit(f'propsheet: {name}: {e}')
    else:
        done = set()                                   # one panel per camera: the nearest copy it sees
        for view, it in sorted(found, key=lambda q: _lens_dist(desc, *q)):
            if view in done or not seen_from(desc, view, it):
                continue
            done.add(view)
            pic, close = _paint_alone(desc, view, it, item or None)
            panels.append((_fit(pic, S), f'{view}: {it["name"]}' + ('' if close else ' (cut from its frame)')))
    return _compose(film, name, panels, S)


def _compose(film, name, panels, S):
    from PIL import Image, ImageDraw, ImageFont
    import phonelook
    font = ImageFont.truetype(FONT, 22)
    big = ImageFont.truetype(FONT, 30)
    W = len(panels) * (S + 20) + 20
    out = Image.new('RGB', (W, S + 110), (255, 255, 255))
    dr = ImageDraw.Draw(out)
    how = ('photo, then the prop alone in the film\'s own frames; white gaps: a hand or fire in front of it'
           if name in plan_props(film) else 'photo, then each camera close up')
    dr.text((20, 14), f'{name}  (prop sheet, {film}: {how})', fill=(20, 20, 20), font=big)
    for k, (im, label) in enumerate(panels):
        x = 20 + k * (S + 20)
        out.paste(im, (x, 60))
        dr.rectangle((x, 60, x + S - 1, 60 + S - 1), outline=(180, 180, 180))
        dr.text((x + 4, 60 + S + 8), label[:48], fill=(40, 40, 40), font=font)
    d = os.path.join(ROOT, 'notes', 'props', film)
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, name.replace(SEP, '--').replace(' ', '-') + '.jpg')
    out.save(path, quality=90)
    rec = _record(film)
    rec[name] = {'code': _code_of(film, name), 'sheet': os.path.relpath(path, ROOT), 'photos': photos(name),
                 'looked': None}
    _save(film, rec)
    try:
        phonelook.made(film, 'prop', name, json.dumps(rec[name], sort_keys=True), spawn=False)
    except Exception:
        pass
    return path


# ================================================================================================ props named in the plan
# Sam's Y (18 Dec, the Vetoed lessons: the flat yellow bottle was the failure this rule was written for, and the rule
# never ran, because Vetoed draws its props in its own files, not in the places kit). The same rule, wider: every row
# of a film's plan table (notes/FILM.md, the table with the "KNOWN (where) or NEW" column) whose cell starts
# "NEW prop" is a new prop, wherever it is drawn. One prop per row (Sam's Y). Once built, the cell names the code
# that draws it: "NEW prop, drawn in MODULE.function, MODULE.function" (every function that draws it, in any shot).
# Its sheet is drawn from the film's own frames: each frame where it shows, drawn with it and without it; the pixels
# that differ are the prop alone, as the viewer sees it, close up (the up-to-three times per shot it shows).
_KN = re.compile(r'KNOWN.*NEW')
_NEWPROP = re.compile(r'^\W*NEW prop\b')
_DRAWN = re.compile(r'drawn in\s+([\w.]+(?:\s*[,;]\s*[\w.]+)*)', re.I)


def _cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


PLAN_AT = {}            # film: plan file, for the kit tests only (default notes/FILM.md)


def _plan(film):
    """(header cells, [row cells], KNOWN-or-NEW column, size column or None) of the film's plan table."""
    path = PLAN_AT.get(film) or os.path.join(ROOT, 'notes', film + '.md')
    if not os.path.isfile(path):
        return None, [], None, None
    lines = open(path, encoding='utf-8').read().splitlines()
    for i, ln in enumerate(lines):
        if not ln.lstrip().startswith('|'):
            continue
        head = _cells(ln)
        col = next((k for k, c in enumerate(head) if _KN.search(c)), None)
        if col is None:
            continue
        sz = next((k for k, c in enumerate(head) if _SZCOL.search(c)), None)
        rows = []
        for r in lines[i + 2:]:
            if not r.lstrip().startswith('|'):
                break
            rows.append(_cells(r))
        return head, rows, col, sz
    return None, [], None, None


def plan_table(film):
    """(header cells, [(thing, KNOWN-or-NEW cell)]) of the film's plan table; (None, []) if it has none."""
    head, rows, col, _ = _plan(film)
    return head, [(rc[0].strip('*').strip(), rc[col] if col < len(rc) else '') for rc in rows]


def plan_props(film):
    """{prop name: [drawing functions 'MODULE.function']} for each "NEW prop" row of the film's plan, and (plans with
    the size column) each "KNOWN prop" row drawn at another size than life: it is held like a new one."""
    key = ('plan', film)
    if key not in _CACHE:
        out = {}
        for thing, cell in plan_table(film)[1]:
            if thing and _NEWPROP.match(cell):
                m = _DRAWN.search(cell)
                out[thing] = [q.strip() for q in re.split(r'[,;]', m.group(1)) if q.strip()] if m else []
        for thing, d in plan_sizes(film).items():
            if d['known'] and off_life(d):
                out[thing] = d['drawers']
        _CACHE[key] = out
    return _CACHE[key]


# ------------------------------------------------------------------------------------------- every prop's real size
# Sam's Y (18 Dec, Vetoed note 10: "the pistol so absurd looking", props drawn 1.5-1.8x life size; the pistol was a
# reused prop, prepper_cast.glock, so the NEW prop rows never saw it, and a chat answered the real-size check
# "chosen" without his words). NEW films only: a plan table with the "real size; drawn at" column (the template's)
# gives EVERY prop row, NEW or KNOWN, its real size (a sizes.SIZES kind) and the size it is drawn at: "N x" or the
# code setting that sizes it (MODULE.NAME or MODULE.NAME['key'], read from the file, so the row follows the code).
# Another size than life needs Sam's own words in the row (Sam: "..."), found in his saved messages (rule 7); a
# KNOWN prop at another size also needs the photo line, sheet and look of a new one. Plans before the column: as before.
LIFE = 0.05                      # within 5% of 1x is life size
SAMLOG = os.path.join(ROOT, 'notes', 'ledger', 'sam')
_SZCOL = re.compile(r'real size', re.I)
_PROPCELL = re.compile(r'^\W*(NEW|KNOWN) prop\b')
_KNOWNPROP = re.compile(r'^\W*KNOWN prop\b')
_DOTTED = re.compile(r'\b([A-Za-z_]\w*\.[A-Za-z_]\w*)\b')
_SAMSAID = re.compile(r'Sam\b[^:";]*:\s*["\u201c]([^"\u201d]+)["\u201d]')
_TIMES = re.compile(r'^\s*(\d+(?:\.\d+)?)\s*x\b', re.I)
_SETTING = re.compile(r'^\s*(\w+)\.(\w+)\s*(?:\[\s*[\'"]?(\w+)[\'"]?\s*\])?\s*$')


def _setting(film, mod, name, key):
    """The number a film's code sets, MODULE.NAME or MODULE.NAME['key'], read from its file (not run)."""
    import ast
    tree = ast.parse(open(_mod_file(film, mod), encoding='utf-8').read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            v = node.value
            if isinstance(v, ast.Call) and getattr(v.func, 'id', '') == 'dict':
                val = {kw.arg: ast.literal_eval(kw.value) for kw in v.keywords}
            else:
                val = ast.literal_eval(v)
            if key is not None:
                val = val[key]
            if not isinstance(val, (int, float)):
                raise ValueError(f'{mod}.{name} is not a number')
            return float(val)
    raise ValueError(f'{mod}.{name} is not set in {mod}')


def _norm(s):
    return ' '.join(re.sub(r"[^a-z0-9']+", ' ', s.lower().replace('\u2019', "'")).split())


def sam_said(words):
    """True when these words are in Sam's saved messages (his, not a chat's). It cannot judge what they mean."""
    import glob
    w = _norm(words)
    if len(w) < 8:
        return False
    if 'samlog' not in _CACHE:
        _CACHE['samlog'] = [_norm(open(p, encoding='utf-8').read()) for p in glob.glob(os.path.join(SAMLOG, '*.md'))]
    return any(w in t for t in _CACHE['samlog'])


def parse_size(film, cell):
    """{kind, real, times, said, ok, err} from a size cell: 'KIND; DRAWN AT' and, for another size, 'Sam: "words"'."""
    import sizes
    out = {'kind': None, 'real': None, 'times': None, 'said': None, 'ok': False, 'err': None}
    m = _SAMSAID.search(cell)
    if m:
        out['said'] = m.group(1).strip()
        out['ok'] = sam_said(out['said'])
        cell = cell[:m.start()] + cell[m.end():]
    parts = [p.strip() for p in cell.split(';') if p.strip() and p.strip() != '-']
    if len(parts) < 2:
        out['err'] = 'its real size and the size it is drawn at ("KIND; MODULE.SETTING" or "KIND; 1x")'
        return out
    out['kind'], out['real'] = parts[0], sizes.SIZES.get(parts[0])
    drawn = re.sub(r'^drawn at\s*:?\s*', '', parts[1], flags=re.I)
    t, s = _TIMES.match(drawn), _SETTING.match(drawn)
    try:
        out['times'] = float(t.group(1)) if t else _setting(film, *s.groups()) if s else None
    except (ValueError, OSError, KeyError, SyntaxError) as e:
        out['err'] = f'the size it is drawn at, read from "{drawn}" ({e})'
    if out['times'] is None and not out['err']:
        out['err'] = f'the size it is drawn at as "N x" or its code setting (MODULE.NAME[\'key\']), not "{drawn}"'
    return out


def plan_sizes(film):
    """{prop name: parse_size + known, drawers} for every prop row of a plan with the size column; {} before it."""
    key = ('sizes', film)
    if key not in _CACHE:
        head, rows, col, sz = _plan(film)
        out = {}
        for rc in (rows if sz is not None else []):
            cell = rc[col] if col < len(rc) else ''
            if _PROPCELL.match(cell):
                d = parse_size(film, rc[sz] if sz < len(rc) else '')
                d['known'] = bool(_KNOWNPROP.match(cell))
                m = _DRAWN.search(cell)
                d['drawers'] = ([q.strip() for q in re.split(r'[,;]', m.group(1)) if q.strip()] if m else
                                _DOTTED.findall(cell.split(';')[0]))
                out[rc[0].strip('*').strip()] = d
        _CACHE[key] = out
    return _CACHE[key]


def off_life(d):
    return d['times'] is not None and abs(d['times'] - 1.0) > LIFE


def size_faults(film):
    """One line per prop row whose real size or drawn size is missing, or drawn at another size without Sam's words."""
    out = []
    for name, d in sorted(plan_sizes(film).items()):
        tag = f'prop "{name}" ({film})'
        if d['err']:
            out.append(f'{tag}: its plan row lacks {d["err"]}')
        elif not d['real']:
            out.append(f'{tag}: no real size for "{d["kind"]}": look it up and add it to source/sizes.py SIZES')
        elif off_life(d) and not d['ok']:
            rw, rh, k = d['real'][0], d['real'][1], d['times']
            what = (f'drawn at {k:g}x life size: a real {d["kind"]} is {rw * 100:.1f} x {rh * 100:.1f} cm, this one '
                    f'{rw * k * 100:.1f} x {rh * k * 100:.1f} cm')
            out.append(f'{tag}: {what}; ' + (
                'every prop is drawn at its real size (Sam, Vetoed note 10): put it back to 1x, or ask Sam and put '
                'his own words in its row (Sam: "...", rule 7)' if not d['said'] else
                'the words given as Sam\'s are not in his saved messages (notes/ledger/sam): a chat\'s "chosen" is '
                'not his choice (rule 7)'))
    return out


def _mod_file(film, mod):
    """The file of a drawing module: source/MOD.py, else notes/learn/**/MOD.py (the film's own folder first)."""
    p = os.path.join(HERE, mod + '.py')
    if os.path.exists(p):
        return p
    import glob
    hits = sorted(glob.glob(os.path.join(ROOT, 'notes', 'learn', '**', mod + '.py'), recursive=True))
    own = [h for h in hits if os.path.basename(os.path.dirname(h)).startswith(film)]
    if len(own) == 1 or len(hits) == 1:
        return (own or hits)[0]
    raise ValueError(f'drawing module "{mod}" ' + ('not found' if not hits else f'is in {len(hits)} places'))


def plan_code_key(film, name):
    """The prop's drawing code as it is now: a hash of every file that holds one of its drawing functions."""
    drawers = plan_props(film).get(name) or []
    h = hashlib.sha1()
    for f in sorted({_mod_file(film, d.rpartition('.')[0]) for d in drawers}):
        h.update(open(f, 'rb').read())
    return h.hexdigest()[:12]


def _code_of(film, name):
    if film and name in plan_props(film):
        return plan_code_key(film, name)
    return code_key(name.partition(SEP)[0])


def _load(film, mod):
    """Import a drawing module; any kit setting it changes on import is put back (vetoed._practice's way)."""
    import importlib
    if mod in sys.modules:
        return sys.modules[mod]
    f = _mod_file(film, mod)
    if os.path.dirname(f) not in sys.path:
        sys.path.insert(0, os.path.dirname(f))
    kits = [m for m in list(sys.modules.values())
            if os.path.abspath(getattr(m, '__file__', None) or '/').startswith(HERE)]
    keep = [(m, k, getattr(m, k)) for m in kits for k in dir(m) if k.isupper() or k == 'SS']
    m = importlib.import_module(mod)
    for km, k, v in keep:
        if getattr(km, k, None) is not v:
            setattr(km, k, v)
    return m


class _Watch:
    """Wraps a prop's drawing functions: notes when any of them draws, and can draw the frame without them."""
    def __init__(self, film, drawers):
        self.film, self.drawers, self.hit, self.hide, self.shape, self._keep = film, drawers, False, False, {}, []

    def _noop(self, d):
        def none(*a, **k):
            return None
        none.__dict__.update(getattr(d, '__dict__', {}))
        none.__name__, none.__qualname__ = getattr(d, '__name__', 'none'), getattr(d, '__qualname__', 'none')
        return none

    def _seen(self, d):
        def drew(*a, **k):
            self.hit = True
            return d(*a, **k)
        drew.__dict__.update(getattr(d, '__dict__', {}))
        drew.__name__, drew.__qualname__ = getattr(d, '__name__', 'drew'), getattr(d, '__qualname__', 'drew')
        return drew

    def _wrap(self, name, fn):
        from PIL import Image

        def outer(*a, **k):
            onto = any(isinstance(q, Image.Image) for q in list(a) + list(k.values()))   # draws straight onto it
            if onto:
                self.shape[name] = 'draws'
                if self.hide:
                    return None
                self.hit = True
                return fn(*a, **k)
            r = fn(*a, **k)
            if r is None or (isinstance(r, list) and not r):
                return r                                   # nothing to draw at this moment
            shape = ('callable' if callable(r) else
                     'item' if isinstance(r, tuple) and r and callable(r[-1]) else
                     'items' if isinstance(r, list) and all(isinstance(q, tuple) and q and callable(q[-1]) for q in r)
                     else type(r).__name__)
            self.shape[name] = shape
            fix = self._noop if self.hide else self._seen
            if shape == 'callable':
                return fix(r)
            if shape == 'item':
                return r[:-1] + (fix(r[-1]),)
            if shape == 'items':
                return [q[:-1] + (fix(q[-1]),) for q in r]
            raise ValueError(f'{name} returns a {shape}: name the function that draws the prop (a drawing, an item '
                             f'(x, z, draw), a list of items, or one that draws straight onto the picture)')
        return outer

    def __enter__(self):
        for d in self.drawers:
            mod, _, fn = d.rpartition('.')
            m = _load(self.film, mod)
            if not hasattr(m, fn):
                raise ValueError(f'the plan says the prop is drawn in {d}, which does not exist')
            self._keep.append((m, fn, getattr(m, fn)))
            setattr(m, fn, self._wrap(d, getattr(m, fn)))
        return self

    def __exit__(self, *e):
        for m, fn, f in reversed(self._keep):
            setattr(m, fn, f)


def _film_frames(film):
    """(frame(t) -> picture, [(shot, t0, t1)]) of a film's own code (source/FILM.py: frame_at or picture, SHOTS, DUR)."""
    F = _load(film, film)
    frame = getattr(F, 'frame_at', None) or getattr(F, 'picture', None)
    if frame is None or not hasattr(F, 'DUR'):
        raise ValueError(f'source/{film}.py has no frame_at (or picture) and DUR: the sheet cannot draw its frames')
    shots = [(s[0], float(s[1]), float(s[2])) for s in getattr(F, 'SHOTS', [])] or [('film', 0.0, float(F.DUR))]
    return frame, shots


def _alone(with_im, without_im, pad=12):
    """The pixels that differ between the frame with the prop and without it, on white, cropped close round them."""
    import numpy as np
    from PIL import Image
    a = np.asarray(with_im.convert('RGB'), dtype=np.int16)
    b = np.asarray(without_im.convert('RGB'), dtype=np.int16)
    m = np.abs(a - b).max(axis=2) > 6
    if not m.any():
        return None
    ys, xs = np.nonzero(m)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    out = np.full_like(a, 255)
    out[m] = a[m]
    pic = Image.fromarray(out[y0:y1, x0:x1].astype('uint8'))
    big = max(x1 - x0, y1 - y0)
    side = big + 2 * max(pad, int(0.12 * big))   # a white square close round it (never past the frame's edge)
    sq = Image.new('RGB', (side, side), (255, 255, 255))
    sq.paste(pic, ((side - pic.width) // 2, (side - pic.height) // 2))
    return sq


SHEET_SS = 2          # the chosen frames are drawn at twice the size (as the final is), so the close-up is sharp


class _drawn_at:
    """The drawing kits' size (burnham.SS, body.SS) set for a moment, and put back."""
    def __init__(self, ss):
        self.ss, self.keep = ss, []

    def __enter__(self):
        for name in ('burnham', 'body'):
            m = sys.modules.get(name)
            if m is not None and hasattr(m, 'SS'):
                self.keep.append((m, m.SS))
                m.SS = self.ss

    def __exit__(self, *e):
        for m, v in self.keep:
            m.SS = v


def plan_panels(film, name, step=0.5, per_shot=3):
    """[(picture, label)]: the prop alone, close up, at up to `per_shot` times in each shot where it shows."""
    drawers = plan_props(film).get(name)
    if not drawers:
        raise ValueError(f'the plan row "{name}" does not say where it is drawn ("NEW prop, drawn in MODULE.function")')
    frame, shots = _film_frames(film)
    out = []
    with _Watch(film, drawers) as w:
        for shot, t0, t1 in shots:
            seen, t = [], t0 + step / 2
            while t < t1:
                w.hit = False
                frame(t)
                if w.hit:
                    seen.append(round(t, 3))
                t += step
            if not seen:
                continue
            pick = sorted({seen[0], seen[len(seen) // 2], seen[-1]})[:per_shot]
            for t in pick:
                with _drawn_at(SHEET_SS):
                    w.hide = False
                    a = frame(t)
                    w.hide = True
                    b = frame(t)
                    w.hide = False
                pic = _alone(a, b, pad=6 * SHEET_SS)
                if pic is not None:
                    out.append((pic, f'{shot} at {t:.1f} s (from the film\'s frame)'))
    if not out:
        raise ValueError(f'"{name}" is not seen in any frame of {film} (sampled every {step} s)')
    return out


# ================================================================================================ records, the gate
def _rec_path(film):
    return os.path.join(ROOT, 'notes', 'props', film, 'record.json')


def _record(film):
    p = _rec_path(film)
    return json.load(open(p)) if os.path.exists(p) else {}


def _save(film, rec):
    os.makedirs(os.path.dirname(_rec_path(film)), exist_ok=True)
    json.dump(rec, open(_rec_path(film), 'w'), indent=1, sort_keys=True)


def lacks(film, name, rec=None):
    """What a new prop kind still lacks (empty: ready)."""
    rec = _record(film) if rec is None else rec
    out = []
    if name in plan_props(film) and not plan_props(film)[name]:
        out.append('where it is drawn, in its plan row ("NEW prop, drawn in MODULE.function, ...")')
    if not photos(name):
        out.append('a reference photo (references/props.txt)')
    r = rec.get(name)
    try:
        code = _code_of(film, name)
    except (ValueError, OSError) as e:
        code = None
        out.append(f'drawing code it can find ({e})')
    if not r:
        out.append(f'its sheet (python3 source/propsheet.py sheet {film} "{name}")')
    elif r.get('code') != code or sorted(r.get('photos') or []) != sorted(photos(name)):
        out.append(f'a new sheet: its drawing or photo changed (python3 source/propsheet.py sheet {film} "{name}")')
    elif not r.get('looked'):
        out.append(f'a look at its sheet beside the photo (python3 source/propsheet.py looked {film} "{name}" "...")')
    return out


def faults(film):
    """One line per new prop the film uses that is not ready: places-kit kinds, and the plan's "NEW prop" rows."""
    out = []
    try:
        used = [n for n in sorted(uses(film)) if is_new(n)]
    except (OSError, ValueError) as e:
        used = []
        if not isinstance(e, FileNotFoundError):
            out.append(f'{film}: places unreadable ({e})')
    rec = _record(film)
    out += [f + ' (real sizes, Sam\'s Y 18 Dec)' for f in size_faults(film)]
    names = used + [n for n in sorted(plan_props(film)) if is_new(n) and n not in used]
    for name in names:
        lack = lacks(film, name, rec)
        if lack:
            out.append(f'prop "{name}" ({film}) lacks: ' + '; '.join(lack))
    return out


def film_of(path):
    """The film a picture belongs to: animations/FILM/... or a file named FILM-..., with a places file."""
    import places as PL
    rel = os.path.relpath(os.path.abspath(path), ROOT).split(os.sep)
    cands = []
    if len(rel) > 2 and rel[0] == 'animations':
        cands.append(rel[1])
    base = os.path.basename(path)
    cands += [base.split('-')[0], os.path.splitext(base)[0].split('_')[0]]
    for c in cands:
        if c and (os.path.exists(PL.places_file(c)) or plan_props(c)):
            return c
    return None


def send_faults(path):
    """humancheck.sendgate: reasons a picture of a film may not go to Sam yet (its new prop kinds)."""
    film = film_of(path)
    if not film or os.path.abspath(path).startswith(os.path.join(ROOT, 'notes', 'props')):
        return []
    return [f + ' (prop sheet rule, Sam\'s Y 7 Dec)' for f in faults(film)]


# ================================================================================================ main
def main(a):
    if len(a) >= 2 and a[0] == 'status':
        film = a[1]
        try:
            used = uses(film)
        except FileNotFoundError:
            used = {}
        new = [n for n in sorted(used) if is_new(n)]
        print(f'{film}: {len(used)} places-kit prop kinds used, {len(new)} new since the rule')
        head, rows = plan_table(film)
        pp = [n for n in sorted(plan_props(film)) if n not in used]
        print(f'{film}: plan table ' + (f'read, {len(rows)} rows, {len(pp)} "NEW prop" rows' if head else
                                        'NOT FOUND (no "KNOWN (where) or NEW" column in notes/FILM.md)'))
        new += [n for n in pp if is_new(n)]
        ps = plan_sizes(film)
        if ps:
            print(f'{film}: {len(ps)} prop rows with a real size and drawn size' + ''.join(
                f'\n  {n}: {d["kind"]}, drawn at {d["times"]:g}x' + (' (Sam\'s words)' if d['ok'] else '')
                for n, d in sorted(ps.items()) if d['times'] is not None))
            for f in size_faults(film):
                print('  ' + f)
        for n in new:
            lack = lacks(film, n)
            print(f'  {n}: ' + ('ready' if not lack else 'lacks ' + '; '.join(lack)))
        return 0
    if len(a) >= 2 and a[0] in ('sheet', 'all'):
        film = a[1]
        try:
            desc = _film_desc(film)
            used = uses(film, desc)
        except FileNotFoundError:
            desc, used = None, {}
        plan = [n for n in sorted(plan_props(film)) if n not in used]
        names = a[2:] or [n for n in sorted(used) + plan if a[0] == 'all' or is_new(n)]
        for n in names:
            print(sheet(film, n, desc))
        if not names:
            print(f'{film}: no new prop kinds: nothing to draw')
        return 0
    if len(a) == 4 and a[0] == 'looked':
        film, name, words = a[1], a[2], a[3]
        rec = _record(film)
        if name not in rec:
            raise SystemExit(f'propsheet: no sheet of "{name}" yet: python3 source/propsheet.py sheet {film} "{name}"')
        if len(words.split()) < 8:
            raise SystemExit('propsheet: say what the sheet shows against the photo (eight words or more)')
        if rec[name].get('code') != _code_of(film, name):
            raise SystemExit('propsheet: the sheet is older than the drawing code: draw it again first')
        rec[name]['looked'] = words
        _save(film, rec)
        print(f'propsheet: {name}: look recorded')
        return 0
    if a[:1] == ['before'] and not os.path.exists(BEFORE):   # once, the day the rule began
        with open(BEFORE, 'w', encoding='utf-8') as f:
            f.write('# Prop kinds that stood before the prop sheet rule (Sam\'s Y, 7 Dec 2026): free of it.\n')
            f.write('\n'.join(all_names()) + '\n')
        print(f'propsheet: {len(all_names())} names written')
        return 0
    print(__doc__)
    return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
