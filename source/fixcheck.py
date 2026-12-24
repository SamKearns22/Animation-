"""fixcheck: no fix goes to Sam until the fault he saw is no longer found (Sam, 21 Dec: "design a tool for checking
your fixes before you send them to me. If the problem is still picked up on, it's not fixed." And: "This tool needs
to apply to all visual checking in our films, not just these cases").

Why (the case it was built from): Dumbsday's final went to Sam three times with beard faults. A fix was looked at on
one or two frames, judged by eye, and sent; the third made Rogers' chin WORSE. Nothing measured the fault itself
before and after, on every frame where it could show.

Used by the case (Sam, 24 Dec): every fix is compared before and after at the exact moments he saw the fault. A note is recorded HERE only when
it earns a detector: a fix has already failed once, the fault is too small or too brief for the eye, or the same detector will serve other films.
A note with none recorded prints nothing. For one that is recorded:
  1. When the note is taken, it becomes a NOTE here: Sam's words, who, the frames where he saw it, the whole range of
     frames where it could show (every shot that person is in with that pose), and a DETECTOR: a runnable test that
     finds that fault in a frame. Detectors are kinds (DETECTORS below); a note no measurement can yet find gets the
     'look' detector (a fresh helper's eyes on a before/after sheet, asked Sam's words as a yes/no per frame) and a
     line saying a measured detector is owed (rule 6: a tool that holds the limit).
  2. It is run on the video Sam saw, on those frames: it must FIND the fault there (a detector that does not find
     the fault Sam saw is not a detector: the note is refused until it does).
  3. After a fix, the SAME detector runs on the SAME frames of the new drawing, and on every frame of the range.
     PASS only if: no frame still has it; no frame is worse than before; no other note's detector for that film
     newly fires (a fix that adds a fault fails); every frame could be measured (one it cannot see is a fail, not
     a pass). Each run writes numbers before/after per frame and a labelled before/after sheet across the range.
  4. The send step (humancheck sendgate before SendUserFile; finish.py) prints 'fix check: PASS/FAIL' per note,
     and a note that has not passed is never called fixed: sending is refused for a file that claims fixes until
     every note it claims has passed on that file's own frames.

Commands:
  python3 source/fixcheck.py note FILM ID --who W --detector KIND --said "Sam's words" --video SEEN.mp4
          --times T T .. --spans T0-T1,T0-T1 [--param k=v ..]     record a note (and prove the detector finds it)
  python3 source/fixcheck.py probe FILM ID [--every N]            draw the range's frames from the code as it is now
          (the film's picture(t), house look on, as the render does), with the head trace, for a check before any
          render (slow: a frame is ~20 s; --every samples)
  python3 source/fixcheck.py check FILM ID [--after NEW.mp4] [--every N]   before/after on the range: PASS / FAIL
  python3 source/fixcheck.py status FILM [--file SENT.mp4]        one 'fix check:' line per note (exit 1 if any fail)
  python3 source/fixcheck.py look FILM ID VERDICT                 record the helper's per-frame answers (look notes)
Records: source/data/fixcheck/FILM.json (notes, every run's numbers); sheets in source/data/fixcheck/FILM/ID/.
"""
import hashlib
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(HERE, 'data', 'fixcheck')
FPS = 24            # frames a second in a film's video file
DRAW_FPS = 12       # drawings a second (film_engine.DRAW_FPS): each drawing is held two frames, so it is measured once


# ---------------------------------------------------------------- the notes ----
def _path(film):
    return os.path.join(DATA, f'{film}.json')


def load(film):
    try:
        with open(_path(film)) as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def save(film, notes):
    os.makedirs(DATA, exist_ok=True)
    with open(_path(film), 'w') as fh:
        json.dump(notes, fh, indent=1)


def _spans(s):
    return [tuple(float(x) for x in a.split('-')) for a in s.split(',') if a]


def range_times(note, every=1):
    """Every frame of the note's range (each span, every `every`-th frame), and every frame Sam named, sorted."""
    ts = set(round(t, 4) for t in note['times'])
    for t0, t1 in note['spans']:
        for i in range(int(math.ceil(t0 * DRAW_FPS - 1e-3)), int(round(t1 * DRAW_FPS)), max(1, every)):   # t1: the next shot's
            ts.add(round(i / DRAW_FPS, 4))
    return sorted(ts)


# ---------------------------------------------------------------- frames ----
def video_frame(video, t):
    """The frame of `video` shown at t, as a 1080 x 1920 RGB array (a half-size animatic is scaled up)."""
    i = int(round(t * FPS))
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', video, '-vf', f'select=eq(n\\,{i}),scale=1080:1920',
                          '-vsync', '0', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         capture_output=True).stdout
    if len(raw) != 1080 * 1920 * 3:
        return None
    return np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3)


