#!/usr/bin/env python3
"""MAP  steadyshadow: the paper look's shadows never blink (Sam, 30 Dec, Keyboard Karen's final: "Shadow flicker occurred throughout the video around the faces mostly"; before it 25 and 27 Dec, Christmas Preach).

WHAT WENT WRONG: house_look works out from ONE drawing's colours which shape lies on which. A strap a dot nearer a jaw, a hair nearer a pair of glasses, and it decides otherwise; the next drawing it decides back.
The fix of 25 Dec made it change its mind half as often. It still asked each drawing alone, so it could never be cured there. And every new mouth shape (five to ten a second) brought a shadow of its own.
NOW: a film's drawings are all drawn first; then each shadow is the one its shape has had in the drawings round it (FAR each side, within the shot), carried along with that shape as it moves.
  a shadow that comes or goes for a drawing or two ... never does
  a shape that is new every drawing or two (a talking mouth) ... casts none
  a real change ... comes in over a few drawings
MAP
  leave(png, pic, code) ... pass one (film_engine): this drawing's own shadows, kept beside the drawings in CACHE-shade
  steady(i, lo, hi) ....... pass two: (shadow, light edge) for drawing i, from drawings lo to hi (its shot)
  report() ................ how much still blinks, and where: printed by every render ("SHADOWS: ...")
"""
import os

import cv2
import numpy as np

FAR = 4                     # drawings each side (a third of a second at 12 a second)
SOFT = 4.                   # shadows are compared this soft: a dot of misfit between two drawings is not a change
BLINK = .3                  # a shadow this much stronger or weaker than its own on the drawing before has blinked


def _dir(cache):
    d = cache.rstrip('/') + '-shade'
    os.makedirs(d, exist_ok=True)
    return d


def _path(cache, i, w):
    return os.path.join(_dir(cache), f'{i:04d}-{w}.npz')


def _mark(cache, i, code):
    return f'{code} {os.path.getmtime(os.path.join(cache, f"{i:04d}.png")):.3f} v1'


