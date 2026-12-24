"""quickrender: an animatic draws only what changed, only as finely as its size shows, and checks each picture once (Sam, 24 Dec: "a firm encoded solution to
cutting animatic rendering time as it is currently the aspect of our builds that slows us down the most").

film_engine.render does all of this by itself for every review copy (an animatic, a small clip); nobody has to name a shot or set a switch. A final is never touched:
it draws everything, at full fineness.

MAP
  review()         is this render a review copy (smaller than full size)?
  people()         1. people drawn 2 dots for each dot of the page each way, not 3: the page is already twice the animatic's size
  look()           2. the paper look laid at the animatic's own size (its sizes scale; the paper is the full sheet made smaller), not at full size and then shrunk
  sort_out()       3. after a change of code: a few pictures of every shot are drawn again and compared, dot for dot, with the ones kept. Between two that came out
                      the same, a picture is kept if the story says the same at its time (told()); everything else is drawn. Before, any change redrew the film
  told()           what the story says at a time: the camera, everybody's pose and face. A film that keeps it elsewhere gives its own told(t). With none, twice as
                      many pictures are compared
  kept_check()     4. the clipping check and the solid room keep each picture's CLEAN answer beside the picture: the same picture, the same check, the same allowances:
                      not worked out again. A picture with any line, and one picture of every shot, is always worked out afresh. They used to run again on a third
                      of the film after every animatic, nearly as long as the drawing, with nothing on the screen
  report()         the time each part took, the slowest shots; one line a render in notes/logs/animatic-times.tsv

Limit: a change shorter than half a second, between two pictures that came out the same, that the story's own words (told) do not hold, would be missed on an animatic.
--redo SHOT draws a shot whole; a clip (--span) and the final always draw everything.
"""
import hashlib
import json
import os
import pickle
import time

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(os.path.dirname(HERE), 'notes', 'logs', 'animatic-times.tsv')
FINE = 2                         # 1 was tried (24 Dec): a third quicker again, but six times as many dots of the pen line move
APART = .5                       # seconds between the pictures compared (half that for a film that cannot say what its story holds)
STORE = {}                       # the render at work: cache, fps, key (kept_check); empty: every check is worked out
CHECKERS = ('cover', 'world', 'clipcheck', 'flatsolid', 'solidity')
ALLOWS = ('ALLOW', 'CONTACT', 'TOUCH', 'REST', 'MOMENTUM', 'PUSH', 'FREE', 'SWAP', 'EXCLUDE', 'COVER', 'HEIGHT', 'PROP', 'THROUGH', 'CARR', 'WORLD', 'ROOM', 'MARK', 'CAM', 'CLEAR')


def review(size, ss):
    return ss == 1 and size[0] < 1080


def people(on):
    """On: people drawn for a review copy. Returns what it was."""
    import blocks_people as P
    was, P.FINE[0] = P.FINE[0], FINE if on else None
    return was


def put_back(was):
    import blocks_people as P
    P.FINE[0] = was


def look(pic, size):
    """The house look for a review copy: laid at its own size, handed back at the page's size (each dot as a square, so shrinking it by `size` gives it exactly).
    None when the page is not a whole number of times bigger."""
    import house_look as H
    k = pic.size[0] // size[0]
    if k < 2 or pic.size != (size[0] * k, size[1] * k):
        return None
    key = ('small', *size)
    if key not in H._PAPER:
        sheet = Image.fromarray(H.paper(*pic.size))
        H._PAPER[key] = np.asarray(sheet.resize(size, Image.LANCZOS), np.float32)
    return H.apply(pic.convert('RGB').resize(size, Image.LANCZOS), H._PAPER[key]).resize(pic.size, Image.NEAREST)


