#!/usr/bin/env python3
"""look: the fixing chat's routine in ONE step (tool cost job, chat 2, Sam's Y 29 Nov). Measured on the last film's
two dearest fixing chats (notes/archive/tool-cost-job.md): every look at a frame took 2-3 steps (draw the stills, a hand-
written cropping snippet, open the picture) plus a hand-written probe of the cover check, and every step re-reads the
whole chat (~190k tokens). This draws each time ONCE, runs the checks that work on one frame on that same drawing,
and writes one small labelled picture.

MAP
  draw(film, t) ...... the film's picture at t, recorded for the cover check (one drawing serves both); a drawing that
                       stops (FigureError, any error) is a FAULT line, never swallowed
  frame_faults() ..... the cover check at t, worded as pre-flight words it, with where it is on screen (the crop),
                       and COULD NOT TEST for anyone drawn with no depth
  sheet() ............ per time: the whole frame at phone size (640 px tall), then each meeting point (a fault, or
                       --box) at FULL size (Seeing like Sam 1: phone size first, full size where things meet);
                       --before puts Sam's frame from the last render beside it; --full: whole frames at full size
  main() ............. prints only faults, one line each (8 at most; --full for all), then the picture's path,
                       its size and its rough picture cost. Exit 1 when anything is a FAULT or COULD NOT TEST

    python3 source/look.py FILM T [T ...] [--box X0,Y0,X1,Y1] [--before] [--full] [--no-check] [--out PATH]
    python3 source/look.py test

It is not the pre-flight: only the checks that judge one drawn frame run here (cover, the drawing's own checks).
Moves, pop-ins, outlines and the rest still run in pre-flight before any render (rule 59).
"""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT_DIR = os.path.expanduser('~/.cache/look')
PHONE_H = 640          # px: a whole frame as a phone shows it (1080 x 1920 -> 360 x 640)
CROP = 480             # px: a meeting point at full size, this square at most
MAX_CROPS = 4          # per time; the rest are named in the text
MAX_LINES = 8          # fault lines printed without --full


def film_module(name):
    return sys.modules.get(name) or importlib.import_module(name.replace('-', '_'))


def draw(film, t, check=True):
    """(image or None, cover records or None, error text or None)."""
    import cover
    pic = cover.picture_fn(film)
    if pic is None:
        return None, None, f'{film.__name__} has no picture(t) or frame_image(t)'
    if not check:
        try:
            return pic(t).convert('RGB'), None, None
        except Exception as e:                      # a drawing that stops is reported, never hidden
            return None, None, f'{type(e).__name__}: {e}'
    cover.begin('cover')
    try:
        im = pic(t)
    except Exception as e:
        cover.end()
        return None, None, f'{type(e).__name__}: {e}'
    r = cover.end()
    return im.convert('RGB'), r, None


def frame_faults(film, t, rec, im):
    """([(text, box)], [could-not-test text]): the cover check on this one drawing, as cover_faults words it."""
    import numpy as np
    import cover
    import clipcheck as C
    fr = np.asarray(im)
    al = lambda a, b: C._allowed(film, cover._Part(a), cover._Part(b), t)
    shot = C._shot(film, t)
    out = []
    for far, near, px in cover.faults(rec.items, fr, al):
        x0, y0 = max(far['box'][0], near['box'][0]), max(far['box'][1], near['box'][1])
        x1, y1 = min(far['box'][2], near['box'][2]), min(far['box'][3], near['box'][3])
        box = _meeting(far, near, fr, (x0, y0, x1, y1)) if x1 > x0 and y1 > y0 else tuple(far['box'])
        out.append((f'{t:.2f} s (shot {shot}): {far["name"]} ({far["rng"][0]:.2f} m away) is drawn over '
                    f'{near["name"]} ({near["rng"][1]:.2f} m, nearer): passes through it on screen ({px} px)', box, px))
    out.sort(key=lambda f: -f[2])
    blind = []
    if not rec.items:
        blind.append(f'{t:.2f} s: clipcheck: COULD NOT TEST: nothing the film draws was recorded (cover.py)')
    elif rec.blind:
        blind.append(f'{t:.2f} s (shot {shot}): clipcheck: COULD NOT TEST: {", ".join(sorted(rec.blind))} drawn '
                     f'with no depth (cover.person(img, who, depth))')
    return [(a, b) for a, b, _ in out], blind


