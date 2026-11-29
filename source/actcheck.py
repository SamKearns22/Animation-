#!/usr/bin/env python3
"""actcheck: does the drawn acting carry the acting list? (Sam, 29 Nov, Patriots 5 notes on animatic 6:
"the acting notes you provided earlier in the build have not been convincingly implemented in many scenes. Often,
you describe the acting required in context very well in your plan but only get it right when I ask you to take a
look at those same notes a second time.")

Why it was missed: rule 74's checks proved the acting list was written and sent, and that a talking head moves at
all (preflight.head_life_faults); nothing measured the drawing against the list. A head that bobs 2 px passed, so
shots 3, 5, 6 and 10 of Patriots 5 went to Sam with the list's "eager", "sincerely touched", "big hand gestures"
and "startles" barely visible. This check measures, from the recorded drawing (cover.py splits every person into
body, arms and head), how much each acting person moves, at phone size, in head-heights, and compares it with Sam's
own good example: the Patriot's "Jesus Christ, lads" in Patriots 3 (a new big arm pose about twice a second, eyes
darting).

MAP
  sample 40 ........ track(film, who, t0, t1, fps): per time, each part's box, centre and far point (the hand end of
                     an arm: hand_end, the arm pixel furthest from the body's centre, or from the frame edge cutting it) and a small grey copy of the head (the face)
  measure 90 ....... energy(track): hand beats a second (a hand moving more than BEAT_HH head-heights in a third of a
                     second, counted once per move), hand travel a second, head travel, face changes (the head's own
                     drawing changing inside its box: eyes, brows, mouth)
  rows 150 ......... ROWS in the film (ACT_ROWS: (shot, who, kind, t0, t1) shot-relative, kind 'talk' or 'react');
                     faults(film): each row against FLOOR[kind]; prints PASS / FAULT / COULD NOT TEST (rule 19)
  example .......... notes/learn/acting-weak/ (Sam's 29 Nov words; the measured numbers of the good and weak shots)

    python3 source/actcheck.py FILM                 every ACT_ROWS row of the film
    python3 source/actcheck.py FILM SHOT WHO [KIND]  one row (the whole shot)
  gate ............. gate(name): finish.py stops an animatic unless the last full run was on this code, all PASS
"""
import importlib
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

BEAT_HH = 0.45      # a hand beat: the hand end moves this many head-heights within a third of a second
FACE_D = 0.06       # a face change: this share of the head's own drawing changes between samples a third apart
# The floors, measured (29 Nov) on Sam's good example and his weak notes; see notes/learn/acting-weak/numbers.md.
# talk: a talking person's hands and face; react: a listener's or a startle's head and body.
# Sam (29 Nov): Patriots 3's scene is the character's energy but "done in a more rudimentary way than what we are
# capable of now": its numbers (travel 3.66 head-heights a second, beats 0.89, face 0.67) are the least that reads
# as lively, never the aim. A talking floor sits under it so a fault means clearly weaker than that example.
FLOOR = {'talk': dict(travel=2.0, beats=0.6, face=0.5),
         'react': dict(head=0.35, face=0.25)}


# ------------------------------------------------------------------------------------------------ sample
def _parts(items, who):
    out = {}
    for it in items:
        n = it['name']
        if not n.startswith(who + ' ') or it.get('mask') is None or it.get('box') is None:
            continue
        part = n[len(who) + 1:]
        x0, y0 = it['box'][0], it['box'][1]
        m = np.asarray(it['mask'])
        if m.ndim == 3:
            m = m[..., -1]
        ys, xs = np.nonzero(m > 0)
        if not len(xs):
            continue
        if part in out and len(out[part]['xs']) >= len(xs):
            continue                    # a part drawn twice (a layer split by a cover): keep the larger
        out[part] = dict(box=it['box'], xs=xs + x0, ys=ys + y0, mask=m > 0, px=np.asarray(it['px']))
    return out


def hand_end(xs, ys, bc, fw, fh):
    """The hand end of an arm's pixels: the pixel furthest from the body's centre bc; but an arm cut by the frame's
    edge (a close-up: the shoulder off the picture) has its root at that edge, so its hand end is the pixel furthest
    from where it leaves the frame (chat 25: in Patriots 5's shot 3 close-up the old rule measured the frame's edge,
    so the Patriot's fists on the bars, and any move of them, were never seen)."""
    edge = (xs <= 0) | (ys <= 0) | (xs >= fw - 1) | (ys >= fh - 1)
    if edge.sum() >= 3:
        rx, ry = xs[edge].mean(), ys[edge].mean()
    else:
        rx, ry = bc
    i = int(np.argmax((xs - rx) ** 2 + (ys - ry) ** 2))
    return (float(xs[i]), float(ys[i]))


def track(film, who, t0, t1, fps=6):
    import cover
    rows = []
    n = max(2, int(round((t1 - t0) * fps)) + 1)
    for t in np.linspace(t0, t1, n):
        items, _fr, _bl = cover.record(film, float(t))
        p = _parts(items, who)
        if 'head' not in p:
            rows.append(None)
            continue
        h = p['head']
        hh = h['box'][3] - h['box'][1]
        r = dict(t=float(t), hh=hh, head=(h['xs'].mean(), h['ys'].mean()))
        body = p.get('body')
        bc = (body['xs'].mean(), body['ys'].mean()) if body else r['head']
        fh, fw = _fr.shape[:2]
        for arm in ('armL', 'armR'):
            if arm in p:
                a = p[arm]
                r[arm] = hand_end(a['xs'], a['ys'], bc, fw, fh)
        from PIL import Image
        # the face's drawing, not its outline: the head layer's own pixels (eyes, brows, mouth) at a fixed size
        px = h['px'][..., :3].mean(axis=2) * h['mask']
        face = Image.fromarray(px.astype(np.uint8))
        r['face'] = np.asarray(face.convert('L').resize((32, 32))).astype(np.float32) / 255
        rows.append(r)
    return rows


