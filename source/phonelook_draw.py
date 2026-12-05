#!/usr/bin/env python3
"""phonelook_draw: the drawing side of phonelook.py (Right first time point 3), run as its own program so that the
people, places and pose tools, which call phonelook.made, never import drawing code (freeze.py's count of finished
films reached from the people kit stays 0).

  draw_person() .... five turns full length and the face close, each a phone screen (360 x 640)
  draw_place() ..... the view painted by the kit alone (places.picture)
  draw_pose() ...... the gallery pose on the plain model from five views
  draw() ........... one picture to notes/phone/FILM/KIND-NAME.png
  baseline() ....... every piece that exists now marked seen, no picture

    python3 source/phonelook_draw.py draw FILM person|place|pose NAME [OUT.png]
    python3 source/phonelook_draw.py baseline
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from phonelook import (FULL, PHONE, ROOT, key, picture_path, person_texts, place_texts, pose_text, seen,  # noqa: E402
                       _write)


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
    if argv and argv[0] == 'draw':
        out = draw(argv[1], argv[2], argv[3], argv[4] if len(argv) > 4 else None)
        print(out)
        if os.path.exists(out[:-4] + '.log'):     # drawn: the log (kept only when the drawing failed) goes
            os.remove(out[:-4] + '.log')
    elif argv and argv[0] == 'baseline':
        print(f'{baseline()} pieces marked as seen')
    else:
        print(__doc__)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
