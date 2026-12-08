#!/usr/bin/env python3
"""MAP  monitor: the movement monitor (Sam's Y and Y, 7 Dec: a permanent way for Claude to SEE a complicated shot's
movement before Sam does; "This tool must be applicable to any conceivable situation"; it runs by itself on every
complicated shot, the one exception to "checks are advised". Design: notes/proposals/movement-monitor.md).

It knows no film. It reads the engine's own record of every frame (seeing.frames: each drawn thing as its own
layer, at its depth, its full outline even where covered, in drawing order) and the film's plain list of what should
happen (FILM_monitor.monitor_beats, optional). From that it writes three pictures and a list of faults.

  record ........ facts(case): per frame, per drawn thing: owner, part (body, head, arm), kind, depth, painted px,
                  seen px, middle, the hand's point (an arm's end furthest from its body), what covers it
  pictures ...... colour (each thing its own flat colour: seeing.whereis_image), glow (any hidden part of a person
                  glows cyan; a part covered by something FURTHER away glows red: drawn in the wrong order), paths
                  (faint in-betweens, every head's and hand's path through the span)
  checks ........ GENERAL, every shot, no setup:
                    order    something nearer drawn under something further away (an arm through a shelf)
                    pops     a thing or a part vanishes or appears mid-frame, no cut, away from the edge
                    speed    a head, hand or body faster than its kind can move (metres a second, from its depth)
                    lean     a person's head too far ahead of their hips (degrees), unless the beat allows it
                    blind    a beat names something the record cannot see on its own (drawn inside something
                             else): the monitor says it cannot check it, never passes it
                  BEATS, from the film's list (each a plain dict; see BEAT_WORDS):
                    takes / puts   where the hand closes, the scene there visibly changes at PHONE size and
                                   stays changed; how much of the change his own body hides
                    touches        the hand's outline meets the thing's outline, without passing through it
                    appears / vanishes / moves   the named thing does so, visibly, at phone size
  time .......... before every run one plain line says how long it will take (from notes/monitor/timings.tsv, every
                  earlier run; a film with no record gets 2 sample frames timed first); after, the real time
  auto .......... after every clip and animatic: by itself ONLY on beats marked new=True not yet passed (Sam, 8 Dec);
                  everything else on Sam's ask (MONITOR=1)
  report ........ out/report.txt, out/sheet-*.jpg (overview), out/fault-NN.jpg (each fault: before, after, glow,
                  cropped at 2x); every line "T s  CHECK  what", plain words

    python3 source/monitor.py FILM T0 T1 [--out DIR] [--fresh] [--src OLD_SOURCE_COPY]   render (cached), check, draw
    python3 source/monitor.py again CASE_DIR                        check and draw an existing render again

A film adds beats in source/FILM_monitor.py (new=True: a new or ambitious move, built for the first time):
    def monitor_beats(t0, t1): return [dict(t=45.2, who='robber', does='takes', hand='R', what='a drink', new=True)]
"""
import glob
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import seeing  # noqa: E402

W, H = seeing.W, seeing.H              # the record's size: half the film's 1080 x 1920
LENS = 1500.0 / 2                      # px per metre at 1 m depth, at the record's half size (cover.LENS)
PHONE = 0.5                            # phone size against the record: a 1080 film seen about 270 wide
MIN_PX = 40                            # px at record size: less is outline noise
SPEED = {'head': 3.0, 'body': 3.5, 'hand': 7.0}     # m/s: a person at a frantic pace stays under these
LEAN_UP = 20.0                         # degrees of head ahead of hips while the hands work above the hips: a reach
#                                        at chest or eye height needs no bend (Sam, 7 Dec: the robber's 18-26 at eye-level
#                                        shelves was "leaning far too forward with his head"); the film's own plan
#                                        never excuses it (the plan was the fault; he measured 22-23); 20, not 15:
#                                        GTA's cop aiming over his car at 18 was passed by Sam
LEAN_LOW = 50.0                        # with a hand below the hips (reaching low), a bend from the hips
PERSON_DEPTH = 0.25                    # m: one person's arm and another's body closer than this are side by side
CHANGE = 32                            # 0-255: a colour step the eye sees at phone size
SEEN_SHARE = 0.5                       # of a change, at least this share must be clear of the body in front of it
BEAT_WORDS = ('takes', 'puts', 'touches', 'appears', 'vanishes', 'moves')
SURFACE = ('room', 'floor', 'ceiling', 'wall', 'tiles', 'ground', 'road', 'sky', 'sea', 'grass', 'pavement', 'rug',
           'mat', 'carpet', 'backdrop', 'street')   # span every distance: never 'in front of' anyone
AIRY = ('effect', 'smoke', 'fire', 'flame', 'light', 'glow', 'spark', 'dust', 'steam', 'shadow', 'beam', 'mist',
        'cloud', 'haze', 'flash', 'splash')     # see-through or weightless: nothing is 'behind' them wrongly
GLOW = (0, 230, 255)
WRONG = (255, 40, 40)


# ---------------------------------------------------------------------------------------------- record
def _part(name):
    n = name.lower()
    for p in ('head', 'arm', 'body', 'leg'):
        if p in n:
            return p
    return 'thing'


def _load(case, i):
    ids, painted, meta = seeing.load_layers(os.path.join(case, 'layers', f'{i:03d}.npz'))
    return ids, painted, meta


def _hand(arm_mask, body_mask):
    """The arm's end furthest from the middle of its body: where the hand is, whatever the view."""
    ys, xs = np.nonzero(arm_mask)
    if not len(xs):
        return None
    by, bx = np.nonzero(body_mask)
    cx, cy = (bx.mean(), by.mean()) if len(bx) else (xs.mean(), ys.mean())
    k = int(np.argmax((xs - cx) ** 2 + (ys - cy) ** 2))
    return float(xs[k]), float(ys[k])


