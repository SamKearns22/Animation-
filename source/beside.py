#!/usr/bin/env python3
"""MAP  beside: EVERY FIX SHOWN BESIDE THE MOMENT SAM COMPLAINED ABOUT (Sam's Y, 25 Dec; before it, a fix was judged by eye on the new drawing alone, and Dumbsday's beards came to him wrong three times)

Nothing to remember: finish.py (a whole animatic) and film_plan's `final OUT --small --span T0 T1` (a clip) call it by themselves. It reads the film's notes table (notes/FILM.md: his words, shot, time), cuts each moment out of
the version he watched, finds the same moment of the same shot in the new one, and makes: one video for Sam (Before | Now, his own words over it) and one picture for the chat (the moment whole, then the part that changed, large).
It cannot tell whether a fault has gone: somebody looks. It does say: a note where NOTHING CHANGED (so not fixed), a note with no time, and shots that changed with no note there.

    python3 source/beside.py FILM NEW.mp4 [--old WATCHED.mp4] [--at T0 T1]          by hand (--at: NEW.mp4 is a clip of these seconds)

HIS CLOCK: a finished film plays 1.2 times faster than it is drawn (1.1 before 27 Dec), or its plan's own `pace:` (rule 70), so 43 s on his phone is 47 s on the corner's clock (Coplifting, 8 Dec: a chat looked in the wrong place). A time in a row is read as his phone's, unless
only the corner's reading falls in the shot the row names, or the cell says "corner"; the line printed says which moment was taken. A row with shots and no time: every shot it names is compared, and the moment that changed most is shown.

  notes(film) ........... his notes, from the table: number, words, shots, seconds as he gave them
  when(...) ............. those seconds on the film's own clock
  watched(film) ......... that version (the last animatic kept in animations/drafts), and its shots' times
  moved(...) ............ a moment of the old film in the new one: the same shot, as far into it
  make(film, new, ...) .. the video, the picture, the lines
The first cut of a note is kept (source/data/beside/FILM/), so three tries at a fix are all set against what HE saw, never against the last try.
"""
import hashlib
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DRAFTS, KEPT = os.path.join(ROOT, 'animations', 'drafts'), os.path.join(HERE, 'data', 'beside')
W, H, FPS = 540, 960, 24
AROUND, LEAST, MOST = .7, 2.2, 6.                      # seconds shown each side of his moment; the shortest and longest pair
SAME = .0015                                           # less of the picture than this differing is the video file's own noise (tried 25 Dec: two makings of one film differ by under .0003)
STAMP = (0, 0, 320, 50)                                 # the time in the corner of a review copy: never a change


def _git(*a, raw=False):
    r = subprocess.run(['git', *a], cwd=ROOT, capture_output=True)
    return (r.stdout if raw else r.stdout.decode('utf-8', 'replace')) if r.returncode == 0 else None


def seconds(s):
    """'39.5', '0:39', '39.5-41', 'about 12 s and 14 s', '17-23 s (chat 2)' -> (from, to); None when no time is there ('board 1', 'all')."""
    s = re.sub(r'\([^)]*\)', ' ', s.lower().replace('\u2013', '-'))
    one = r'(?:\d+:)?\d+(?:\.\d+)?'
    q = re.findall(rf'({one})(?:\s*(?:-|to|and)\s*({one}))?\s*(?:s|sec|secs|seconds?)\b', s) or re.findall(rf'(\d+:\d\d(?:\.\d+)?)(?:\s*(?:-|to|and)\s*(\d+:\d\d(?:\.\d+)?))?', s)
    if not q and re.fullmatch(rf'(?:\s|,|-|to|and|at|about|around|from|corner|{one})+', s):
        q = [(x, '') for x in re.findall(one, s)]
    T = [int(x.split(':')[0]) * 60 + float(x.split(':')[1]) if ':' in x else float(x) for v in q for x in v if x]
    return (min(T), max(T)) if T else None


