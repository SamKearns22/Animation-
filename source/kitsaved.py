"""kitsaved: the kit's own drawing of the kit test casts (story/blessed-*.txt), saved once, for the kit tests to
hold it to (tool audit chat 4, 3 Dec 2026).

Until 3 Dec the people, places and moves kits were tested by swapping them into Blessed's own film code and comparing
with its frames (people.replicate, places.replicate, acting.replicate). With the finished films' code going to the
store and the kits on one way only, those comparisons are stored with it (store/source/kit_replicate.py), and the
tests hold the kits to these saved pictures and numbers instead, made by the kits alone from the same three
description files:

    people   the 'blessed' people sheet (every person at five turns, the press pack's first 8)  blessed-people.png
             and the 31 journalists' looks                                                     blessed-press.json
    places   each of the 12 views painted by places.picture (half size)                       blessed-place-VIEW.png
    moves    every block's joints on rough.py's draft clock, each twelfth of a second          blessed-moves.json

    python3 source/kitsaved.py make [people|places|moves]   draw them again (only when a kit change is MEANT to
                                                            change them: say so in the commit, as for any held picture)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, 'data', 'kit-saved')
FILM = 'blessed'
PRESS = ('skin', 'hair_c', 'jacket', 'trousers', 'shirt', 'shoe', 'shoulders', 'height', 'hw', 'seed')


def differ(a, b):
    """Share (%) of pixels that differ by more than 24 levels (the kits' replicate bar)."""
    import numpy as np
    A, Bm = np.asarray(a.convert('RGB'), np.int16), np.asarray(b.convert('RGB'), np.int16)
    if A.shape != Bm.shape:
        return 100.0
    return float((np.abs(A - Bm).max(axis=2) > 24).mean() * 100)


def people_sheet():
    """The kit's people sheet of the test cast, as a picture (drawn to a file and read back)."""
    import tempfile
    import people as P
    from PIL import Image
    out = os.path.join(tempfile.mkdtemp(), 'p.png')
    P.sheet(FILM, out)
    return Image.open(out).convert('RGB')


def press():
    """The 31 journalists of the press pack as the kit dresses them: {i: {fact: value}} (JSON-ready)."""
    import people as P
    d = P.crowds(FILM)['press']
    out = {}
    for i in range(31):
        k = P.crowd_person(d, i, 0, None)
        out[str(i)] = {q: k.get(q) for q in PRESS} | {'face_m': k['kit_face']['m']}
    return json.loads(json.dumps(out))


def place(view):
    import body as B
    import places as PL
    B.SS = 1                                      # the house quality for a test picture (a full run leaves others)
    im = PL.picture(view, FILM).convert('RGB')
    return im.resize((im.width // 2, im.height // 2))


def views():
    import places as PL
    return list(PL.load(FILM)['views'])


def _num(v):
    if isinstance(v, bool) or v is None:
        return v
    if isinstance(v, (int, float)):
        return round(float(v), 4)
    if isinstance(v, (tuple, list)):
        return [_num(x) for x in v]
    if isinstance(v, dict):
        return {k: _num(x) for k, x in v.items()}
    if isinstance(v, (set, frozenset)):
        return sorted(str(x) for x in v)
    if isinstance(v, str):
        return v
    return '<' + type(v).__name__ + '>'   # a function or object: its kind only (its text holds a memory address)


def moves():
    """{block: [[t, mark, yaw, joints, head yaw], ...]} on the draft clock, every twelfth of a second of 0-8 s;
    a block left as code is listed with no frames."""
    import acting as A
    import rough as R
    desc = A.load(FILM)
    A.install_gaits(desc)
    film = R.draft_side(FILM, desc)
    out = {}
    for key in desc['shots']:
        b = A.block_for(desc, key)
        rows = []
        if not (b.get('code') and not (b['hands'] or b['body'] or b['walk'] or b['keys'] or b['stance'])):
            for i in range(96):
                t = i / 12
                sp, mark, yaw, j, hy = A.person(desc, film, key, t)
                rows.append([round(t, 4), _num(mark), _num(yaw), _num({k: v for k, v in sorted(j.items())
                                                                         if not k.startswith('_')}), _num(hy)])
        out[key] = rows
    return json.loads(json.dumps(out))


def moves_apart(a, b, tol=1e-3):
    """[(block, frames that differ, worst)] between two moves() results."""
    def worst(x, y):
        if isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
            return max([worst(p, q) for p, q in zip(x, y)] or [0.0])
        if isinstance(x, dict) and isinstance(y, dict):
            return max([worst(x.get(k), y.get(k)) for k in set(x) | set(y)] or [0.0])
        if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
            return abs(x - y)
        return 0.0 if x == y else 99.0
    out = []
    for key in sorted(set(a) | set(b)):
        ra, rb = a.get(key), b.get(key)
        if ra is None or rb is None or len(ra) != len(rb):
            out.append((key, -1, 99.0))
            continue
        ds = [worst(x, y) for x, y in zip(ra, rb)]
        n = sum(d > tol for d in ds)
        if n:
            out.append((key, n, max(ds)))
    return out


def make(what=('people', 'places', 'moves')):
    os.makedirs(DIR, exist_ok=True)
    if 'people' in what:
        people_sheet().save(os.path.join(DIR, 'blessed-people.png'))
        json.dump(press(), open(os.path.join(DIR, 'blessed-press.json'), 'w'), indent=0, sort_keys=True)
    if 'places' in what:
        for v in views():
            place(v).save(os.path.join(DIR, f'blessed-place-{v}.png'))
    if 'moves' in what:
        json.dump(moves(), open(os.path.join(DIR, 'blessed-moves.json'), 'w'), separators=(',', ':'), sort_keys=True)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] != ['make']:
        raise SystemExit(__doc__)
    make(a[1:] or ('people', 'places', 'moves'))
    print('saved in', DIR)