def facts(case):
    """Per frame, per drawn thing: what the engine itself drew. Cached as case/facts.json."""
    path = os.path.join(case, 'facts.json')
    meta, fr = seeing.case_frames(case)
    if os.path.exists(path) and os.path.getmtime(path) >= os.path.getmtime(os.path.join(case, 'meta.json')):
        return meta, json.load(open(path))
    out = []
    for i in range(len(fr)):
        ids, painted, lm = _load(case, i)
        bodies = {L['owner']: painted[k] for k, L in enumerate(lm) if _part(L['name']) == 'body'}
        rows = []
        for k, L in enumerate(lm):
            m = painted[k]
            seen = ids == k
            ys, xs = np.nonzero(m)
            if not len(xs):
                continue
            r = dict(k=k, name=L['name'], owner=L['owner'], kind=L.get('kind', ''), depth=L.get('depth'),
                     part=_part(L['name']), person=seeing._is_person(L), painted=int(m.sum()), seen=int(seen.sum()),
                     mid=[float(xs.mean()), float(ys.mean())], box=[int(xs.min()), int(ys.min()), int(xs.max()),
                                                                   int(ys.max())])
            if r['person']:
                cov = {}
                hid = m & ~seen
                if hid.any():
                    for j in np.unique(ids[hid]):
                        if j >= 0 and j != k:
                            cov[str(int(j))] = int((ids[hid] == j).sum())
                r['covered'] = cov
                over = {}                        # what this part is drawn OVER (painted under where it shows)
                if seen.any():
                    for j in range(len(lm)):
                        if j != k and lm[j]['owner'] != L['owner']:
                            n = int((seen & painted[j]).sum())
                            if n >= MIN_PX:
                                over[str(j)] = n
                r['over'] = over
                if r['part'] == 'arm':
                    r['hand'] = _hand(m, bodies.get(L['owner'], m))
                if r['part'] == 'body':
                    h = r['box'][3] - r['box'][1]
                    band = m[r['box'][1] + int(0.45 * h): r['box'][1] + int(0.6 * h) + 1]
                    bx = np.nonzero(band.any(0))[0]
                    r['hips'] = [float(bx.mean()) if len(bx) else r['mid'][0], r['box'][1] + 0.52 * h]
            rows.append(r)
        unowned = int((ids < 0).sum())
        out.append(dict(t=meta['times'][i], things=rows, unowned=unowned))
    json.dump(out, open(path, 'w'))
    return meta, out


# ---------------------------------------------------------------------------------------------- checks
def _cut(fr, i):
    """A cut: the picture changes a lot on average, or almost everywhere (two shots in the same colours)."""
    if i == 0:
        return False
    a = np.asarray(Image.open(fr[i - 1]).convert('L'), np.float32)
    b = np.asarray(Image.open(fr[i]).convert('L'), np.float32)
    d = np.abs(a - b)
    return d.mean() > seeing.CUT or (d > 20).mean() > 0.6


def _edge(box, pad=4):
    return box[0] < pad or box[1] < pad or box[2] > W - pad or box[3] > H - pad


def _surface(r):
    n = (r['kind'] + ' ' + r['name']).lower()
    b = r['box']
    return any(w in n for w in SURFACE + AIRY) or r['painted'] > 0.2 * W * H or \
        (b[2] - b[0]) * (b[3] - b[1]) > 0.5 * W * H          # spans most of the picture: a room, a backdrop


def _tol(o):
    """How far apart two distances must be to mean front and behind: a thing's depth is its middle, so anything
    with size (a car someone sits in, a counter someone stands at) allows half its own width in metres."""
    if o['person']:
        return PERSON_DEPTH
    return max(0.05, 0.5 * (o['box'][2] - o['box'][0]) * o['depth'] / LENS)


def check_order(F):
    """A person's part covered by something further from the lens than it is: drawn in the wrong order."""
    out, last = [], {}
    for f in F:
        by = {r['k']: r for r in f['things']}
        names = [r['name'] for r in f['things']]
        twice = {n for n in names if names.count(n) > 1}   # one name, several things: who is who is unknown
        for r in f['things']:
            if r['depth'] is None or r['name'] in twice or r['kind'] == 'item':
                continue
            for key in ('covered', 'over'):            # a film's own sorted list draws in depth order by itself:
                r[key] = {j: px for j, px in r.get(key, {}).items()     # only names or keys could disagree there
                          if not (r['kind'] == 'item' and by.get(int(j), {}).get('kind') == 'item')
                          and by.get(int(j), {}).get('name') not in twice}
            for j, px in r['covered'].items():
                o = by.get(int(j))
                if o and not _surface(o) and o['kind'] != 'item' and o['depth'] is not None and o['depth'] > r['depth'] + _tol(o) and px >= MIN_PX \
                        and o['owner'] != r['owner']:
                    key = (r['name'], o['name'])
                    if last.get(key, -9) < f['t'] - 0.5:
                        out.append((f['t'], 'order', f"{r['name']} is hidden behind {o['name']}, which is further "
                                    f"away ({o['depth']:.2f} m against {r['depth']:.2f} m; {px} dots)",
                                    dict(who=r['name'])))
                    last[key] = f['t']
            for j, px in r.get('over', {}).items():      # the other way: drawn over something nearer
                o = by.get(int(j))
                if o and not _surface(o) and o['kind'] != 'item' and o['depth'] is not None and r['depth'] > o['depth'] + _tol(o) + (0.4 if not o['person'] else 0):
                    key = (o['name'], r['name'], 'over')
                    if last.get(key, -9) < f['t'] - 0.5:
                        out.append((f['t'], 'order', f"{r['name']} shows in front of {o['name']}, which is nearer "
                                    f"({o['depth']:.2f} m against {r['depth']:.2f} m; {px} dots): it goes through it",
                                    dict(who=r['name'])))
                    last[key] = f['t']
    return out