def notes(film):
    """The rows of the notes table in notes/FILM.md that hold his words."""
    p = os.path.join(ROOT, 'notes', film + '.md')
    out, cols = [], None
    for ln in open(p, encoding='utf-8').read().splitlines() if os.path.exists(p) else ():
        if not ln.startswith('|'):
            cols = None
            continue
        c = [q.strip() for q in re.split(r'(?<!\\)\|', ln)[1:-1]]
        low = [q.lower() for q in c]
        if cols is None:
            cols = {k: low.index(k) for k in ('#', 'shot', 'time', 'note', 'status') if k in low} if {'note', 'time'} <= set(low) else {}
        elif cols and not set(ln) <= set('|-: ') and len(c) > max(cols.values()) and c[cols['note']]:
            g = lambda k: c[cols[k]] if k in cols else ''                                          # noqa: E731
            said = re.search(r'["“](.+)["”]', g('note'))
            at = seconds(g('time')) or seconds(' '.join(re.findall(r'(?:at|around|about|from)\s+((?:\d+:)?\d+(?:\.\d+)?(?:\s*(?:s|sec|seconds)\b)?)', g('note'))))
            out.append(dict(no=g('#'), shot=g('shot'), at=at, cell=g('time'), said=(said.group(1) if said else g('note')), status=g('status'), key=hashlib.sha1((g('#') + g('note')).encode()).hexdigest()[:10]))
    return out


def named(cell, S):
    """The shots a row names: by name, by number (3 to 12, 9 and 10) or `all`."""
    low = cell.lower()
    if re.match(r'\s*all\b', low):
        return list(S)
    out = [s for s in S if re.search(rf'(?<![a-z0-9]){re.escape(s[0].lower())}(?![a-z0-9])', low)]
    if not out:
        for a, b in re.findall(r'(\d+)(?:\s*(?:to|-)\s*(\d+))?', low):
            out += S[int(a) - 1:int(b or a)]
    return list(dict.fromkeys(out))


def when(q, S, speed):
    """His seconds on the film's clock, and which clock they were read on."""
    if q['at'] is None:
        return None, ''
    a, b = q['at']
    his = (a * speed, b * speed)
    if speed == 1.:
        return his, ''
    inside = lambda t: any(s[1] - .3 <= (t[0] + t[1]) / 2 < s[2] + .3 for s in named(q['shot'], S))                  # noqa: E731
    if 'corner' in q['cell'].lower() or (not inside(his) and inside((a, b))):
        return (a, b), "the corner's clock"
    return his, f'his phone; {his[0]:.1f} in the film'


def _shots(film, rev=None):
    """[(name, from, to)] of a film made from its plan, now or as it was at a save; [] for any other film. The films' files are written with - in one place and _ in another: both are tried (30 Dec: keyboard-karen's plan,
    keyboard_karen, was not found, so shots whose times had moved were set beside the wrong ones). A plan that is there but cannot be read is said aloud."""
    import film_plan as FP
    for name in dict.fromkeys((film, film.replace('-', '_'), film.replace('_', '-'))):
        try:
            if rev is None:
                if not os.path.exists(os.path.join(ROOT, 'story', name + '-plan.txt')):
                    continue
                F = FP.Film(name)
            else:
                t = {k: _git('show', f'{rev}:story/{name}-{k}.txt') for k in ('plan', 'people', 'places')}
                if t['plan'] is None:
                    continue
                F = FP.Film(name, **t)
            return [(s['name'], s['t0'], s['t1']) for s in F.D['shots']]
        except Exception as e:
            print(f'BESIDE: the plan of {name} could not be read ({type(e).__name__}: {e}): moments are matched by the clock alone', flush=True)
            return []
    return []


def keep_shots(film):
    """Beside the kept animatic: when each of its shots runs, so the next round can find a moment again after the timing has moved."""
    S = _shots(film)
    if S:
        json.dump(S, open(os.path.join(DRAFTS, film + '-shots.json'), 'w'))


