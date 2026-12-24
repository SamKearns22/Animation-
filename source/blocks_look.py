#!/usr/bin/env python3
"""MAP  blocks_look: seeing a draft properly (building-blocks trial, job A, 22 Dec). ONE command turns a draft into a few
phone-size pages, each readable in one look, plus a short list of what the numbers say. Advice only: it stops nothing.
Apart from the kit: it imports the engine's own tap (views.TAP) and edits nothing. In use only if Sam says so.

    python3 source/blocks_look.py pack VIDEO.mp4 OUTDIR [--record REC.json | --film MODULE]
      (a film's animatic keeps REC itself as it draws: VIDEO.mp4.look.json, film_engine._seen; --film draws it all again)
    python3 source/blocks_look.py record MODULE REC.json          the engine's record alone (who is where, every drawing)
    python3 source/blocks_look.py again OLD.mp4 NEW.mp4 T OUT.jpg [--who NAME --record REC.json]   after a fix: before
                                                                  over after, half a second either side of T
    python3 source/blocks_look.py rank FAULTS.md                  the fault list, worst first, the top five on top

THE PAGES (OUTDIR), in the order to open them
  1-film-N.jpg      the whole film small, four pictures a second, and under each row the SOUND: its loudness, what is
                    said, and how much each person is moving, on one clock: a late reaction is a gap you can see
  story.md          the UNDERSTANDING form: filled in from 1-film alone, before the script is opened (STORY below)
  2-person-WHO-N    that person cut out by the engine and enlarged at every beat: body, face, both hands
  2-eyes            everyone's eyes alone, large, and where the other person is: a wrong look shows
  3-same-WHO        the same head, body and held thing from every shot, drawn at ONE size, so a change shows
  4-move-N          the MOVEMENT: each part's path through the shot, a dot per drawing (bunched = slow, spread = fast),
                    and its speed underneath; a flat line is a part that never moves
  numbers.md        what the record measures: jumps, sliding feet, frozen parts, sizes and colours that change
  faults.md         the form for step 7: each fault, its cause, its best fix, what better looks like (FAULTS below)

THE RECORD  {'fps', 'dur', 'shots': [[name, t0, t1]], 'lines': [[t0, t1, who, text]], 'frames': [{'t', 'shot', 'people':
  [{'who', 'yaw', 'k' (picture dots per body unit), 'at' {part: [x, y]}, 'head': box, 'props': [box], 'face': {...}}],
  'things': [[name, box]]}]}. Recorder() takes it from any film that draws people with the kit (views.person). With no
  record (somebody else's film) people come from a body finder on the picture (from_picture: seeing.py's), rougher.

  Recorder 70 | from_picture 209 | sound 393 | film page 399 | person page 455 | eyes page 490 | same page 564 | movement 629 | numbers 714 | forms 863 | pack, again, rank, main 881
"""
import json
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import numpy as np                                                  # noqa: E402
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageOps    # noqa: E402

W = 1080                                      # a page's width: a phone held upright
PARTS = ('head', 'chest', 'hips', 'handL', 'handR', 'footL', 'footR')
COL = {'head': (214, 40, 40), 'chest': (120, 60, 170), 'hips': (120, 120, 120), 'handL': (20, 120, 220), 'handR': (240, 140, 20),
       'footL': (30, 150, 80), 'footR': (150, 190, 30)}
WHO_COL = [(30, 100, 200), (220, 90, 30), (40, 150, 80), (150, 50, 160), (120, 120, 120)]
# What counts, in body units (a person is about 1000 tall, a head about 200): chosen on the clean test scene, where
# each line must stay quiet, then left alone.
JUMP = 170.0                                  # a hand or head further than this in one drawing (1/12 s) ...
JUMP_X = 3.2                                  # ... and this many times its neighbours: a jump, not a fast move
SLIDE = 14.0                                  # a planted foot drifting this far a drawing, for SLIDE_N drawings
SLIDE_N = 3
FROZEN = 1.0                                  # a chest that never moves this far in a whole shot of FROZEN_S or more
FROZEN_S = 0.9
SIZE = 0.09                                   # a head, hat or held thing this share bigger or smaller between shots
HOP = 40.0                                    # head, body and both feet all moved this far at once in one drawing
HAND = 12.0                                   # a hand is there when its colour (within this, Lab) shows where the arm ends
COLOUR = 13.0                                 # a colour this far off (Lab) between shots


def font(n):
    return ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), n)


# ================================================================================================ the record
MEASURING = {'head_box'}


class Recorder:
    """with Recorder() as r: film.picture(t)  ->  r.people: everyone views.person drew, with their joints on the picture."""
    def __init__(self):
        self.people, self.cur, self.img = [], None, None

    def __enter__(self):
        import views
        self.V, self.was = views, views.TAP[0]
        views.TAP[0] = self.tap
        FLAT.append(self)
        return self

    def __exit__(self, *a):
        self.V.TAP[0] = self.was
        if self in FLAT:
            FLAT.remove(self)

    def add(self, who, **p):
        n = sum(q['who'].split('#')[0] == who for q in self.people)
        self.people.append(dict(dict(who=who + (f'#{n + 1}' if n else ''), yaw=0.0, head=None, props=[], face={}, seated=False, done=True), **p))

    @staticmethod
    def _box(a, b):
        q = ImageChops.difference(a.convert('RGB'), b.convert('RGB')).getbbox()
        return [int(v) for v in q] if q else None

    def tap(self, stage, img, **kw):
        if self.was:
            self.was(stage, img, **kw)
        if stage == 'start':
            f = sys._getframe(1)
            while f:
                if f.f_code.co_name in MEASURING:          # drawn on a sheet of its own only to be measured (hats)
                    self.off = img
                    return
                f = f.f_back
            self.img = img
            L, j2, sp, j = kw['L'], kw['j2'], kw['sp'], kw['j']
            P = lambda q: [round(float(v), 1) for v in L.P(*q)]                         # noqa: E731
            mid = lambda a, b: ((j2[a][0] + j2[b][0]) / 2, (j2[a][1] + j2[b][1]) / 2)   # noqa: E731
            at = {'chest': P(mid('shL', 'shR')), 'hips': P(mid('hipL', 'hipR'))}
            for sd in 'LR':
                at['hand' + sd], at['foot' + sd] = P(j2['wr' + sd]), P(j2['foot' + sd])
                at['elbow' + sd], at['shoulder' + sd], at['hip' + sd] = P(j2['el' + sd]), P(j2['sh' + sd]), P(j2['hip' + sd])
            who = str(sp.get('who') or sp.get('name') or 'person')
            n = sum(p['who'].split('#')[0] == who for p in self.people)
            self.cur = dict(who=who + (f'#{n + 1}' if n else ''), yaw=float(kw['yaw'] or 0), k=round(float(L.s), 4), at=at, head=None,
                            props=[], face={}, seated=bool(j.get('seated')), done=False)
            self.people.append(self.cur)
        elif self.cur is None or self.img is not img:
            return
        elif stage in ('head', 'prop'):
            self.snap = img.copy()
            if stage == 'head':
                self.cur['face'] = {k: (round(v, 3) if isinstance(v, float) else v) for k, v in (kw.get('face') or {}).items()
                                    if isinstance(v, (int, float, str, bool))}
        elif stage == 'prop_end':
            b = self._box(self.snap, img)
            if b:
                self.cur['props'].append(b)
        elif stage == 'head_end':
            b = self._box(self.snap, img)
            self.cur['head'], self.cur['done'] = b, True
            if b:
                self.cur['at']['head'] = [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2]