def _pop_seen(fr, i, fa, fb, name):
    """Does the picture itself change where the thing came or went, at phone size? (A sleeve flipping behind a
    sleeve of the same colour is invisible: no fault.)"""
    case = os.path.dirname(os.path.dirname(fr[i]))
    ia, _, la = _load(case, i - 1)
    ib, _, lb = _load(case, i)
    ka = [k for k, L in enumerate(la) if L['name'] == name]
    kb = [k for k, L in enumerate(lb) if L['name'] == name]
    region = np.isin(ia, ka) ^ np.isin(ib, kb)
    a, b = _phone(Image.open(fr[i - 1])), _phone(Image.open(fr[i]))
    reg = np.asarray(Image.fromarray((region * 255).astype('uint8')).resize(a.shape[1::-1], Image.BOX)) > 127
    changed = reg & (np.abs(a - b).max(-1) > CHANGE)
    if reg.sum() and changed.sum() < 0.4 * reg.sum():
        return False                  # it still looks the same there: the record lost it, the picture did not
    return int(changed.sum()) >= 12


def _same(ra, rb):
    """One thing in two frames, or two things sharing a name? Its distance cannot change by a quarter in a step."""
    da, db = ra.get('depth'), rb.get('depth')
    return da is None or db is None or abs(da - db) <= 0.25 * max(da, db)


def check_pops(F, fr):
    out = []
    for i in range(1, len(F)):
        if _cut(fr, i):
            continue
        a = {r['name']: r for r in F[i - 1]['things']}
        b = {r['name']: r for r in F[i]['things']}
        for n in set(a) | set(b):
            ra, rb = a.get(n), b.get(n)
            if ra and rb and not _same(ra, rb):
                continue                           # two different things that share a name (a crowd's 'walker')
            sa, sb = (ra['painted'] if ra else 0), (rb['painted'] if rb else 0)   # drawn or not: being covered by
            #                                        someone walking in front is no pop
            big = max(sa, sb)
            if big < 150 or min(sa, sb) > 0.25 * big:
                continue
            r = ra if sa > sb else rb
            case = os.path.dirname(os.path.dirname(fr[i]))
            pad = 4 if _still(fr, i, case) else int(0.15 * W)   # a moving camera carries things out in a step
            if _edge(r['box'], pad) or not _pop_seen(fr, i, F[i - 1], F[i], n):
                continue
            if r['person'] or r['part'] != 'thing':
                word = 'vanishes' if sa > sb else 'appears'
                out.append((F[i]['t'], 'pops', f"{n} {word} between two frames ({sa} to {sb} dots drawn), "
                            "not at the edge and with no cut", dict(who=n)))
    return out


def _points(f):
    """Each person's head, hips and hands this frame: {owner: {head: (x, y, depth), ...}}."""
    P = {}
    bodies = [r['owner'] for r in f['things'] if r['person'] and r['part'] == 'body']
    for r in f['things']:
        if not r['person'] or r['depth'] is None or r['kind'] == 'item' or bodies.count(r['owner']) > 1:
            continue                                  # (several people under one name: whose hand is whose is unknown)
        d = P.setdefault(r['owner'], {})
        if r['part'] == 'head':
            d['head'] = (*r['mid'], r['depth'])
        elif r['part'] == 'body':
            d['body'] = (*r['mid'], r['depth'])
            d['hips'] = (*r['hips'], r['depth'])
        elif r['part'] == 'arm' and r.get('hand'):
            side = 'R' if r['name'].rstrip().endswith('R') else 'L'
            d['hand' + side] = (*r['hand'], r['depth'])
    return P


def _still(fr, i, case):
    """Is the camera still between frames i-1 and i? (Scenery, not people, barely changes.)"""
    a = np.asarray(Image.open(fr[i - 1]).convert('L'), np.float32)
    b = np.asarray(Image.open(fr[i]).convert('L'), np.float32)
    ppl = _person_mask(case, i - 1, None) | _person_mask(case, i, None)
    d = np.abs(a - b)[~ppl]
    return d.size == 0 or d.mean() < 4.0


def check_speed(F, fr, fps):
    """Heads and hands are judged against their own body (a moving camera or a ride moves the whole person: that
    is no fault); a whole body only while the camera is still."""
    out, last = [], {}
    case = os.path.dirname(os.path.dirname(fr[0]))
    for i in range(1, len(F)):
        if _cut(fr, i):
            continue
        a, b = _points(F[i - 1]), _points(F[i])
        still = None
        for who in set(a) & set(b):
            if 'body' not in a[who] or 'body' not in b[who]:
                continue
            (bx0, by0, bd0), (bx1, by1, bd1) = a[who]['body'], b[who]['body']
            if abs(bd0 - bd1) > 0.25 * max(bd0, bd1):
                continue                           # a different person under the same name
            for p in set(a[who]) & set(b[who]):
                if p == 'hips':
                    continue
                (x0, y0, d0), (x1, y1, d1) = a[who][p], b[who][p]
                if p == 'body':
                    if still is None:
                        still = _still(fr, i, case)
                    if not still:
                        continue
                    dx, dy = x1 - x0, y1 - y0
                else:
                    dx, dy = (x1 - bx1) - (x0 - bx0), (y1 - by1) - (y0 - by0)
                v = math.hypot(dx, dy) * ((d0 + d1) / 2) / LENS * fps
                kind = 'hand' if p.startswith('hand') else p
                if v > SPEED[kind] and last.get((who, p), -9) < F[i]['t'] - 0.3:
                    last[(who, p)] = F[i]['t']
                    out.append((F[i]['t'], 'speed', f"{who}'s {_say(p)} moves {v:.1f} m a second "
                                f"{'' if p == 'body' else 'against the body '}in one step ({SPEED[kind]:.0f} at most "
                                f"for a {kind}): a jump, not a move", dict(who=who)))
    return out


def _say(p):
    return {'handR': 'right hand', 'handL': 'left hand'}.get(p, p)


def lean_of(P):
    if 'head' not in P or 'hips' not in P:
        return None
    (hx, hy, _), (px, py, _) = P['head'], P['hips']
    if py - hy < 5:
        return None
    return math.degrees(math.atan2(abs(hx - px), py - hy))


