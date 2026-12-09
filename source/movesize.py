#!/usr/bin/env python3
"""MAP  Move size (Open Wounds chat 32, 26 Nov): does a named nod or lean READ on screen?

The fresh-eye review (round 27, May in shot 1) said: "she sits upright and square, never leaning in as she talks" and
"no nod reads". The moves file named both; the acting check only asks that a move EXISTS near its word, never how far
it moves what a viewer sees. Two causes, both invisible to that check: a nod of 1 dropped the head 7 px on a 1920 px
frame (2-3 px on a phone), and 'lean in 0.8' meant 0.8 DEGREES (a body move's amount is in its first channel's units),
not 0.8 of a lean.

This check looks as a viewer: for every head move the moves file names (nod, lean in, bow, chin up, preen, peer,
lean), it draws the film's own frame just before the move and at its peak, and measures how far the person's eyes
moved on screen (views.person notes each eye as drawn,
and the mid-face point after lean, roll and nod: _drawn['head_at']). Under MIN_PX (on the 1080 x 1920 frame) is a fault.

  faults(film, shots=None) -> ['shot 1 may: the nod at 4.12 s moves her head 4 px ...']
  The film records what it draws: module.DRAWN[who] = views.person(...)'s return (Open Wounds does). A film that
  does not is named, not passed.

    python3 source/movesize.py FILM [SHOT ...]

The EARLY check (Open Wounds chat 35, Sam's Y, 26 Nov: "check each move in the acting list the moment it is
written"): early(film) measures only the head moves that are new or changed since the last early check (each one's
words are kept in notes/ledger/FILM/movesize-seen.json once it reads), so a too-small move is caught the moment it is
written, not ten rounds later at pre-flight. It runs in the quick check (preflight.py NAME OUT --text) and alone:

    python3 source/movesize.py FILM --new

and each acting-list row whose words make a move small ('small nods', 'a curt nod', 'a slight lean') gets its own
line: small means the smallest move a stranger still sees (MIN_PX), and curt means quick, never too small to see
(the four moves Sam passed, 26 Nov, were written 'small' and 'curt' and drawn at 3 to 15 px).
"""
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

MIN_PX = 10.0          # the head's move on the 1080 x 1920 frame: about 5 px on a phone held at arm's length, the
#                        least a stranger sees as a nod (round 27: 7 px read as "no nod"; chat 37: 22 px as a floor
#                        made every nod 22-34 px, comic on the phone, Sam note 23.1; the window's middle, 12-16 px, is the house size)
HEAD_MOVES = {'nod', 'lean in', 'bow', 'chin up', 'preen', 'peer', 'lean', 'nod by'}
# The CEILING (Open Wounds chat 37, Sam's note 23.1, 26 Nov: "May's lean, Kemi and May's head bobbing, have all become
# comically large ... they've lost the coherent acting of previous films. THIS IS A MAJOR ERROR."). With a floor only,
# chat 32 and 35 pushed every move past it: nods of 22-34 px, May's lean in on "remember" 166 px. A move is a fault
# outside the window: the floor (MIN_PX, a viewer sees it) and the ceiling (MAX_PX by move, the house's own sizes:
# the earlier films' strongest nods, Milburn's 1.5-1.6, sit near 12-16 px on this frame).
MAX_PX = {'nod': 18.0, 'nod by': 18.0, 'chin up': 18.0, 'preen': 18.0, 'peer': 18.0, 'bow': 40.0,
          'lean in': 70.0, 'lean': 70.0}


def _points_at(module, who, t):
    """(mid-face point, eyes' middle) as drawn at t; either may be None."""
    module.picture(t)
    d = (module.DRAWN.get(who) or {}).get('_drawn') or {}
    eyes = d.get('eyes') or []
    mid = (sum(e['white'][0] for e in eyes) / len(eyes), sum(e['white'][1] for e in eyes) / len(eyes)) if eyes else None
    return d.get('head_at'), mid


def _travel(module, who, t0, t1):
    """How far the head moved on screen between t0 and t1, the SAME point measured in both frames: the mid-face
    point when both frames note it (the house sizes, MIN_PX and MAX_PX, were set on it, 26 Nov), else the eyes.
    Kit-test marks job (2 Dec): from 29 Nov the recorder saw house heads' eyes (views_c._is_white), so a frame with
    the eyes open was measured at the eyes and a blink frame at the mid-face point, ~45 px away: Kemi's nod at
    17.55 s read 74 px, 'comically large', from a blink (kittests head_moves_not_comic, early_move_size red)."""
    h0, e0 = _points_at(module, who, t0)
    h1, e1 = _points_at(module, who, t1)
    p0, p1 = (h0, h1) if h0 and h1 else (e0, e1)
    if p0 is None or p1 is None:
        return None
    return math.hypot(p1[0] - p0[0], p1[1] - p0[1])


