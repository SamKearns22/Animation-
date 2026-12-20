#!/usr/bin/env python3
"""unison: are a crowd's movements their own? (The Patriot 5, chat 13b, 28 Nov; shared by every crowd that moves
together: the shoulder tower, the walking boat, any later group.) Sam, 28 Nov (brief row 23): "avoid uniformity
during the tower and boat scenes ... if they're all moving in the exact same way in the exact same time, then it
will look robotic".

MAP
  faults(sig, lim, max_lag, names) .. sig: (men, frames, features), each man's movement measured frame by frame (any
                    features, scaled so a clear move is about 1). Each man's own movement is his signal less its own
                    average. Faults: a man with no movement of his own; two men whose movements match (correlation
                    over lim) at any offset up to max_lag frames: the same move a moment later is still the same move
                    (the old walking boat: one walk for all, each at his own moment, read as a machine)
  named_faults(head_of, names, t0, t1) .. named people in one shot: no two heads turning together (Dumbsday lessons 4)
  LIM ............. the line (0.8: shoulder_tower.unison_faults' own, set on the practice tower: men 2-5 95% alike)

The tower's own check (shoulder_tower.unison_faults) is the zero-offset case of this one (move to shared: chat 13
owns that file; it can call faults(sig, lim, 0) with its own features).
"""
import numpy as np

LIM = 0.8
STILL = 0.05          # a man whose movement is smaller than this has none of his own


def _corr(a, b):
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    return 0.0 if na == 0 or nb == 0 else float(a @ b / (na * nb))


def alike(sa, sb, max_lag=0):
    """The best match of two men's movements (frames, features) at any offset up to max_lag frames, and that offset.
    Each overlap is compared on its own (its own averages taken off), so a shift never pads with stillness."""
    best, at = -1.0, 0
    n = len(sa)
    for lag in range(-max_lag, max_lag + 1):
        a = sa[max(0, lag):n + min(0, lag)]
        b = sb[max(0, -lag):n + min(0, -lag)]
        if len(a) < max(4, n // 2):
            continue
        a = (a - a.mean(axis=0)).ravel()
        b = (b - b.mean(axis=0)).ravel()
        c = _corr(a, b)
        if c > best:
            best, at = c, lag
    return best, at


def faults(sig, lim=LIM, max_lag=0, names=None, fps=12):
    sig = np.asarray(sig, float)
    n = sig.shape[0]
    nm = names or [f'man {i + 1}' for i in range(n)]
    own = sig - sig.mean(axis=1, keepdims=True)
    size = np.sqrt((own.reshape(n, -1) ** 2).mean(axis=1))
    out = [f'{nm[i]}: no move of his own' for i in range(n) if size[i] < STILL]
    for i in range(n):
        for m in range(i + 1, n):
            if size[i] < STILL or size[m] < STILL:
                continue
            c, lag = alike(sig[i], sig[m], max_lag)
            if c > lim:
                when = 'at the same time' if lag == 0 else f'{abs(lag) / fps:.2f} s apart'
                out.append(f'{nm[i]} and {nm[m]} move in unison ({100 * c:.0f}% alike, {when})')
    return out


def named_faults(head_of, names, t0, t1, fps=12, lim=LIM):
    """Dumbsday lessons 4 (Sam's Y, 20 Dec): named people in one shot (not only a crowd) must not turn their heads
    together. head_of(who, t) -> head yaw in degrees. Compared on the turning itself (degrees a frame, a clear turn
    about 1), at the same moment: Dumbsday's line-up turned in perfect sync. A person who never turns is no fault
    here (a held look, or Sam's "still" pick)."""
    n = max(4, int((t1 - t0) * fps))
    ts = [t0 + i / fps for i in range(n)]
    sig, keep = [], []
    for w in names:
        y = np.array([float(head_of(w, t) or 0.0) for t in ts])
        v = np.diff(y) / 4.0
        if np.sqrt((v ** 2).mean()) >= STILL:
            sig.append(v[:, None])
            keep.append(w)
    if len(sig) < 2:
        return []
    return [f.replace('his own', 'their own') for f in faults(np.array(sig), lim, 0, keep, fps)
            if 'no move of' not in f]
