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
                     face_step(), face_faults() .. the face from the settings the drawing used (views_d.face_settings, recorded by
                     cover): a change is the settings moving FACE_UNIT; saucer eyes (WIDE_MAX) where Sam did not ask
                     for them (the film's FACE_ASKED), and wide eyes then a half-shut droop (Sam's notes 36, 44)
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
        out[part] = dict(box=it['box'], xs=xs + x0, ys=ys + y0, mask=m > 0, px=np.asarray(it['px']),
                         face=it.get('face'))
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
        r['set'] = h.get('face')                # the face's settings as drawn (views_d.face_settings), when recorded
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
    by_set = all(r.get('set') for r in rows)    # chat 27: read from the settings the drawing used, when recorded
    for i in range(step, len(rows)):
        if by_set:
            ch = face_step(rows[i - step]['set'], rows[i]['set']) >= 1.0
        else:                                   # (people drawn outside the people kit: the head's pixels)
            ch = float(np.abs(rows[i]['face'] - rows[i - step]['face']).mean()) > FACE_D
        if ch and not changing:
            faces += 1
        changing = ch
    return dict(beats=beats / span, travel=travel / span, head=head / span, face=faces / span, span=span)


# ------------------------------------------------------------------------------------------------ the face
# Chat 27 (Sam: "I'll trust you with this face check"): a face is scored from the settings the code draws it with,
# not from its pixels. The pixel measure saw a hand pass a face as acting, a real 45-degree head turn as 0.035 and
# eyes behind a mask as almost nothing, and the only faces it passed were saucer-eyed (Sam's notes 36 and 44).
# FACE_UNIT: how far each setting moves to make one face change on its own (a third of a second apart); changes add
# up, so a brow lift with a small turn counts too. The talking mouth's shapes (visemes, 'v:...') are speech, never
# a change; a new mouth shape that is not speech (a gasp, a grin) is one.
FACE_UNIT = dict(head_yaw=30.0, nod=0.3, roll=10.0, tip=20.0, wide=0.25, lid4=0.25, look=0.5, look_v=0.5,
                 brow_up=0.02, frown=0.03, smile=0.4, anger=0.4)
FACE_REST = dict(lid4=0.12)
BLANK_SHOWN = 0.3   # less of the coloured part's height than this showing: a blank white stare (acting learning chat
#                     2's bored and chat 4's exasperated; an eye roll is a moving clip, never a held still)


def iris_shown(f):
    """How much of the coloured part's height shows (0..1) for the settings f, from the eye's own drawing (faces.eye,
    people_parts.gaze: gaze_dy is a share of the eye's half-height, the centre moves 0.85 of it; the coloured part is
    0.95 half-heights round; the opening runs from 1 - lid above the middle to 0.8 x (1 - squint) below). Chat 2's
    rule (lids past half with the eyes up past 2) missed chat 4's exasperated: light lids, eyes up 2.5."""
    wide = max(0.0, min(1.0, _fv(f, 'wide')))
    k = 1 + 0.55 * wide
    lid = _fv(f, 'lid4') * (1 - wide)
    c = 0.85 * min(1.0, _fv(f, 'gaze_dy')) / k             # in the opened eye's half-heights (people_parts.DOWN_MAX)
    r = 0.95 / k
    top, bot = -(1 - lid), 0.8 * (1 - _fv(f, 'squint'))
    return max(0.0, min(c + r, bot) - max(c - r, top)) / (2 * r)
WIDE_MAX = 0.5     # eyes wider than this are saucers: Sam, note 36 (Danny's startle at 1.0: "too cartoony") and note
#                    44 (shot 3 at 0.8: "far too big ... psycho"); 0.35 passed both. Allowed only where Sam asked for
#                    wide eyes (the film's FACE_ASKED: note 25, the Patriot's pop in shot 1)
DROOP = (0.4, 0.7)  # a half-shut lid (neither open nor squeezed shut): after saucer eyes within SWING s it reads as
SWING = 1.5         # "closes them drunkenly 1 second afterwards" (note 44); 0.85 (eyes screwed shut) is a choice


def _fv(f, k):
    v = f.get(k, FACE_REST.get(k, 0.0))
    return float(v) if isinstance(v, (int, float)) else (1.0 if v is True else 0.0)


def face_step(a, b):
    """How far the face moved from settings a to b, in face changes (1.0 = one change)."""
    d = sum(abs(_fv(b, k) - _fv(a, k)) / u for k, u in FACE_UNIT.items())
    ma, mb = str(a.get('mouth', 'rest')), str(b.get('mouth', 'rest'))
    if ma != mb and not (ma.startswith('v:') or mb.startswith('v:')):
        d += 1.0
    return d


def face_faults(rows, asked=()):
    """Faces too strong for this film's look, from the settings: saucer eyes (WIDE_MAX) outside a span Sam asked
    for (asked: (t0, t1) film times), and saucer eyes followed by a half-shut droop within SWING s (note 44)."""
    rows = [r for r in rows if r and r.get('set')]
    out, last_wide = [], None
    for r in rows:
        t, f = r['t'], r['set']
        ok = any(a <= t <= b for a, b in asked)
        if _fv(f, 'wide') > WIDE_MAX:
            last_wide = t
            if not ok:
                out.append(f"{t:.2f}s saucer eyes (wide {_fv(f, 'wide'):.2f}, most {WIDE_MAX}: Sam's notes 36, 44)")
        lid = _fv(f, 'lid4')
        if iris_shown(f) < BLANK_SHOWN and not f.get('blink'):
            out.append(f'{t:.2f}s the coloured part of the eye almost hidden (lid {lid:.2f}, eyes up or down '
                       f'{_fv(f, "gaze_dy"):.1f}, {iris_shown(f):.0%} of it shows): only white, a blank stare '
                       f'(acting learning chats 2 and 4: bored big, exasperated)')
        if last_wide is not None and 0 < t - last_wide <= SWING and DROOP[0] <= lid <= DROOP[1] and not f.get('blink'):
            out.append(f'{t:.2f}s eyes wide then half shut {t - last_wide:.1f} s later (lid {lid:.2f}): "closes them '
                       f'drunkenly" (note 44)')
            last_wide = None
    return out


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
    rows = track(film, who, lo, hi)
    e = energy(rows)
    tag = f'shot {shot} {who} ({kind}, {lo - a:.1f}-{hi - a:.1f} s)'
    if e is None:
        return f'COULD NOT TEST {tag}: {who} not recorded (drawn outside the people kit?)'
    nums = ', '.join(f'{k} {v:.2f}/s' for k, v in e.items() if k != 'span')
    asked = [(t0_, t1_) for s_, w_, t0_, t1_, _why in getattr(film, 'FACE_ASKED', []) if w_ == who]
    strong = face_faults(rows, asked)
    if strong:
        return f'FAULT {tag}: face too strong: ' + '; '.join(strong[:3]) + f' (all: {nums})'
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