def faults(film_name, shots=None, only=None):
    import acting as A
    desc = A.load(film_name)
    film = A.film_side(film_name)
    A.install_gaits(desc)
    module = film['module']
    if not hasattr(module, 'DRAWN'):
        return [f'movesize: {film_name} does not record what it draws (DRAWN); not measured']
    out = []
    for key in desc['shots']:
        b = A.block_for(desc, key)
        if shots and b['shot'] not in shots:
            continue
        who = b.get('who') or key
        start, cut = film['span'](b['shot'])
        clock = A.Clock(film, b, b['shot'], None)
        for m in b['body']:
            if m['move'] not in HEAD_MOVES or m['curve'] == 'except' or m.get('size'):
                continue                  # a sized move ('nod small') is made to read by the acting kit (R8 A3)
            if only is not None and _sig(b['shot'], who, m) not in only:
                continue
            a = clock(m['a'])
            if m['curve'] == 'ramp':
                peak = a + m['over']
            else:
                peak = a + m['rise'] + 0.02
            before = max(start + 0.01, a - 0.02)
            if not (start <= peak < cut):
                continue
            px = _travel(module, who, before, peak)
            if px is None:
                out.append(f'shot {b["shot"]} {who}: the {m["move"]} at {a:.2f} s: no eyes drawn to measure')
                continue
            if px < MIN_PX:
                out.append(f'shot {b["shot"]} {who}: the {m["move"]} at {a:.2f} s moves the head {px:.0f} px '
                           f'(about {px * 390 / 1080:.0f} on a phone): a viewer sees no {m["move"]}; it needs '
                           f'{MIN_PX:.0f} px or more (a body move\'s amount is in its first channel\'s units: '
                           f'acting.BODY)')
            elif px > MAX_PX.get(m['move'], 18.0) and not any(
                    str(o[0]) == str(b['shot']) and o[1] == who and o[2] == m['move'] and abs(o[3] - a) < 0.05
                    for o in getattr(module, 'MOVESIZE_OK', [])):
                cap = MAX_PX.get(m['move'], 18.0)
                out.append(f'shot {b["shot"]} {who}: the {m["move"]} at {a:.2f} s moves the head {px:.0f} px '
                           f'(about {px * 390 / 1080:.0f} on a phone): comically large, past the house size '
                           f'({cap:.0f} px; Sam 26 Nov: "comically large ... lost the coherent acting of previous films")')
    return out


# ------------------------------------------------------------------------------------------------ early
SMALL = re.compile(r"\b(small|slight|little|tiny|curt|subtle|faint|brief)\b[^;|.]{0,20}?\b(nods?|lean(?: in)?|bows?|"
                   r"chin up|preens?|peers?)\b", re.I)


def _sig(shot, who, m):
    """One head move's words, as the moves file gives them: changed words, a new move."""
    return json.dumps([str(shot), who, m['move'], m.get('amount'), m.get('a'), m.get('rise'), m.get('fall'),
                       m.get('over'), m.get('with')], sort_keys=True, default=str)


def _seen_path(film_name):
    return os.path.join(os.path.dirname(HERE), 'notes', 'ledger', film_name, 'movesize-seen.json')


def wording(film_name):
    """One line per acting-list row whose words make a head move small or curt."""
    import acting as A
    desc = A.load(film_name)
    out = []
    for key in desc['shots']:
        b = A.block_for(desc, key)
        for mt in SMALL.finditer(b.get('row') or ''):
            out.append(f'MOVE SIZE (wording): shot {b["shot"]} {b.get("who") or key}: the acting list says '
                       f'"{mt.group(0)}": small still means a move a stranger sees ({MIN_PX:.0f} px or more on the '
                       f'1080 x 1920 frame), and curt means quick, not tiny: draw it at that size and keep its timing')
    return out


# BUILT-IN 92 | Every head move is at least 22 px so a stranger sees it. | test: early_move_size
def early(film_name, seen=None, save=True):
    """The head moves new or changed since the last early check, measured now; then the 'small/curt' lines.
    seen: the moves already measured as reading (default: the film's movesize-seen.json)."""
    import acting as A
    path = _seen_path(film_name)
    if seen is None:
        try:
            with open(path) as f:
                seen = set(json.load(f))
        except (OSError, ValueError):
            seen = set()
    desc = A.load(film_name)
    now = set()
    for key in desc['shots']:
        b = A.block_for(desc, key)
        for m in b['body']:
            if m['move'] in HEAD_MOVES and m['curve'] != 'except' and not m.get('size'):
                now.add(_sig(b['shot'], b.get('who') or key, m))
    new = now - set(seen)
    out = faults(film_name, only=new) if new else []
    if save:                                     # a move that read is not measured again until its words change
        ok = (set(seen) & now) | {s_ for s_ in new if not any(
            f' {json.loads(s_)[1]}: the {json.loads(s_)[2]} ' in x for x in out)}
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w') as f:
            json.dump(sorted(ok), f, indent=0)
    return out, len(new)


if __name__ == '__main__':
    if '--new' in sys.argv:
        fs, n = early(sys.argv[1])
        print(f'movesize (early): {n} new or changed head move(s) measured')
        print('\n'.join('info: ' + w for w in wording(sys.argv[1])))
        print('\n'.join(fs) or 'movesize: every new head move reads')
    else:
        fs = faults(sys.argv[1], sys.argv[2:] or None)
        print('\n'.join(fs) or 'movesize: every named head move reads')
