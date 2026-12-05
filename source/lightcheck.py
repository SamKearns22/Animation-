#!/usr/bin/env python3
"""MAP  lightcheck: does a place keep ONE light in every shot? (Right first time, places and light; The Patriot 5 notes 44
and 47, Sam 29 Nov: "The lighting in shot 1 is good now. But it is inconsistent with the lighting in following shots in the
same location ... Make 1 the main style and apply consistency".) Until now the one-light test existed for that one cell only,
so light stayed a shot's own setting. This is the general form: the first view of a place is its main style; every other
view of the same place, drawn empty, must keep its brightness and its colour balance.

    light_faults(views, bright_tol=0.25, tint_tol=0.12)   views: {name: RGB array (H, W, 3), or (array, mask) where the
        mask is True on the dots to judge (leave a window or a lamp out)}; the FIRST is the main style.
        Returns plain-words faults: how much brighter or darker, which way the colour moved.
    A film opts in: PLACE_VIEWS = {'cell': {'shot 1': fn, 'shot 5': fn, ...}} (fn() returns the empty place's picture,
    or (picture, mask)); preflight runs it (lightcheck.film_faults).
"""
import numpy as np


def _measure(v):
    a, m = (v if isinstance(v, tuple) else (v, None))
    a = np.asarray(a, dtype=float)[..., :3]
    px = a[np.asarray(m, bool)] if m is not None else a.reshape(-1, 3)
    mean = px.mean(axis=0)
    return mean.mean(), (mean[2] / max(mean[0], 1e-6))        # brightness, blue over red


def light_faults(views, bright_tol=0.25, tint_tol=0.12):
    names = list(views)
    if len(names) < 2:
        return []
    b0, t0 = _measure(views[names[0]])
    out = []
    for n in names[1:]:
        b, t = _measure(views[n])
        if abs(b / b0 - 1) > bright_tol:
            out.append(f"{n}: the light is {abs(b / b0 - 1) * 100:.0f}% {'brighter' if b > b0 else 'darker'} than {names[0]}'s "
                       f"(at most {bright_tol * 100:.0f}%): one place keeps one light")
        if abs(t / t0 - 1) > tint_tol:
            out.append(f"{n}: the colour of the light has moved {'bluer' if t > t0 else 'warmer'} than {names[0]}'s "
                       f"(blue over red {t:.2f} against {t0:.2f}): one place keeps one light")
    return out


def film_faults(film):
    out = []
    for place, fns in (getattr(film, 'PLACE_VIEWS', None) or {}).items():
        out += [f'{place}, ' + x for x in light_faults({n: fn() for n, fn in fns.items()})]
    return out