def video_frames(video, times):
    """Many frames at once (one ffmpeg pass): {t: array}."""
    want = {int(round(t * FPS)): t for t in times}
    if not want:
        return {}
    sel = '+'.join(f'eq(n\\,{i})' for i in sorted(want))
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', video, '-vf', f"select='{sel}',scale=1080:1920",
                        '-vsync', '0', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True)
    n = 1080 * 1920 * 3
    out = {}
    for k, i in enumerate(sorted(want)):
        chunk = p.stdout[k * n:(k + 1) * n]
        if len(chunk) == n:
            out[want[i]] = np.frombuffer(chunk, np.uint8).reshape(1920, 1080, 3)
    return out


def _cache_dirs(film):
    """The render's picture caches for this film (film_engine: FILM-WxH-ssN), full size first."""
    root = os.environ.get('FILM_CACHE', os.path.expanduser('~/.cache/filmcache'))
    try:
        ds = [d for d in os.listdir(root) if d == film or d.startswith(film + '-')]
    except OSError:
        return []
    return [os.path.join(root, d) for d in sorted(ds, key=lambda d: ('1080x1920' not in d, d))]


def trace_at(film, t):
    """What the drawing recorded at t (fixtrace): from a probe of this code, else the render's cache."""
    i = int(round(t * FPS))
    k = i * DRAW_FPS // FPS                       # the drawing this video frame shows (each held FPS / DRAW_FPS frames)
    for p in [os.path.join(DATA, film, 'probe', f'{i:04d}.fix.json')] + [os.path.join(d, f'{k:04d}.fix.json')
                                                                          for d in _cache_dirs(film)]:
        if os.path.exists(p):
            with open(p) as fh:
                return json.load(fh)
    return None


# ---------------------------------------------------------------- detectors ----
def _poly_mask(pts, box):
    x0, y0, x1, y1 = box
    im = Image.new('L', (x1 - x0, y1 - y0), 0)
    ImageDraw.Draw(im).polygon([(x - x0, y - y0) for x, y in pts], fill=1)
    return np.asarray(im, bool)


def _median_at(img, pts, r=2):
    out = []
    for x, y in pts:
        x, y = int(round(x)), int(round(y))
        if 0 <= x < img.shape[1] and 0 <= y < img.shape[0]:
            out.append(img[max(0, y - r):y + r + 1, max(0, x - r):x + r + 1].reshape(-1, 3))
    return np.median(np.concatenate(out), 0) if out else None


def beard_edge(img, tr, prm):
    """Skin showing where a beard should cover: in the band just inside the solid head's own outline, from the
    sideburn's top (the ear's middle, v_top) down round the chin and back up (Thor's bare blocks at the jaw's
    corners and beside the ears; Rogers' pale line and chin strap along the jaw). The outline comes from the drawing
    itself (fixtrace), never from the beard code under test. Returns the count of skin pixels in the band, the band's
    size, the fault mask and the head's box, or why it could not measure."""
    sil = tr.get('sil')
    if not sil:
        return dict(err=tr.get('error', 'no outline'))
    v_top = float(prm.get('v_top', 0.30))
    xy = np.array([(q[0], q[1]) for q in sil])
    fh = max(8.0, tr['fh'])
    pad = int(fh * 0.15) + 4
    box = (max(0, int(xy[:, 0].min()) - pad), max(0, int(xy[:, 1].min()) - pad),
           min(img.shape[1], int(xy[:, 0].max()) + pad), min(img.shape[0], int(xy[:, 1].max()) + pad))
    if box[2] - box[0] < 6 or box[3] - box[1] < 6:
        return dict(off=True)                     # drawn, but wholly outside the picture: nothing to see
    x0, y0, x1, y1 = box
    inside = _poly_mask([tuple(p) for p in xy], box)
    for ear in tr.get('_ears', []):              # an ear is skin by rights (drawn over the head turned)
        inside &= ~_poly_mask([tuple(q) for q in ear], box)
    covers = tr.get('covers') or [q[3] == 'bottom' or q[2] >= v_top for q in sil]   # (22 Dec: the beard's own edge round
    low = [(q[0] - x0, q[1] - y0) for q, c in zip(sil, covers) if c]     # the head: above it the outline is bare cheek)
    line = Image.new('L', (x1 - x0, y1 - y0), 0)
    if tr.get('covers'):
        for (a, ca), (b, cb) in zip(zip(sil, covers), zip(sil[1:], covers[1:])):
            if ca and cb:
                ImageDraw.Draw(line).line([(a[0] - x0, a[1] - y0), (b[0] - x0, b[1] - y0)], fill=1, width=1)
    elif len(low) > 1:
        ImageDraw.Draw(line).line(low, fill=1, width=1)
    # each run of the outline below v_top is drawn on its own (the far side down, the near side up): no chord
    # across the face where the list wraps
    import scipy.ndimage as ND
    line = np.asarray(line, bool)
    if not line.any():
        return dict(err='no outline below the sideburn top')
    d = ND.distance_transform_edt(~line)
    w = max(2.5, float(prm.get('band', 0.06)) * fh)
    band = inside & (d <= w)
    if tr.get('covers'):                          # the slim sideburn beside the ear: its own width only, the cheek is bare
        jaw = Image.new('L', (x1 - x0, y1 - y0), 0)
        for (a, ca), (b, cb) in zip(zip(sil, covers), zip(sil[1:], covers[1:])):
            if ca and cb and (a[2] >= 0.80 or a[3] == 'bottom'):
                ImageDraw.Draw(jaw).line([(a[0] - x0, a[1] - y0), (b[0] - x0, b[1] - y0)], fill=1, width=1)
        jaw = np.asarray(jaw, bool)
        dj = ND.distance_transform_edt(~jaw) if jaw.any() else np.full(d.shape, 1e9)
        band = inside & ((dj <= w) | (d <= max(1.5, 0.015 * fh)))
        for c in tr.get('cheeks', []):
            band &= ~_poly_mask([tuple(q) for q in c], box)
    crop = img[y0:y1, x0:x1].astype(np.float32)
    skin = _median_at(img, tr['skin_at'])
    beard = _median_at(img, tr['beard_at'])
    if skin is None or beard is None:
        return dict(err='samples off the frame')
    lum = crop @ np.array([0.299, 0.587, 0.114], np.float32)
    ls, lb = float(skin @ [0.299, 0.587, 0.114]), float(beard @ [0.299, 0.587, 0.114])
    ds = np.linalg.norm(crop - skin, axis=-1)
    db = np.linalg.norm(crop - beard, axis=-1)
    sep = float(np.linalg.norm(skin - beard))
    if sep < 25:
        return dict(err=f'skin and beard too alike to tell apart here ({sep:.0f})')
    ink = lum < min(ls, lb) - 35
    # skin is skin-coloured AND as light as the face's skin: the beard's light grain strokes (Thor's close-up, final4:
    # brightness 131 against skin 166) sit between the two colours but are darker; the bare patches Sam saw read 167
    skinlike = (ds < db) & (ds < 0.7 * sep) & (lum > ls - 20) & ~ink
    pale = (lum > ls + 12) & ~ink                 # a line paler than the skin itself (Rogers' glowing jaw)
    bad = band & (skinlike | pale)
    lab, n = ND.label(bad)
    big = int(np.bincount(lab.ravel())[1:].max()) if n else 0
    # the ink of the outline must be there: else the trace is not this video's drawing (not measured, not a pass)
    ink_on = float((ink & (d <= 1.5) & inside).sum()) / max(1.0, float((line & inside).sum()))
    return dict(n=int(bad.sum()), band=int(band.sum()), big=big, box=box, mask=bad, ink_on=round(ink_on, 2),
                sep=round(sep), skin=[int(c) for c in skin], beard=[int(c) for c in beard])


