#!/usr/bin/env python3
"""MAP  facesize: how big each face is on a phone, on the shot board, beside a film Sam liked (cost-cutting job G, his Y 23 Dec).

"Too far away" came three times on Vetoed's desk shot and was fixed by eye each time (10% closer, then posted still
small). Measured since: Trump's head there is 180 dots tall on the 1080 x 1920 picture; in MidTerminal it was 305-312.

  Heads ......... with Heads(film) as h: film.picture(t) -> h.sizes(width): {who: head height in dots of the 1080-wide
                  picture}, read from the film's own drawing (blocks_look.Recorder: hat and hair included). A drawing that tells
                  nobody where its heads are gives {} and the board says NOT MEASURED, never "fine".
  liked() ....... notes/face-sizes.tsv: film, shot, time, people seen, who, head height: films Sam passed, measured by
                  `measure`; their frames in notes/face-sizes/ (small pictures, beside the shot on the board)
  closest() ..... the film's own line, at the top of the board: the closest it ever gets to each person against the closest a liked film
                  gets to them (Vetoed: Trump 172 at best, MidTerminal 312. Its two-shot beside MidTerminal's two-shot read
                  92%, fine: the first version of this tool, which would have missed Sam's note)
  verdict() ..... each shot's line: its biggest face beside liked shots with as many people. Under SMALL of it says SMALLER. A line for Sam and the chat to
                  look at, not a stop: a wide shot may be meant (his call).

    python3 source/facesize.py measure FILM [--shots A,B]   a passed film's sizes into the table
    python3 source/facesize.py show FILM                    a film's shots against the table, no board drawn
"""
import csv
import importlib
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
TABLE = os.path.join(ROOT, 'notes', 'face-sizes.tsv')
PICS = os.path.join(ROOT, 'notes', 'face-sizes')
COLS = ['film', 'shot', 'time', 'people', 'who', 'head']           # `measure` only films Sam passed; leave out a shot he called far away
SMALL = 0.75


class Heads:
    def __enter__(self):
        import blocks_look
        self.r = blocks_look.Recorder()
        self.r.__enter__()
        return self

    def __exit__(self, *a):
        self.r.__exit__(*a)

    def sizes(self, im):
        """{who: dots tall on a 1080-wide picture}, for heads wholly or mostly inside the picture."""
        W, H = im.size
        out, boxes = {}, []
        for p in self.r.people:
            b = p['head']
            if not b:
                continue
            x0, y0, x1, y1 = b
            if x0 <= 0 or y0 <= 0 or x1 >= W or y1 >= H:       # cut by the edge: its height says nothing
                continue
            who = p['who'].split('#')[0]                        # drawn twice in one place (a reflection pass, a second coat) is one person
            if any(w == who and min(x1, q[2]) - max(x0, q[0]) > (x1 - x0) / 2 and min(y1, q[3]) - max(y0, q[1]) > (y1 - y0) / 2
                   for w, q in boxes):
                continue
            boxes.append((who, b))
            out[p['who']] = round((y1 - y0) * 1080 / W)
        return out


def liked(table=TABLE):
    if not os.path.exists(table):
        return []
    with open(table, encoding='utf-8') as f:
        rows = list(csv.DictReader((x for x in f if not x.startswith('#')), delimiter='\t'))
    for r in rows:
        r['people'], r['head'] = int(r['people']), int(r['head'])
    return rows


def group(n):
    return 'one person' if n == 1 else 'two people' if n == 2 else 'a group'


def verdict(film, frames, rows=None):
    """frames: [{who: height}] of one shot. (line, small?): the shot's biggest face beside the middle size of the liked shots with as
    many people (one, two, a group; the biggest face of each)."""
    rows = [r for r in (liked() if rows is None else rows) if r['film'].replace('-', '_') != film.replace('-', '_')]
    best = max(((h, w.split('#')[0], len(f)) for f in frames for w, h in f.items()), default=None)
    if best is None:
        return 'faces: NOT MEASURED (this drawing does not say where its heads are): look at them at phone size', False
    h, who, n = best
    top = {}
    for r in rows:
        if group(r['people']) == group(n):
            top[(r['film'], r['shot'])] = max(top.get((r['film'], r['shot']), 0), r['head'])
    if not top:
        return f'biggest face: {who}, {h} dots tall; no liked shot of {group(n)} to set it beside', False
    mid = statistics.median_low(top.values())
    return (f'biggest face: {who}, {h} dots tall; {len(top)} liked shots of {group(n)}: {min(top.values())} to {max(top.values())}, '
            f'middle {mid}. {"SMALLER: " if h < SMALL * mid else ""}{h / mid:.0%} of the middle'), h < SMALL * mid