# ---------------------------------------------------------------------------------------------- what the story says
def _plain(v, deep=0):
    if isinstance(v, np.ndarray):
        return ['a', np.round(v.astype(float), 4).tolist()] if v.dtype.kind in 'fiub' else ['a', str(v.dtype)]
    if isinstance(v, (float, np.floating)):
        return round(float(v), 4)
    if v is None or isinstance(v, (str, bool, int, np.integer)):
        return str(v)
    if deep > 8:
        return type(v).__name__
    if isinstance(v, dict):
        return [[str(k), _plain(x, deep + 1)] for k, x in sorted(v.items(), key=lambda q: str(q[0]))]
    if isinstance(v, (list, tuple, set)):
        return [_plain(x, deep + 1) for x in (sorted(v, key=str) if isinstance(v, set) else v)]
    return [type(v).__name__] + ([_plain(vars(v), deep + 1)] if hasattr(v, '__dict__') and not callable(v) else [])


def told(film, t):
    """A fingerprint of what the story says at t; None when the film cannot say."""
    try:
        if hasattr(film, 'told'):
            v = film.told(t)
        elif all(hasattr(film, a) for a in ('CAST', 'state', 'cam_for')):
            v = [film.shot_of(t), film.cam_for(t), [(w, film.state(w, t)) for w in film.CAST]]
        else:
            return None
        return hashlib.sha1(json.dumps(_plain(v)).encode()).hexdigest()
    except Exception:
        return None


def leave(path, film, t, secs):
    """Beside a drawn picture: what the story said, and how long the picture took."""
    with open(path[:-4] + '.told', 'w') as fh:
        json.dump({'told': told(film, t), 's': round(secs, 2)}, fh)


def _left(path):
    try:
        with open(path[:-4] + '.told') as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


# ---------------------------------------------------------------------------------------------- what changed
def _again(i):
    """Picture i drawn again: is it the one that was kept, dot for dot, with the same body faults?"""
    import film_engine as E
    path = os.path.join(E._JOB['cache'], f'{i:04d}.png')
    try:
        with Image.open(path) as im:
            old = np.asarray(im)
        with open(path[:-4] + '.body.json') as fh:
            body = json.load(fh)
    except (OSError, ValueError):
        old = body = None
    E._frame((i, False))
    if old is None:
        return i, False
    with Image.open(path) as im:
        new = np.asarray(im)
    with open(path[:-4] + '.body.json') as fh:
        return i, old.shape == new.shape and bool((old == new).all()) and json.load(fh) == body


def _same_words(i):
    import film_engine as E
    path = os.path.join(E._JOB['cache'], f'{i:04d}.png')
    was = _left(path).get('told')
    return i, was is not None and was == told(E._JOB['film'], i / E._JOB['fps'])


def _old(path):
    return all(os.path.exists(path[:-4] + e) for e in ('.png', '.code', '.body.json', '.read.json'))