def beard_edge_hit(m, prm):
    """A frame has the fault when a patch of skin in the band is big enough to see at phone size: one blob of at
    least `min_blob` pixels (on the 1080 frame), or skin over `min_frac` of the band."""
    return m['big'] >= int(prm.get('min_blob', 6)) or m['n'] >= float(prm.get('min_frac', 0.04)) * max(1, m['band'])


def beard_high(img, tr, prm):
    """Beard on the bare cheeks (Sam, 22 Dec: "Thor's sideburns go up to his eyes which can't be right"): the share of
    the cheek between the eye's height and the beard's edge, beside the nose round to the ear, in the beard's colour."""
    if tr.get('error') or 'cheeks' not in tr:
        return dict(err=tr.get('error', 'the head did not say where its cheeks are'))
    skin, beard = np.array(tr['skin'], np.float32), np.array(tr['beard'], np.float32)
    box = _box_of([q for c in tr['cheeks'] for q in c], img, 6)
    if box is None:
        return dict(off=True)
    x0, y0, x1, y1 = box
    crop = img[y0:y1, x0:x1].astype(np.float32)
    seen = _median_at(img, tr['skin_at'])
    if seen is None:
        return dict(err='samples off the frame')
    beard = beard * (seen.sum() / max(1.0, skin.sum()))            # the film's light on both
    way = beard - seen
    along = ((crop - seen) @ way) / float(way @ way)               # 0 his skin, 1 the beard's own colour
    off = np.linalg.norm(crop - seen - along[..., None] * way, axis=-1)
    hair = (along > 0.35) & (along < 1.25) & (off < 26)
    best, mask = 0.0, np.zeros(crop.shape[:2], bool)
    for c in tr['cheeks']:
        m = _poly_mask([tuple(q) for q in c], box)
        if m.sum() < 30:
            continue
        best = max(best, float((hair & m).sum()) / m.sum())
        mask |= hair & m
    return dict(n=int(mask.sum()), share=round(best, 3), box=box, mask=mask)


def _box_of(pts, img, pad):
    a = np.array(pts, float).reshape(-1, 2)
    if not len(a):
        return None
    x0, y0 = max(0, int(a[:, 0].min()) - pad), max(0, int(a[:, 1].min()) - pad)
    x1, y1 = min(img.shape[1], int(a[:, 0].max()) + pad), min(img.shape[0], int(a[:, 1].max()) + pad)
    return (x0, y0, x1, y1) if x1 - x0 > 3 and y1 - y0 > 3 else None