def _meeting(far, near, fr, box):
    """The box round the pixels where the further thing really shows over the nearer one (the frame holds the
    further one's own colour inside both shapes), so the full-size crop lands on the meeting point, not on the middle
    of two big boxes. Falls back to the overlap of their boxes."""
    import numpy as np
    x0, y0, x1, y1 = box

    def cut(r):
        sx, sy = x0 - r['box'][0], y0 - r['box'][1]
        return r['mask'][sy:sy + y1 - y0, sx:sx + x1 - x0], r['px'][sy:sy + y1 - y0, sx:sx + x1 - x0].astype(int)
    try:
        ma, pa = cut(far)
        mb, _ = cut(near)
        f = fr[y0:y1, x0:x1, :3].astype(int)
        hit = ma & mb & (np.abs(f - pa[..., :3]).max(-1) <= 6)
        ys, xs = np.nonzero(hit)
    except Exception:
        return box
    if not len(xs):
        return box
    return (x0 + int(xs.min()), y0 + int(ys.min()), x0 + int(xs.max()) + 1, y0 + int(ys.max()) + 1)


def _group(boxes, size=CROP):
    """Faults whose meeting points share one full-size window become one crop with all their names."""
    out = []
    for lab, b in boxes:
        c = ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
        for g in out:
            if abs(g[2][0] - c[0]) < size / 3 and abs(g[2][1] - c[1]) < size / 3:
                g[0].append(lab)
                break
        else:
            out.append(([lab], b, c))
    return [(' + '.join(labs), b) for labs, b, _ in out]


