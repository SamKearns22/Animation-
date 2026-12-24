#!/usr/bin/env python3
"""playing: who looks at whom, how one shot joins the next, and what each person's acting says, worked out from a film's plan before anything is drawn (acting and joins job, Sam's Y, 24 Dec).

Why: notes/acting-and-joins-job.md (Sam's notes on 14 films). The most repeated ones were eyes on nobody, poses that jump at a cut, and somebody in the picture doing nothing.

PREVENTED (film_plan calls these; a plan has to say nothing)
  minds(F, who) ........ the eyes' own keys: a speaker looks at whom he speaks to (a breath before he starts), everyone else at whoever speaks, each after his own short wait. A written `A looks:` wins
                         until `A looks: speaker` gives the eyes back.
  over_the_cut(F) ...... what a shot says with no time (`B arms: folded`) is a change already under way when the cut comes and done just after it, for anybody the shot before also showed. It used to be there at once.
TOLD (film_plan faults, in seconds, by line number)
  joins(F) ............. each cut inside one place: a hand or elbow over JUMP m from where it was, somebody standing somewhere else, turned, sat down or empty-handed, gone or there all at once, two people
                         who swapped sides, a camera that hardly changed. `join: later` in the shot: time has passed, nothing is compared.
  acting(F) ............ a line said with no feeling written, a listener in the picture who does nothing through a line, a silent shot in which somebody does nothing, one face held over HELD s, `slight` on a face too small to show it.
                         Stillness is an answer when it is written: `B face: calm from line 2`.
A FILM WITH ITS OWN DRAWING CODE (nothing runs this by itself)
  cuts(rec) ............ the same jump, from the record its animatic keeps beside it: python3 source/playing.py OUT.mp4.look.json. Look before believing it: in older films a big jump may be meant.
"""
import hashlib
import json
import math
import sys

import numpy as np

JUMP = .20                       # m. Patriot Christmas's 33 joins in animatics 1 to 3: 9 to 10 and 10 to 11 (Sam's notes 26 and 28) .59 to .74, 7 to 8 (never named) .62, every other at most .18
MOVED = .35                      # m: standing somewhere else after a cut
SAME = 1.2                       # a cut that changes the size of things by less than this, in one view, reads as a slip and not a cut
HELD = 7.                        # s: one written face, nothing else done
SMALL = 100                      # dots: a face under this shows clear and big only (guides/acting-set.md)
BEFORE, AFTER = .125, .29        # s: a change that goes over a cut
LISTEN = .8                      # s: a line shorter than this asks nothing of a listener
DOES = ('face', 'looks', 'arms', 'hand R', 'hand L', 'nods', 'turns', 'walks', 'runs', 'sits', 'does')
CARRIED = ('face', 'looks', 'arms', 'hand R', 'hand L', 'turns')


# -------------------------------------------------------- prevented
def _wait(who):
    return .12 + .33 * hashlib.md5(who.encode()).digest()[0] / 255.


def spoken_to(F, q):
    """Whom a line is said to: `line 1 A to B:`; or whoever spoke last before it, or speaks next, in the same place; or the only other person there."""
    if q.get('to'):
        return q['to']
    s, i = F.shot(q['start']), F.lines.index(q)
    here = lambda w: any(w in z['people'] for z in F.D['shots'] if F.place(z) is F.place(s) and abs(z['t0'] - s['t0']) < 30)      # noqa: E731
    for other in [*reversed(F.lines[:i]), *F.lines[i + 1:]]:
        if other['who'] != q['who'] and here(other['who']):
            return other['who']
    rest = [w for w in s['people'] if w != q['who']]
    return rest[0] if len(rest) == 1 else 'us'


def minds(F, who):
    out = []
    for q in F.lines:
        to, t = (spoken_to(F, q), q['start'] - .15) if q['who'] == who else (q['who'], q['start'] + _wait(who))
        if not out or out[-1]['to'] != to:
            t0 = max(0., t, out[-1]['t1'] if out else 0.)
            out.append(dict(to=to, t0=t0, t1=t0 + .3))
    return out


def over_the_cut(F):
    S = F.D['shots']
    before = {b['name']: a for a, b in zip(S, S[1:]) if joined(F, a, b)}
    for w, K in F.K.items():
        for ch in CARRIED:
            for i, k in enumerate(K[ch]):
                a = before.get(k['shot'])
                if a is None or k['given'] != (None, None) or w not in a['people'] or F.mark(w, a['t1'] - .05) is None:
                    continue
                name = k['at'][1] if ch.startswith('hand') and k.get('at') and k['at'][0] == 'on' else k['to'] if ch == 'looks' else None
                if name and name not in F.cast and name not in ('us', 'down', 'up', 'left', 'right', 'speaker') and F.thing(a['view'], name) is None:
                    continue                                                                # (the camera before has no such thing to go to)
                was = max([q['t1'] for q in K[ch][:i] if q is not k], default=0.)
                k['t0'], k['t1'] = max(k['t0'] - BEFORE, min(was, k['t0'])), k['t1'] + AFTER