def eye_open(img, tr, prm):
    """An eye that is not blinking must show its white or its iris on a phone (V2 point 1, Sam's Y, 22 Dec): the tallest
    unbroken run, down the picture, of dots that are neither ink nor the lid's skin, inside the eye's own opening."""
    if tr.get('closed'):
        return dict(off=True)
    box = _box_of(tr['poly'], img, 4)
    if box is None:
        return dict(off=True)
    x0, y0, x1, y1 = box
    crop = img[y0:y1, x0:x1].astype(np.float32)
    lum = crop @ np.array([0.299, 0.587, 0.114], np.float32)
    sat = crop.max(-1) - crop.min(-1)
    # how much white or iris each column of dots adds up to (part dots count as parts: eyes are 2 to 6 dots tall)
    white = np.clip((lum - 60) / 100, 0, 1) * np.clip((78 - sat) / 30, 0, 1)
    white *= np.clip(np.linalg.norm(crop - np.array(tr['lid'], np.float32), axis=-1) / 22 - 0.7, 0, 1)   # not a pale lid
    inside = _poly_mask([tuple(q) for q in tr['poly']], box)
    round_ = ~inside & (lum > 90)                                  # nor the skin round the eye, as this picture has it
    if round_.sum() >= 6:
        white *= np.clip(np.linalg.norm(crop - np.median(crop[round_], axis=0), axis=-1) / 22 - 0.7, 0, 1)
    ir = np.array(tr['iris'], np.float32)
    iris = np.clip(1.6 - np.linalg.norm(crop - ir, axis=-1) / 40, 0, 1) if ir.max() - ir.min() > 30 or ir.max() > 90 else 0 * lum
    show = np.maximum(white, iris) * inside
    cols = np.sort(show.sum(0))[::-1]
    tall = float(cols[:3].mean())                                  # three dots wide at least
    return dict(n=round(max(0.0, float(prm.get('dots', 1.6)) - tall), 2), tall=round(tall, 2), box=box, mask=show > 0.5)