def check_lean(F, beats):
    """How far a head may go ahead of the hips is set by where the hands are working, never by the plan: hands above
    the hips need no bend (LEAN_UP); a hand below them allows a bend from the hips (LEAN_LOW)."""
    out, worst = [], {}
    for f in F:
        for who, P in _points(f).items():
            a = lean_of(P)
            if a is None:
                continue
            hy = P['hips'][1]
            low = any(P[h][1] > hy for h in ('handL', 'handR') if h in P)
            ok = LEAN_LOW if low else LEAN_UP
            if a > ok and a - ok > worst.get(who, (0, 0, 0))[1] - worst.get(who, (0, 0, 0))[2]:
                worst[who] = (f['t'], a, ok)
    for who, (t, a, ok) in worst.items():
        out.append((t, 'lean', f"{who}'s head is {a:.0f} degrees ahead of the hips while the hands work "
                    f"{'low' if ok == LEAN_LOW else 'at chest or eye height'} (at most {ok:.0f}): tipping forward, "
                    "not standing on the feet", dict(who=who)))
    return out


def _idx(F, t):
    return min(range(len(F)), key=lambda i: abs(F[i]['t'] - t))


def _phone(img):
    return np.asarray(img.convert('RGB').resize((int(W * PHONE), int(H * PHONE)), Image.BOX), np.int16)


def _person_mask(case, i, F=None):
    ids, painted, lm = _load(case, i)
    m = np.zeros((H, W), bool)
    for k, L in enumerate(lm):
        if seeing._is_person(L):
            m |= ids == k
    return m


def check_beats(case, F, fr, beats):
    out = []
    names = {r['name'].lower() for f in F for r in f['things']}
    for b in beats:
        does, who, t = b.get('does'), b.get('who'), b['t']
        if does not in BEAT_WORDS:
            out.append((t, 'blind', f"the beat '{does}' is not one the monitor can check yet: practise it first",
                        dict(beat=b)))
            continue
        what = (b.get('what') or '').lower()
        if what and does in ('touches', 'appears', 'vanishes', 'moves') and not any(what in n for n in names):
            out.append((t, 'blind', f"'{b['what']}' is not drawn as its own thing (it is painted inside something "
                        "else), so the monitor cannot see it: record it separately first", dict(beat=b)))
            continue
        if does in ('takes', 'puts'):
            out += _check_take(case, F, fr, b)
        elif does == 'touches':
            out += _check_touch(case, F, b)
        else:
            out += _check_thing(F, b)
    return out


def _check_take(case, F, fr, b):
    """Where the hand closes, the scene (not the people) visibly changes at phone size, and stays changed."""
    if b.get('hand') == 'any':                     # the plan does not say which hand: either may show it
        tries = [dict(b, hand=h) for h in ('R', 'L')]
        rs = [_check_take(case, F, fr, c) for c in tries]
        k = max(range(2), key=lambda j: (not rs[j], not any(r[1] == 'blind' for r in rs[j]),
                                         (tries[j].get('_seen') or {}).get('clear', -1)))
        if '_seen' in tries[k]:
            b['_seen'] = tries[k]['_seen']
        if all(c.get('_off') for c in tries):
            b['_off'] = True
        return rs[k]
    i = _idx(F, b['t'])
    P = _points(F[i]).get(b['who'], {})
    hp = P.get('hand' + b.get('hand', 'R'))
    i0, i1 = _idx(F, b['t'] - 0.12), _idx(F, b['t'] + b.get('after', 0.6))
    r = int(b.get('reach_px', 34))
    if hp is not None:
        x, y = int(hp[0]), int(hp[1])
        box = (max(0, x - r), max(0, y - r), min(W, x + r), min(H, y + r))
    else:                                         # the hand is hidden (seen from behind): judge all round the person,
        rs = [q for q in F[i]['things'] if q['owner'] == b['who']]      # where a viewer would see the thing change
        if not rs:                                # another camera at this moment: nothing for a viewer to see
            b['_off'] = True
            return []
        box = (max(0, min(q['box'][0] for q in rs) - r), max(0, min(q['box'][1] for q in rs) - r),
               min(W, max(q['box'][2] for q in rs) + r), min(H, max(q['box'][3] for q in rs) + r))
    A, B = Image.open(fr[i0]), Image.open(fr[i1])
    pa, pb = _person_mask(case, i0, F), _person_mask(case, i1, F)
    s = PHONE
    pbx = (int(box[0] * s), int(box[1] * s), max(int(box[2] * s), int(box[0] * s) + 1),
           max(int(box[3] * s), int(box[1] * s) + 1))
    a, bb = _phone(A), _phone(B)
    ppl = np.asarray(Image.fromarray(((pa | pb) * 255).astype('uint8')).resize(a.shape[1::-1], Image.BOX)) > 0
    diff = np.abs(a - bb).max(-1) > CHANGE
    win = np.zeros(diff.shape, bool)
    win[pbx[1]:pbx[3], pbx[0]:pbx[2]] = True
    clear = int((diff & win & ~ppl).sum())
    behind = int((win & ppl).sum())
    need = int(b.get('min_phone_px', 12))
    share = clear / max(1, clear + int((win & ppl & (np.abs(a - bb).max(-1) <= CHANGE)).sum() * 0))
    rows = []
    word = 'takes' if b['does'] == 'takes' else 'puts down'
    if clear < need:
        rows.append((b['t'], b['does'], f"{b['who']} {word} {b.get('what', 'something')}, but at phone size the "
                     f"place it {'came from' if b['does'] == 'takes' else 'went'} hardly changes ({clear} dots clear "
                     f"of anyone, {need} needed; {behind} dots of that spot are hidden by people)",
                     dict(beat=b, box=box, i0=i0, i1=i1)))
    b['_seen'] = dict(clear=clear, behind=behind, share=share)
    return rows


