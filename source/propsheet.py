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
The send guard (humancheck.sendgate) refuses a picture of a film while any new kind in it lacks 1-3.

    python3 source/propsheet.py status FILM            every new prop kind the film uses, and what it lacks
    python3 source/propsheet.py sheet FILM [NAME ...]  draw the sheets (all the film's new kinds when none named)
    python3 source/propsheet.py looked FILM NAME "what I saw, against the photo"
    python3 source/propsheet.py all FILM               the sheets of EVERY kind the film uses (old ones too: a look)

Map: names, photos 40 | the refusal 95 | which cameras see it 115 | the sheet 140 | records, the gate 230 | main 280
"""
import hashlib
import inspect
import json
import math
import os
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
    for x in (pc.x0, pc.x1):
        for d in (pc.d0, d1):
            for z in (pc.z0, pc.z1):
                cx, cd = pc.cam_xd(x, d)
                if cd > 0.2:
                    X, Y = L.p(cx, cd, z)
                    if -50 <= X <= 1130 and -50 <= Y <= 1970:
                        return True
    return False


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
        PL.paint_with(img, d2, view, cam, 0.0, [], layers=('back', 'mid', 'front'))
    finally:
        PPa.B.SS = ss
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
    im.thumbnail((size, size), Image.LANCZOS)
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
    from PIL import Image, ImageDraw, ImageFont
    import phonelook
    desc = desc or _film_desc(film)
    kind_name, _, item = name.partition(SEP)
    found = uses(film, desc).get(name)
    if not found:
        raise SystemExit(f'propsheet: {film} does not use "{name}"')
    panels, S = [], 640
    for p in photos(name) or []:
        panels.append((_fit(Image.open(os.path.join(ROOT, p)).convert('RGB'), S), 'photo: ' + os.path.basename(p)))
    if not panels:
        panels.append((Image.new('RGB', (S, S), (250, 236, 236)), 'NO PHOTO (old kind: drawn as it stands)'))
    done = set()                                       # one panel per camera: the nearest copy it sees
    for view, it in sorted(found, key=lambda q: _lens_dist(desc, *q)):
        if view in done or not seen_from(desc, view, it):
            continue
        done.add(view)
        pic, close = _paint_alone(desc, view, it, item or None)
        panels.append((_fit(pic, S), f'{view}: {it["name"]}' + ('' if close else ' (cut from its frame)')))
    font = ImageFont.truetype(FONT, 22)
    big = ImageFont.truetype(FONT, 30)
    W = len(panels) * (S + 20) + 20
    out = Image.new('RGB', (W, S + 110), (255, 255, 255))
    dr = ImageDraw.Draw(out)
    dr.text((20, 14), f'{name}  (prop sheet, {film}: photo, then each camera close up)', fill=(20, 20, 20), font=big)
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
    rec[name] = {'code': code_key(kind_name), 'sheet': os.path.relpath(path, ROOT), 'photos': photos(name),
                 'looked': None}
    _save(film, rec)
    try:
        phonelook.made(film, 'prop', name, json.dumps(rec[name], sort_keys=True), spawn=False)
    except Exception:
        pass
    return path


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
    kind_name = name.partition(SEP)[0]
    out = []
    if not photos(name):
        out.append('a reference photo (references/props.txt)')
    r = rec.get(name)
    if not r:
        out.append(f'its sheet (python3 source/propsheet.py sheet {film} "{name}")')
    elif r.get('code') != code_key(kind_name) or sorted(r.get('photos') or []) != sorted(photos(name)):
        out.append(f'a new sheet: its drawing or photo changed (python3 source/propsheet.py sheet {film} "{name}")')
    elif not r.get('looked'):
        out.append(f'a look at its sheet beside the photo (python3 source/propsheet.py looked {film} "{name}" "...")')
    return out


def faults(film):
    """One line per new prop kind the film uses that is not ready."""
    try:
        used = uses(film)
    except (OSError, ValueError) as e:
        return [] if isinstance(e, FileNotFoundError) else [f'{film}: places unreadable ({e})']
    rec = _record(film)
    out = []
    for name in sorted(used):
        if is_new(name):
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
        if c and os.path.exists(PL.places_file(c)):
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
        used = uses(film)
        new = [n for n in sorted(used) if is_new(n)]
        print(f'{film}: {len(used)} prop kinds used, {len(new)} new since the rule')
        for n in new:
            lack = lacks(film, n)
            print(f'  {n}: ' + ('ready' if not lack else 'lacks ' + '; '.join(lack)))
        return 0
    if len(a) >= 2 and a[0] in ('sheet', 'all'):
        film = a[1]
        desc = _film_desc(film)
        used = uses(film, desc)
        names = a[2:] or [n for n in sorted(used) if a[0] == 'all' or is_new(n)]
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
        if rec[name].get('code') != code_key(name.partition(SEP)[0]):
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