def grounded(img, tr, prm):
    """A shadow where he stands (V2 point 3): the ground right beside each foot against the same ground further out."""
    x, y, w, h = tr['pool']
    q, H, W = tr['unit'], img.shape[0], img.shape[1]
    lum = img.astype(np.float32) @ np.array([0.299, 0.587, 0.114], np.float32)

    def patch(cx, cy):
        r = max(2, int(9 * q))
        a, b = int(cx), int(cy)
        return lum[b - r // 2:b + r // 2 + 1, a - r:a + r + 1] if r <= a < W - r and r <= b < H - r else None
    got = []
    for fx, fy in tr['feet']:                                   # just below the shoe, and past the pool (the lighter
        # side: the other often falls on somebody's boots)
        near, far = patch(fx, fy + 26 * q), [patch(fx + sg * 2.4 * w, fy + 26 * q) for sg in (-1, 1)]
        far = [np.median(f) for f in far if f is not None]
        if near is not None and far:
            got.append(1 - float(np.median(near)) / max(1.0, max(far)))
    if not got:
        return dict(off=True)
    dark = max(got)
    return dict(n=max(0, round(100 * (float(prm.get('dark', 0.15)) - dark))), dark=round(float(dark), 3),
                box=_box_of([(x - 1.3 * w, y - 4 * h), (x + 1.3 * w, y + 2 * h)], img, 2) or (0, 0, W, H))


def soft_light(img, tr, prm):
    """No disc round a light (V2 point 4): ring by ring out from the light, the share of the way round where the picture
    just inside the ring is the picture just outside it with the light's colour laid flat over it (a disc's rim, all
    round at one distance). A light that falls away softly changes too little from ring to ring to count."""
    R = tr['reach']
    cx, cy = np.array(tr['lines'], float).reshape(-1, 2).mean(0)
    c = np.array(tr.get('colour', (200, 228, 255)), np.float32)
    box = _box_of([(cx, cy)], img, int(R) + 2)
    if any(a != b for a, b in tr['lines']) or box is None or R < 12 or not (0 <= cx < img.shape[1] and 0 <= cy < img.shape[0]):
        return dict(off=True)
    import cv2
    soft = cv2.blur(img[box[1]:box[3], box[0]:box[2]].astype(np.float32), (3, 3))
    an = np.linspace(0, 2 * math.pi, 72, endpoint=False)

    def ring(r):
        x, y = np.round(cx + r * np.cos(an) - box[0]).astype(int), np.round(cy + r * np.sin(an) - box[1]).astype(int)
        ok = (x >= 0) & (y >= 0) & (x < soft.shape[1]) & (y < soft.shape[0])
        return soft[np.clip(y, 0, soft.shape[0] - 1), np.clip(x, 0, soft.shape[1] - 1)], ok
    def ks(r):
        (a, _), (b, _) = ring(max(1.0, r - 2.5)), ring(r + 2.5)
        way = c - b
        return ((a - b) * way).sum(1) / np.maximum(1.0, (way ** 2).sum(1))
    best, at = 0.0, 0
    rs = np.arange(max(9.0, 0.06 * R), max(12.0, 0.75 * R), 1.0)   # (past the bright thing itself)
    for r in rs:
        (a, oa), (b, ob) = ring(r - 2.5), ring(r + 2.5)
        way = c - b
        k = ((a - b) * way).sum(1) / np.maximum(1.0, (way ** 2).sum(1))
        off = np.linalg.norm(a - b - k[:, None] * way, axis=1)
        near = 0.5 * (ks(r - 6) + ks(r + 6)) if r > 9 else 0.0       # (a soft fall is as steep on either side)
        hit = (k - near > float(prm.get('least', 0.04))) & (k < 0.5) & (off < 25) & oa & ob   # (a disc of any near blue)
        sh = float(hit.sum()) / max(24, int((oa & ob).sum()))
        if sh > best:
            best, at = sh, int(r)
    return dict(n=round(100 * best), rim=round(best, 3), at=at, box=box)


# A detector: measure(img, trace_head, params) -> dict (err=... when it cannot see), hit(m, params) -> bool, the
# number compared before/after ('n'), and which traced kind it reads. New kinds go here (rule 6: a note a tool could
# have caught becomes a detector here, kept for every later film).
DETECTORS = {
    'beard_edge': dict(measure=beard_edge, hit=beard_edge_hit, score='n', trace='short',
                       about='skin showing inside a beard\'s edge (jaw, chin, sideburns)'),
    'beard_high': dict(measure=beard_high, hit=lambda m, p: m['share'] >= float(p.get('share', 0.12)), score='share',
                       trace='short', about='beard climbing the cheeks above its proper edge'),
    'eye_open': dict(measure=eye_open, hit=lambda m, p: m['n'] > 0, score='n', trace='eye',
                     about='an eye too shut to read on a phone, not in a blink'),
    'grounded': dict(measure=grounded, hit=lambda m, p: m['n'] > 0, score='n', trace='ground',
                     about='a standing, crouching or kneeling person with no shadow under them'),
    'soft_light': dict(measure=soft_light, hit=lambda m, p: m['rim'] >= float(p.get('rim', 0.4)), score='n', trace='light',
                       anyone=True, about='a glow with a hard rim (a disc)'),
    'look': dict(measure=None, hit=None, score=None, trace=None,
                 about='no measurement yet: a fresh helper looks at the before/after sheet with Sam\'s words'),
}


def heads(film, t, who, kind):
    tr = trace_at(film, t)
    if tr is None:
        return None
    return with_parts(tr, who, kind)


def with_parts(tr, who, kind):
    """The traced heads of `who` (of this kind), each carrying the ears traced for that person."""
    ears = [h['poly'] for h in tr if h.get('kind') == 'ear' and h.get('who') == who]
    return [dict(h, _ears=ears) for h in tr if h.get('who') == who and (kind is None or h.get('kind') == kind)]


def measure(film, note, img, t):
    """The note's detector on one frame: dict, or dict(err=...) when it cannot measure (never counted as a pass)."""
    if img is None:
        return dict(err='no frame')
    det = DETECTORS[note['detector']]
    if det.get('anyone'):                         # not a person's: every light of the frame
        tr = trace_at(film, t)
        hs = None if tr is None else [h for h in tr if h.get('kind') == det['trace']]
    else:
        hs = heads(film, t, note['who'], det['trace'])
    if hs is None:
        return dict(err='no trace for this frame (probe it, or render it)')
    if not hs:
        return dict(off=True)                     # not drawn at t (out of shot): nothing to find
    best = None
    for h in hs:
        m = det['measure'](img, h, note.get('params', {}))
        if 'err' in m:
            return m
        if m.get('off'):
            continue
        if m.get('ink_on', 1.0) < float(note.get('params', {}).get('min_ink', 0.35)):
            return dict(err=f"the head's outline is not where this code draws it (ink on outline {m['ink_on']}): "
                            'the video was drawn by other code, so it cannot be compared here', box=m['box'])
        m['hit'] = bool(det['hit'](m, note.get('params', {})))
        if best is None or m[det['score']] > best[det['score']]:
            best = m
    return best or dict(off=True)


# ---------------------------------------------------------------- sheets ----
def _crop(img, m, size=220):
    if img is None or 'box' not in m:
        return Image.new('RGB', (size, size), (60, 60, 60))
    x0, y0, x1, y1 = m['box']
    im = Image.fromarray(np.ascontiguousarray(img[y0:y1, x0:x1])).convert('RGB')
    if m.get('mask') is not None:
        a = np.asarray(im).copy()
        a[m['mask']] = (255, 0, 255)
        mk = Image.fromarray(a)
        im = Image.blend(im, mk, 0.75)
    k = size / max(im.size)
    return im.resize((max(1, int(im.size[0] * k)), max(1, int(im.size[1] * k))), Image.NEAREST)


def sheet(out, rows, title):
    """rows: [(label, before_img, before_m, after_img, after_m)]: each row the same frame before and after, the
    detector's finds in magenta. Worst rows first (the caller sorts); at most 24 rows on a sheet."""
    from PIL import ImageFont
    try:
        font = ImageFont.truetype('DejaVuSans.ttf', 16)
    except OSError:
        font = ImageFont.load_default()
    rows = rows[:24]
    cols = 4
    cw, chh = 2 * 230 + 10, 260
    nr = max(1, math.ceil(len(rows) / cols))
    sh = Image.new('RGB', (cols * cw, 40 + nr * chh), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    d.text((8, 10), title, fill=(0, 0, 0), font=font)
    for k, (lab, bi, bm, ai, am) in enumerate(rows):
        x, y = (k % cols) * cw, 40 + (k // cols) * chh
        sh.paste(_crop(bi, bm), (x + 4, y + 22))
        sh.paste(_crop(ai, am), (x + 234, y + 22))
        d.text((x + 4, y + 2), lab, fill=(0, 0, 0), font=font)
        for dx, m, tag in ((4, bm, 'before'), (234, am, 'after')):
            s = (m.get('err', '')[:22] if 'err' in m else 'not in shot' if m.get('off') else
                 f"{tag}: {m['n']}" + (' FOUND' if m.get('hit') else ' clear'))
            d.text((x + dx, y + 244), s, fill=(200, 0, 0) if m.get('hit') or 'err' in m else (0, 120, 0), font=font)
    sh.save(out)
    return out


# ---------------------------------------------------------------- probe: draw from the code as it is ----
def _film(film):
    sys.path.insert(0, HERE)
    import importlib
    return importlib.import_module(film.replace('-', '_'))


def _probe_one(args):
    film, t, odir = args
    F = _film(film)
    import body as B
    import fixtrace
    import house_look
    B.SS = 2
    fixtrace.start()
    pic = F.picture(t)
    tr = fixtrace.take()
    pic = house_look.apply(pic).convert(pic.mode)
    if hasattr(F, 'overlay'):
        pic = F.overlay(pic, t)
    i = int(round(t * FPS))
    pic.convert('RGB').resize((1080, 1920), Image.LANCZOS).save(os.path.join(odir, f'{i:04d}.png'))
    with open(os.path.join(odir, f'{i:04d}.fix.json'), 'w') as fh:
        json.dump(tr, fh)
    return t


def probe(film, times, workers=4):
    odir = os.path.join(DATA, film, 'probe')
    os.makedirs(odir, exist_ok=True)
    stamp = os.path.join(odir, 'code.txt')
    code = _code_hash()
    if open(stamp).read() != code if os.path.exists(stamp) else True:
        for f in os.listdir(odir):                # drawn by other code: never mixed with this code's frames
            os.remove(os.path.join(odir, f))
        with open(stamp, 'w') as fh:
            fh.write(code)
    todo = [t for t in times if not os.path.exists(os.path.join(odir, f'{int(round(t * FPS)):04d}.png'))]
    from multiprocessing import Pool
    n = 0
    with Pool(workers) as pool:
        for t in pool.imap_unordered(_probe_one, [(film, t, odir) for t in todo]):
            n += 1
            if len(todo) >= 4 and n in {len(todo) // 4, len(todo) // 2, 3 * len(todo) // 4}:
                print(f'PROGRESS {round(100 * n / len(todo))}%', flush=True)
            print(f'probe frame {t:.3f} drawn ({n}/{len(todo)})', flush=True)
    return odir


def _code_hash():
    """The drawing code as it is now: the render's own fingerprint (film_engine._code_print), so a probe's frames
    and the render's frames name the same code, and frames drawn by other code are never taken for this fix."""
    sys.path.insert(0, HERE)
    import film_engine
    return film_engine._code_print()[:12]


def probe_frames(film, times):
    odir = os.path.join(DATA, film, 'probe')
    out = {}
    for t in times:
        p = os.path.join(odir, f'{int(round(t * FPS)):04d}.png')
        if os.path.exists(p):
            out[t] = np.asarray(Image.open(p).convert('RGB'))
    return out


# ---------------------------------------------------------------- the commands ----
def run_on(film, note, frames, times):
    return {t: measure(film, note, frames.get(t), t) for t in times}


def _slim(m):
    return {k: v for k, v in m.items() if k not in ('mask',)}


def cmd_note(film, nid, a):
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    times = []
    if '--times' in a:
        for x in a[a.index('--times') + 1:]:
            if x.startswith('--'):
                break
            times.append(float(x))
    note = dict(said=opt('--said', ''), who=opt('--who'), detector=opt('--detector', 'look'), video=opt('--video'),
                times=times, spans=_spans(opt('--spans', '')), params={}, runs=[], state='open')
    if '--param' in a:
        for x in a[a.index('--param') + 1:]:
            if x.startswith('--'):
                break
            k, v = x.split('=')
            note['params'][k] = v
    if note['detector'] not in DETECTORS:
        sys.exit(f'no detector {note["detector"]!r}: one of {", ".join(DETECTORS)} (add one in DETECTORS)')
    notes = load(film)
    notes[nid] = note
    save(film, notes)
    if note['detector'] == 'look':
        print(f'{nid}: recorded with the look detector (no measurement yet): rule 6 says build a measured one')
        return 0
    return cmd_proves(film, nid)


def cmd_proves(film, nid):
    """Step 2: the detector must find the fault on the frames where Sam saw it, in the video he saw."""
    notes = load(film)
    note = notes[nid]
    fr = video_frames(note['video'], note['times'])
    res = run_on(film, note, fr, note['times'])
    found = [t for t, m in res.items() if m.get('hit')]
    for t, m in sorted(res.items()):
        print(f'  {t:7.3f} s: ' + (m['err'] if 'err' in m else 'not in shot' if m.get('off') else
                                     (f"{m['n']} skin px in a band of {m['band']} (biggest patch {m['big']})" if 'band' in m else
                                          ', '.join(f'{k} {v}' for k, v in m.items() if k not in ('mask', 'box', 'hit')))
                                     + (' FOUND' if m.get('hit') else ' not found')))
    note['proved'] = dict(video=note['video'], found=found, numbers={str(t): _slim(m) for t, m in res.items()})
    note['state'] = 'open' if found else 'detector-misses'
    save(film, notes)
    if not found:
        print(f'{nid}: REFUSED: the detector does not find the fault where Sam saw it; fix the detector first')
        return 1
    print(f'{nid}: the detector finds the fault Sam saw at {", ".join(f"{t:.2f}" for t in found)} s')
    return 0


def cmd_check(film, nid, after=None, every=1, sheet_out=None):
    """Step 3: the SAME detector on the SAME frames, before (the video Sam saw) and after (the new drawing)."""
    notes = load(film)
    note = notes[nid]
    times = range_times(note, every)
    before = video_frames(note['video'], times)
    if after:
        aft = video_frames(after, times)
        src = after
    else:
        aft = probe_frames(film, times)
        src = f'probe of code {_code_hash()}'
    rb = run_on(film, note, before, times)
    ra = run_on(film, note, aft, times)
    det = DETECTORS[note['detector']]
    fails = []
    still = [t for t in times if ra[t].get('hit')]
    if still:
        fails.append(f"still found at {len(still)} of {len(times)} frames ({', '.join(f'{t:.2f}' for t in still[:6])}"
                     + (' ..' if len(still) > 6 else '') + ')')
    tol = float(note.get('params', {}).get('worse_by', 3))
    worse = [t for t in times if 'n' in ra[t] and 'n' in rb[t] and ra[t][det['score']] > rb[t][det['score']] + tol]
    if worse:
        fails.append(f"worse than before at {len(worse)} frames ({', '.join(f'{t:.2f}' for t in worse[:6])})")
    blind = [t for t in times if 'err' in ra[t]]
    if blind:
        fails.append(f"could not measure {len(blind)} frames ({ra[blind[0]]['err']})")
    # a fix that adds a fault: every other measured note of this film, on its own frames that fall in this range
    for oid, other in notes.items():
        if oid == nid or other['detector'] == 'look' or other.get('state') == 'detector-misses':
            continue
        ts = [t for t in range_times(other, every) if t in aft or t in set(times)]
        if not ts:
            continue
        fa = {t: aft.get(t) for t in ts}
        fb = video_frames(other['video'], ts)
        oa, ob = run_on(film, other, fa, ts), run_on(film, other, fb, ts)
        new = [t for t in ts if oa[t].get('hit') and not ob[t].get('hit')]
        if new:
            fails.append(f"adds note {oid}'s fault at {', '.join(f'{t:.2f}' for t in new[:6])}")
    ok = not fails
    meas = [t for t in times if 'n' in rb[t] and 'n' in ra[t]]
    tot_b, tot_a = sum(rb[t]['n'] for t in meas), sum(ra[t]['n'] for t in meas)
    d = os.path.join(DATA, film, nid)
    os.makedirs(d, exist_ok=True)
    rows = []
    order = sorted(times, key=lambda t: -(ra[t].get('n', 1e9) if 'err' not in ra[t] else 1e9) - 0.001 * rb[t].get('n', 0))
    named = [t for t in note['times'] if t in times]
    for t in named + [t for t in order if t not in named]:
        if rb[t].get('off') and ra[t].get('off'):
            continue
        rows.append((f'{t:.2f} s' + (' (Sam saw it)' if t in named else ''), before.get(t), rb[t], aft.get(t), ra[t]))
    out = sheet_out or os.path.join(d, 'before-after.png')
    sheet(out, rows, f'{film} {nid}: "{note["said"][:70]}"  {"PASS" if ok else "FAIL"}  (skin px before {tot_b}, after {tot_a}; '
                     f'{len(meas)} frames)')
    run = dict(after=src, every=every, frames=len(times), measured=len(meas), before_total=tot_b, after_total=tot_a,
               result='PASS' if ok else 'FAIL', why=fails, sheet=os.path.relpath(out, ROOT), code=_code_hash(),
               after_sha=_file_sha(after) if after else None,
               numbers={f'{t:.3f}': [_slim(rb[t]).get('n'), _slim(ra[t]).get('n')] for t in times})
    note['runs'].append(run)
    note['state'] = 'passed' if ok else 'open'
    save(film, notes)
    print(f"fix check: {'PASS' if ok else 'FAIL'} - {nid} ({note['said'][:60]}): skin px before {tot_b}, after {tot_a} "
          f"over {len(meas)} of {len(times)} frames" + ('' if ok else '; ' + '; '.join(fails)))
    print(f'sheet: {os.path.relpath(out, ROOT)}')
    return 0 if ok else 1


def _file_sha(p):
    if not p or not os.path.exists(p):
        return None
    h = hashlib.sha1()
    with open(p, 'rb') as fh:
        for b in iter(lambda: fh.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()[:12]


def status_lines(film, sent=None):
    """'fix check:' per open or checked note. A note counts as fixed only by a PASS run; for a file being sent, a
    PASS on that file itself (or on the clip it was spliced from, when the run names the probe of the same code)."""
    out, bad = [], 0
    sha = _file_sha(sent) if sent else None
    for nid, n in load(film).items():
        if n.get('state') == 'closed':
            continue
        last = n['runs'][-1] if n.get('runs') else None
        if n['detector'] == 'look' and not n.get('look_ok'):
            out.append(f'fix check: FAIL - {nid}: no helper look recorded (fixcheck.py look); not fixed')
            bad += 1
        elif last is None:
            out.append(f'fix check: FAIL - {nid}: never checked since the note; not fixed')
            bad += 1
        elif last['result'] != 'PASS':
            out.append(f"fix check: FAIL - {nid}: {'; '.join(last['why'])[:160]}; not fixed")
            bad += 1
        elif sent and last.get('after_sha') not in (None, sha) and last.get('code') != _code_hash():
            out.append(f'fix check: FAIL - {nid}: passed on another file, not on {os.path.basename(sent)}: run check --after it')
            bad += 1
        else:
            out.append(f"fix check: PASS - {nid}: skin px {last['before_total']} -> {last['after_total']} over "
                       f"{last['measured']} frames")
    return out, bad


def send_faults(path):
    """humancheck.sendgate: for a video of a film with notes here, every note that has not PASSED on its own
    detector, as a line for the message (rule 93: the file is sent; the note is not called fixed)."""
    if os.path.splitext(path)[1].lower() not in ('.mp4', '.mov', '.gif', '.webm', '.png', '.jpg'):
        return []
    base = os.path.basename(path)
    out = []
    films = [f[:-5] for f in os.listdir(DATA) if f.endswith('.json') and base.startswith(f[:-5])] if os.path.isdir(DATA) else []
    for film in sorted(films, key=len)[-1:]:       # the longest name: a 'dumbsday-v2' video is not Dumbsday's
        lines, _ = status_lines(film)
        out += [ln for ln in lines if 'FAIL' in ln]
    return out


def cmd_look(film, nid, verdict):
    """A 'look' note's helper answers: a file with one line per frame 'T: seen' or 'T: not seen'."""
    notes = load(film)
    n = notes[nid]
    lines = [ln.strip() for ln in open(verdict) if ':' in ln]
    seen = [ln for ln in lines if ln.split(':', 1)[1].strip().lower().startswith('seen')]
    n['look_ok'] = bool(lines) and not seen
    n['runs'].append(dict(result='PASS' if n['look_ok'] else 'FAIL', why=seen[:6] or [], before_total=0,
                          after_total=len(seen), measured=len(lines), code=_code_hash()))
    n['state'] = 'passed' if n['look_ok'] else 'open'
    save(film, notes)
    print(f"fix check: {'PASS' if n['look_ok'] else 'FAIL'} - {nid} (helper look, {len(lines)} frames, {len(seen)} still seen)")
    return 0 if n['look_ok'] else 1


def main(a):
    if len(a) < 2:
        print(__doc__)
        return 2
    cmd, film = a[0], a[1]
    if cmd == 'status':
        lines, bad = status_lines(film, a[a.index('--file') + 1] if '--file' in a else None)
        print('\n'.join(lines) or f'fix check: no notes recorded for {film}')
        return 1 if bad else 0
    nid = a[2]
    every = int(a[a.index('--every') + 1]) if '--every' in a else 1
    if cmd == 'note':
        return cmd_note(film, nid, a[3:])
    if cmd == 'proves':
        return cmd_proves(film, nid)
    if cmd == 'probe':
        note = load(film)[nid]
        ts = range_times(note, every)
        if '--times-only' in a:
            ts = note['times']
        probe(film, ts)
        return 0
    if cmd == 'check':
        return cmd_check(film, nid, a[a.index('--after') + 1] if '--after' in a else None, every)
    if cmd == 'look':
        return cmd_look(film, nid, a[3])
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