def _check_touch(case, F, b):
    i = _idx(F, b['t'])
    ids, painted, lm = _load(case, i)
    hand = [k for k, L in enumerate(lm) if L['owner'] == b['who'] and 'arm' in L['name']
            and L['name'].rstrip().endswith(b.get('hand', 'R'))]
    thing = [k for k, L in enumerate(lm) if (b.get('what') or '').lower() in L['name'].lower()]
    if not hand or not thing:
        return [(b['t'], 'blind', f"cannot find {b['who']}'s hand or {b.get('what')} drawn at this moment",
                 dict(beat=b))]
    hm = np.any([painted[k] for k in hand], 0)
    tm = np.any([painted[k] for k in thing], 0)
    grow = np.asarray(Image.fromarray((tm * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5))) > 0
    if not (hm & grow).any():
        return [(b['t'], 'touches', f"{b['who']}'s hand does not reach {b['what']} (a gap between them)",
                 dict(beat=b))]
    through = (hm & tm & np.isin(ids, thing)).sum()
    if through > 4 * MIN_PX:
        return [(b['t'], 'touches', f"{b['who']}'s hand goes INTO {b['what']} ({through} dots of hand hidden "
                 "inside it), not onto it", dict(beat=b))]
    return []


def _check_thing(F, b):
    what = b['what'].lower()
    i0, i1 = _idx(F, b['t'] - 0.15), _idx(F, b['t'] + 0.3)

    def seen(i):
        return sum(r['seen'] for r in F[i]['things'] if what in r['name'].lower())

    def mid(i):
        rs = [r for r in F[i]['things'] if what in r['name'].lower()]
        return rs[0]['mid'] if rs else None
    a, z = seen(i0), seen(i1)
    min_px = MIN_PX / PHONE ** 2 * 0.25
    if b['does'] == 'appears' and z < min_px:
        return [(b['t'], 'appears', f"{b['what']} should appear but shows {z} dots", dict(beat=b))]
    if b['does'] == 'vanishes' and z > 0.3 * max(a, 1):
        return [(b['t'], 'vanishes', f"{b['what']} should go but still shows {z} of {a} dots", dict(beat=b))]
    if b['does'] == 'moves':
        m0, m1 = mid(i0), mid(i1)
        if m0 and m1 and math.hypot(m1[0] - m0[0], m1[1] - m0[1]) * PHONE < 2:
            return [(b['t'], 'moves', f"{b['what']} should move but hardly does at phone size", dict(beat=b))]
    return []


# ---------------------------------------------------------------------------------------------- pictures
def glow_image(frame_png, layers_npz):
    """Every hidden part of every person glows cyan; a part hidden behind something FURTHER away glows red."""
    ids, painted, lm = seeing.load_layers(layers_npz)
    f = np.asarray(Image.open(frame_png).convert('RGB'), np.float32)
    depth = np.array([L.get('depth') if L.get('depth') is not None else 99.0 for L in lm] + [99.0])
    out = f.copy()
    for k, L in enumerate(lm):
        if not seeing._is_person(L):
            continue
        hid = painted[k] & (ids != k)
        if not hid.any():
            continue
        cover = ids[hid]
        wrong = np.zeros_like(hid)
        wrong[hid] = (cover >= 0) & (depth[cover] > depth[k] + 0.05) & \
            np.array([lm[j]['owner'] != L['owner'] if j >= 0 else False for j in cover])
        ok = hid & ~wrong
        out[ok] = out[ok] * 0.5 + np.array(GLOW) * 0.5
        out[wrong] = out[wrong] * 0.3 + np.array(WRONG) * 0.7
        edge = painted[k] & ~(np.asarray(Image.fromarray((painted[k] * 255).astype('uint8'))
                                         .filter(ImageFilter.MinFilter(3))) > 0)
        out[edge & hid] = np.array(GLOW)
    return Image.fromarray(out.clip(0, 255).astype('uint8'))


def path_image(case, F, fr, i0=0, i1=None, every=3):
    """The span in one picture: the last frame faint, every 3rd frame's people as thin outlines, and the path of
    each head (dots) and hand (line) through the span, one colour per person."""
    i1 = len(F) if i1 is None else i1
    base = np.asarray(Image.open(fr[i1 - 1]).convert('L').convert('RGB'), np.float32) * 0.4 + 140
    im = Image.fromarray(base.astype('uint8'))
    d = ImageDraw.Draw(im)
    cols = {}
    for i in range(i0, i1, every):
        ids, painted, lm = _load(case, i)
        for k, L in enumerate(lm):
            if seeing._is_person(L):
                c = cols.setdefault(L['owner'], seeing._colour(dict(L, name=L['owner'] + ' body')))
                e = painted[k] & ~(np.asarray(Image.fromarray((painted[k] * 255).astype('uint8'))
                                              .filter(ImageFilter.MinFilter(3))) > 0)
                ys, xs = np.nonzero(e)
                fade = 0.35 + 0.65 * (i - i0) / max(1, i1 - i0)
                cc = tuple(int(255 - (255 - v) * fade) for v in c)
                for x, y in zip(xs[::2], ys[::2]):
                    im.putpixel((int(x), int(y)), cc)
    trails = {}
    for i in range(i0, i1):
        for who, P in _points(F[i]).items():
            for p, v in P.items():
                if p in ('head', 'handL', 'handR'):
                    trails.setdefault((who, p), []).append((v[0], v[1]))
    for (who, p), pts in trails.items():
        c = tuple(max(0, v - 60) for v in cols.get(who, (40, 40, 40)))
        if p == 'head':
            for x, y in pts:
                d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=c)
        else:
            d.line(pts, fill=c, width=2)
            d.ellipse((pts[-1][0] - 4, pts[-1][1] - 4, pts[-1][0] + 4, pts[-1][1] + 4), outline=c, width=2)
    for who, c in cols.items():
        pts = trails.get((who, 'head'))
        if pts:
            d.text((pts[0][0] + 6, pts[0][1] - 18), who, fill=(0, 0, 0), font=seeing._font(13))
    return im


def _label(img, s):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, img.width, 20), fill=(255, 255, 255))
    d.text((4, 3), s, fill=(0, 0, 0), font=seeing._font(13))
    return img