# ------------------------------------------------------------------------------------------------ measure
def energy(rows, fps=6):
    rows = [r for r in rows if r]
    if len(rows) < 3:
        return None
    hh = float(np.median([r['hh'] for r in rows])) or 1.0
    span = rows[-1]['t'] - rows[0]['t'] or 1.0
    step = max(1, int(round(fps / 3)))         # samples in a third of a second
    beats, travel, moving = 0, 0.0, False
    for i in range(step, len(rows)):
        a, b = rows[i - step], rows[i]
        d = 0.0
        for arm in ('armL', 'armR'):
            if arm in a and arm in b:
                d = max(d, np.hypot(b[arm][0] - a[arm][0], b[arm][1] - a[arm][1]) / hh)
        if d > BEAT_HH and not moving:
            beats += 1
        moving = d > BEAT_HH
    for i in range(1, len(rows)):
        a, b = rows[i - 1], rows[i]
        for arm in ('armL', 'armR'):
            if arm in a and arm in b:
                travel += np.hypot(b[arm][0] - a[arm][0], b[arm][1] - a[arm][1]) / hh
    head = sum(np.hypot(rows[i]['head'][0] - rows[i - 1]['head'][0], rows[i]['head'][1] - rows[i - 1]['head'][1])
               for i in range(1, len(rows))) / hh
    faces, changing = 0, False
    for i in range(step, len(rows)):
        d = float(np.abs(rows[i]['face'] - rows[i - step]['face']).mean())
        if d > FACE_D and not changing:
            faces += 1
        changing = d > FACE_D
    return dict(beats=beats / span, travel=travel / span, head=head / span, face=faces / span, span=span)


# ------------------------------------------------------------------------------------------------ rows
def _shot(film, shot):
    for r in film.SHOTS:
        if str(r[0]) == str(shot):
            return float(r[1]), float(r[2])
    raise KeyError(f'no shot {shot} in {film.__name__}.SHOTS')


def row_fault(film, shot, who, kind, t0=None, t1=None):
    """'PASS ...', 'FAULT ...' or 'COULD NOT TEST ...' for one acting row."""
    a, b = _shot(film, shot)
    lo = a + (t0 if t0 is not None else 0.15)
    hi = a + (t1 if t1 is not None else b - a - 0.15)
    e = energy(track(film, who, lo, hi))
    tag = f'shot {shot} {who} ({kind}, {lo - a:.1f}-{hi - a:.1f} s)'
    if e is None:
        return f'COULD NOT TEST {tag}: {who} not recorded (drawn outside the people kit?)'
    nums = ', '.join(f'{k} {v:.2f}/s' for k, v in e.items() if k != 'span')
    low = [k for k, v in FLOOR[kind].items() if e[k] < v]
    if low:
        return (f'FAULT {tag}: weak acting: ' + ', '.join(f'{k} {e[k]:.2f}/s under {FLOOR[kind][k]}' for k in low)
                + f' (all: {nums}). Sam, 29 Nov: "weak acting"; the good example is Patriots 3\'s "Jesus Christ, '
                  'lads" (a big new arm pose about twice a second, eyes darting)')
    return f'PASS {tag}: {nums}'


def faults(film):
    return [row_fault(film, *r) for r in getattr(film, 'ACT_ROWS', [])]


STAMPS = os.path.join(os.path.dirname(HERE), 'notes', 'passes')


def _stamp_path(name):
    return os.path.join(STAMPS, f'{name.replace("_", "-")}-acting.json')


def write_stamp(name, lines):
    import film_engine
    os.makedirs(STAMPS, exist_ok=True)
    import json
    with open(_stamp_path(name), 'w') as fh:
        json.dump({'code': film_engine.code_hash(), 'lines': lines}, fh)


def gate(name):
    """The animatic's stop (Sam was told, 29 Nov: weak acting stops an animatic): None when the last full actcheck
    ran on this code and every row PASSED; else why not. A film with no ACT_ROWS is not stopped (no acting list);
    COULD NOT TEST is a stop."""
    film = importlib.import_module(name)
    if not getattr(film, 'ACT_ROWS', None):
        return None
    import json
    import film_engine
    p = _stamp_path(name)
    if not os.path.exists(p):
        return f'the acting check has not run: python3 source/actcheck.py {name} (about 10 min)'
    st = json.load(open(p))
    if st.get('code') != film_engine.code_hash():
        return f'the acting check ran on older code: python3 source/actcheck.py {name} (about 10 min)'
    bad = [x for x in st.get('lines', []) if not x.startswith('PASS')]
    return ('weak acting (actcheck): ' + ' | '.join(b[:160] for b in bad)) if bad else None


def main(argv):
    film = importlib.import_module(argv[0])
    if len(argv) >= 3:
        print(row_fault(film, argv[1], argv[2], argv[3] if len(argv) > 3 else 'talk'))
        return 0
    out = faults(film)
    if not out:
        print(f'COULD NOT TEST: {argv[0]} has no ACT_ROWS (one per acting-list row: shot, who, talk|react)')
        return 1
    write_stamp(argv[0], out)
    print('\n'.join(out))
    return 1 if any(not o.startswith('PASS') for o in out) else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