def leave(cache, i, code, img):
    """This drawing's own shadows, worked out once (img: the clean drawing at the size the look is laid at)."""
    import house_look as H
    w = min(img.size[0], 1080) if img.size[0] % 1080 == 0 else img.size[0]
    p = _path(cache, i, w)
    try:
        with np.load(p) as z:
            if str(z['mark']) == _mark(cache, i, code):
                return
    except Exception:
        pass
    a, s, lit = H.shade_of(img)
    small = cv2.resize(a, (a.shape[1] // 2, a.shape[0] // 2), interpolation=cv2.INTER_AREA)
    q = lambda m: (np.clip(m, 0, 1) * 255 + .5).astype(np.uint8)                                # noqa: E731
    tmp = p[:-4] + f'.{os.getpid()}.npz'
    np.savez_compressed(tmp, a=small, s=q(s), lit=q(lit), mark=_mark(cache, i, code))
    os.replace(tmp, p)


_GOT = {}


def _get(cache, i, w):
    k = (cache, i, w)
    if k not in _GOT:
        for old in [q for q in _GOT if q[0] != cache or abs(q[1] - i) > 2 * FAR + 4]:
            del _GOT[old]
        with np.load(_path(cache, i, w)) as z:
            _GOT[k] = z['a'], z['s'], z['lit'], str(z['mark'])
    return _GOT[k]


_DIS = []


def _carry(a, b):
    """(where each dot of drawing a is in drawing b, how far it is the same dot there: 0 to 1), at half size."""
    if not _DIS:
        _DIS.append(cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST))
    h, w = a.shape[:2]
    F = _DIS[0].calc(cv2.cvtColor(a, cv2.COLOR_RGB2GRAY), cv2.cvtColor(b, cv2.COLOR_RGB2GRAY), None)
    x, y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    there = cv2.remap(b, x + F[..., 0], y + F[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    d = cv2.blur(np.abs(a.astype(np.int16) - there).max(2).astype(np.float32), (3, 3))
    return F, np.clip((26 - d) / 14, 0, 1)


def _back(m, dx, dy):
    return cv2.warpAffine(m, np.float32([[1, 0, dx], [0, 1, dy]]), (m.shape[1], m.shape[0]), borderMode=cv2.BORDER_REPLICATE)


def _middle(V, W):
    """The mean of the middle half of what the drawings say, each with its weight: one or two that say otherwise count for nothing."""
    o = np.argsort(V, 0)
    v, w = np.take_along_axis(V, o, 0), np.take_along_axis(W, o, 0)
    c = np.cumsum(w, 0)
    T = c[-1]
    k = np.clip(np.minimum(c, T * .75) - np.maximum(c - w, T * .25), 0, None)
    return (k * v).sum(0) / np.maximum(k.sum(0), 1e-6), T


def steady(cache, i, lo, hi, w):
    """(shadow, light edge) of drawing i, 0 to 1, from the drawings lo to hi - 1 of its shot. A shadow goes with the shape that casts it, so it is looked for beside where that shape is on the other drawing."""
    import house_look as H
    import rustic
    a, s, lit, _ = _get(cache, i, w)
    k = w / 1080
    L = {**H.LOOK, **(rustic.LOOK if rustic.ON[0] else {})}
    near = [j for j in range(max(lo, i - FAR), min(hi, i + FAR + 1)) if j != i and os.path.exists(_path(cache, j, w))]
    C = {j: _carry(a, _get(cache, j, w)[0]) for j in near}
    h2, w2 = a.shape[:2]
    x, y = np.meshgrid(np.arange(w2, dtype=np.float32), np.arange(h2, dtype=np.float32))
    out = []
    for which, own, (dx, dy) in ((1, s, (L['shadow_dx'] * k / 2, L['shadow_dy'] * k / 2)), (2, lit, (0., 0.))):
        own = own.astype(np.float32) / 255
        soft = lambda m: cv2.resize(cv2.GaussianBlur(m, (0, 0), SOFT * k), (w2, h2), interpolation=cv2.INTER_AREA)      # noqa: E731
        B = soft(own)
        V, W, M, tot = [B], [np.ones_like(B)], {}, 1.
        for j in near:
            F, m = C[j]
            if dx or dy:
                F, m = _back(F, dx, dy), _back(m, dx, dy)
            M[j] = F
            V.append(cv2.remap(soft(_get(cache, j, w)[which].astype(np.float32) / 255), x + F[..., 0], y + F[..., 1], cv2.INTER_LINEAR))
            u = 1 - abs(j - i) / (FAR + 2)
            W.append(m * u)
            tot += u
        mid, T = _middle(np.stack(V), np.stack(W))
        want = mid * np.clip((T / tot - .30) / .30, 0, 1)                    # a shape that is hardly ever there casts none: a talking mouth
        full = lambda m: cv2.resize(m, (own.shape[1], own.shape[0]), interpolation=cv2.INTER_LINEAR)      # noqa: E731
        wide = lambda m: cv2.GaussianBlur(m, (0, 0), SOFT * k)                # noqa: E731
        z = np.clip(own * full(np.clip(wide(want) / (wide(B) + .006), 0, 3.)), 0, 1)       # its own sharp shape, as strong as the drawings round it say (looked at a little wide: a fast nod left its edge in beads)
        lost = np.clip(1 - B / .06, 0, 1) * (want > .03) * np.clip((T / tot - .6) / .2, 0, 1)      # none here, but there on most of the others, and nothing much moves there: theirs
        if (lost > 0).any() and near:
            f = full(lost.astype(np.float32))
            yy, xx = np.nonzero(f > 0)
            P = [np.zeros(len(yy), np.float32)]
            Q = [np.ones(len(yy), np.float32)]
            for n, j in enumerate(near):
                gx = xx + 2 * full(M[j][..., 0])[yy, xx]
                gy = yy + 2 * full(M[j][..., 1])[yy, xx]
                src = _get(cache, j, w)[which]
                P.append(src[np.clip(np.round(gy).astype(int), 0, src.shape[0] - 1), np.clip(np.round(gx).astype(int), 0, src.shape[1] - 1)].astype(np.float32) / 255)
                Q.append(full(W[n + 1])[yy, xx])
            z[yy, xx] = np.maximum(z[yy, xx], _middle(np.stack(P), np.stack(Q))[0] * f[yy, xx])
        out.append(z.astype(np.float32))
    return out


def keep(cache, i, w, s):
    cv2.imwrite(os.path.join(_dir(cache), f'{i:04d}-{w}-laid.png'), (s * 255 + .5).astype(np.uint8))


def blinks(q):
    """Dots of shadow that blinked between drawings i - 1 and i: (as each drawing had it alone, as laid)."""
    cache, i, w = q
    try:
        a, s, _, _ = _get(cache, i, w)
        b, r, _, _ = _get(cache, i - 1, w)
        L = [cv2.imread(os.path.join(_dir(cache), f'{j:04d}-{w}-laid.png'), 0) for j in (i, i - 1)]
        F, m = _carry(a, b)
        F, m = _back(F, 2.5 * w / 1080, 3.5 * w / 1080), _back(m, 2.5 * w / 1080, 3.5 * w / 1080)
        x, y = np.meshgrid(np.arange(a.shape[1], dtype=np.float32), np.arange(a.shape[0], dtype=np.float32))
        sm = lambda v: cv2.resize(cv2.GaussianBlur(v.astype(np.float32) / 255, (0, 0), 2. * w / 1080), (a.shape[1], a.shape[0]), interpolation=cv2.INTER_AREA)      # noqa: E731
        n = lambda u, v: int(((np.abs(sm(u) - cv2.remap(sm(v), x + F[..., 0], y + F[..., 1], cv2.INTER_LINEAR)) > BLINK) & (m > .6)).sum())      # noqa: E731
        return n(s, r), n(*L)
    except Exception:
        return 0, 0


def report(rows, fps, shot_of):
    """rows: [(drawing, alone, laid)]: one line a render prints; says so when shadows still blink."""
    if not rows:
        return ''
    was, now = np.mean([r[1] for r in rows]), np.mean([r[2] for r in rows])
    bad = sorted((r for r in rows if r[2] > 700), key=lambda r: -r[2])[:6]
    return (f'SHADOWS: {now:.0f} dots of shadow a drawing change from one drawing to the next ({was:.0f} before they were steadied)'
            + ('; LOOK at ' + ', '.join(f'{r[0] / fps:.2f} s (shot {shot_of(r[0] / fps)}: {r[2]})' for r in bad) if bad else '; none jumps'))