def watched(film, old=None):
    """(the version he watched, its clean copy, its shots). The files on the disk may be the new ones already: the saved ones are his."""
    out = []
    os.makedirs(os.path.join(KEPT, film), exist_ok=True)
    for kind in ('animatic', 'clean'):
        rel = f'animations/drafts/{film}-{kind}.mp4'
        data = None if old else _git('show', f'HEAD:{rel}', raw=True)
        p = os.path.join('/tmp', f'beside-{film}-{kind}.mp4')
        if data:
            open(p, 'wb').write(data)
        out.append(old if old else p if data else None)
    S = _git('show', f'HEAD:animations/drafts/{film}-shots.json')
    if S:
        S = [tuple(q) for q in json.loads(S)]
    else:
        rev = _git('log', '-1', '--format=%H', '--', f'animations/drafts/{film}-animatic.mp4')
        S = _shots(film, rev.strip()) if rev and rev.strip() else []
    return out[0], out[1], S


def moved(t, old, new):
    """The moment in the new film; None when its shot has gone."""
    s = next((s for s in old if s[1] - 1e-6 <= t < s[2]), None)
    if s is None or not new:
        return t
    n = next((n for n in new if n[0] == s[0]), None)
    return None if n is None else min(n[1] + (t - s[1]), n[2] - .05)


class Film:
    """A video's pictures by the film's own clock. off: where in the film a clip starts; speed: how much faster than it was drawn it plays."""

    def __init__(self, path, off=0., speed=1.):
        import cv2
        self.cv, self.c, self.off, self.path, self.speed = cv2, cv2.VideoCapture(path), off, path, speed
        self.fps = self.c.get(cv2.CAP_PROP_FPS) or FPS
        self.len = self.c.get(cv2.CAP_PROP_FRAME_COUNT) / self.fps
        self.pos, self.im = 10 ** 9, None

    def at(self, t):
        """The picture at t. Asked for in order, it only reads on; back, or far ahead, it seeks."""
        w = max(0, min(int(round(self.len * self.fps)) - 1, int((t - self.off) / self.speed * self.fps + 1e-3)))
        if w < self.pos or w > self.pos + 60:
            self.c.set(self.cv.CAP_PROP_POS_FRAMES, w)
            self.pos, self.im = w - 1, None
        while self.pos < w - 1 and self.c.grab():
            self.pos += 1
        if self.pos < w or self.im is None:
            ok, q = self.c.read()
            if ok:
                self.im = q if q.shape[:2] == (H, W) else self.cv.resize(q, (W, H), interpolation=self.cv.INTER_AREA)
            self.pos = w
        return self.im

    def run(self, t0, n, step=1 / FPS):
        """n pictures from t0 on, step apart."""
        return [self.at(t0 + i * step) for i in range(n)]


def speed_of(finished, clean):
    """How much faster the finished film plays than its clean copy."""
    import subtitles
    if not clean:
        return subtitles.SPEED
    a, b = Film(finished).len, Film(clean).len
    return min((1., 1.1, 1.2, 1.43, subtitles.SPEED), key=lambda k: abs(b / k - a))


