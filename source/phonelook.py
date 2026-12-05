#!/usr/bin/env python3
"""MAP  phonelook: a small phone-size picture from each tool the moment it makes a piece (Right first time point 3; plan
step 3, notes/proposals/right-first-time.md: "each tool that makes a person, pose or set gives one small phone-size
sheet the moment it is made, looked at then, as a viewer, piece by piece; not saved up for the animatic").

  made() ........... called by the tools that make a piece: people.load (each person in the film's people file),
                     places.load (each view in the film's places file), posegallery.pose (each gallery pose). A piece
                     whose description is new or changed since the record (its words hashed) gets its picture drawn
                     at once in a separate process (so nothing the drawing sets can touch the film being drawn) and
                     one line printed: "LOOK (phone size): what, where". Seen before: nothing, no cost.
  draw() ........... the picture itself, each tile one phone screen (360 x 640, a third of the film's 1080 x 1920):
                       person: front, three-quarter, side, three-quarter behind, behind (a full-length shot), then
                               the face close (head and shoulders), true colours, the film's own stamps (people.load)
                       place:  the view painted by the kit alone (places.picture), no cast
                       pose:   the pose on the plain model from five views (posegallery.test), at film scale
  baseline() ....... marks every piece that exists now as seen, with no picture (finished films are never redrawn)
  RECORD ........... notes/phone/made.tsv (committed, merge=union): film, kind, name, hash, date, picture
  OFF .............. no picture while the kit tests run (KITTESTS_RUNNING) or with PHONELOOK=off

Finished films: their pieces are in the baseline, so nothing is drawn for them and none of their frames change (the
picture is made in another process; the tools' return values are untouched).

    python3 source/phonelook.py draw FILM person|place|pose NAME [OUT.png]   draw one now (pose: FILM is 'kit')
    python3 source/phonelook.py baseline                                     mark everything that exists as seen
    python3 source/phonelook.py list [FILM]                                  the pictures made, newest last
"""
import hashlib
import os
import subprocess
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RECORD = os.path.join(ROOT, 'notes', 'phone', 'made.tsv')
OUT_DIR = os.path.join(ROOT, 'notes', 'phone')
PHONE = (360, 640)            # one phone screen: a third of the film frame (1080 x 1920), as every phone sheet here
FULL = (1080, 1920)
_SEEN = None                  # {(film, kind, name): hash}, read once per process


def key(text):
    return hashlib.sha1(text.encode('utf-8')).hexdigest()[:12]


def _off():
    return os.environ.get('KITTESTS_RUNNING') == '1' or os.environ.get('PHONELOOK', '').lower() == 'off'


def seen(path=None):
    global _SEEN
    if _SEEN is not None and path is None:
        return _SEEN
    p = path or RECORD
    out = {}
    if os.path.exists(p):
        for ln in open(p, encoding='utf-8'):
            f = ln.rstrip('\n').split('\t')
            if len(f) >= 4:
                out[(f[0], f[1], f[2])] = f[3]
    if path is None:
        _SEEN = out
    return out


def picture_path(film, kind, name):
    safe = ''.join(c if c.isalnum() or c in '-_' else '-' for c in name.lower())
    return os.path.join(OUT_DIR, film, f'{kind}-{safe}.png')


def _write(film, kind, name, h, pic, path=None):
    p = path or RECORD
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'a', encoding='utf-8') as f:
        f.write(f'{film}\t{kind}\t{name}\t{h}\t{date.today().isoformat()}\t{pic}\n')
    if path is None and _SEEN is not None:
        _SEEN[(film, kind, name)] = h


def made(film, kind, name, text, record=None, spawn=True):
    """A tool has just made piece `name` of `kind` for `film` from the description `text`. New or changed: start its
    phone picture (another process) and say where it will be. Returns the picture's path, or None when seen before."""
    if _off():
        return None
    h = key(text)
    if seen(record).get((film, kind, name)) == h:
        return None
    pic = picture_path(film, kind, name)
    _write(film, kind, name, h, os.path.relpath(pic, ROOT), record)
    if spawn:
        os.makedirs(os.path.dirname(pic), exist_ok=True)
        log = open(pic[:-4] + '.log', 'w')
        subprocess.Popen([sys.executable, os.path.join(HERE, 'phonelook.py'), 'draw', film, kind, name, pic],
                         cwd=ROOT, stdout=log, stderr=log, env=dict(os.environ, PHONELOOK='off'),
                         start_new_session=True)
    print(f'LOOK (phone size): {kind} {name} ({film}) is new or changed: {os.path.relpath(pic, ROOT)} '
          f'(look at it now, as a viewer)', file=sys.stderr)
    return pic


# ---------------------------------------------------------------------------------------------- the descriptions
def person_texts(film):
    import people
    ds = people.parse(open(people.people_file(film), encoding='utf-8').read())
    return {w: person_text(d) for w, d in ds.items() if 'crowd' not in d}


def person_text(d):
    """A person's description as text (the facts the people file gives, before load adds its stamps)."""
    return repr(sorted((k, repr(v)) for k, v in d.items() if not k.startswith('_')))


def place_texts(film, desc=None):
    """Each view's description (its place, colours, camera and pieces) as text."""
    import places
    desc = desc if desc is not None else places.load(film)
    return {v: repr(it) for v, it in desc.get('views', {}).items()}