def joined(F, a, b):
    """Two shots that follow on: one place, no time passed."""
    return b['join'] != 'later' and F.place(a) is F.place(b)


# -------------------------------------------------------- told: joins
def pose(G):
    """A flat person's hands and elbows, metres from the middle of the hips, by the side of the PICTURE they are on."""
    o = (np.asarray(G['hipL'][:2]) + np.asarray(G['hipR'][:2])) / 2
    return {n + sd: np.asarray(G[n + sd][:2]) - o for n in ('hand', 'el') for sd in 'LR'}


def _inside(F, s, x, d, t, m=.25):
    """Somebody at x, d well inside the picture of shot s at t."""
    cam = F.level(s['view'])[0]
    x, d = F.seen(s['view'], x, d)
    z, cx, _ = F.camera(s, t)
    return d > .25 and abs(cam.p(x, d, 0.)[0] - cx) * z < 540 - m * cam.ppm(d) * z


def joins(F):
    import blocks_people as P
    out, side = [], dict(L='left', R='right')
    S = F.D['shots']
    for a, b in zip(S, S[1:]):
        if not joined(F, a, b):
            continue
        ta, tb = b['t0'] - 1. / F.FPS + 1e-6, b['t0'] + 1e-6
        A, Z = F.state(ta), F.state(tb)
        pa, pz = ({p['who']: p for p in q['people']} for q in (A, Z))
        say = lambda why: out.append(f'line {b["n"]}: the join {a["name"]} > {b["name"]}: {why}')            # noqa: E731
        for w in sorted({*pa, *pz}):
            ma, mz = F.mark(w, ta), F.mark(w, tb)
            if w not in pz:
                if ma and _inside(F, a, ma['x'], ma['d'], ta) and _inside(F, b, ma['x'], ma['d'], tb):
                    say(f'{w} is gone, though this camera sees where {w} stood (put {w} in people, or let {w} leave first)')
                continue
            if w not in pa:
                if _inside(F, a, mz['x'], mz['d'], ta) and _inside(F, b, mz['x'], mz['d'], tb):
                    say(f'{w} is there all at once, on a spot the camera before saw empty')
                continue
            far = math.hypot(mz['x'] - ma['x'], mz['d'] - ma['d'])
            sat = [bool((F.now(F.K[w]['sits'], t)[0] or {}).get('h')) for t in (ta, tb)]
            held = [sorted(v['kind'] for v in ((F.now(F.K[w]['holds'], t)[0] or {}).get('held') or {}).values()) for t in (ta, tb)]
            if far > MOVED:
                say(f'{w} stands {far:.1f} m from where {w} was')
            if sat[0] != sat[1]:
                say(f'{w} {"sat down" if sat[1] else "got up"} in the cut (give it a time, or `join: later`)')
            if held[0] != held[1]:
                say(f'{w} holds {", ".join(held[0]) or "nothing"} before it and {", ".join(held[1]) or "nothing"} after')
            if pa[w]['view'] != pz[w]['view'] and a['view'] == b['view']:
                say(f'{w} is turned {pa[w]["view"]} before it and {pz[w]["view"]} after')
            elif sat[0] == sat[1] and pa[w]['view'] == pz[w]['view']:
                x, y = (pose(P.laid(w, p['f'], p['view'])) for p in (pa[w], pz[w]))
                n, j = max((float(np.hypot(*(x[q] - y[q]))), q) for q in x)
                if n > JUMP:                                                                # a hand already on its way: only what is more than its own step
                    go = [pose(P.laid(w, f, v)) for f, v, _ in (F.frame(s, w, F.mark(w, t), t) for s, t in ((a, ta - 1. / F.FPS), (b, tb + 1. / F.FPS)))]
                    n -= max(float(np.hypot(*(p[j] - q[j]))) for p, q in ((go[0], x), (y, go[1])))
                if n > JUMP:
                    say(f'{w}\'s {side[j[-1]]} {"hand" if j[:-1] == "hand" else "elbow"} jumps {n * 100:.0f} cm')
        both = [w for w in pa if w in pz]
        for i, w in enumerate(both):
            for v in both[i + 1:]:
                x, y = ((q[w]['X'] - q[v]['X']) * q[w]['m'] for q in (pa, pz))
                if x * y < 0 and min(abs(x), abs(y)) > .25:
                    say(f'{w} and {v} swap sides (keep the camera on one side of them)')
        if a['view'] == b['view'] and set(pa) == set(pz):
            (z0, x0, y0), (z1, x1, y1) = A['cam'], Z['cam']
            r, shift = max(z0 / z1, z1 / z0), math.hypot(x1 - x0, y1 - y0) * min(z0, z1)
            if r < SAME and shift < 200 and (r > 1.02 or shift > 20):
                say(f'the camera hardly changes ({r:.2f} times, {shift:.0f} dots): leave it where it was, or change the size by {SAME - 1:.0%} or more')
    return out