def sort_out(ids, shot_of, fps, cache, code, pool):
    """ids: this render's pictures, in order; code: {picture: the stamp it must carry} (film_engine._prints). Those drawn by older code that would come out the same are kept (stamped with this code). Returns (kept, drawn to
    compare, {shot: how many pictures must be drawn})."""
    import film_engine as E
    at = lambda i: os.path.join(cache, f'{i:04d}.png')
    late = [i for i in ids if not E.frame_kept(at(i), code[i]) and _old(at(i))]
    if not late:
        return 0, 0, {}
    words = dict(pool.imap_unordered(_same_words, late, chunksize=4))
    apart = max(2, int(round(fps * (APART if any(_left(at(i)).get('told') for i in late) else APART / 2))))
    runs, had = [], set(late)                    # stretches of one shot whose pictures are all there
    for i in ids:
        if i in had:
            if runs and runs[-1][-1] == i - 1 and shot_of(i / fps) == shot_of((i - 1) / fps):
                runs[-1].append(i)
            else:
                runs.append([i])
    first = sorted({r[len(r) // 2] for r in runs})                 # the middle of each shot: if it changed there, most of the shot did: look no closer
    same = dict(pool.imap_unordered(_again, first))
    more = sorted({i for r in runs if same[r[len(r) // 2]] for i in [*r[::apart], r[-1]]} - set(first))
    same.update(pool.imap_unordered(_again, more))
    kept, draw = 0, {}
    for r in runs:
        marks = [i for i in r if i in same]
        for i in r:
            if i in same:
                continue
            a, b = max((m for m in marks if m < i), default=None), min((m for m in marks if m > i), default=None)
            plain = _left(at(i)).get('told') is None              # a film that cannot say: the two pictures either side decide
            if a is not None and b is not None and same[a] and same[b] and (plain or words[i]):
                with open(at(i)[:-4] + '.code', 'w') as fh:
                    fh.write(code[i])
                kept += 1
            else:
                draw[shot_of(i / fps)] = draw.get(shot_of(i / fps), 0) + 1
    return kept, len(same), draw


# ---------------------------------------------------------------------------------------------- each check once
def begin_checks(film, cache, fps, times, shot_of):
    """From here the two checks keep their clean answers in this render's folder. times: the pictures to be checked; the middle one of every shot is always done afresh
    (a wrong distance given to a thing changes no dot of the picture)."""
    by = {}
    for t in times:
        by.setdefault(shot_of(t), []).append(round(t, 4))
    h = hashlib.sha1()
    for m in CHECKERS:
        f = os.path.join(HERE, m + '.py')
        if os.path.exists(f):
            with open(f, 'rb') as fh:
                h.update(fh.read())
    for k, v in sorted(vars(film).items()):
        if k.isupper() and any(w in k for w in ALLOWS):
            h.update(json.dumps([k, _plain(v)]).encode())
    STORE.update(film=film.__name__, cache=cache, fps=fps, key=h.hexdigest(), mod=film, fresh={v[len(v) // 2] for v in by.values()})


def end_checks():
    STORE.clear()


def kept_check(kind, args, work, clean):
    """work(args), args (film's name, t), or its answer kept from the last time this very picture was checked and came out clean(answer)."""
    name, t = args[:2]
    if STORE.get('film') != name or abs(round(t * STORE['fps']) - t * STORE['fps']) > .02:
        return work(args)
    path = os.path.join(STORE['cache'], f'{int(round(t * STORE["fps"])):04d}.png')
    try:
        with open(path, 'rb') as fh:
            key = (hashlib.sha1(fh.read()).hexdigest(), told(STORE['mod'], t), STORE['key'])
    except OSError:
        return work(args)
    side = f'{path[:-4]}.{kind}.pkl'
    try:
        with open(side, 'rb') as fh:
            was, got = pickle.load(fh)
        if was == key and round(t, 4) not in STORE['fresh']:
            return got
    except Exception:
        pass
    got = work(args)
    try:
        if os.path.exists(side):
            os.remove(side)
        if clean(got):
            with open(side, 'wb') as fh:
                pickle.dump((key, got), fh)
    except Exception:                             # an answer that will not save is worked out again next time
        if os.path.exists(side):
            os.remove(side)
    return got


# ---------------------------------------------------------------------------------------------- how long it took
def report(name, size, cache, ids, shot_of, fps, drawn, t_draw, t_check, log=True):
    per = {}
    for i in ids:
        s = _left(os.path.join(cache, f'{i:04d}.png')).get('s')
        if s:
            per.setdefault(shot_of(i / fps), []).append(s)
    slow = sorted(((sum(v) / len(v), k) for k, v in per.items()), reverse=True)[:3]
    line = f'TIME: {len(ids)} pictures, {drawn} drawn, drawing {t_draw / 60:.1f} min, checks after {t_check / 60:.1f} min; slowest shots ' + \
        ', '.join(f'{k} ({s:.1f} s a picture)' for s, k in slow)
    if log and os.path.exists(os.path.join(os.path.dirname(HERE), 'notes', name.replace('_', '-') + '.md')):
        new = not os.path.exists(LOG)
        with open(LOG, 'a') as fh:
            if new:
                fh.write('when\tfilm\tsize\tpictures\tdrawn\tdrawing min\tchecks min\tslowest shots\n')
            fh.write(f'{time.strftime("%Y-%m-%d %H:%M")}\t{name}\t{size[0]}x{size[1]}\t{len(ids)}\t{drawn}\t{t_draw / 60:.1f}\t{t_check / 60:.1f}\t'
                     + ', '.join(f'{k} {s:.1f} s' for s, k in slow) + '\n')
    return line
