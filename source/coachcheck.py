#!/usr/bin/env python3
"""coachcheck: does the work coach's drawn acting carry her acting-list rows? (Sam, 3 Dec: "ensure acting notes are
nailed first time"). actcheck cannot see her: her typing hands sit at the frame's bottom edge (its hand end never
moves: travel 0.00) and her head only tilts. So each row is measured from the film's own settings, per word.

MAP
  'stare'  eyes on him through the line (or `span`), no typing, a firm nod on its `lands` word if it has one;
           'blink': blinks a minute
  rows ... film.COACH_ROWS: dict(line, kind, why, [lands]) where kind is
           'mouse'  hand on the mouse: no typing taps, head still allowed to tilt
           'type'   typing taps a second at least TAPS_MIN on both hands (hand lift of at least TAP_MIN units)
           'look'   her eyes move at least LOOK_MIN to the screen on the word and are back on the monitor after
           'take'   her hand carries the note at least TAKE_MIN px (film.take_measure) and holds it from the take to the drop
  head ... every talking row: the head tilts (roll swing in degrees) or dips (nod 0..1) by at least HEAD_MIN
    python3 source/coachcheck.py FILM
"""
import importlib
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

TAPS_MIN, TAP_MIN = 2.5, 25.0     # a tap lifts the hand 25 units or more: seen at phone size
LOOK_MIN, TAKE_MIN = 0.3, 300.0     # px of a 1080-high two-shot: over a quarter of the frame
HEAD_ROLL_MIN, HEAD_NOD_MIN = 3.0, 0.3


def _window(film, r):
    if 'span' in r:
        return r['span']
    ln = film._L[r['line']]
    return ln['start'], ln['end']


def _head(film, t0, t1):
    hl = film.HEAD_LIFE['coach']
    v = [hl.at_time(t0 + i / 12) for i in range(int((t1 - t0) * 12) + 1)]
    return max(a for a, _ in v) - min(a for a, _ in v), max(b for _, b in v) - min(b for _, b in v)


def _hand_ys(film, t0, t1, fps=24):
    out = []
    for i in range(int((t1 - t0) * fps) + 1):
        _sp, j = film.coach_j(t0 + i / fps)
        out.append((j['wrL'][1], j['wrR'][1]))
    return out


def _taps(ys, fps=24):
    """Taps a second on the busier hand: dips of the hand of at least TAP_MIN units below its own resting height."""
    best = 0
    for h in (0, 1):
        s = [y[h] for y in ys]
        base = max(s)
        n, down = 0, False
        for v in s:
            d = abs(base - v) >= TAP_MIN
            n += d and not down
            down = d
        best = max(best, n / (len(s) / fps))
    return best


def row(film, r):
    t0, t1 = _window(film, r) if ('line' in r or 'span' in r) else (0.0, film.DUR)
    tag = (f"line {r['line']} ({r['why']})" if 'line' in r else
           f"{t0:.2f}-{t1:.2f} s ({r['why']})" if 'span' in r else f"whole film ({r['why']})")
    rolls, nods = _head(film, t0, t1) if r['kind'] != 'blink' else (0.0, 0.0)
    head_ok = rolls >= HEAD_ROLL_MIN or nods >= HEAD_NOD_MIN
    nums = f'head tilt {rolls:.1f} deg, dip {nods:.2f}'
    bad = []
    if r['kind'] == 'type':
        ys = _hand_ys(film, t0, t1)
        tp = _taps(ys)
        nums += f', taps {tp:.1f}/s'
        if tp < TAPS_MIN:
            bad.append(f'typing taps {tp:.1f}/s under {TAPS_MIN}')
    if r['kind'] == 'mouse':
        tp = _taps(_hand_ys(film, t0, t1))
        nums += f', taps {tp:.1f}/s'
        if tp > 0.5:
            bad.append('typing before "Alright": she is on the mouse')
    if r['kind'] == 'look':
        w = film.word_at(r['line'], r['lands'])
        ks = [film.coach_sp({}, w + d / 12)['look'] for d in range(-12, 24)]
        base = film.coach_sp({}, t0)['look']
        shift = max(abs(k - base) for k in ks)
        back = abs(film.coach_sp({}, w + 2.0)['look'] - base)
        nums += f', look shift {shift:.2f}, back {back:.2f} after'
        if shift < LOOK_MIN:
            bad.append(f'look shift {shift:.2f} under {LOOK_MIN}')
        if back > 0.05:
            bad.append('eyes do not come back to the monitor')
    if r['kind'] == 'stare':      # the verdict: eyes on him all through, hands off the keys, a firm nod on the last word
        n = max(2, int((t1 - t0) / 0.25))
        on = sum(film.eye_contact(t0 + i * (t1 - t0) / n) >= 0.8 for i in range(n + 1)) / (n + 1)
        typing = any(film._typing_at(t0 + i * (t1 - t0) / n) for i in range(n + 1))
        nums += f', eyes on him {on:.0%} of the line, typing {"yes" if typing else "no"}'
        if r.get('lands'):
            w = film.word_at(r['line'], r['lands'])
            nod = max(film._CoachHead(film.HEAD_LIFE['coach'].life).at_time(w + d / 24)[1] for d in range(-3, 6))
            nums += f', nod on "{r["lands"]}" {nod:.2f}'
            if nod < 0.9:
                bad.append(f'no firm nod on "{r["lands"]}" ({nod:.2f})')
        if on < 0.75:
            bad.append(f'eyes on him only {on:.0%} of the line')
        if typing:
            bad.append('she is still typing during the verdict')
    if r['kind'] == 'blink':
        import numpy as np
        f = film._coach_face()
        n = len(f['blinks'])
        per_min = n / (film.DUR / 60)
        nums = f'{n} blinks in {film.DUR:.0f} s ({per_min:.0f} a minute)'
        if per_min < 12:
            bad.append(f'only {per_min:.0f} blinks a minute')
    if r['kind'] == 'take':
        trav, w1, w2 = film.take_measure()
        nums += f', hand carries the note {trav:.0f} px across the two-shot (hold {w1:.1f} at the take, {w2:.1f} at the drop)'
        if trav < TAKE_MIN or min(w1, w2) < 1.0:
            bad.append(f'carry {trav:.0f} px under {TAKE_MIN} or the hand lets go early')
    if r['kind'] == 'blink':
        return ('FAULT ' if bad else 'PASS ') + tag + ': ' + ('; '.join(bad) if bad else nums)
    if r['kind'] != 'mouse' and not head_ok and r.get('talks', True):
        bad.append(f'head almost still ({nums})')
    return ('FAULT ' if bad else 'PASS ') + tag + ': ' + ('; '.join(bad) if bad else nums)


def faults(film):
    return [row(film, r) for r in film.COACH_ROWS]


def main(argv):
    out = faults(importlib.import_module(argv[0]))
    print('\n'.join(out))
    n = sum(o.startswith('PASS') for o in out)
    print(f'coachcheck {argv[0]}: {n} of {len(out)} pass')
    return 0 if n == len(out) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