# -------------------------------------------------------- told: acting
def _done(F, w, a, b):
    """What somebody is written to do between a and b (a look counts when it was given a time: the rest of the eyes look after themselves)."""
    return [k for ch in DOES for k in F.K[w][ch] if (a <= k['t0'] <= b or a <= k['t1'] <= b) and (ch != 'looks' or k['given'] != (None, None))]


def acting(F):
    out, sized = [], {}
    S = F.D['shots']

    def seen(w, t):
        s, mk = F.shot(t), F.mark(w, t)
        return w in s['people'] and mk is not None and _inside(F, s, mk['x'], mk['d'], t, 0.)
    for q in F.lines:
        w, a, b = q['who'], q['start'], q['end']
        mid = (a + b) / 2
        if not q['off'] and any(seen(w, t) for t in (a + .1, mid, b - .1)):
            fresh = [k for k in F.K[w]['face'] if F.shot(a)['t0'] - .2 <= k['t1'] <= b]
            if not fresh and not any(abs(v) > .02 for n, v in F.feeling(w, mid).items() if n != 'lids'):
                out.append(f'line {q["no"]}: {w} says it with no feeling written ({w} face: ...; `calm` if that is the joke)')
        if b - a < LISTEN:
            continue
        others = [v for v in F.cast if v != w and seen(v, mid)]
        idle = [v for v in others if not _done(F, v, a - .3, min(b + .8, F.shot(mid)['t1'] - .15))]          # (what the next shot opens on is no answer to this line)
        if idle and (len(others) <= 3 or len(idle) == len(others)):
            out.append(f'line {q["no"]}: {" and ".join(idle)} {"does" if len(idle) == 1 else "do"} nothing while {w} says it')
    for s in S:
        if s['t1'] - s['t0'] >= 1.5 and not any(q['start'] < s['t1'] and q['end'] > s['t0'] for q in F.lines):
            idle = [w for w in s['people'] if seen(w, (s['t0'] + s['t1']) / 2) and not _done(F, w, s['t0'] - .2, s['t1'])]
            if idle and (len(s['people']) <= 3 or len(idle) == len(s['people'])):
                out.append(f'line {s["n"]}: shot {s["name"]} has no words, and {" and ".join(idle)} {"does" if len(idle) == 1 else "do"} nothing in it')
    for w in F.cast:
        t, since = 0., None
        while t < F.dur:
            if not seen(w, t) or _done(F, w, t - .25, t + .25):
                since = None
            else:
                since = t if since is None else since
                if t - since > HELD:
                    out.append(f'shot {F.shot(t)["name"]}, {since:.1f} s on: {w} keeps one face and one pose for over {HELD:.0f} s')
                    break
            t += .25
        for k in F.K[w]['face']:
            if not k['what'].endswith('slight'):
                continue
            t = min(k['t1'] + .1, F.dur - .01)
            n = sized.setdefault((w, k['shot']), F.face_tall(w, t))
            if n and n < SMALL:
                out.append(f'line {k["n"]}: {w} face: {k["what"]}: the face is {n:.0f} dots tall there, too small for slight (clear or big, or a closer camera)')
    return out


# -------------------------------------------------------- any other film: from the record its animatic kept
def cuts(rec):
    """[(time, who, part, metres)] of every join in a blocks_look record, the most first in each. Two shots of different places have nobody's hips to compare by, so a big jump there may be meant."""
    fr, out = sorted(rec.get('frames') or [], key=lambda f: f['t']), []
    for s in rec['shots'][1:]:
        a, b = [f for f in fr if s[1] - .3 < f['t'] < s[1] - 1e-3], [f for f in fr if s[1] - 1e-3 <= f['t'] < s[1] + .3]
        if not a or not b:
            continue
        near = [{p['who']: _arms(p) for p in f['people'] if p['at'].get('hips')} for f in (*a[-2:], *b[:2])]
        i = len(a[-2:]) - 1                                                                 # the last drawing before the cut
        for w in sorted(near[i].keys() & near[i + 1].keys()):
            d = [(math.dist(v, near[i + 1][w][q]), q) for q, v in near[i][w].items() if q in near[i + 1][w]]
            if d and max(d)[0] > JUMP:
                q = max(d)[1]
                step = max([math.dist(x[w][q], y[w][q]) for n, (x, y) in enumerate(zip(near, near[1:])) if n != i and w in x and w in y and q in x[w] and q in y[w]], default=0.)
                if max(d)[0] - step > JUMP:
                    out.append((s[1], w, q, max(d)[0] - step))
    return out


def _arms(p):
    k, o = p['k'] * 1000 / 1.75, p['at']['hips']
    return {q: ((v[0] - o[0]) / k, (v[1] - o[1]) / k) for q, v in p['at'].items() if q[:-1] in ('hand', 'elbow')}


def told(rec):
    return [f'JOIN at {t:.2f} s: {w}\'s {q[:-1]} jumps {m * 100:.0f} cm in the cut: look at the last and first drawing' for t, w, q, m in cuts(rec)]


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    print('\n'.join(told(json.load(open(sys.argv[1])))) or 'no pose jumps at any join')