FLAT = []                                     # the records open now (the flat people do not go through views.TAP)
YAW = {'front': 0.0, 'right': 90.0, 'left': -90.0, 'back': 180.0}


def flat(who, G, dot, ppm, size, tall):
    """A flat person (blocks_flat's drawing G) told to every record open now: where the head, hands and feet came out. dot(p): a joint (metres, y up) as a dot of the
    picture; ppm: dots to a metre there; size: the picture's; tall: their height. (Cost cutting step I: the board's face-size line said NOT MEASURED for every flat film.)"""
    if not FLAT:
        return
    q = 1080.0 / size[0]
    P = lambda p: [round(float(v) * q, 1) for v in dot(p)]                                             # noqa: E731
    # the record's L is the left of the picture (views' way); the kit's L is the person's own left
    at, side = {}, (('L', 'R') if G['near'] == 'L' else ('R', 'L')) if G['side'] else ('L', 'R') if G['shL'][0] <= G['shR'][0] else ('R', 'L')
    for sd, k in zip('LR', side):
        at['hand' + sd], at['foot' + sd], at['elbow' + sd], at['shoulder' + sd], at['hip' + sd] = (P(G[n + k]) for n in ('hand', 'an', 'el', 'sh', 'hip'))
    at['chest'], at['hips'] = P((G['shL'] + G['shR']) / 2), P((G['hipL'] + G['hipR']) / 2)
    box, hb = None, G.get('head_box')
    if hb:
        a, b = P((hb[0], hb[3])), P((hb[2], hb[1]))
        if b[0] > 0 and b[1] > 0 and a[0] < 1080 and a[1] < size[1] * q:
            box = [int(round(v)) for v in (*a, *b)]
            at['head'] = [(box[0] + box[2]) / 2, (box[1] + box[3]) / 2]
    F = G['J']['F']
    face = {k: round(float(v), 3) for k, v in F.get('ex', {}).items() if isinstance(v, (int, float))}
    face.update(corners=face.get('smile', 0.0), brow_up=face.get('brow', 0.0) / 11)
    for r in FLAT:
        r.add(str(who), yaw=YAW.get(G['view'], 0.0), k=round(ppm * q * tall / 1000.0, 4), at=dict(at), head=box, face=face, seated=G.get('sat', 0) > .3)


def film_facts(film):
    """(shots, lines, fps, length) from the names films use for them."""
    shots = [[s[0], float(s[1]), float(s[2])] for s in getattr(film, 'SHOTS', [])]
    lines = [[float(x['start']), float(x['end']), str(x.get('who', '')), x['text']] for x in getattr(film, 'LINES', [])
             if isinstance(x, dict) and 'start' in x and 'end' in x]
    return shots, lines, getattr(film, 'FPS', 12), float(getattr(film, 'DUR', 0) or (shots[-1][2] if shots else 0))


def frame_record(film, t, r):
    things = [[n, [round(float(v)) for v in b]] for n, b in (film.look_things(t) if hasattr(film, 'look_things') else [])]
    shot = film.shot_of(t) if hasattr(film, 'shot_of') else ''
    return dict(t=round(t, 4), shot=shot[0] if isinstance(shot, (tuple, list)) else str(shot), people=r.people, things=things)


_F = []


def _rec_one(t):
    with Recorder() as r:
        _F[0].picture(t + 1e-6)
    return frame_record(_F[0], t, r)


def record(film, out, workers=4):
    from multiprocessing import get_context
    shots, lines, fps, dur = film_facts(film)
    _F[:] = [film]
    with get_context('fork').Pool(workers) as p:
        fr = p.map(_rec_one, [n / fps for n in range(int(round(dur * fps)))], chunksize=4)
    rec = dict(fps=fps, dur=dur, shots=shots, lines=lines, frames=fr)
    save(rec, out)
    return rec


def save(rec, out):
    with open(out, 'w') as f:
        json.dump(rec, f, separators=(',', ':'))


# ================================================================================================ the pictures
class Video:
    def __init__(self, path):
        import cv2
        self.path, c = path, cv2.VideoCapture(path)
        self.fps, self.n = c.get(cv2.CAP_PROP_FPS), int(c.get(cv2.CAP_PROP_FRAME_COUNT))
        self.size = (int(c.get(cv2.CAP_PROP_FRAME_WIDTH)), int(c.get(cv2.CAP_PROP_FRAME_HEIGHT)))
        self.dur, self.c, self.keep = self.n / self.fps, c, {}

    def at(self, t):
        import cv2
        i = min(self.n - 1, max(0, int(t * self.fps + 0.5)))
        if i not in self.keep:
            self.c.set(cv2.CAP_PROP_POS_FRAMES, i)
            ok, f = self.c.read()
            if not ok:
                return Image.new('RGB', self.size)
            self.keep[i] = Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
        return self.keep[i]

    def crop(self, t, box, size, scale=1.0):
        """box in the record's dots (1080 wide) cut from the picture at t, fitted in `size`, white outside the frame."""
        k = self.size[0] / 1080
        x0, y0, x1, y1 = (v * k for v in box)
        w, h = size
        return self.at(t).transform((int(w), int(h)), Image.AFFINE, ((x1 - x0) / w, 0, x0, 0, (y1 - y0) / h, y0), Image.BICUBIC,
                                    fillcolor=(255, 255, 255))


def cuts(v, step=1 / 12):
    """Shot changes read from the picture (when there is no record)."""
    out, prev = [0.0], None
    for i in range(int(v.dur / step)):
        g = np.asarray(v.at(i * step).convert('L').resize((54, 96)), float)
        if prev is not None and np.abs(g - prev).mean() > 28:
            out.append(i * step)
        prev = g
    return [[f'shot {i + 1}', a, b] for i, (a, b) in enumerate(zip(out, out[1:] + [v.dur]))]