def closest(film, shots, rows=None):
    """shots: {shot: [{who: height}]}. The closest look at each person known from a liked film; when none is
    known, the film's biggest face against the middle of the liked films' biggest. [(line, small?, shot, liked row or None)]."""
    rows = [r for r in (liked() if rows is None else rows) if r['film'].replace('-', '_') != film.replace('-', '_')]
    best = {}
    for nm, frames in shots.items():
        for f in frames:
            for w, h in f.items():
                w = w.split('#')[0]
                if h > best.get(w, (0,))[0]:
                    best[w] = (h, nm)
    out = []
    for w, (h, nm) in sorted(best.items(), key=lambda x: -x[1][0]):
        own = [r for r in rows if r['who'] == w]
        if own:
            r = max(own, key=lambda r: r['head'])
            out.append((f'closest look at {w}: {h} dots tall (shot {nm}); in {r["film"]}: {r["head"]}. ', h / r['head'], nm, r))
    if not out and best and rows:
        tops = {}
        for r in rows:
            tops[r['film']] = max(tops.get(r['film'], 0), r['head'])
        mid = statistics.median_low(tops.values())
        w, (h, nm) = max(best.items(), key=lambda x: x[1][0])
        out.append((f'closest face in the film: {w}, {h} dots tall (shot {nm}); in {len(tops)} liked films the middle is {mid}. ', h / mid, nm, None))
    return [(a + (f'SMALLER: {q:.0%}' if q < SMALL else f'{q:.0%}, fine'), q < SMALL, nm, r) for a, q, nm, r in out]


def pic_path(r):
    return os.path.join(PICS, f'{r["film"]}-{str(r["shot"]).replace(" ", "_").replace("/", "_")}.jpg')


def read(film, only=(), at=(0.5,)):
    """[(shot, time, picture, sizes)]: the middle of every camera's longest turn (a film cuts back to the same few cameras)."""
    F, out, longest = importlib.import_module(film.replace('-', '_')), [], {}
    for s in F.SHOTS:
        n, a, b = str(s[0]), float(s[1]), float(s[2])
        if b - a > longest.get(n, (0, 0, 0))[0]:
            longest[n] = (b - a, a, b)
    for nm, (_, a, b) in longest.items():
        if only and nm not in only:
            continue
        for u in at:
            t = a + (b - a) * u
            with Heads() as h:
                try:
                    im = F.picture(t)
                except Exception as e:                       # an old film its own way of drawing broke since
                    print(f'{film} {nm} {t:.1f}: not drawn ({type(e).__name__}: {e})', flush=True)
                    continue
            out.append((nm, round(t, 2), im, h.sizes(im)))
    return out


def measure(film, only=(), save=True):
    got, best = read(film, only), {}
    for nm, t, im, sz in got:
        if sz and (nm not in best or max(sz.values()) > max(best[nm][2].values())):
            best[nm] = (t, im, sz)
    new = [dict(film=film, shot=nm, time=t, people=len(sz), who=w.split('#')[0], head=h)
           for nm, (t, im, sz) in best.items() for w, h in sorted(sz.items(), key=lambda x: -x[1])[:3]]
    if save:
        os.makedirs(PICS, exist_ok=True)
        for nm, (t, im, sz) in best.items():
            im.convert('RGB').resize((216, 384)).save(pic_path(dict(film=film, shot=nm)), quality=78)
        keep = [r for r in liked() if not (r['film'] == film and (not only or r['shot'] in only))]
        with open(TABLE, 'w', encoding='utf-8') as f:
            f.write('# Head heights in films Sam passed (dots, on the 1080 x 1920 picture): source/facesize.py measure FILM\n')
            w = csv.DictWriter(f, COLS, delimiter='\t', lineterminator='\n')
            w.writeheader()
            w.writerows(sorted(keep + new, key=lambda r: (r['film'], float(r['time']), -r['head'])))
    return new, sorted({nm for nm, *_ in got} - set(best))


def main(a):
    if len(a) < 2 or a[0] not in ('measure', 'show'):
        print(__doc__)
        return 1
    only = a[a.index('--shots') + 1].split(',') if '--shots' in a else ()
    if a[0] == 'measure':
        new, none = measure(a[1], only)
        for r in new:
            print(r['shot'], r['who'], r['head'], f'({r["people"]} seen)')
        if none:
            print('NOT MEASURED:', ', '.join(none))
        return 0
    by = {}
    for nm, t, im, sz in read(a[1], only):
        by.setdefault(nm, []).append(sz)
    for ln, *_ in closest(a[1], by):
        print(ln)
    for nm, fr in by.items():
        print(f'{nm}: ' + verdict(a[1], fr)[0])
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