def overview(case, F, fr, out, n=4):
    """plain | colour | glow at n moments, and the paths picture of the whole span."""
    picks = [int(round(x)) for x in np.linspace(0, len(fr) - 1, n)]
    cw, ch = W // 2, H // 2
    S = Image.new('RGB', (cw * 3, ch * n + 22 * n), 'white')
    for r, i in enumerate(picks):
        lay = os.path.join(case, 'layers', f'{i:03d}.npz')
        row = [Image.open(fr[i]).convert('RGB'), seeing.whereis_image(fr[i], lay), glow_image(fr[i], lay)]
        for c, (im, s) in enumerate(zip(row, ('as drawn', 'colour: who is what', 'glow: hidden parts'))):
            S.paste(_label(im.resize((cw, ch), Image.LANCZOS), f"{F[i]['t']:.2f} s  {s}"), (c * cw, r * (ch + 22)))
    S.save(os.path.join(out, 'sheet-moments.jpg'), quality=88)
    P = path_image(case, F, fr)
    P.save(os.path.join(out, 'sheet-paths.jpg'), quality=90)
    for who, box in movers(F).items():          # anyone who moves: their paths at 2x
        x0, y0, x1, y1 = box
        sc = max(2, min(4, int(900 / max(x1 - x0, y1 - y0))))
        _label(P.crop(box).resize(((x1 - x0) * sc, (y1 - y0) * sc), Image.LANCZOS), f'{who}: paths, close') \
            .save(os.path.join(out, f'paths-{who.replace(" ", "_")}.jpg'), quality=90)


def movers(F, min_px=12):
    """Each person whose head or hands travel at least min_px through the span: the box round all their frames."""
    tr, boxes = {}, {}
    for f in F:
        for who, P in _points(f).items():
            for p, v in P.items():
                tr.setdefault(who, {}).setdefault(p, []).append(v[:2])
        for r in f['things']:
            if r['person']:
                b = boxes.get(r['owner'], r['box'])
                boxes[r['owner']] = [min(b[0], r['box'][0]), min(b[1], r['box'][1]), max(b[2], r['box'][2]),
                                     max(b[3], r['box'][3])]
    out = {}
    for who, ps in tr.items():
        if any(max(math.hypot(x - v[0][0], y - v[0][1]) for x, y in v) >= min_px for v in ps.values()):
            b = boxes[who]
            out[who] = (max(0, b[0] - 30), max(0, b[1] - 30), min(W, b[2] + 30), min(H, b[3] + 30))
    return out


def fault_picture(case, F, fr, row, out, n):
    t, check, text, info = row
    i = _idx(F, t)
    box = info.get('box')
    if box is None:
        who = info.get('who') or (info.get('beat') or {}).get('who')
        rs = [r for r in F[i]['things'] if who and (r['owner'] == who or r['name'] == who)]
        if rs:
            box = (min(r['box'][0] for r in rs), min(r['box'][1] for r in rs),
                   max(r['box'][2] for r in rs), max(r['box'][3] for r in rs))
        else:
            box = (0, 0, W, H)
    pad = 90                                       # wide enough to show where the thing went, not just the hand
    x0, y0 = max(0, box[0] - pad), max(0, box[1] - pad)
    x1, y1 = min(W, max(box[2] + pad, x0 + 120)), min(H, max(box[3] + pad, y0 + 120))
    i0, i1 = info.get('i0', max(0, i - 2)), info.get('i1', min(len(fr) - 1, i + 2))
    lay = os.path.join(case, 'layers', f'{i:03d}.npz')
    cells = [(Image.open(fr[i0]), f"before {F[i0]['t']:.2f}"), (Image.open(fr[i1]), f"after {F[i1]['t']:.2f}"),
             (glow_image(fr[i], lay), 'glow'), (seeing.whereis_image(fr[i], lay), 'colour')]
    sc = 2 if (x1 - x0) < 300 else 1
    cw, chh = (x1 - x0) * sc, (y1 - y0) * sc
    S = Image.new('RGB', (cw * 4 + 12, chh + 60), 'white')
    for c, (im, s) in enumerate(cells):
        S.paste(_label(im.convert('RGB').crop((x0, y0, x1, y1)).resize((cw, chh), Image.LANCZOS), s),
                (c * (cw + 4), 0))
    d = ImageDraw.Draw(S)
    d.text((4, chh + 6), f"{t:.2f} s  {check}: {text}"[:160], fill=(0, 0, 0), font=seeing._font(13))
    p = os.path.join(out, f'fault-{n:02d}.jpg')
    S.save(p, quality=88)
    return p


# ---------------------------------------------------------------------------------------------- run
def beats_for(film, t0, t1):
    try:
        import importlib
        M = importlib.import_module(film + '_monitor')
    except ImportError:
        return []
    return [b for b in M.monitor_beats(t0, t1) if t0 <= b['t'] < t1]


def analyse(case, beats=None):
    meta, F = facts(case)
    _, fr = seeing.case_frames(case)
    beats = beats_for(meta['film'], meta['t0'], meta['t1']) if beats is None else beats
    rows = check_order(F) + check_pops(F, fr) + check_speed(F, fr, meta['fps']) + check_lean(F, beats) + \
        check_beats(case, F, fr, beats)
    rows.sort(key=lambda r: r[0])
    out = os.path.join(case, 'monitor')
    os.makedirs(out, exist_ok=True)
    for p in glob.glob(os.path.join(out, 'fault-*.jpg')):
        os.remove(p)
    overview(case, F, fr, out)
    lines = [f"Movement monitor: {meta['film']} {meta['t0']:.2f}-{meta['t1']:.2f} s, {len(fr)} frames, "
             f"{len(beats)} beats from the film's list"]
    unowned = max(f['unowned'] for f in F)
    if unowned > 0.02 * W * H:
        lines.append(f"  blind: up to {100 * unowned / (W * H):.0f}% of the picture is drawn by nothing the record "
                     "knows: wrap it (cover.thing) so the monitor can see it")
    untrue = sorted({r['name'] for f in F for r in f['things'] if r['kind'] == 'item' and r['person']})
    if untrue:
        lines.append(f"  blind: {len(untrue)} people come from the film's own drawing list, whose distances are only "
                     "sorting keys, so their order, speed and lean are NOT checked (" + ', '.join(untrue[:6]) +
                     (' ...' if len(untrue) > 6 else '') + "): draw them through the people kit to be checked")
    for n, r in enumerate(rows, 1):
        p = fault_picture(case, F, fr, r, out, n) if n <= 24 else ''
        lines.append(f"  {r[0]:6.2f} s  {r[1]:8s} {r[2]}" + (f"  [{os.path.basename(p)}]" if p else ''))
    off = [b for b in beats if b.get('_off')]
    if off:
        lines.append(f"  off screen (another camera then): {len(off)} planned moment(s): " +
                     ', '.join(f"{b['t']:.2f} {b['who']} {b['does']} {b.get('what', '')}" for b in off[:4]))
    took = [b for b in beats if '_seen' in b]
    if took:
        lines.append(f"  beats seen clearly: {sum(1 for b in took if b['_seen']['clear'] >= b.get('min_phone_px', 12))}"
                     f" of {len(took)} takes and puts")
    if not rows:
        lines.append('  nothing found')
    open(os.path.join(out, 'report.txt'), 'w').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    return rows