def from_picture(v, fps=6):
    """No engine record: people found on the finished pictures by a ready-made body finder (seeing.py's models). It
    misses cartoon people often; every page says which way the people were found."""
    import mediapipe as mp
    import seeing
    from mediapipe.tasks import python as mpt
    from mediapipe.tasks.python import vision
    path = seeing.model('pose_landmarker_full.task') if hasattr(seeing, 'model') else None
    lm = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(
        base_options=mpt.BaseOptions(model_asset_path=path), num_poses=4, min_pose_detection_confidence=0.3))
    shots, frames, last, wore = cuts(v), [], [], {}
    names = {'handL': 15, 'handR': 16, 'footL': 27, 'footR': 28, 'elbowL': 13, 'elbowR': 14, 'shoulderL': 11, 'shoulderR': 12,
             'hipL': 23, 'hipR': 24}
    for n in range(int(v.dur * fps)):
        t = n / fps
        r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(np.asarray(v.at(t)))))
        ppl, H = [], 1080 * v.size[1] / v.size[0]
        for P in r.pose_landmarks:
            q = lambda i: [P[i].x * 1080, P[i].y * H]                                    # noqa: E731
            at = {k: q(i) for k, i in names.items()}
            at['chest'] = [(a + b) / 2 for a, b in zip(q(11), q(12))]
            at['hips'] = [(a + b) / 2 for a, b in zip(q(23), q(24))]
            hs = np.array([q(i) for i in range(11)])
            c, r_ = hs.mean(0), max(20.0, np.ptp(hs[:, 0]) * 1.1, np.hypot(*np.subtract(at['chest'], at['hips'])) * 0.3)
            at['head'] = [float(x) for x in c]
            k = max(0.05, math.hypot(*np.subtract(at['chest'], at['hips'])) / 390)
            ppl.append(dict(who='', yaw=0.0, k=k, at=at, head=[c[0] - r_, c[1] - 1.3 * r_, c[0] + r_, c[1] + r_], props=[], face={}))
        free = list(last)
        for p in ppl:                                                  # the same name for whoever is nearest
            near = min(free, key=lambda o: math.hypot(*np.subtract(o['at']['chest'], p['at']['chest'])), default=None)
            if near and math.hypot(*np.subtract(near['at']['chest'], p['at']['chest'])) < 160:
                p['who'] = near['who']
                free.remove(near)
            else:                                                      # else whoever wore this colour before
                c, h = p['at']['chest'], p['at']['hips']
                x, y = c[0], c[1] + 0.4 * (h[1] - c[1])
                col = lab(v.crop(t, [x - 40 * p['k'], y - 40 * p['k'], x + 40 * p['k'], y + 40 * p['k']], (16, 16)))
                taken = {q['who'] for q in ppl if q['who']}
                known = sorted((float(np.linalg.norm(col - g)), w) for w, g in wore.items() if w not in taken)
                p['who'] = known[0][1] if known and known[0][0] < 16 else f'person{len(wore) + 1}'
                wore.setdefault(p['who'], col)
        last = ppl
        shot = next((s[0] for s in shots if s[1] <= t < s[2]), '')
        frames.append(dict(t=t, shot=shot, people=ppl, things=[]))
    lm.close()
    return dict(fps=fps, dur=v.dur, shots=shots, lines=[], frames=frames, found='picture')


# ================================================================================================ helpers on the record
def people_in(rec):
    out = {}
    for f in rec['frames']:
        for p in f['people']:
            out[p['who']] = out.get(p['who'], 0) + 1
    return [w for w, n in sorted(out.items(), key=lambda q: -q[1]) if n >= 3]


def tracks(rec, who, shot):
    """{'t': [...], part: array of (x, y) in body units, 'k'} for who in the shot (gaps left out)."""
    rows = [(f['t'], p) for f in rec['frames'] if shot[1] - 1e-6 <= f['t'] < shot[2] - 1e-6 for p in f['people'] if p['who'] == who]
    if len(rows) < 3:
        return None
    k = float(np.median([p['k'] for _, p in rows]))
    out = dict(t=np.array([t for t, _ in rows]), k=k, rows=rows)
    for q in PARTS:
        if all(p['at'].get(q) for _, p in rows):
            out[q] = np.array([p['at'][q] for _, p in rows]) / k
    return out


def speed(tr, q):
    return np.hypot(*np.diff(tr[q], axis=0).T) if q in tr else np.zeros(len(tr['t']) - 1)


def energy(rec, who):
    """(times, how much the person moves in each drawing: the busiest part, body units, plus the face's own change)."""
    T, E, prev = [], [], None
    for f in rec['frames']:
        p = next((p for p in f['people'] if p['who'] == who), None)
        e = 0.0
        if p and prev and prev[0] == f['shot']:
            a, b = prev[1], p
            e = max([math.hypot(*np.subtract(a['at'][q], b['at'][q])) / b['k'] for q in PARTS if a['at'].get(q) and b['at'].get(q)] or [0])
            for c, g in (('wide', 60), ('brow_up', 400), ('corners', 25), ('jaw', 50), ('lid4', 40)):
                x, y = a['face'].get(c, 0) or 0, b['face'].get(c, 0) or 0
                if isinstance(x, (int, float)) and isinstance(y, (int, float)):
                    e = max(e, abs(x - y) * g)
        T.append(f['t'])
        E.append(e)
        prev = (f['shot'], p) if p else None
    return np.array(T), np.array(E)


def body_box(p, pad=60):
    k = p['k']
    pts = [q for q in p['at'].values() if q]
    x0, y0 = min(q[0] for q in pts), min(q[1] for q in pts)
    x1, y1 = max(q[0] for q in pts), max(q[1] for q in pts)
    for b in [p['head'] or [x0, y0, x1, y1]] + p['props']:
        x0, y0, x1, y1 = min(x0, b[0]), min(y0, b[1]), max(x1, b[2]), max(y1, b[3])
    return [x0 - pad * k, y0 - pad * k, x1 + pad * k, y1 + pad * k]


def fit(box, ratio):
    """The box grown to the tile's shape (width / height)."""
    x0, y0, x1, y1 = box
    w, h, cx, cy = x1 - x0, y1 - y0, (x0 + x1) / 2, (y0 + y1) / 2
    w, h = max(w, h * ratio), max(h, w / ratio)
    return [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2]


def on_screen(box, H=1920):
    x0, y0, x1, y1 = box
    a = max(0, min(1080, x1) - max(0, x0)) * max(0, min(H, y1) - max(0, y0))
    return a / max(1.0, (x1 - x0) * (y1 - y0))


def beats(rec, who, per10=12):
    """The moments worth enlarging for who: each shot's first drawing and its settled end, the middle of each line they
    say, each burst of movement (its fastest drawing and where it lands), then the biggest gaps filled."""
    T, E = energy(rec, who)
    seen = [f['t'] for f in rec['frames'] for p in f['people'] if p['who'] == who and on_screen(body_box(p, 0)) > 0.25]
    if not seen:
        return []
    want = {}
    dt = 1 / rec['fps']
    for n, a, b in rec['shots']:
        want[a + dt] = 5
        want[b - dt] = 3
    for a, b, w, _ in rec['lines']:
        if w == who:
            want[(a + b) / 2] = 4
    for i in range(1, len(E) - 1):
        if E[i] > 25 and E[i] >= E[i - 1] and E[i] > E[i + 1]:
            want[T[i]] = 2 + min(2.5, E[i] / 80)
            j = i
            while j < len(E) - 1 and E[j] > 12 and j - i < 6:
                j += 1
            want[T[j]] = max(want.get(T[j], 0), 2)
    n = max(4, int(per10 * max(1.0, math.ceil(rec['dur'] / 10))))
    pick = []
    for t, _ in sorted(want.items(), key=lambda q: -q[1]):
        t = min(seen, key=lambda s: abs(s - t))
        if all(abs(t - p) > 0.16 for p in pick) and len(pick) < n:
            pick.append(t)
    while len(pick) < min(n, len(seen)):
        t = max(seen, key=lambda s: min(abs(s - p) for p in pick))
        if min(abs(t - p) for p in pick) < 0.2:
            break
        pick.append(t)
    return sorted(pick)


