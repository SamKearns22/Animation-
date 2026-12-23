#!/usr/bin/env python3
"""inshot: who does each camera see, and who has newly come into a shot after its framing changed? (Dumbsday V2 point 5,
Sam's Y, 22 Dec: zooming out 25% on Cyclops brought the top of Nightcrawler's head into the bottom of his close-up,
where nobody had put him and nobody noticed.)

It draws each shot small (its start, middle and end), takes where every person was drawn (fixtrace 'body'), and
compares who is seen with the list last accepted for that shot. Anyone new is named with where and how much of the
picture they take; someone gone is named too. Either the drawing is put right or the new list is accepted, once.

  python3 source/inshot.py FILM             name who has come into, or left, each shot (exit 1 if anyone; pre-flight runs it)
  python3 source/inshot.py FILM --accept    this is who belongs in each shot: remember it
Records: source/data/inshot/FILM.json. The first run of a film has nothing to compare with: it lists who is seen."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data', 'inshot')
LEAST = 0.004          # a person's box must cover this share of the picture to count as seen


def _where(box):
    x0, y0, x1, y1 = box
    at = [n for n, hit in (('left edge', x0 < 0), ('right edge', x1 > 1080), ('top edge', y0 < 0), ('bottom edge', y1 > 1920)) if hit]
    return ' and '.join(at) or 'whole'


def seen(trace):
    """{who: (share of the picture, where)} from one drawing's fixtrace records."""
    out = {}
    for h in trace:
        if h.get('kind') != 'body' or not h.get('who'):
            continue
        x0, y0, x1, y1 = h['box']
        w, t = min(1080, x1) - max(0, x0), min(1920, y1) - max(0, y0)
        share = w * t / (1080 * 1920.0) if w > 0 and t > 0 else 0.0
        if share >= LEAST and share > out.get(h['who'], (0,))[0]:
            out[h['who']] = (round(share, 4), _where(h['box']))
    return out


def _draw(args):
    film, t = args
    sys.path.insert(0, HERE)
    import importlib
    import body as B
    import fixtrace
    B.SS = 1
    F = importlib.import_module(film.replace('-', '_'))
    fixtrace.start()
    F.picture(t)
    return seen(fixtrace.take())


def spans(F):
    """[(shot number, start, end)] from the film's SHOTS (name, start, end)."""
    return [(i + 1, float(s[1]), float(s[2])) for i, s in enumerate(F.SHOTS)]


def look(film, shots=None, workers=4):
    """{shot number: {who: [share, where]}} as the film draws now."""
    sys.path.insert(0, HERE)
    import importlib
    from multiprocessing import Pool
    F = importlib.import_module(film.replace('-', '_'))
    todo = [(n, a + (b - a) * u) for n, a, b in spans(F) if shots is None or n in shots for u in (0.03, 0.5, 0.97)]
    with Pool(workers) as pool:
        got = pool.map(_draw, [(film, round(t * 12) / 12) for _, t in todo], chunksize=1)
    out = {}
    for (n, _), g in zip(todo, got):
        d = out.setdefault(str(n), {})
        for who, v in g.items():
            if v[0] > d.get(who, [0])[0]:
                d[who] = list(v)
    return out


def compare(was, now):
    """Plain lines: who has come into each shot since `was`, and who has left it."""
    out = []
    for n in sorted(now, key=int):
        if n not in was:
            continue
        for who in sorted(set(now[n]) - set(was[n])):
            share, where = now[n][who]
            out.append(f'NEW IN SHOT {n}: {who} ({where}, {100 * share:.1f}% of the picture): nobody put them there')
        for who in sorted(set(was[n]) - set(now[n])):
            out.append(f'GONE FROM SHOT {n}: {who} ({was[n][who][1]}, {100 * was[n][who][0]:.1f}% of the picture before)')
    return out


def _path(film):
    return os.path.join(DATA, film + '.json')


def faults(film):
    """Pre-flight's lines ([] when no list has been accepted yet: nothing to compare with)."""
    if not os.path.exists(_path(film)):
        return []
    with open(_path(film)) as fh:
        return compare(json.load(fh), look(film))


def main(a):
    if not a or a[0].startswith('-'):
        print(__doc__)
        return 0
    film = a[0]
    now = look(film)
    if '--accept' not in a and os.path.exists(_path(film)):
        with open(_path(film)) as fh:
            out = compare(json.load(fh), now)
        print('\n'.join(out) or f'{film}: every shot sees who it saw before')
        return 1 if out else 0
    for n in sorted(now, key=int):
        print(f'shot {n}: ' + ', '.join(f'{w} {100 * v[0]:.1f}% ({v[1]})' for w, v in sorted(now[n].items(), key=lambda x: -x[1][0])))
    if '--accept' in a:
        os.makedirs(DATA, exist_ok=True)
        with open(_path(film), 'w') as fh:
            json.dump(now, fh, indent=1, sort_keys=True)
        print(f'remembered: {os.path.relpath(_path(film))}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