def _crop(im, box, size=CROP):
    """A full-size window on box's centre (never scaled up); a box bigger than the window is scaled to fit."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    if w <= size and h <= size:
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
        x0 = max(0, min(im.width - size, cx - size // 2))
        y0 = max(0, min(im.height - size, cy - size // 2))
        win = (x0, y0, min(im.width, x0 + size), min(im.height, y0 + size))
        return im.crop(win), win, 1.0
    c = im.crop(box)
    k = size / max(w, h)
    return c.resize((max(1, int(w * k)), max(1, int(h * k)))), tuple(box), k


def _label(im, text):
    from PIL import Image, ImageDraw
    out = Image.new('RGB', (im.width, im.height + 18), 'white')
    out.paste(im, (0, 0))
    ImageDraw.Draw(out).text((4, im.height + 3), text[:max(8, im.width // 6)], fill=(200, 0, 0))
    return out


def sheet(rows, full=False, out=None):
    """rows: [(t, image, before or None, [(label, box)])] -> one picture; returns (path, (w, h))."""
    from PIL import Image, ImageDraw
    tiles_rows = []
    for t, im, bef, boxes in rows:
        tiles = []
        for name, src in (('before (last render)', bef), ('now', im)):
            if src is None:
                continue
            k = 1.0 if full else min(1.0, PHONE_H / src.height)
            small = src.resize((max(1, int(src.width * k)), max(1, int(src.height * k)))) if k < 1 else src.copy()
            d = ImageDraw.Draw(small)
            crops = []
            for i, (lab, box) in enumerate(_group(boxes)[:MAX_CROPS]):
                c, win, s = _crop(src, box)
                d.rectangle(tuple(int(v * k) for v in win), outline=(255, 0, 0), width=2)
                d.text((int(win[0] * k) + 3, int(win[1] * k) + 2), str(i + 1), fill=(255, 0, 0))
                crops.append(_label(c, f'{i + 1} {name} {"full size" if s == 1 else f"x{s:.2f}"}: {lab}'))
            tiles.append(_label(small, f'{t:.2f}s {name}' + ('' if full or k == 1 else ' (phone size)')))
            tiles += crops
        tiles_rows.append(tiles)
    rows_im = []
    for tiles in tiles_rows:
        w, h = sum(i.width for i in tiles) + 4 * (len(tiles) - 1), max(i.height for i in tiles)
        r = Image.new('RGB', (w, h), (235, 235, 235))
        x = 0
        for i in tiles:
            r.paste(i, (x, 0))
            x += i.width + 4
        rows_im.append(r)
    W, H = max(r.width for r in rows_im), sum(r.height for r in rows_im) + 4 * (len(rows_im) - 1)
    s = Image.new('RGB', (W, H), (235, 235, 235))
    y = 0
    for r in rows_im:
        s.paste(r, (0, y))
        y += r.height + 4
    os.makedirs(OUT_DIR, exist_ok=True)
    p = out or os.path.join(OUT_DIR, 'look.png')
    s.save(p)
    return p, s.size


def look(film_name, ts, box=None, before=False, full=False, check=True, out=None):
    """(fault lines, could-not-test lines, picture path or None, picture size)."""
    film = film_module(film_name)
    faults, blind, rows = [], [], []
    for t in ts:
        im, rec, err = draw(film, t, check)
        if err:
            faults.append(f'{t:.2f} s: the drawing stopped: {err}')
            continue
        boxes = []
        if check:
            fs, bl = frame_faults(film, t, rec, im)
            faults += [f for f, _ in fs]
            blind += bl
            boxes = [(f.split(': ', 1)[1].split(' (')[0] + ' over ' + f.split('drawn over ')[1].split(' (')[0], b)
                     for f, b in fs]
        if box:
            boxes = [('--box', box)] + boxes
        bef = None
        if before:
            import still
            bef = still.before(film_name, t)
            if bef is not None and bef.size != im.size:
                bef = bef.resize(im.size)
        rows.append((t, im, bef, boxes))
    p, size = sheet(rows, full, out) if rows else (None, (0, 0))
    return faults, blind, p, size


def report(film_name, ts, faults, blind, p, size, full=False, check=True):
    n = len(faults) + len(blind)
    ran = 'cover check and the drawing\'s own checks' if check else 'the drawing\'s own checks only (--no-check)'
    lines = [f'look {film_name} {" ".join(f"{t:g}" for t in ts)}: ' +
             (f'{n} fault(s) ({ran})' if n else f'no faults ({ran})')]
    shown = (faults + blind) if full else (faults + blind)[:MAX_LINES]
    lines += [f' FAULT {f}' if 'COULD NOT TEST' not in f else f' {f}' for f in shown]
    if n > len(shown):
        lines.append(f' +{n - len(shown)} more: --full')
    if p:
        lines.append(f'look: {p} ({size[0]}x{size[1]} px, about {size[0] * size[1] // 750} picture tokens)')
    return lines


def test():
    """A made-up film: an arm 2.2 m away drawn over a name card 1.44 m away is ONE fault, cropped at full size; drawn
    the right way round, none; a drawing that stops is a FAULT; a person drawn with no depth is COULD NOT TEST; the
    picture stays small (a frame at phone size and one crop); --full gives the frame at full size."""
    import types
    import tempfile
    import cover
    import figure
    from PIL import Image, ImageDraw

    def film(order, depth=True, broken=False):
        def picture(t):
            if broken:
                raise figure.FigureError("figure check: L arm: elbow folded back across the body")
            img = Image.new('RGBA', (1080, 1920), (255, 255, 255, 255))
            d = ImageDraw.Draw(img)
            card = lambda: d.rectangle((400, 1000, 700, 1100), fill=(240, 236, 220), outline=(0, 0, 0))
            arm = lambda: d.rectangle((500, 900, 560, 1150), fill=(40, 40, 70))
            steps = {'card': (lambda: cover.thing(img, 'name card', 1.44), card),
                     'arm': ((lambda: cover.person(img, 'andy', 2.2)) if depth else None, arm)}
            for k in order:
                ctx, fn = steps[k]
                if ctx is None:
                    fn()
                    continue
                with ctx():
                    fn()
            if not depth:
                REC = cover.REC[0]
                if REC is not None:
                    REC.blind.add('andy')
            return img.convert('RGB')
        m = types.ModuleType('fake_look_film')
        m.picture, m.SHOTS, m.FPS = picture, [('1', 0, 1)], 12
        return m

    out = []
    with tempfile.TemporaryDirectory() as tmp:
        sys.modules['fake_look_film'] = film(['card', 'arm'])
        wrong, bl, p, size = look('fake_look_film', [0.0], out=os.path.join(tmp, 'a.png'))
        if len(wrong) != 1 or 'andy' not in wrong[0] or 'name card' not in wrong[0]:
            out.append(f'arm over the nearer card: {wrong}')
        if not p or size[1] > PHONE_H + 18 or size[0] > 360 + 4 + CROP:
            out.append(f'picture not small: {size}')
        import numpy as np
        crop = np.asarray(Image.open(p).crop((364, 0, 364 + CROP, CROP)).convert('RGB')).astype(int)
        if not ((crop[..., 0] < 80) & (crop[..., 2] > 60)).any():
            out.append('the crop does not hold the arm at full size')
        lines = report('fake_look_film', [0.0], wrong, bl, p, size)
        if len(lines) != 3 or not lines[1].startswith(' FAULT') or 'picture tokens' not in lines[2]:
            out.append(f'report lines: {lines}')
        sys.modules['fake_look_film'] = film(['arm', 'card'])
        right, bl2, _, _ = look('fake_look_film', [0.0], out=os.path.join(tmp, 'b.png'))
        if right or bl2:
            out.append(f'drawn right, still faulted: {right} {bl2}')
        sys.modules['fake_look_film'] = film(['card', 'arm'], broken=True)
        stop, _, p3, _ = look('fake_look_film', [0.0], out=os.path.join(tmp, 'c.png'))
        if not stop or 'FigureError' not in stop[0]:
            out.append(f'a drawing that stops was not a fault: {stop}')
        sys.modules['fake_look_film'] = film(['card', 'arm'], depth=False)
        _, blind, _, _ = look('fake_look_film', [0.0], out=os.path.join(tmp, 'd.png'))
        if not blind or 'COULD NOT TEST' not in blind[0]:
            out.append(f'no depth was not COULD NOT TEST: {blind}')
        sys.modules['fake_look_film'] = film(['card', 'arm'])
        _, _, _, fsize = look('fake_look_film', [0.0], full=True, out=os.path.join(tmp, 'e.png'))
        if fsize[1] < 1920:
            out.append(f'--full frame not full size: {fsize}')
        many = report('x', [0.0], [f'f{i}' for i in range(12)], [], None, (0, 0))
        if len(many) != 1 + MAX_LINES + 1 or '+4 more' not in many[-1]:
            out.append(f'12 faults not capped with a +more line: {len(many)}')
        if len(report('x', [0.0], [f'f{i}' for i in range(12)], [], None, (0, 0), full=True)) != 13:
            out.append('--full does not print every fault')
    sys.modules.pop('fake_look_film', None)
    return not out, '; '.join(out) or (f'one fault, cropped full size, picture {size[0]}x{size[1]} (about '
                                        f'{size[0] * size[1] // 750} tokens); right way round clean; a stopped drawing '
                                        f'and a depthless person both reported; --full {fsize[0]}x{fsize[1]}')


def main(a):
    if not a or a[0] in ('-h', '--help'):
        print(__doc__)
        return 0
    if a[0] == 'test':
        ok, d = test()
        print('PASS' if ok else 'FAIL', d)
        return 0 if ok else 1
    film, rest = a[0], a[1:]

    def opt(k):
        nonlocal rest
        if k not in rest:
            return None
        i = rest.index(k)
        v = rest[i + 1]
        rest = rest[:i] + rest[i + 2:]
        return v
    box = opt('--box')
    box = tuple(int(float(v)) for v in box.split(',')) if box else None
    out = opt('--out')
    flags = {f for f in rest if f.startswith('--')}
    ts = [float(x) for x in rest if not x.startswith('--')]
    full, check = '--full' in flags, '--no-check' not in flags
    faults, blind, p, size = look(film, ts, box, '--before' in flags, full, check, out)
    print('\n'.join(report(film, ts, faults, blind, p, size, full, check)))
    return 1 if faults or blind else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