# ---- time estimate (Sam, 8 Dec: "an accurate estimate of how long it will take to run on any particular job") ----
TIMINGS = os.path.join(HERE, '..', 'notes', 'monitor', 'timings.tsv')
TIMING_COLS = ('date', 'film', 't0', 't1', 'frames', 'draw_s', 'check_s', 'est_s')
CHECK_PER_FRAME = 0.2                  # s: about 10 s of checking per 50 frames, until a film has its own record


def _timings(path=None):
    """Every earlier run as a dict; a missing or damaged line is skipped, never fatal."""
    rows = []
    try:
        with open(path or TIMINGS) as fh:
            for ln in fh.read().splitlines()[1:]:
                v = ln.split('\t')
                if len(v) >= 7:
                    try:
                        rows.append(dict(film=v[1], t0=float(v[2]), t1=float(v[3]), frames=int(v[4]),
                                         draw=float(v[5]), check=float(v[6])))
                    except ValueError:
                        pass
    except OSError:
        pass
    return rows


def _record_timing(film, t0, t1, frames, draw_s, check_s, est_s, path=None):
    path = path or TIMINGS
    os.makedirs(os.path.dirname(path), exist_ok=True)
    new = not os.path.exists(path)
    with open(path, 'a') as fh:
        if new:
            fh.write('\t'.join(TIMING_COLS) + '\n')
        fh.write('\t'.join([__import__('datetime').date.today().isoformat(), film, f'{t0:.2f}', f'{t1:.2f}',
                            str(frames), f'{draw_s:.1f}', f'{check_s:.1f}',
                            '' if est_s is None else f'{est_s:.0f}']) + '\n')


def estimate(film, t0, t1, rows, drawn=False, sample=None):
    """(seconds, number of earlier runs used, how). Drawing is the film's cost per frame, from earlier runs of the
    same film (those overlapping this span first); checking is the same for every film. `drawn`: the frames
    are already on disk, so only the checking is left. `sample`: seconds per frame measured just now."""
    mine = [r for r in rows if r['film'] == film and r['frames'] > 0 and r['draw'] > 0]
    fps = round(mine[-1]['frames'] / (mine[-1]['t1'] - mine[-1]['t0'])) if mine else 12
    n = max(1, int(round((t1 - t0) * (fps or 12))))
    allr = [r for r in rows if r['frames'] > 0 and r['check'] > 0]
    chk = (sum(r['check'] for r in allr) / sum(r['frames'] for r in allr)) if allr else CHECK_PER_FRAME
    if drawn:
        return n * chk, len(mine), 'cached'
    near = [r for r in mine if r['t0'] < t1 and r['t1'] > t0] or mine
    if near:
        per = sum(r['draw'] for r in near) / sum(r['frames'] for r in near)
        return n * (per + chk), len(near), 'runs'
    if sample:
        return n * (sample + chk), 0, 'sample'
    return None, 0, 'none'


def _sample_cost(film, t0, t1, src=None):
    """Seconds to draw one frame of this film in this span: one warm-up frame (loading the film's code), then one
    timed frame from the middle of the span, both thrown away."""
    import tempfile
    import time
    cwd = os.getcwd()
    try:
        with tempfile.TemporaryDirectory() as d:
            seeing.frames(src or HERE, film, t0, t0 + 0.09, os.path.join(d, 'a'))
            mid = t0 + (t1 - t0) / 2
            a = time.time()
            m = seeing.frames(src or HERE, film, mid, mid + 0.09, os.path.join(d, 'b'))
            return (time.time() - a) / max(1, len(m['times']))
    finally:
        os.chdir(cwd)


def _minutes(s):
    return 'under 1 minute' if s < 60 else f'about {max(1, round(s / 60))} minute' + ('' if round(s / 60) <= 1 else 's')


def _mins_secs(s):
    return f'{s:.0f} seconds' if s < 90 else f'{int(s // 60)} min {int(s % 60):02d} s'


def say_estimate(film, t0, t1, drawn=False, src=None, path=None):
    """Prints the one plain line before a run; returns the estimated seconds (None if it cannot say)."""
    rows = _timings(path)
    sample = None
    sec, k, how = estimate(film, t0, t1, rows, drawn)
    if how == 'none':
        print(f'Movement monitor: no earlier run of {film}; timing 2 sample frames first ...', flush=True)
        try:
            sample = _sample_cost(film, t0, t1, src)
        except Exception as e:      # an estimate must never stop the run
            print(f'Movement monitor: could not time the sample ({type(e).__name__}); running without an estimate',
                  flush=True)
            return None
        sec, k, how = estimate(film, t0, t1, rows, drawn, sample)
    word = _minutes(sec) if sec >= 60 else f'about {max(5, round(sec / 5) * 5)} seconds'
    src_say = {'runs': f'from {k} earlier run{"" if k == 1 else "s"}', 'sample': 'from 2 sample frames: no earlier run yet',
               'cached': 'frames already drawn, checking only'}[how]
    print(f'Movement monitor: {word} for {t0:.1f}-{t1:.1f} s of {film} ({src_say})', flush=True)
    return sec


