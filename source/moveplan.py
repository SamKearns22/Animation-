#!/usr/bin/env python3
"""MAP  moveplan: moves by numbers, for any film (rule 102). Sam, 8 Dec, after the Coplifting robber: "The robber
result after switching to pure mathematics as a way of animating has been extremely successful ... this method of
animating movement needs to become a principle way of working, especially for complex shots"; then "extrapolated into
a standard process, into a tool that any film can use to manage animation complexity". The robber's grabbing
(Coplifting chats 14-16, coplifting_grab.py) was worked out in numbers in the solid room before anything was drawn;
this is the same method with nothing of the robber's in it.

THE ORDER OF WORK, for every new or complex move (reaching, taking, carrying, stepping, opening, pushing, touching
another person, moving through a set, anyone passing in front of anyone):
  1 the room ....... the film's places plan in metres; world.measure(film, t) gives every panel, person and product
                     as solids from the drawing's own numbers (nothing kept by hand)
  2 the tries ...... sweep(targets, spots, judge): every target from every sensible standing spot, side by side
  3 the judge ...... judge_with(draw, solid=, seen=): the standard tests, cheapest first: the pose can be drawn (the
                     touching tool's reach, the figure guard), nothing passes through anything and nobody is drawn
                     over someone nearer (world THROUGH, LAYER), enough of the target seen (seen_share)
  4 the plan ....... assign(verdicts, order, where, group): each passing target to its nearest passing spot, mixed
                     by kind; timeline(at, order, t0, t1, cycle, step, step_max): fitted to the shot's time, the
                     steps between spots counted. Nothing is drawn that did not pass
  5 the body ....... arm_to(j, side, target): the elbow solved from where the hand must be (out to the side, never
                     folded across); a hand meeting a surface (resting, pressing, leaning, a palm on a counter or
                     glass): rest_on(j, side, point, normal), the default (R19 part 2, Sam's Y 9 Dec): the hand put
                     ON the surface at a real hand's thickness (truesize.on_surface), never into it; stepup.place / arc / slides: each foot pinned to a room point, no slide;
                     limits a body cannot pass live in the drawing kit (views_d.neck_nod: the eyes do the rest)
  6 the check ...... scan(faults, t0, t1): every 12th of a second, every 48th only round a fault (Sam, 8 Dec: "Every
                     48th of a second seems crazy"); world.check over the clip before it is sent (clipstamp does)
  7 the record ..... record(film, move, verdicts, plan): notes/moves/FILM.json; the plan check (preflight
                     gate_warnings) names a NEW move row with no record before building (plan_faults)
  8 the look ....... after ANY change to a move: every body part looked at full size where it changed, not only
                     the part fixed (chat 15 fixed the arms and broke the head); anything the eye catches that no
                     test measured gets a measure in the kit (the head sinking: "the neck shows", still to build)

  report(verdicts, where) .... the tries as plain lines: each target, the spots it passed from, why it failed elsewhere

THE AXE'S TEN FAULTS, held here and in the kit (17 Dec; rule 102 (a)-(f); kittests_complex):
  judge_with/drawing_checks .. the drawn pose is run through the drawing's own checks (check_arm3), on screen or off
  samples/gate ............... judge and scan on the same drawings (every frame); late_lambdas: a loop's kept lambda
  as_judged .................. the film draws exactly the judged pose (record(poses=)); PoseMismatch when not
  phase_faults ............... every carry / hold / rest / ready is its own key, judged alone
  Allowance/waive ............ an allowance waives only what Sam's own words name
  record ..................... a new film's move needs span, poses, phases (held keys), a clean gate; send_faults:
                               clipstamp refuses a clip of a recorded move with no gate
  elsewhere: views_d draws a held prop nearer than the head over it (held3d.prop_marks); cover records held props and
  true distances (cover.at); clipcheck.deep / points_inside (thin things inside); views.drawn_snap (aims as drawn)

What it cannot do yet (said plainly, Statement Two): one body's own parts crossing (an arm over its own face) are not
seen by LAYER (the people kit paints a person as one layer; a held prop is now its own layer); a prop part in front
of the head and part behind it on screen is not split (over_head is all or nothing); how a body LOOKS (a neck, a face's shape) is measured
only where the kit has a measure; things that fall, pile up or bend (cloth, liquid) have no solids here.

    python3 source/moveplan.py demo        the method on a made-up shelf (no film): tries, plan and timeline
"""
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)

