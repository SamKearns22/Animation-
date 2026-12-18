#!/usr/bin/env python3
"""The Hook Text must not cover anything that matters (Sam, 18 Oct: it sat over the MILLBANK TOWER sign). A film
lists what must stay readable in KEEP_CLEAR [(name, box_at)], box_at(t) -> (x0, y0, x1, y1) on the 1080 x 1920
frame (or None when not in view), and its Hook Text in HOOK = (text, {'y': .., 'x': .., 'until': .., 'centre': ..})
with the same settings finish.py is given. preflight.py runs it; each fault names the time and the thing covered.
Rule 75 (tool job, 11 Nov): never skipped quietly (finish.py and pre-flight both call faults); since 18 Dec a film
with no KEEP_CLEAR is checked against every face, held thing and piece with words read from its drawing (cover.py),
and says so, and `plan_faults` is no longer a gate (Sam, 8 Dec: the Hook Text sometimes comes to him late in the project; no
animatic waits for it). A film without HOOK just has no Hook Text card until Sam gives one.

    python3 source/hookcheck.py FILM
"""
import importlib
import os
import sys
import tempfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hook_text as H            # noqa: E402


def hook_box(text, y=880, x=None, centre=False, w=None, **_):
    """Where the Hook Text's white boxes sit on the frame (x0, y0, x1, y1)."""
    with tempfile.TemporaryDirectory() as tmp:
        png = os.path.join(tmp, 'hook.png')
        H.card(1080, 1920, text, y, png, centre=centre, x_mid=x, width=w)
        return Image.open(png).getbbox()


def plan_faults(film):
    """Sam, 8 Dec: the Hook Text is NOT required for an animatic (it often comes to him later). Never a gate: always
    empty. Once a film has a HOOK, faults() still checks it covers nothing important."""
    return []


SAMPLES = 4.0     # a second: frames recorded across the Hook Text's time for what it must not cover


def drawn_keep_clear(film, span):
    """What the Hook Text must not cover, read from the drawing itself (checks-from-the-start plan, step E): every
    face, every held thing and every piece with words, as cover.py records them, on frames 4 a second across the Hook
    Text's time. ([(name, box_at)], said) or (None, why)."""
    import cover
    pic = cover.picture_fn(film)
    if pic is None:
        return None, 'the film has no picture(t) to read faces and held things from'
    n = max(2, int(span * SAMPLES) + 1)
    times = [span * i / (n - 1) for i in range(n)]
    seen = {}                                       # name -> [(t, box)]
    for t in times:
        r = cover.begin('cover')
        try:
            pic(t)
        except Exception as e:
            cover.end()
            return None, f'the frame at {t:.2f} s could not be drawn ({type(e).__name__}: {e})'
        cover.end()
        for it in r.items:
            nm = str(it.get('name', ''))
            what = 'face' if it.get('kind') == 'person' and nm.endswith(' head') else \
                'held' if ' held ' in nm else 'words' if it.get('text') else None
            if what is None or not it.get('box'):
                continue
            k = it['k']
            x0, y0, x1, y1 = it['box']
            seen.setdefault(nm, []).append((t, (x0 * k, y0 * k, x1 * k, y1 * k)))
    if not seen:
        return None, 'no face, held thing or words were drawn in the Hook Text\'s time'

    def box_at(rows):
        def at(t):
            best = min(rows, key=lambda r: abs(r[0] - t))
            return best[1] if abs(best[0] - t) <= 1.0 / SAMPLES else None
        return at
    names = sorted(seen)
    return [(nm, box_at(seen[nm])) for nm in names], f'{len(names)} thing(s) read from the drawing: ' + ', '.join(names)


def faults(film):
    if not hasattr(film, 'HOOK'):
        return []
    text, opts = film.HOOK
    hb = hook_box(text, **opts)
    until = opts.get('until', 3.6)                  # seconds of the delivered file (rule 70: played at 1.1x),
    import subtitles as SUB                         # so the film's own clock runs SPEED times as far
    fps = getattr(film, 'FPS', 12)
    keep = getattr(film, 'KEEP_CLEAR', None)        # the film's own list wins; none is needed (Sam, 17 Dec)
    if keep is None:
        keep, said = drawn_keep_clear(film, until * SUB.SPEED)
        if keep is None:
            return [f'Hook Text: COULD NOT TEST: {said}']
        print('Checks: Hook Text against ' + said)
    out = []
    for name, box_at in keep:
        for i in range(int(until * SUB.SPEED * fps) + 1):
            b = box_at(i / fps)
            if b and min(hb[2], b[2]) - max(hb[0], b[0]) > 0 and min(hb[3], b[3]) - max(hb[1], b[1]) > 0:
                out.append(f'{i / fps:.2f} s: the Hook Text {hb} covers {name} {tuple(int(v) for v in b)}')
                break
    return out


if __name__ == '__main__':
    f = faults(importlib.import_module(sys.argv[1]))
    print('\n'.join(f) if f else 'Hook Text check: clear of everything listed')