def who_at(rec, who, t):
    f = min(rec['frames'], key=lambda f: abs(f['t'] - t))
    return f, next((p for p in f['people'] if p['who'] == who), None)


def page(title, rows, out, note=''):
    """Rows of (image) stacked under a title."""
    h = 58 + (26 if note else 0) + sum(r.height + 6 for r in rows)
    o = Image.new('RGB', (W, h), (250, 249, 246))
    d = ImageDraw.Draw(o)
    d.text((12, 8), title, font=font(32), fill=(20, 20, 20))
    y = 54
    if note:
        d.text((12, y), note, font=font(17), fill=(110, 110, 110))
        y += 26
    for r in rows:
        o.paste(r, (0, y))
        y += r.height + 6
    o.save(out, quality=84)
    return out


def tag(im, text, col=(20, 20, 20), n=17):
    d = ImageDraw.Draw(im)
    w = d.textlength(text, font=font(n))
    d.rectangle([0, 0, w + 8, n + 6], fill=(255, 255, 255))
    d.text((4, 2), text, font=font(n), fill=col)
    return im


# ================================================================================================ 1 the film and its sound
def sound(path, sr=8000):
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True)
    x = np.frombuffer(r.stdout, np.int16).astype(float) / 32768
    return x, sr


def film_pages(v, rec, outdir):
    x, sr = sound(v.path)
    who = people_in(rec)[:4]
    En = {w: energy(rec, w) for w in who}
    cols = 8
    step = max(0.25, v.dur / (4 * 5 * cols))
    step = math.ceil(step * 4) / 4
    tw = W // cols
    th = int(tw * v.size[1] / v.size[0])
    n = int(math.ceil(v.dur / step))
    rows, outs = [], []
    top = max(1e-3, np.percentile(np.abs(x), 99.5)) if len(x) else 1
    for r0 in range(0, n, cols):
        t0 = r0 * step
        G = 58 + 46
        R = Image.new('RGB', (W, th + G), 'white')
        d = ImageDraw.Draw(R)
        X = lambda t: (t - t0) / step * tw                                                # noqa: E731
        for c in range(cols):
            t = t0 + c * step
            if t < v.dur:
                im = v.at(t).resize((tw - 2, th), Image.LANCZOS)
                R.paste(im, (c * tw, 0))
                d.rectangle([c * tw, 0, c * tw + 44, 17], fill='white')
                d.text((c * tw + 2, 1), f'{t:.2f}', font=font(14), fill='black')
        y = th + 30
        for px in range(W):                                             # the sound's loudness
            a = int((t0 + px / tw * step) * sr)
            s = x[a:a + max(1, int(step / tw * sr))]
            if len(s):
                h = min(1.0, float(np.abs(s).max()) / top) * 26
                d.line([(px, y - h), (px, y + h)], fill=(170, 176, 186))
        for a, b, w, text in rec['lines']:                              # what is said, over its own sound
            if b > t0 and a < t0 + cols * step:
                col = WHO_COL[who.index(w) % 5] if w in who else (0, 0, 0)
                d.line([(X(max(a, t0)), th + 3), (X(b), th + 3)], fill=col, width=5)
                d.text((max(2, X(a)), th + 8), f'{w}: {text}' if a >= t0 - 0.01 else '...' + text[-18:], font=font(16), fill=col)
        for s in rec['shots']:                                          # the cuts
            if t0 <= s[1] < t0 + cols * step and s[1] > 0:
                d.line([(X(s[1]), 0), (X(s[1]), th + G)], fill=(230, 0, 0), width=4)
        base = th + G - 4
        for i, w in enumerate(who):                                     # how much each person moves
            T, E = En[w]
            pts = [(X(t), base - min(1.0, e / 160) * 40) for t, e in zip(T, E) if t0 - 0.1 <= t <= t0 + cols * step + 0.1]
            if len(pts) > 1:
                d.line(pts, fill=WHO_COL[i % 5], width=3)
        rows.append(R)
    note = 'red line = cut | grey = sound | coloured line = how much moves: ' + ', '.join(f'{w} {("blue", "orange", "green", "purple")[i]}'
                                                                                           for i, w in enumerate(who))
    for k in range(0, len(rows), 5):
        outs.append(page(f'The film, {k * cols * step:.0f} to {min(v.dur, (k + 5) * cols * step):.0f} s', rows[k:k + 5],
                         f'{outdir}/1-film-{k // 5 + 1}.jpg', note))
    return outs