def run(film, t0, t1, out=None, fresh=False, src=None):
    """src: a copy of source/ at an older commit (a replay of what Sam saw); its own film code gives the beats."""
    import time
    out = os.path.abspath(out or os.path.join(HERE, 'data', 'monitor', film, f'{t0:.2f}-{t1:.2f}'))
    drawn = not fresh and os.path.exists(os.path.join(out, 'meta.json'))
    est = say_estimate(film, t0, t1, drawn, src)
    t_draw = 0.0
    if not drawn:
        cwd = os.getcwd()
        a = time.time()
        seeing.frames(src or HERE, film, t0, t1, out)
        t_draw = time.time() - a
        os.chdir(cwd)
    t_chk = time.time()
    try:
        return _run_check(film, t0, t1, out, src)
    finally:
        t_chk = time.time() - t_chk
        _finish(film, t0, t1, out, drawn, t_draw, t_chk, est)


def _finish(film, t0, t1, out, drawn, t_draw, t_chk, est):
    try:
        with open(os.path.join(out, 'meta.json')) as fh:
            n = len(json.load(fh)['times'])
    except (OSError, ValueError, KeyError):
        return
    total = t_draw + t_chk
    if est:
        d = 100 * (total - est) / est
        print(f'Movement monitor: took {_mins_secs(total)}, estimate was {_mins_secs(est)} ({d:+.0f}%)', flush=True)
    if not drawn:                       # a cached run's drawing time is not the film's: record only real drawing
        _record_timing(film, t0, t1, n, t_draw, t_chk, est)


def _run_check(film, t0, t1, out, src):
    if src:                                      # the beats from the film as it was, this copy's monitor list
        import importlib.util
        sys.path.insert(0, os.path.abspath(src))
        m = importlib.import_module(film)
        sp = importlib.util.spec_from_file_location(film + '_monitor', os.path.join(HERE, film + '_monitor.py'))
        if os.path.exists(sp.origin):
            M = importlib.util.module_from_spec(sp)
            sp.loader.exec_module(M)
            return analyse(out, [b for b in M.monitor_beats(t0, t1) if t0 <= b['t'] < t1])
        del m
    return analyse(out)


def spans(film, dur, pad=0.6, join=1.5):
    """The complicated moments of a whole film: every beat in its list, padded and joined into stretches."""
    bs = sorted(b['t'] for b in beats_for(film, 0.0, dur))
    out = []
    for t in bs:
        a, z = max(0.0, t - pad), min(dur, t + pad)
        if out and a - out[-1][1] < join:
            out[-1][1] = z
        else:
            out.append([a, z])
    return [tuple(x) for x in out]


_DONE = set()
PASSED = os.path.join(os.path.dirname(HERE), 'notes', 'monitor')   # FILM-passed.tsv: new moves that came out clean


def _key(b):
    return f"{b['who']}|{b['does']}|{b.get('what', '')}|{b['t']:.2f}"


def passed(film):
    p = os.path.join(PASSED, f'{film}-passed.tsv')
    return set(open(p).read().split('\n')) - {''} if os.path.exists(p) else set()


def _mark_passed(film, beats, rows):
    """A new move with no fault within 0.6 s for its person is passed: the monitor stops running on it by itself."""
    ok = []
    for b in beats:
        hit = any(abs(r[0] - b['t']) <= 0.6 and (r[3].get('beat') is b or b['who'] in (r[3].get('who') or ''))
                  for r in rows)
        if not hit and not b.get('_off'):
            ok.append(_key(b))
    if ok:
        os.makedirs(PASSED, exist_ok=True)
        with open(os.path.join(PASSED, f'{film}-passed.tsv'), 'a') as fh:
            fh.write('\n'.join(ok) + '\n')
    return ok


def auto(film, span, dur):
    """Called after every clip (span) and animatic (span None) by the film engine and by any film's own clip code
    (humancheck.Writer.finish). Sam, 8 Dec: "I should manually ask for the tool to be used except in the case where
    you are building a new or ambitious movement for the first time". So by itself it watches only the film's beats
    marked new=True that have not yet come out clean (notes/monitor/FILM-passed.tsv); everything else only when Sam
    asks (MONITOR=1 before the render, or `monitor.py FILM T0 T1`). Advice only; Claude opens the pictures first."""
    if not film:
        return
    if span:
        span = (round(span[0], 2), round(span[1], 2))
        if (film, span) in _DONE:                 # the engine and the body check both ask: once is enough
            return
        _DONE.add((film, span))
    asked = os.environ.get('MONITOR') == '1'
    if asked:
        todo = [span] if span else spans(film, dur)
    else:
        done = passed(film)
        fresh = [b for b in beats_for(film, span[0] if span else 0.0, span[1] if span else (dur or 9999.0))
                 if b.get('new') and _key(b) not in done]
        if not fresh:
            print(f'movement monitor: not run here (no new or ambitious move still to pass); Sam can ask for it '
                  '(MONITOR=1)', flush=True)
            return
        todo = []
        for t in sorted(b['t'] for b in fresh):
            a, z = max(0.0, t - 0.6), t + 0.6
            if span:
                a, z = max(a, span[0]), min(z, span[1])
            if todo and a - todo[-1][1] < 1.5:
                todo[-1][1] = z
            else:
                todo.append([a, z])
    for t0, t1 in todo:
        rows = run(film, round(t0, 2), round(t1, 2), fresh=True)
        if not asked:
            inside = [b for b in fresh if t0 <= b['t'] < t1]
            n = len(_mark_passed(film, inside, rows))
            print(f'movement monitor: {n} of {len(inside)} new moves came out clean (they will not be watched by '
                  'themselves again)', flush=True)
        print(f"movement monitor: {len(rows)} to look at in {t0:.2f}-{t1:.2f} s; open "
              f"source/data/monitor/{film}/{t0:.2f}-{t1:.2f}/monitor/ before sending", flush=True)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'again':
        analyse(a[1])
    elif len(a) >= 3:
        out = a[a.index('--out') + 1] if '--out' in a else None
        run(a[0], float(a[1]), float(a[2]), out, '--fresh' in a, a[a.index('--src') + 1] if '--src' in a else None)
    else:
        print(__doc__)