COARSE, FINE = 1.0 / 12, 1.0 / 48       # s: scan()'s steps: one per drawing (12 a second); finer only round a fault
SEEN_SHARE = 0.5                        # a target counts as seen when this share of its own picture shows
STARTED = '2026-12-09'                  # films whose notes began on or after this get the plan check (rule 102)


# ---------------------------------------------------------------------------------------------- 2-3 tries
def drawing_checks(j, who='someone', checks=()):
    """Complex-move fault 5 (Vetoed axe, 17 Dec): the plan passed a carry the film's drawing then refused (its 3D arm
    test, views.check_arm3: an elbow under 25 degrees). The judge runs EVERY check the people kit runs on a pose when
    it draws it, whether he is on screen or off: both arms' 3D test (bones at the rig's lengths, the elbow no tighter
    than 25 degrees, never folded back across the body), then the film's own `checks` (functions of the pose that
    raise or return a reason). Raises figure.FigureError (or returns the film check's reason); '' when it would draw."""
    import figure as F
    import views as V
    allow, named = list(F._ALLOW), os.environ.pop('ARM_FOLD_NAMED', None)   # strict here, whatever overrule an
    F._ALLOW.clear()                                                          # older film set for its whole run
    try:
        for sd in 'LR':
            if all(k + sd in j for k in ('sh', 'el', 'wr')):
                V.check_arm3(j, sd, f"{who}'s {sd} arm")
    finally:
        F._ALLOW[:] = allow
        if named is not None:
            os.environ['ARM_FOLD_NAMED'] = named
    for c in checks:
        why = c(j)
        if why:
            return str(why)
    return ''


def judge_with(draw, solid=None, seen=None, checks=(), who='someone'):
    """One try, by the standard tests, cheapest first. draw(): draws the pose (raises the touching tool's TouchFault
    when out of reach, any other error when the figure guard refuses it) and returns the pose it drew (a views pose
    dict): the kit's drawing checks then run on that very pose (drawing_checks, fault 5), plus the film's `checks`;
    solid(): '' or why the solid room refuses it (THROUGH, LAYER, DEEP, LOOK lines); seen(): the share of the target
    that shows (0-1). Returns ('ok', share) or (why, share)."""
    try:
        pose = draw()
        if isinstance(pose, dict) and 'shR' in pose:
            why = drawing_checks(pose, who, checks)
            if why:
                return f'refused by the film\'s drawing check: {why[:90]}', 0.0
    except Exception as e:
        name = type(e).__name__
        return (('out of reach: ' if name == 'TouchFault' else 'refused by the figure check: ') + str(e)[:90]), 0.0
    if solid is not None:
        try:
            why = solid()
        except Exception as e:
            why = f'refused by the figure check: {str(e)[:90]}'
        if why:
            return why, 0.0
    share = 1.0 if seen is None else float(seen())
    return ('ok' if share >= SEEN_SHARE else f'hidden ({share:.0%} shows)'), share


def seen_share(empty_before, empty_after, full_before, full_after, tol=30):
    """The share of a change that shows: the target's own picture is what changes in the EMPTY room (nobody drawn)
    between before and after; what shows is the change it makes with everyone drawn (RGB arrays). Coplifting chat 11:
    counting changed dots alone passed a product half behind a head on a sliver."""
    import numpy as np
    d = lambda a, b: np.abs(np.asarray(a, int) - np.asarray(b, int)).sum(2) > tol
    own = d(empty_before, empty_after)
    seen = own & d(full_before, full_after)
    return float(seen.sum() / own.sum()) if own.any() else 0.0


def _job(a):
    judge, g, s = a
    return g, s, judge(g, s)


def sweep(targets, spots, judge, where=None, near=None, procs=1):
    """judge(target, spot) for every target from every spot ({(target, spot): (verdict, share)}). where(target): the
    target's position along the spots' line (metres), with `near`: only spots within `near` m are tried. procs > 1:
    side by side (the judge must be a plain function)."""
    jobs = [(judge, g, s) for s in spots for g in targets
            if where is None or near is None or abs(where(g) - s) <= near]
    if procs > 1 and len(jobs) > procs:
        import multiprocessing as mp
        with mp.get_context('fork').Pool(procs) as pool:
            return {(g, s): v for g, s, v in pool.imap_unordered(_job, jobs)}
    return {(g, s): v for g, s, v in map(_job, jobs)}