# ================================================================================================ 2 a person, enlarged
def person_pages(v, rec, who, outdir):
    B = beats(rec, who)
    outs = []
    for g in range(0, len(B), 12):
        ts = B[g:g + 12]
        rows = []
        bw, bh = W // 4, 390
        body = Image.new('RGB', (W, bh * -(-len(ts) // 4)), 'white')
        heads = Image.new('RGB', (W, 216 * -(-len(ts) // 6)), 'white')
        hands = Image.new('RGB', (W, 118 * -(-len(ts) // 6)), 'white')
        for i, t in enumerate(ts):
            f, p = who_at(rec, who, t)
            if not p:
                continue
            b = body_box(p, 40)
            b[3] = min(b[3], 1960)
            tl = v.crop(f['t'], fit(b, (bw - 4) / (bh - 4)), (bw - 4, bh - 4))
            body.paste(tag(tl, f"{f['t']:.2f} {f['shot']}"), (i % 4 * bw, i // 4 * bh))
            if p['head']:
                h = p['head']
                q = 0.16 * (h[3] - h[1])
                tl = v.crop(f['t'], fit([h[0] - q, h[1] - q, h[2] + q, h[3] + 2 * q], 176 / 212), (176, 212))
                heads.paste(tag(tl, f"{f['t']:.2f}"), (i % 6 * 180, i // 6 * 216))
            for s, sd in enumerate('LR'):
                a = p['at'].get('hand' + sd)
                if a:
                    r = 70 * p['k']
                    tl = v.crop(f['t'], [a[0] - r, a[1] - r * 1.27, a[0] + r, a[1] + r * 1.27], (88, 112))
                    hands.paste(tag(tl, f"{f['t']:.1f}{sd}", n=12), (i % 6 * 180 + s * 90, i // 6 * 118))
        rows = [body, heads, hands]
        outs.append(page(f'{who}, every beat' + (f' ({g // 12 + 1})' if len(B) > 12 else ''), rows, f'{outdir}/2-person-{_safe(who)}-{g // 12 + 1}.jpg',
                         'whole figure; the face at the same moments; left (L) and right (R) hand at the same moments'))
    return outs


def eyes_page(v, rec, outdir):
    """Everyone's eyes alone, big enough to see where they point, with an arrow to the person they share the shot with."""
    rows = []
    tw, th = W // 4, 104
    for who in people_in(rec)[:4]:
        ts = [t for t in beats(rec, who) if (who_at(rec, who, t)[1] or {}).get('head')][:12]
        R = Image.new('RGB', (W, 24 + (th + 4) * -(-len(ts) // 4)), 'white')
        ImageDraw.Draw(R).text((8, 1), who, font=font(17), fill=(60, 60, 60))
        for i, t in enumerate(ts):
            f, p = who_at(rec, who, t)
            h, y = p['head'], (p['head'][3] - p['head'][1])
            r_ = 0.155 * y
            c = [(h[0] + h[2]) / 2, h[1] + 0.53 * y]
            tl = v.crop(f['t'], [c[0] - r_ * (tw - 4) / th, c[1] - r_, c[0] + r_ * (tw - 4) / th, c[1] + r_], (tw - 4, th))
            o = [q for q in f['people'] if q['who'] != who and q['head'] and on_screen(q['head']) > 0.5]
            side = '' if not o else f"   {o[0]['who']} is {'to the right' if o[0]['head'][0] > h[0] else 'to the left'}"
            R.paste(tag(tl, f"{f['t']:.2f}{side}", n=13), (i % 4 * tw, 24 + i // 4 * (th + 4)))
        rows.append(R)
    return [page('Where do they look?', rows, f'{outdir}/2-eyes.jpg', 'the eyes alone at every beat; the label says where the other person is')] if rows else []


def _safe(s):
    return ''.join(c if c.isalnum() else '-' for c in s)


# ================================================================================================ 3 the same thing from every shot
VIEW = {0: 'front', 45: 'three-quarter', 90: 'side', 135: 'behind', 180: 'back'}


def in_hand(p):
    """The boxes of what is really in a hand (its middle within a hand's reach of a wrist), biggest first."""
    out = []
    for b in p['props']:
        c = ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
        if any(p['at'].get(h) and math.hypot(c[0] - p['at'][h][0], c[1] - p['at'][h][1]) < 80 * p['k'] for h in ('handL', 'handR')):
            out.append(b)
    return sorted(out, key=lambda b: -(b[2] - b[0]) * (b[3] - b[1]))


def samples(rec, who, per=2):
    """Per shot, the drawing nearest its start and its end where who is well on screen: [(shot, frame, person)]."""
    out = []
    for n, a, b in rec['shots']:
        fs = [(f, p) for f in rec['frames'] if a <= f['t'] < b - 1e-6 for p in f['people'] if p['who'] == who and p['head']
              and on_screen(p['head']) > 0.8]
        if fs:
            i = [min(2, len(fs) - 1), max(0, len(fs) - 3)][:per]
            for k in dict.fromkeys(i):
                out.append((n, *fs[k]))
    return out


def lab(im):
    import cv2
    a = cv2.cvtColor(np.asarray(im.convert('RGB'), np.float32) / 255, cv2.COLOR_RGB2Lab)
    return np.median(a.reshape(-1, 3), 0)


def patches(v, f, p):
    """Colours at fixed places on the person: the top of the head (hat or hair), the chin (beard or skin), the chest."""
    out = {}
    h = p['head']
    hw, hh = h[2] - h[0], h[3] - h[1]
    cx = (h[0] + h[2]) / 2
    spots = {'top of head': [cx - .15 * hw, h[1] + .08 * hh, cx + .15 * hw, h[1] + .2 * hh],
             'jaw': [cx - .22 * hw, h[1] + .74 * hh, cx - .02 * hw, h[1] + .9 * hh]}
    c, q = p['at']['chest'], p['at']['hips']
    spots['chest'] = [c[0] - 60 * p['k'], c[1] + .25 * (q[1] - c[1]), c[0] + 60 * p['k'], c[1] + .6 * (q[1] - c[1])]
    for n, b in spots.items():
        if on_screen(b) > 0.95:
            out[n] = lab(v.crop(f['t'], b, (24, 24)))
    return out


def same_page(v, rec, who, outdir):
    S = samples(rec, who)
    if not S:
        return []
    outs = []
    for g in range(0, len(S), 10):
        part = S[g:g + 10]
        c = min(6 if len(part) == 6 else 5, len(part))
        tw = W // max(4, c)
        rows = []
        for label, unit, box in (('head', 372, lambda p: (p['at']['head'][0], p['at']['head'][1])),
                                 ('body', 760, lambda p: (p['at']['chest'][0], p['at']['chest'][1] + 170 * p['k']))):
            th = int(tw * (1.02 if label == 'head' else 1.12))
            R = Image.new('RGB', (W, 22 + (th + 4) * -(-len(part) // c)), 'white')
            d = ImageDraw.Draw(R)
            d.text((8, 1), f'the same {label}, one size: each grey square is {unit // 6} body units', font=font(16), fill=(90, 90, 90))
            for i, (n, f, p) in enumerate(part):
                x, y = box(p)
                r = unit * p['k'] / 2
                tl = v.crop(f['t'], [x - r, y - r * th / tw, x + r, y + r * th / tw], (tw - 4, th))
                dd = ImageDraw.Draw(tl, 'RGBA')
                for q in range(1, 6):
                    dd.line([(q * tw / 6, 0), (q * tw / 6, th)], fill=(60, 60, 60, 46))
                for q in range(1, 7):
                    dd.line([(0, q * tw / 6), (tw, q * tw / 6)], fill=(60, 60, 60, 46))
                R.paste(tag(tl, f"{n} {f['t']:.1f}", n=15), (i % c * tw, 22 + i // c * (th + 4)))
            rows.append(R)
        held = [(n, f, p, b) for n, f, p in part for b in in_hand(p)[:1]]
        if held:
            th = 170
            R = Image.new('RGB', (W, 22 + th), 'white')
            ImageDraw.Draw(R).text((8, 1), 'what they hold, one size', font=font(16), fill=(90, 90, 90))
            tw2 = W // max(5, min(10, len(held)))
            for i, (n, f, p, b) in enumerate(held[:10]):
                r = 90 * p['k']
                x, y = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
                R.paste(tag(v.crop(f['t'], [x - r * tw2 / th, y - r, x + r * tw2 / th, y + r], (tw2 - 4, th)), f"{n} {f['t']:.1f}", n=13), (i * tw2, 22))
            rows.append(R)
        outs.append(page(f'{who}, the same in every shot?', rows, f'{outdir}/3-same-{_safe(who)}-{g // 10 + 1}.jpg',
                         'one person, first and last drawings of each shot: nothing should change size, colour or shape'))
    return outs


def things_page(v, rec, outdir):
    """Loose things (a bag, a chair) from every shot, sized against the nearest person's scale."""
    out = []
    names = dict.fromkeys(n for f in rec['frames'] for n, _ in f['things'])
    for n in names:
        tiles = []
        for s, a, b in rec['shots']:
            fs = [(f, bx) for f in rec['frames'] if a <= f['t'] < b - 1e-6 for m, bx in f['things'] if m == n and on_screen(bx) > 0.6 and f['people']]
            for k in dict.fromkeys([min(1, len(fs) - 1), len(fs) - 2]) if fs else []:
                f, bx = fs[max(0, k)]
                kk = f['people'][0]['k']
                x, y, r = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2, 230 * kk
                tiles.append(tag(v.crop(f['t'], [x - r, y - r, x + r, y + r], (262, 262)), f"{n} {s} {f['t']:.1f}", n=15))
        if tiles:
            R = Image.new('RGB', (W, 268 * -(-len(tiles) // 4)), 'white')
            for i, q in enumerate(tiles):
                R.paste(q, (i % 4 * 270, i // 4 * 268))
            out.append(R)
    return [page('Loose things, the same in every shot?', out, f'{outdir}/3-same-things.jpg')] if out else []


# ================================================================================================ 4 the movement
def move_pages(v, rec, outdir):
    panels = []
    for s in rec['shots']:
        for who in people_in(rec)[:4]:
            tr = tracks(rec, who, s)
            if tr is None or on_screen(body_box(tr['rows'][len(tr['rows']) // 2][1], 0)) < 0.25:
                continue
            pw, ph, gh = 536, 470, 110
            bx = np.array([body_box(p, 30) for _, p in tr['rows']])
            b = fit([max(-60, bx[:, 0].min()), bx[:, 1].min(), min(1140, bx[:, 2].max()), min(1960, bx[:, 3].max())], pw / ph)
            base = v.crop(tr['t'][len(tr['t']) // 2], b, (pw, ph)).convert('L').convert('RGB')
            im = Image.blend(base, Image.new('RGB', base.size, 'white'), 0.55)
            d = ImageDraw.Draw(im)
            m = lambda q: ((q[0] * tr['k'] - b[0]) / (b[2] - b[0]) * pw, (q[1] * tr['k'] - b[1]) / (b[3] - b[1]) * ph)   # noqa: E731
            for part in PARTS:
                if part in tr:
                    pts = [m(q) for q in tr[part]]
                    d.line(pts, fill=COL[part], width=2)
                    for i, q in enumerate(pts):
                        r = 4 if i else 7
                        d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=COL[part], outline='white')
            G = Image.new('RGB', (pw, gh), 'white')
            g = ImageDraw.Draw(G)
            for lv, tx in ((40, '40'), (120, '120')):
                y = gh - 4 - min(1.0, lv / 200) * (gh - 10)
                g.line([(0, y), (pw, y)], fill=(225, 225, 225))
                g.text((2, y - 13), tx, font=font(11), fill=(170, 170, 170))
            nT = len(tr['t'])
            for part in PARTS:
                if part in tr:
                    sp = speed(tr, part)
                    g.line([((i + 1) / nT * pw, gh - 4 - min(1.0, e / 200) * (gh - 10)) for i, e in enumerate(sp)], fill=COL[part], width=3)
            for i, t in enumerate(tr['t']):
                if abs(t * 2 - round(t * 2)) < 0.02:
                    g.text((i / nT * pw, gh - 13), f'{t:.1f}', font=font(11), fill=(120, 120, 120))
            P = Image.new('RGB', (pw, ph + gh), 'white')
            P.paste(tag(im, f'{who}, {s[0]} {s[1]:.1f} to {s[2]:.1f} s'), (0, 0))
            P.paste(G, (0, ph))
            still = [q for q in PARTS[:5] if q in tr and np.ptp(tr[q], axis=0).max() < FROZEN]
            if still:                                                       # a breath is too small to see as a line: say it
                ImageDraw.Draw(P).text((8, ph + 6), 'NEVER MOVES: ' + ', '.join(still), font=font(15), fill=(200, 30, 30))
            panels.append(P)
    outs = []
    for k in range(0, len(panels), 6):
        part = panels[k:k + 6]
        rows = []
        for i in range(0, len(part), 2):
            R = Image.new('RGB', (W, part[i].height), 'white')
            for c, q in enumerate(part[i:i + 2]):
                R.paste(q, (c * 544, 0))
            rows.append(R)
        key = Image.new('RGB', (W, 24), 'white')
        x = 8
        for q in PARTS:
            ImageDraw.Draw(key).text((x, 2), q, font=font(17), fill=COL[q])
            x += 130
        outs.append(page('How they move' + (f' ({k // 6 + 1})' if len(panels) > 6 else ''), [key] + rows, f'{outdir}/4-move-{k // 6 + 1}.jpg',
                         'a dot is one drawing, the big dot the first; below: speed of each part, drawing by drawing'))
    return outs


# ================================================================================================ the numbers
def top_of_head(v, f, p):
    """(height, width) of the hat, or the hair, in body units, from the picture: the engine's own head box leaves a hat out."""
    import cv2
    h = p['head']
    hw, hh = h[2] - h[0], h[3] - h[1]
    b = [h[0] - .45 * hw, h[1] - .55 * hh, h[2] + .45 * hw, h[3] + .1 * hh]
    if on_screen(h) < 0.98:
        return None
    n = 200
    m = cv2.cvtColor(np.asarray(v.crop(f['t'], b, (n, n)).convert('RGB'), np.float32) / 255, cv2.COLOR_RGB2Lab)
    y0, y1, x0, x1 = [int(q * n) for q in ((.55 + .06) / 1.65, (.55 + .16) / 1.65, (.45 + .4) / 1.9, (.45 + .6) / 1.9)]
    c = np.median(m[y0:y1, x0:x1].reshape(-1, 3), 0)
    near = (np.linalg.norm((m - c) * (0.35, 1, 1), axis=2) < 20).astype(np.uint8)       # shade counts less: a darker band is still the hat
    near = cv2.morphologyEx(near, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))           # and so does the ink line between them
    ids = cv2.connectedComponents(near)[1]
    seed = np.bincount(ids[y0:y1, x0:x1].ravel())
    seed[0] = 0
    ys, xs = np.nonzero(ids == seed.argmax())
    if not seed.any() or ys.min() < 2 or xs.min() < 2 or xs.max() > n - 3:              # ran into the background
        return None
    return (ys.max() - ys.min()) / n * (b[3] - b[1]) / p['k'], (xs.max() - xs.min()) / n * (b[2] - b[0]) / p['k']


def hands_seen(v, rec, who):
    """A hand that is not where its arm ends to the end of a shot: hidden in the body, or drawn loose somewhere else. The
    hand's colour is the one most of this person's hands share; a place a caption covers is not judged."""
    import cv2
    seen = {}
    for n, a, b in rec['shots']:
        fs = [(f, p) for f in rec['frames'] if a <= f['t'] < b - 1e-6 for p in f['people'] if p['who'] == who]
        for f, p in fs[::max(1, len(fs) // 8)]:
            for sd in 'LR':
                h, r = p['at'].get('hand' + sd), 32 * p['k']
                if h and on_screen([h[0] - r, h[1] - r, h[0] + r, h[1] + r]) > 0.95:
                    im = np.asarray(v.crop(f['t'], [h[0] - r, h[1] - r, h[0] + r, h[1] + r], (32, 32)).convert('RGB'), np.float32) / 255
                    if (im.min(2) > 0.97).mean() < 0.06:                    # pure white: caption letters
                        seen.setdefault((n, sd), []).append((f['t'], cv2.cvtColor(im, cv2.COLOR_RGB2Lab)))
    if not seen:
        return []
    mid = np.array([np.median(m[12:20, 12:20].reshape(-1, 3), 0) for q in seen.values() for _, m in q])
    skin = mid[np.argmin([np.median(np.linalg.norm(mid - c, axis=1)) for c in mid])]
    out = []
    for (n, sd), q in seen.items():
        off = [(np.linalg.norm(m - skin, axis=2) < HAND).mean() < 0.05 for _, m in q]
        run = next((i for i in range(len(off)) if all(off[i:])), None)
        if len(off) >= 4 and run is not None and len(off) - run >= 0.4 * len(off):
            out.append(('HAND', q[run][0], f"no hand to be seen at the end of {who}'s {'left' if sd == 'L' else 'right'} arm ({n})"))
    return out


def numbers(v, rec):
    """[(kind, when, words)]: only what the record or the picture measures plainly."""
    out = []
    for who in people_in(rec):
        for s in rec['shots']:
            tr = tracks(rec, who, s)
            if tr is None:
                continue
            for q in ('head', 'chest', 'handL', 'handR'):
                sp = speed(tr, q)
                for i, e in enumerate(sp):
                    near = [x for x in (sp[i - 1] if i else None, sp[i + 1] if i + 1 < len(sp) else None) if x is not None]
                    if e > JUMP and near and e > JUMP_X * max(6.0, max(near)):
                        out.append(('JUMP', tr['t'][i + 1], f"{who}'s {q} leaps {e:.0f} units in one drawing ({s[0]})"))
            if all(q in tr for q in ('head', 'chest', 'hips', 'footL', 'footR')):     # the whole person moved in one piece
                st = np.array([np.diff(tr[q], axis=0) for q in ('head', 'chest', 'hips', 'footL', 'footR')])
                for i in range(st.shape[1]):
                    m = st[:, i].mean(0)
                    if np.hypot(*m) > HOP and np.abs(st[:, i] - m).max() < 6:
                        near = [np.hypot(*st[:, j].mean(0)) for j in (i - 1, i + 1) if 0 <= j < st.shape[1]]
                        if max(near) < HOP / 3:
                            out.append(('HOP', tr['t'][i + 1], f"all of {who} hops {np.hypot(*m):.0f} units in one drawing, feet and all ({s[0]})"))
            back = [p for _, p in tr['rows'] if (p['face'].get('look') or 0) < -0.6]    # look: + the way the face is turned, - back over the shoulder
            if len(back) > 0.5 * len(tr['rows']) and abs(tr['rows'][0][1]['yaw']) > 20:
                out.append(('EYES', tr['t'][0], f"{who}'s eyes point back, away from where the face is turned, through {s[0]}"))
            for sd in 'LR':                                             # a planted foot must stay where it is
                q = 'foot' + sd
                if q not in tr:
                    continue
                y, x = tr[q][:, 1], tr[q][:, 0]
                floor = np.percentile(np.concatenate([tr[f][:, 1] for f in ('footL', 'footR') if f in tr]), 92)
                run = 0
                for i in range(1, len(x)):
                    down = y[i] > floor - 9 and y[i - 1] > floor - 9
                    d = abs(x[i] - x[i - 1])
                    other = 'foot' + ('R' if sd == 'L' else 'L')
                    od = abs(tr[other][i, 0] - tr[other][i - 1, 0]) if other in tr else 0
                    oup = other in tr and tr[other][i, 1] < floor - 9
                    slide = down and d > SLIDE and (od > SLIDE * 0.5 and not oup or oup)
                    run = run + 1 if slide else 0
                    if run == SLIDE_N:
                        out.append(('SLIDE', tr['t'][i], f"{who}'s {'left' if sd == 'L' else 'right'} foot slides along the floor while it is down ({s[0]})"))
            if tr['t'][-1] - tr['t'][0] >= FROZEN_S:
                for q in ('chest', 'head'):
                    if q in tr and np.ptp(tr[q], axis=0).max() < FROZEN:
                        out.append(('FROZEN', tr['t'][0], f"{who}'s {q} does not move at all through {s[0]} ({s[1]:.1f} to {s[2]:.1f} s)"))
        S = samples(rec, who, 2)
        # shot against shot, never against the middle of them all (two shots against two hid a grown hat); a held thing is
        # the same in every turn of the body, a head only in the same turn and with the head held level
        level = lambda p: abs(p['face'].get('roll') or 0) < 4 and abs(p['face'].get('tip') or 0) < 4 and abs(p['face'].get('nod') or 0) < 4   # noqa: E731
        tops = {id(p): top_of_head(v, f, p) if level(p) else None for _, f, p in S}
        for what, turn, get in (('hat or hair height', True, lambda p: tops[id(p)] and tops[id(p)][0]),
                                ('hat or hair width', True, lambda p: tops[id(p)] and tops[id(p)][1]),
                                ('head height', True, lambda p: (p['head'][3] - p['head'][1]) / p['k'] if level(p) else None),
                                ('head width', True, lambda p: (p['head'][2] - p['head'][0]) / p['k'] if level(p) else None),
                                ('held thing', False, lambda p: max(in_hand(p)[0][3] - in_hand(p)[0][1], in_hand(p)[0][2] - in_hand(p)[0][0]) / p['k']
                                 if in_hand(p) else None)):
            for view in ({round(p['yaw']) for _, _, p in S} if turn else {None}):
                by = {}
                for n, f, p in S:
                    if (view is None or round(p['yaw']) == view) and get(p):
                        by.setdefault(n, []).append((get(p), f['t']))
                size = {n: (float(np.median([x for x, _ in q])), q[0][1]) for n, q in by.items()}
                big = max(size, key=lambda n: size[n][0], default=None)
                rest = [n for n in size if size[n][0] < size[big][0] / (1 + SIZE)] if big else []
                same = [n for n in size if n not in rest]
                if rest:
                    odd, base = (same, rest) if len(same) <= len(rest) else (rest, same)
                    ratio = np.mean([size[n][0] for n in odd]) / np.mean([size[n][0] for n in base]) - 1
                    out.append(('SIZE', size[odd[0]][1], f"{who}'s {what} is {100 * ratio:+.0f}% in {', '.join(odd)} against {', '.join(base)}"))
        out += hands_seen(v, rec, who)
        cols = [(n, f, p, patches(v, f, p)) for n, f, p in S]
        for spot in ('top of head', 'jaw', 'chest'):
            for view in {round(p['yaw']) for _, _, p in S}:
                q = [(n, f, c[spot]) for n, f, p, c in cols if spot in c and round(p['yaw']) == view]
                if len(q) < 2:
                    continue
                md = np.median([c for _, _, c in q], 0)
                for n, f, c in q:
                    if np.linalg.norm(c - md) > COLOUR:
                        out.append(('COLOUR', f['t'], f"{who}'s {spot} is another colour in {n} against the other shots"))
    for n in dict.fromkeys(m for f in rec['frames'] for m, _ in f['things']):
        ref = people_in(rec)[0]                                          # against one and the same person's scale
        G = [((b[2] - b[0]) / p['k'], f) for f in rec['frames'] for m, b in f['things'] if m == n
             for p in f['people'] if p['who'] == ref]
        if not G:
            continue
        md = float(np.median([g[0] for g in G]))
        seen = set()
        for x, f in G:
            if abs(x / md - 1) > SIZE and f['shot'] not in seen:
                seen.add(f['shot'])
                out.append(('SIZE', f['t'], f"the {n} is {100 * (x / md - 1):+.0f}% in {f['shot']} against the rest of the film"))
    merged = {}
    for kind, t, words in sorted(out, key=lambda q: (q[0], q[1])):
        merged.setdefault((kind, words), t)
    return [(k, t, w) for (k, w), t in merged.items()]


def late_from_sound(v, rec):
    """Each sudden loud sound that is not speech, and how long until each person on screen starts to move."""
    x, sr = sound(v.path)
    if not len(x):
        return []
    n = sr // 50
    env = np.array([np.sqrt(np.mean(x[i:i + n] ** 2)) for i in range(0, len(x) - n, n)])
    out, last = [], -9
    for i in range(3, len(env)):
        t = i / 50
        if env[i] > 0.35 * env.max() and env[i] > 3 * (env[max(0, i - 6):i].mean() + 1e-4) and t - last > 0.8 \
                and not any(a - 0.05 <= t < b + 0.05 for a, b, _, _ in rec['lines']):
            last = t
            gaps = []
            for w in people_in(rec)[:4]:
                T, E = energy(rec, w)
                k = [q for q, e in zip(T, E) if t - 0.05 <= q <= t + 2.5 and e > 18]
                gaps.append(f"{w} {'does not react' if not k else f'moves {max(0.0, k[0] - t):.2f} s after'}")
            out.append(('SOUND', t, 'a sudden sound: ' + '; '.join(gaps)))
    return out


# ================================================================================================ the forms
STORY = """# What the film says, from its pictures, sound and captions alone (fill in BEFORE opening the script)
Look only at 1-film-*.jpg. Write what a stranger would see, not what must have been meant.
1. What happens, beat by beat (one line each, with the time):
2. At each beat, what each person wants and feels, and what in the drawing says so (face, body, eyes). "Cannot tell" is an answer:
3. Where the eye goes first in each shot, and whether that is the thing that matters:
4. The joke: what sets it up, when the viewer could first know it, when it lands, where the laugh is:
5. Each reaction: what it answers, how soon, and whether it says the right thing:

# Then open the script. Every difference is a fault of acting, staging or timing:
| time | the script says | the film says | which (acting, staging, timing) |
|---|---|---|---|
"""
FAULTS = """# Faults, for `blocks_look.py rank` (one row each; notice 1 to 5 = how likely a viewer is to notice; spoils 1 to 5 = how much it spoils the moment)
| time | what is wrong | seen on | cause | best fix | what better looks like | notice | spoils |
|---|---|---|---|---|---|---|---|
"""


def rank(path):
    """The rows of a faults.md, worst first (notice x spoils)."""
    rows = []
    for line in open(path):
        c = [q.strip() for q in line.strip().strip('|').split('|')]
        if len(c) >= 8 and c[6].isdigit() and c[7].isdigit():
            rows.append((int(c[6]) * int(c[7]), c))
    rows.sort(key=lambda q: -q[0])
    out = ['THE TOP FIVE']
    for i, (s, c) in enumerate(rows, 1):
        if i == 6:
            out.append('\nTHE REST (only once the five are done)')
        out.append(f'{i}. {c[0]} s: {c[1]}. Cause: {c[3]}. Fix: {c[4]}. Better: {c[5]}.' if i <= 5 else f'{i}. {c[0]} s: {c[1]}')
    return '\n'.join(out)


# ================================================================================================ pack, again, main
def pack(video, outdir, rec):
    os.makedirs(outdir, exist_ok=True)
    v = Video(video)
    outs = film_pages(v, rec, outdir)
    for who in people_in(rec)[:4]:
        outs += person_pages(v, rec, who, outdir)
        outs += same_page(v, rec, who, outdir)
    outs += eyes_page(v, rec, outdir)
    outs += things_page(v, rec, outdir)
    outs += move_pages(v, rec, outdir)
    # with no engine record the joints are guesses: on the test film 19 lines came out and nearly all were wrong, so none are given
    num = [] if rec.get('found') else numbers(v, rec) + late_from_sound(v, rec)
    with open(f'{outdir}/numbers.md', 'w') as f:
        f.write('# What the numbers say (advice: look at each on the pages before believing it)\n')
        f.write(f"People found from {'the finished picture: too rough to measure, so nothing is listed. Use the pages' if rec.get('found') else 'the engine record'}.\n")
        f.writelines(f'- {k} {t:.2f} s: {w}\n' for k, t, w in num)
    for n, text in (('story.md', STORY), ('faults.md', FAULTS)):
        if not os.path.exists(f'{outdir}/{n}'):
            open(f'{outdir}/{n}', 'w').write(text)
    return outs, num


def again(old, new, t, out, who=None, rec=None):
    """After a fix: the same look, before over after, half a second either side."""
    vs = [Video(old), Video(new)]
    ts = [t + q for q in (-0.5, -0.25, 0.0, 0.25, 0.5)]
    rows = []
    for name, v in zip(('before', 'after'), vs):
        R = Image.new('RGB', (W, 384), 'white')
        for i, q in enumerate(ts):
            q = max(0.0, min(v.dur - 0.05, q))
            p = who_at(rec, who, q)[1] if rec and who else None
            box = fit(body_box(p, 60), 212 / 380) if p else [0, 0, 1080, 1080 * v.size[1] / v.size[0]]
            R.paste(tag(v.crop(q, box, (212, 380)), f'{name} {q:.2f}'), (i * 216, 0))
        rows.append(R)
    return page(f'The fix at {t:.2f} s, before and after', rows, out)


def main(a):
    if a[0] == 'record':
        import importlib
        sys.stdout.flush()
        record(importlib.import_module(a[1]), a[2])
        print(a[2])
    elif a[0] == 'pack':
        if '--record' in a:
            rec = json.load(open(a[a.index('--record') + 1]))
        elif '--film' in a:
            import importlib
            os.makedirs(a[2], exist_ok=True)
            rec = record(importlib.import_module(a[a.index('--film') + 1]), a[2] + '/record.json')
        else:
            rec = from_picture(Video(a[1]))
        outs, num = pack(a[1], a[2], rec)
        print('\n'.join(outs))
        print(f'{len(num)} lines in {a[2]}/numbers.md')
    elif a[0] == 'again':
        rec = json.load(open(a[a.index('--record') + 1])) if '--record' in a else None
        print(again(a[1], a[2], float(a[3]), a[4], a[a.index('--who') + 1] if '--who' in a else None, rec))
    elif a[0] == 'rank':
        print(rank(a[1]))


if __name__ == '__main__':
    main(sys.argv[1:])