def pose_text(fn):
    import inspect
    try:
        return inspect.getsource(fn)
    except (OSError, TypeError):
        return repr(fn)


# ---------------------------------------------------------------------------------------------- the picture
def _phone(im):
    """A full film frame (1080 x 1920) as it shows on a phone."""
    return im.convert('RGB').resize(PHONE)


def _strip(tiles, labels, title):
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), 16)
    tw = max(t.size[0] for t in tiles)
    th = max(t.size[1] for t in tiles)
    out = Image.new('RGB', (10 + len(tiles) * (tw + 10), th + 60), (40, 40, 44))
    d = ImageDraw.Draw(out)
    d.text((10, 8), title, font=font, fill=(240, 240, 240))
    for i, (t, lab) in enumerate(zip(tiles, labels)):
        x = 10 + i * (tw + 10)
        out.paste(t, (x, 34))
        d.text((x, 38 + th), lab, font=font, fill=(200, 200, 200))
    return out


def draw_person(film, who):
    import people
    import people_parts as PP
    from PIL import Image
    from satire_style import install_circle_hands
    B, V = PP.B, PP.V
    install_circle_hands(B)
    cast = people.install(people.load(film))
    sp = cast[who]
    B.SS = 1
    cam = B.Cam(1.0, 540, 960)
    tiles, labels = [], []
    s = 1.1 * sp['height'] / 1.75              # a full-length shot: a 1.75 m person about half the screen's height
    for yaw, lab in zip(people.YAWS, ('front', 'three-quarter', 'side', 'three-quarter behind', 'behind')):
        im = Image.new('RGBA', FULL, (226, 222, 214, 255))
        V.person(im, cam, 540, 1760 - 830 * s, s, dict(sp), 0.0, yaw)
        tiles.append(_phone(im))
        labels.append(lab)
    c = 3.0                                    # the face close: head and shoulders fill the screen
    im = Image.new('RGBA', FULL, (226, 222, 214, 255))
    V.person(im, cam, 540, 300 + 363 * c, c, dict(sp), 0.0, 20)   # the head's top near the screen's top
    tiles.append(_phone(im))
    labels.append('close')
    return _strip(tiles, labels, f"{who} ({film}): as a phone shows it")


def draw_place(film, view):
    import places
    return _strip([_phone(places.picture(view, film))], [view], f'{film}, {view}: as a phone shows it')


def draw_pose(name):
    """The pose on the gallery's plain model from five views, drawn as the person tiles are (a full-length shot)."""
    import posegallery as G
    from PIL import Image
    build = next(f for n, f, _ in G.GALLERY if n == name)
    G.B.SS = 1                                 # drawn at film size, as the person tiles (people.sheet's way)
    cam = G.B.Cam(1.0, 540, 960)
    s = 1.1
    tiles, labels = [], []
    for deg, label in G.VIEWS[:5]:
        im = Image.new('RGBA', FULL, G.BG)
        G.V.person(im, cam, 540, 1760 - 830 * s, s, dict(G.MODEL), 0.0, float(deg), build(G.MODEL))
        tiles.append(_phone(im))
        labels.append(label)
    return _strip(tiles, labels, f'pose "{name}": as a phone shows it (a full-length shot)')


def draw(film, kind, name, out=None):
    im = {'person': lambda: draw_person(film, name), 'place': lambda: draw_place(film, name),
          'pose': lambda: draw_pose(name)}[kind]()
    out = out or picture_path(film, kind, name)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.save(out)
    return out


# ---------------------------------------------------------------------------------------------- the baseline
def baseline(record=None):
    """Every piece that exists now, marked seen with no picture (finished films: never drawn)."""
    os.environ['PHONELOOK'] = 'off'              # reading the places file must not start pictures of its own
    old = seen(record)
    n = 0
    for f in sorted(os.listdir(os.path.join(ROOT, 'story'))):
        for suffix, kind, texts in (('-people.txt', 'person', person_texts), ('-places.txt', 'place', place_texts)):
            if not f.endswith(suffix):
                continue
            film = f[:-len(suffix)]
            try:
                got = texts(film)
            except Exception as e:                  # a file the parser refuses: said, not hidden
                print(f'baseline: {film} {kind}s not read ({e})')
                continue
            for name, text in got.items():
                if (film, kind, name) not in old:
                    _write(film, kind, name, key(text), '-', record)
                    n += 1
    import posegallery as G
    for name, fn, _ in G.GALLERY:
        if ('kit', 'pose', name) not in old:
            _write('kit', 'pose', name, key(pose_text(fn)), '-', record)
            n += 1
    return n


def main(argv):
    if not argv:
        print(__doc__)
        return 0
    if argv[0] == 'draw':
        out = draw(argv[1], argv[2], argv[3], argv[4] if len(argv) > 4 else None)
        print(out)
        if os.path.exists(out[:-4] + '.log'):     # drawn: the log (kept only when the drawing failed) goes
            os.remove(out[:-4] + '.log')
    elif argv[0] == 'baseline':
        print(f'{baseline()} pieces marked as seen')
    elif argv[0] == 'list':
        for ln in open(RECORD, encoding='utf-8'):
            f = ln.rstrip('\n').split('\t')
            if f[5] != '-' and (len(argv) < 2 or f[0] == argv[1]):
                print(f'{f[4]}  {f[1]} {f[2]} ({f[0]}): {f[5]}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