def report(verdicts, where=None):
    """Plain lines: each target, the spots it passed from, and why it failed from the others."""
    by = {}
    for (g, s), (v, sh) in verdicts.items():
        by.setdefault(g, []).append((s, v, sh))
    lines, n_ok = [], 0
    for g in sorted(by, key=lambda q: (where(q) if where else 0, str(q))):
        ok = sorted(s for s, v, _ in by[g] if v == 'ok')
        n_ok += bool(ok)
        bad = '; '.join(f'{s}: {v}' for s, v, _ in sorted(by[g], key=lambda q: str(q[0])) if v != 'ok')
        lines.append(f'  {g}: ' + (f'ok from {ok}' if ok else 'no spot') + (f'  (failed: {bad})' if bad else ''))
    return [f'{n_ok} of {len(by)} targets pass from at least one spot'] + lines


# ---------------------------------------------------------------------------------------------- 4 the plan
def assign(verdicts, order, where, group=None, groups=None, targets=None):
    """{spot: [targets]}: each target that passed goes to the passing spot nearest it (ties: the bigger seen share);
    at each spot the targets are mixed by group (one of each in turn, nearest first within a group). order: the spots
    worked, in turn; targets: their order when two are equally near (default: as the tries listed them)."""
    targets = list(targets) if targets is not None else list(dict.fromkeys(g for g, _ in verdicts))
    at = {s: [] for s in order}
    for g in targets:
        ok = [s for s in order if verdicts.get((g, s), ('',))[0] == 'ok']
        if ok:
            at[min(ok, key=lambda s: (abs(s - where(g)), -verdicts[(g, s)][1]))].append(g)
    if group is None:
        return {s: sorted(v, key=lambda q: abs(where(q) - s)) for s, v in at.items()}
    kinds = list(groups or sorted({group(g) for g in targets}))
    for s in order:
        by = {k: sorted([g for g in at[s] if group(g) == k], key=lambda q: abs(where(q) - s)) for k in kinds}
        mixed = []
        while any(by.values()):
            for k in kinds:
                if by[k]:
                    mixed.append(by[k].pop(0))
        at[s] = mixed
    return at


def steps_between(a, b, step_max):
    """How many steps a move of |b - a| m takes, none over step_max."""
    return 0 if abs(b - a) < 1e-6 else int(math.ceil(abs(b - a) / step_max - 1e-9))