def _differs(a, b):
    import cv2
    import numpy as np
    x, y = (cv2.resize(cv2.GaussianBlur(q, (5, 5), 0), (W // 2, H // 2), interpolation=cv2.INTER_AREA) for q in (a, b))
    d = (cv2.absdiff(x, y).max(2) > 26).astype(np.uint8)
    d[STAMP[1] // 2:STAMP[3] // 2, STAMP[0] // 2:STAMP[2] // 2] = 0
    return cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))


def change(a, b):
    """The share of the picture that differs."""
    return float(_differs(a, b).mean())


def close(a, b):
    """The part of the picture (a bit under half its width) where most has changed; the middle when nothing has."""
    import cv2
    import numpy as np
    w, h = int(.42 * W), int(.42 * H)
    d = cv2.boxFilter(_differs(a, b).astype(np.float32), -1, (w // 2, h // 2), borderType=cv2.BORDER_CONSTANT)
    y, x = np.unravel_index(int(d.argmax()), d.shape) if d.max() > 0 else (H // 4, W // 4)
    x0, y0 = max(0, min(W - w, 2 * int(x) - w // 2)), max(0, min(H - h, 2 * int(y) - h // 2))
    return x0, y0, x0 + w, y0 + h


def _words(d, xy, text, size, fill, wide, rows=2):
    from PIL import ImageFont
    import body
    while True:
        f = ImageFont.truetype(body.SANS, size)
        L, cur = [], ''
        for w in text.split():
            if d.textlength((cur + ' ' + w).strip(), font=f) > wide and cur:
                L.append(cur)
                cur = w
            else:
                cur = (cur + ' ' + w).strip()
        L.append(cur)
        if len(L) <= rows or size < 20:
            break
        size -= 2
    if len(L) > rows:
        L = L[:rows - 1] + [L[rows - 1] + ' ...']
    for i, q in enumerate(L):
        d.text((xy[0], xy[1] + i * int(size * 1.25)), q, font=f, fill=fill)


def _keep(pics, path):
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for q in pics:
        p.stdin.write(q.tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError('beside: his moment could not be kept')


def _whole(old, new, S0, S1):
    """{shot: [(moment in the old film, share that differs), 4 a second]}, old film to new, by each shot's name. A shot that starts at another time now is compared a picture early and late too."""
    from concurrent.futures import ThreadPoolExecutor
    P = [(n, s[1] + .0625, a + .0625, max(1, int(min(b - a, s[2] - s[1]) * 4) - 1), (0,) if abs(a - s[1]) < 1e-4 else (-1, 0, 1)) for n, a, b in S1 for s in S0 if s[0] == n]

    def pics(k):
        out = []
        for p in P:
            J = p[4] if k else (0,)
            q = [f for i in range(p[3]) for j in J for f in [((new if k else old), p[1 + k] + .25 * i + j / FPS)]]
            out.append([v.at(t) for v, t in q])
        return out
    with ThreadPoolExecutor(2) as ex:
        X, Y = ex.map(pics, (0, 1))
    each = lambda q: [min(change(x, y) for y in q[1][i * len(q[2][4]):(i + 1) * len(q[2][4])]) for i, x in enumerate(q[0])]                  # noqa: E731
    with ThreadPoolExecutor(4) as ex:
        return {p[0]: list(zip([p[1] + .25 * i for i in range(p[3])], D)) for p, D in zip(P, ex.map(each, zip(X, Y, P)))}


def make(film, new, clean=None, at=None, old=None, out=None):
    """new: the finished film (or a clip, at=(from, to)); clean: its copy without subtitles. Returns the lines it prints."""
    import cv2
    import numpy as np
    from PIL import Image, ImageDraw
    film = film.replace('_', '-')
    N = notes(film)
    if not N:
        return []
    home = os.path.join(KEPT, film)
    seen, was_clean, S0 = watched(film, old)
    if not seen:
        return [f'BESIDE: no earlier animatic of {film} is kept: nothing to set his notes against']
    rec = os.path.join(home, 'notes.json')
    R = json.load(open(rec)) if os.path.exists(rec) else {}
    fresh = [q for q in N if q['key'] not in R]
    if fresh:                                                                                    # new notes: a new round
        turn = 1 + max([r['round'] for r in R.values()], default=0)
    else:
        turn = max([r['round'] for r in R.values()], default=1)
    S1, fast = _shots(film) or S0, speed_of(seen, was_clean)
    B = Film(new, at[0] if at else 0., 1. if at else speed_of(new, clean))
    C = _whole(Film(was_clean), Film(clean), S0, S1) if not at and clean and was_clean and S0 else {}
    A = Film(seen, speed=fast)
    lines, rows, hit = [], [], set()
    for q in N:
        r = R.get(q['key'])
        if r is None:
            r = R[q['key']] = dict(round=turn, no=q['no'])
        if r['round'] != turn and not q['status'].lower().startswith('open'):
            continue
        more, where = '', named(q['shot'], S0)
        if 'a' not in r:                                                                         # the first time: his moment, on the film's clock
            t, clock = when(q, S0, fast)
            if t is None:
                D = [(v, m) for s in where for m, v in C.get(s[0], ())]
                if not D:
                    if not at:
                        lines.append(f'NOTE {q["no"]}: ' + ('its shots could not be compared here' if where else 'no time or shot written in its row, so nothing was compared'))
                    continue
                t, clock = (max(D)[1],) * 2, 'where it changed most'
            mid = (t[0] + t[1]) / 2
            s = next((s for s in S0 if s[1] - 1e-6 <= mid < s[2]), None)
            a = max(0., min(t[0] - AROUND, mid - LEAST / 2))
            long = min(MOST, max(t[1] + AROUND, mid + LEAST / 2) - a)
            if s:                                                                                # inside its own shot: the next one may have moved
                a = max(a, s[1])
                long = min(long, s[2] - a)
            r.update(t=t, clock=clock, a=a, long=long, fast=fast, S=[list(x) for x in S0])
            r['n'] = max(2, int(long / fast * FPS))
            _keep(A.run(a, r['n'], fast / FPS), os.path.join(home, q['key'] + '.mp4'))           # picture by picture: a cut by the second began a picture early, and everything that moves looked changed (25 Dec)
        t, a, long = r['t'], r['a'], r['long']
        b = moved(a, r['S'], S1)
        if b is None:
            lines.append(f'NOTE {q["no"]}: its shot is not in the new film: tell Sam')
            continue
        step, mid, skip, n = r['fast'] / FPS, (t[0] + t[1]) / 2 - a, 0, r['n']
        if at:                                                                                   # a clip: the part of his moment it holds, less two pictures at each end (they have no neighbour to be matched with)
            if not at[0] - .05 <= b + mid <= at[1] + .05:
                continue
            skip = max(0, int(np.ceil((at[0] + 2.5 / FPS - b) / step - 1e-6)))
            n = max(2, min(n, int((at[1] - 2.5 / FPS - b) / step)) - skip)
        X = Film(os.path.join(home, q['key'] + '.mp4')).run(skip / FPS, n)
        b += skip * step
        Y = B.run(b, n, step)
        Z = [B.run(b + j / FPS, n, step) for j in (-2, -1, 1, 2)] if any(change(x, y) > SAME for x, y in zip(X[::4], Y[::4])) else []
        D = [min(change(x, y) for y in ys) for x, *ys in zip(X, Y, *Z)]                          # a picture early or late is not a change
        i = min(n - 1, max(0, int(mid / step) - skip))
        if D[i] <= SAME:                                                                         # look where it changes, not where it does not
            i = D.index(max(D))
        dead = [s[0] for s in where if s[0] in C and max(v for _, v in C[s[0]]) <= SAME]
        if q['at'] is None and len(where) > 1 and dead:
            more = f'; NO CHANGE in {len(dead)} of the {len(where)} shots it names: {", ".join(dead)}'
        shot = next((s[0] for s in r['S'] if s[1] - 1e-6 <= a + .02 < s[2]), '?')
        spot = f'{q["at"][0]:g} s ({r["clock"]}, shot {shot})' if q['at'] and r['clock'] else f'{t[0]:.1f} s in the film ({r["clock"] or "shot"}, shot {shot})'
        lines.append(f'NOTE {q["no"]} at {spot}: ' + (f'changed, {100 * max(D):.1f}% of the picture at most' if max(D) > SAME else 'NOTHING CHANGED there: it is not fixed') + more + f'  "{q["said"][:70]}"')
        rows.append((q, X, Y, i, close(X[i], Y[i])))
        hit |= {next((s[0] for s in S1 if s[1] - 1e-6 <= b + .02 < s[2]), None), *(s[0] for s in where)}
    json.dump(R, open(rec, 'w'), indent=1)
    extra = sorted(((max(v for _, v in D), n) for n, D in C.items() if n not in hit), reverse=True)
    extra = [f'{n} ({100 * v:.1f}%)' for v, n in extra if v > SAME] + [f'{s[0]} (new)' for s in S1 if C and s[0] not in C]
    if extra:
        lines.append('ALSO CHANGED, no note there: ' + ', '.join(extra) + ': look before sending')
    if not rows:
        return lines
    out = out or os.path.splitext(new)[0] + '-beside.mp4'
    head = 116
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{2 * W}x{H + head}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p',
                          '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    sheet = Image.new('RGB', (4 * 372, 700 * len(rows)), 'white')
    for k, (q, X, Y, i, box) in enumerate(rows):
        top = Image.new('RGB', (2 * W, head), (244, 240, 230))
        d = ImageDraw.Draw(top)
        _words(d, (16, 8), f'{q["no"]}: {q["said"]}', 28, (30, 28, 28), 2 * W - 32)
        d.text((16, 80), 'Before', font=_font(26), fill=(178, 24, 52))
        d.text((W + 16, 80), 'Now', font=_font(26), fill=(20, 110, 60))
        top = np.asarray(top)
        for x, y in zip(X, Y):
            z = np.concatenate([x[:, :, ::-1], y[:, :, ::-1]], 1)
            z[:, W - 1:W + 1] = 255
            p.stdin.write(np.concatenate([top, z]).tobytes())
        for _ in range(8):
            p.stdin.write(np.concatenate([top, z]).tobytes())
        ds = ImageDraw.Draw(sheet)
        _words(ds, (8, 700 * k + 4), f'{q["no"]}: {q["said"]}', 22, (0, 0, 0), 4 * 372 - 16, rows=1)
        for j, v in enumerate((X[i], Y[i])):
            im = Image.fromarray(v[:, :, ::-1])
            sheet.paste(im.resize((360, 640), Image.LANCZOS), (j * 372, 700 * k + 36))
            sheet.paste(im.crop(box).resize((360, 640), Image.LANCZOS), ((2 + j) * 372, 700 * k + 36))
    p.stdin.close()
    if p.wait():
        raise RuntimeError('beside: the video could not be made')
    pic = os.path.splitext(out)[0] + '.jpg'
    sheet.save(pic, quality=88)
    lines += [f'LOOK at {os.path.relpath(pic, ROOT)} before saying anything is fixed: each row is before, now, and the changed part of each, large', f'SEND with it: {os.path.relpath(out, ROOT)} ({len(rows)} notes, before and now)']
    return lines


def _font(n):
    from PIL import ImageFont
    import body
    return ImageFont.truetype(body.SANS, n)


def tell(*a, **k):
    """make(), printed; a slip in it never stops a render or a finish."""
    try:
        L = make(*a, **k)
    except Exception as e:
        L = [f'BESIDE did not run ({type(e).__name__}: {e}): set each fix beside the old version by hand (rule 105)']
    print('\n'.join(L), flush=True)
    return L


if __name__ == '__main__':
    sys.path.insert(0, HERE)
    a = sys.argv[1:]
    if len(a) < 2:
        raise SystemExit(__doc__)
    print('\n'.join(make(a[0], a[1], old=a[a.index('--old') + 1] if '--old' in a else None, at=tuple(float(x) for x in a[a.index('--at') + 1:a.index('--at') + 3]) if '--at' in a else None)))