def timeline(at, order, t0, t1, cycle, step, step_max):
    """[(target, spot)]: as many as fit between t0 and t1 (each target `cycle` s, each step `step` s), shared between
    the spots by how many each offers (every spot that offers any gets at least one)."""
    steps = sum(steps_between(a, b, step_max) for a, b in zip(order, order[1:]))
    n = int((t1 - t0 - steps * step + 1e-6) // cycle)
    tot = sum(len(v) for v in at.values()) or 1
    share = {s: min(len(at[s]), max(1, int(round(n * len(at[s]) / tot)))) for s in order if at[s]}
    while sum(share.values()) > n and share:
        share[max(share, key=lambda s: share[s])] -= 1
    while sum(share.values()) < n and any(share[s] < len(at[s]) for s in share):
        share[max((s for s in share if share[s] < len(at[s])), key=lambda s: len(at[s]) - share[s])] += 1
    return [(g, s) for s in order if s in share for g in at[s][:share[s]]]


# ---------------------------------------------------------------------------------------------- 5 the body
def arm_to(j, side, target, lean=0.0, shape='fist', rise=0.0):
    """The elbow pole for an arm reaching `target` (person units, the torso's frame) so the forearm comes in LEVEL,
    the elbow out to the side at the hand's height (or the highest it can be), never folded in across the chest.
    `rise`: the elbow this much above the hand (taking something from above, over a lip). From Coplifting chat 15's
    level_pole (the solid room: preset elbows put the forearm 2-4 cm into the shelf). Returns views.arm_to's pole."""
    import views as V
    sg = -1 if side == 'L' else 1
    S = j['sh' + side]
    l1, l2 = V.F.UPPER * 0.98, V.F.FORE * 0.98 + V.F.HAND.get(shape, 14)
    d = V._sub(target, S)
    dist = math.sqrt(V._dot(d, d)) or 1e-6
    dist = min(max(dist, abs(l1 - l2) + 1e-3), l1 + l2 - 1e-3)
    n = V._unit(d)
    along = (l1 * l1 - l2 * l2 + dist * dist) / (2 * dist)
    h = math.sqrt(max(0.0, l1 * l1 - along * along))
    C = V._add(S, V._mul(n, along))
    a = math.radians(lean)
    wu = (0.0, -math.cos(a), -math.sin(a))
    u = V._sub(wu, V._mul(n, V._dot(wu, n)))
    u = V._unit(u) if V._dot(u, u) > 1e-9 else V._unit((n[1], -n[0], 0.0))
    v = (n[1] * u[2] - n[2] * u[1], n[2] * u[0] - n[0] * u[2], n[0] * u[1] - n[1] * u[0])
    T = V._add(S, V._mul(n, dist))
    K = V._dot(V._sub(C, T), wu) - rise
    A = h * V._dot(u, wu)
    c = max(-1.0, min(1.0, -K / A)) if abs(A) > 1e-9 else 1.0
    th = math.acos(c)
    Es = [V._add(C, V._add(V._mul(u, h * math.cos(x)), V._mul(v, h * math.sin(x)))) for x in (th, -th)]
    E = max(Es, key=lambda e: (sg * (e[0] - S[0]) > 0, -e[2]))
    pv = V._unit(V._sub(E, C))
    return (sg * pv[0], pv[1], pv[2])


def rest_on(j, side, point, normal, shape='palm', lean=0.0, rise=0.0):
    """The default for a hand meeting a surface in every new film's moves (R19 part 2, Sam's Y 9 Dec: "the hand-resting
    step the default for new films' moves"): `point` where the hand touches (person units, the torso's frame),
    `normal` the surface's outward direction there (a counter top: up, (0, -1, 0); a wall or glass facing the person:
    towards them). The hand is lifted off it by half its real thickness (truesize.on_surface: 3 cm open, 5 cm a fist),
    the same size the solid room checks, so the planned touch is a touch and not a pass into the surface; the elbow
    from arm_to above. Finished films never call it (they draw from their saved copies). Returns j."""
    import truesize
    import views as V
    tgt = truesize.on_surface(point, normal, shape)
    V.arm_to(j, side, tgt, arm_to(j, side, tgt, lean, shape, rise), shape)
    return j


# ---------------------------------------------------------------------------------------------- 6 the check
def scan(faults, t0, t1, coarse=COARSE, fine=FINE):
    """{t: [faults]} for faults(t) -> list: every `coarse` s, then every `fine` s only either side of a coarse time
    that found something (Sam, 8 Dec: judging every 48th of a second everywhere 'seems crazy')."""
    out, n = {}, int(round((t1 - t0) / coarse))
    ts = [round(t0 + i * coarse, 4) for i in range(n + 1)]
    for t in ts:
        f = faults(t)
        if f:
            out[t] = f
    for t in list(out):
        k = 1
        while k * fine < coarse - 1e-9:
            for q in (round(t - k * fine, 4), round(t + k * fine, 4)):
                if t0 <= q <= t1 and q not in out:
                    f = faults(q)
                    if f:
                        out[q] = f
            k += 1
    return dict(sorted(out.items()))


def samples(t0, t1, fps=12):
    """Complex-move fault 6: the times (or path shares, with t0=0, t1=1 and fps the drawings across it) a judge must
    test a move at: every drawing the film shows, both ends included. The axe's path judge tested 16 even steps and
    missed a 2 cm fault the every-frame scan then found: judge and scan disagreed. Judge on these, scan on these."""
    n = max(1, int(math.ceil((t1 - t0) * fps - 1e-9)))
    return [round(t0 + (t1 - t0) * i / n, 6) for i in range(n + 1)]


def gate(faults, t0, t1, fps=12):
    """The final check before a complex move is drawn into a clip (fault 6 and 9): every drawing the film shows, from
    t0 to t1, judged by faults(t); never sampled coarser than the film's own drawings. {t: [faults]}."""
    out = {}
    for t in samples(t0, t1, fps):
        f = faults(t)
        if f:
            out[t] = f
    return out


def late_lambdas(path):
    """Complex-move fault 6 (the axe's segments(): a lambda kept from inside a loop read the loop's LAST s_top when
    called, so the lift aimed at the wrong swing point): every lambda made inside a for loop and KEPT (appended to a
    list, put in a dict, returned, stored on something: not a sort key or a name used at once) that reads a name the loop sets, without binding
    it (lambda u, s0=s0: ...). Returns ['line N: name'] for each."""
    import ast
    try:
        tree = ast.parse(open(path, encoding='utf-8').read())
    except (OSError, SyntaxError):
        return []
    parent = {}
    for n in ast.walk(tree):
        for c in ast.iter_child_nodes(n):
            parent[c] = n
    keep_calls = ('append', 'extend', 'insert', 'add', 'update', 'setdefault', 'appendleft')

    def kept(fn):
        """Kept past this turn of the loop: put in a list or dict, returned, or stored on something."""
        n = fn
        while True:
            p = parent.get(n)
            if isinstance(p, (ast.Tuple, ast.List, ast.Dict, ast.Set, ast.Starred)):
                n = p
                continue
            if isinstance(p, ast.keyword):
                if p.arg == 'key':
                    return False
                n = p
                continue
            if isinstance(p, ast.Call):
                f = p.func
                return isinstance(f, ast.Attribute) and f.attr in keep_calls
            if isinstance(p, (ast.Return, ast.Yield)):
                return True
            if isinstance(p, ast.Assign):
                return any(isinstance(t, (ast.Subscript, ast.Attribute)) for t in p.targets)
            return False

    out = []
    for loop in [n for n in ast.walk(tree) if isinstance(n, ast.For)]:
        sets = {n.id for n in ast.walk(loop.target) if isinstance(n, ast.Name)}
        for stmt in loop.body:
            sets |= {n.id for n in ast.walk(stmt) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}
        for stmt in loop.body:
            for fn in [n for n in ast.walk(stmt) if isinstance(n, ast.Lambda)]:   # (a def in a loop is mostly
                if not kept(fn):                                                     # called at once: not judged)
                    continue
                a = fn.args
                bound = {x.arg for x in a.args + a.kwonlyargs + a.posonlyargs}
                walk = list(ast.walk(fn.body))                       # (its defaults are bound at once)
                inner = {n.id for n in walk if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}
                used = {n.id for n in walk if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
                late = (used & sets) - bound - inner
                if late:
                    out.append(f'line {fn.lineno}: {", ".join(sorted(late))}')
    return sorted(set(out), key=lambda x: int(x.split()[1].rstrip(':')))


# ---------------------------------------------------------------------------------------------- 4b the judged pose
JOINTS = ('shL', 'shR', 'elL', 'elR', 'wrL', 'wrR', 'hipL', 'hipR', 'footL', 'footR')
POSE_TOL = 1.0              # person units (about 2 mm): the drawn pose may differ from the judged one by no more


def pose_of(j):
    """The numbers of a pose that the judge and the drawing must share: every joint, the lean and the bob."""
    out = {k: [round(float(v), 3) for v in j[k]] for k in JOINTS if k in j}
    for k in ('lean', 'bob'):
        out[k] = round(float(j.get(k, 0.0)), 3)
    return out


def pose_gap(a, b):
    """How far apart two poses are: the largest joint distance (person units), or the lean or bob difference."""
    a, b = pose_of(a) if 'shR' in a and not isinstance(a.get('shR'), list) else a, \
        pose_of(b) if 'shR' in b and not isinstance(b.get('shR'), list) else b
    gaps = [math.dist(a[k], b[k]) for k in JOINTS if k in a and k in b]
    gaps += [abs(a.get(k, 0.0) - b.get(k, 0.0)) for k in ('lean', 'bob')]
    missing = [k for k in JOINTS if (k in a) != (k in b)]
    return float('inf') if missing else max(gaps or [0.0])


class PoseMismatch(ValueError):
    pass


def as_judged(film, move, t, j, tol=POSE_TOL, fps=12):
    """Complex-move fault 4 (Vetoed axe, 17 Dec): the film fitted the plan's arms onto its OWN body (another clock, a
    lean, standing for walking), so frames the plan passed were refused by the kit, and could equally have clipped.
    The film's draw calls this with the pose it is about to draw at film time t: it must be the very pose the plan
    judged (record(..., poses=)), within tol person units. Raises PoseMismatch when not; returns j. A film finished
    before 17 Dec, or a move with no judged poses saved, is not asked."""
    import cover
    if cover.finished_before(film):
        return j
    rec = planned(film).get(move) or {}
    poses = rec.get('poses')
    if not poses:
        return j
    k = min(poses, key=lambda q: abs(float(q) - t))
    if abs(float(k) - t) > 0.5 / fps + 1e-6:
        raise PoseMismatch(f'{film} {move}: no judged pose at {t:.3f} s (nearest {float(k):.3f} s): the plan judged '
                           'other times than the film draws (judge on moveplan.samples)')
    g = pose_gap(poses[k], pose_of(j))
    if g > tol:
        raise PoseMismatch(f'{film} {move} at {t:.3f} s: the drawn pose is {g:.1f} units off the judged one: draw '
                           'exactly the pose the plan judged (rule 102)')
    return j


# ---------------------------------------------------------------------------------------------- 4c held poses, allowances
HELD = ('carry', 'hold', 'rest', 'ready')      # poses kept for a while: each is its own judged key (fault 7)


def phase_faults(phases, verdicts):
    """Complex-move fault 7 (the axe's carry was a pose of the swing, never searched as its own): every phase of a
    held kind (carry, hold, rest, ready) names its own key, judged ALONE and passed. phases: [(name, kind, t0, t1,
    key)]; verdicts: {key: (verdict, share)} from judging each key alone. Returns fault lines."""
    out = []
    for name, kind, t0, t1, key in phases:
        if kind not in HELD:
            continue
        if not key:
            out.append(f'{name} ({kind}, {t0:g}-{t1:g} s): no key of its own: judge the {kind} pose alone')
        elif key not in verdicts:
            out.append(f'{name} ({kind}): its key "{key}" was never judged alone')
        elif verdicts[key][0] != 'ok':
            out.append(f'{name} ({kind}): its key "{key}" failed alone: {verdicts[key][0][:80]}')
    return out


class Allowance:
    """Complex-move fault 8: Sam OK'd the axe crossing his FACE mid-swing; a chat widened that to "any part of him".
    An allowance carries Sam's own words, word for word, and waives only faults naming a part those words name."""
    def __init__(self, words, parts, when=''):
        low = words.lower()
        wide = [p for p in parts if p.lower() not in low]
        if wide:
            raise ValueError(f'allowance wider than Sam\'s words: {wide} not in "{words[:80]}" (Right First Time 7: '
                             'keep it as narrow as he said it)')
        if not words.strip():
            raise ValueError('an allowance needs Sam\'s own words')
        self.words, self.parts, self.when = words, tuple(p.lower() for p in parts), when

    def waives(self, fault):
        f = fault.lower()
        return any(re.search(r'\b' + re.escape(p) + r'\b', f) for p in self.parts)


def waive(faults, allowances):
    """(kept, waived): faults no allowance covers, and those Sam's own words allow."""
    kept, gone = [], []
    for f in faults:
        (gone if any(a.waives(f) for a in allowances) else kept).append(f)
    return kept, gone


# ---------------------------------------------------------------------------------------------- 7 the record
def _path(film):
    return os.path.join(ROOT, 'notes', 'moves', f'{film}.json')


def record(film, move, verdicts, plan, note='', span=None, poses=None, phases=None, keys=None, gated=None,
           source=None):
    """Saves one move's numbers plan: how many tries, how many passed, what was planned. The plan check reads it.
    On a film not finished before 17 Dec (the complex-move fixes), a move also gives: span (t0, t1) film seconds;
    poses {t: pose} the judged pose at every drawing (as_judged compares the film's against them); phases (see
    phase_faults) with keys {key: verdict} each judged alone; gated: gate()'s result over the span (no faults); and
    the planning file is read for late-binding lambdas (source: default the caller's file). Refused when any is
    missing or faulty: the tools hold the limits."""
    import cover
    strict = not cover.finished_before(film)
    if strict:
        if source is None:
            import inspect
            source = inspect.stack()[1].filename
        why = []
        if span is None:
            why.append('no span (t0, t1)')
        if not poses:
            why.append('no judged poses (poses={t: pose})')
        if phases is None:
            why.append('no phases listed (phases=[(name, kind, t0, t1, key)])')
        else:
            why += phase_faults(phases, keys or {})
        if gated is None:
            why.append('no every-frame gate (gated=moveplan.gate(...))')
        elif gated:
            why.append(f'the every-frame gate found faults at {len(gated)} drawings, first {min(gated):.3f} s')
        why += [f'late-binding lambda in {os.path.basename(source)} {x}' for x in late_lambdas(source)]
        if why:
            raise ValueError(f'moveplan.record {film} {move}: refused: ' + '; '.join(why))
    p = _path(film)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    data = json.load(open(p)) if os.path.exists(p) else {}
    row = dict(tries=len(verdicts), passed=sum(v[0] == 'ok' for v in verdicts.values()),
               plan=[[str(g), s] for g, s in plan], note=note)
    if span is not None:
        row['span'] = [float(span[0]), float(span[1])]
    if poses:
        row['poses'] = {f'{float(t):.4f}': (v if isinstance(v.get('shR'), list) else pose_of(v))
                        for t, v in poses.items()}
    if phases is not None:
        row['phases'] = [list(x) for x in phases]
    if gated is not None:
        row['gate'] = dict(faults=len(gated))
    data[move] = row
    json.dump(data, open(p, 'w'), indent=1)
    return p


def send_faults(film, times):
    """Complex-move fault 9 (Sam, 17 Dec: my eyes passed faulty frames twice): no clip of a complex move goes to Sam
    on a look alone. For each recorded move whose span the clip's times reach: it must have passed its every-frame
    gate. Lines for the clip's stamp (clipstamp.stamp): [] when every move in it was gated clean."""
    import cover
    if cover.finished_before(film) or not times:
        return []
    lo, hi = min(times), max(times)
    out = []
    for move, rec in planned(film).items():
        sp = rec.get('span')
        if not sp or sp[1] < lo or sp[0] > hi:
            continue
        g = rec.get('gate')
        if g is None:
            out.append(f'moves: COULD NOT TEST {move} ({sp[0]:g}-{sp[1]:g} s): no every-frame gate recorded '
                       '(moveplan.gate, rule 102); a look alone is not a check')
        elif g.get('faults'):
            out.append(f'moves: {move}: the every-frame gate found {g["faults"]} faulty drawings')
    return out


def planned(film):
    p = _path(film)
    return json.load(open(p)) if os.path.exists(p) else {}


def _words(s):
    return {w for w in re.findall(r'[a-z]{4,}', s.lower())}


def plan_faults(film, notes_text, started=None):
    """Rule 102: each NEW move row in the notes' plan table ("NEW move" in its row) needs a numbers plan recorded
    (record()) whose name shares a word with the row's first cell. Films begun before STARTED are not asked."""
    if started is not None and started < STARTED:
        return []
    have = [_words(k) for k in planned(film)]
    out = []
    for ln in notes_text.splitlines():
        if not ln.startswith('|') or 'new move' not in ln.lower():
            continue
        first = ln.strip('|').split('|')[0].strip()
        if not any(_words(first) & h for h in have):
            out.append(f'NEW move with no numbers plan: "{first[:70]}" (rule 102: source/moveplan.py, the order '
                       'of work in its MAP; record() when planned)')
    return out


# ---------------------------------------------------------------------------------------------- demo
def demo():
    """A made-up shelf: 12 items along 2.4 m, a reach of 0.55 m, a low shelf seen only from close in."""
    items = {f'item{i}': (0.2 * i, 'low' if i % 3 == 0 else 'high') for i in range(12)}
    where = lambda g: items[g][0]

    def judge(g, s):
        x, shelf = items[g]
        return judge_with(lambda: None if abs(x - s) <= 0.55 else (_ for _ in ()).throw(ValueError('too far')),
                          solid=lambda: 'the low shelf hides the hand' if shelf == 'low' and abs(x - s) > 0.3 else '',
                          seen=lambda: 0.9)
    spots = [0.4, 1.2, 2.0]
    v = sweep(list(items), spots, judge)
    print('\n'.join(report(v, where)))
    at = assign(v, spots, where, group=lambda g: items[g][1])
    print('at each spot:', at)
    print('timeline:', timeline(at, spots, 0.0, 9.0, cycle=0.85, step=0.7, step_max=0.4))


if __name__ == '__main__':
    if sys.argv[1:2] == ['demo']:
        demo()
    else:
        print(__doc__)
