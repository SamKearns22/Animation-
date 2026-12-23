"""kittests_complex: the ten faults behind the Vetoed axe (Sam, 17 Dec: "Please ensure that whatever errors
contributed to this not working the first time around are permanently fixed and won't impact our next attempt at a
complex move"; notes/learn/process/complex-move-fixes.md). Each test fails on the kit as it was before the fix.

MAP
  held_prop_over_head() ...... 1: a held prop nearer the lens than his face is drawn over his head (views_d)
  held_prop_recorded() ....... 2a: the picture check records a held prop at its depth, or names it COULD NOT TEST
  true_distance_not_guessed() 2b: a strict film with 3D marks may not guess a person's distance from drawn size
  thin_inside_caught() ....... 3: a 2 cm blade wholly inside a desk is a pass-through (clipcheck.overlap / deep)
  drawn_pose_is_judged() ..... 4: the film must draw exactly the pose the plan judged (moveplan.as_judged)
  judge_runs_drawing_checks() 5: the shared judge refuses a pose the drawing would refuse (check_arm3)
  judge_at_frame_rate() ...... 6: judge and scan test the same drawings; a kept loop lambda is caught
  held_poses_own_keys() ...... 7: every carry / hold / rest / ready is its own judged key (moveplan.phase_faults)
  allowance_as_narrow() ...... 8: an allowance waives only the parts Sam's own words name (moveplan.Allowance)
  no_send_without_gate() ..... 9: a clip of a recorded complex move is not sendable without its every-frame gate
  aim_not_mirrored_front_on() 10: held3d aims a fist where the drawing puts it, front on (views.drawn_snap)
  nobody_vanishes_in_view()     somebody is left out of a picture only when no part of him is in it (patriot_christmas.in_sight)
  faint_lines_hold_still()     a thin line keeps its strength as it moves by parts of a dot, and at the size a phone gets
  santa_has_one_pair_of_brows()  the pair inked over his hat lies on the face's own pair, however he leans or nods
  queue_is_whole_families()    everybody in the queue belongs to a family: one skin, a young child, standing together
  one_take_carries_his_pose_on()  where a shot runs on without a cut, his body, head and hands do too
  turned_face_takes_its_colour_now()  a turned face goes red and back again; its first colour does not stick
  look_goes_the_way_the_picture_needs()  eyes meant for somebody on our left go left, however he is turned (views.screen_look)
"""
import math
import os
import sys
import tempfile

from kittests import test

HERE = os.path.dirname(os.path.abspath(__file__))
CAM_DESK = ((0.3, 1.38, -3.0), (0.3, 1.22, 3.0), 2500)     # Vetoed's desk camera
SPOT = (0.0, 3.45)


def _scene():
    import sets as S
    import lying
    import midterminal_cast as MC
    cam = S.Cam(CAM_DESK[0], CAM_DESK[1], focal=CAM_DESK[2])
    x, z = SPOT
    return cam, x, z, 1.9, lying.place(cam, x, z, 0.0, 1.9), dict(MC.TRUMP, full=True, pose='custom')


def _draw(j, yaw=0.0, img=None):
    """Him drawn front on through the desk camera (the film's own path: views.person at the lying.place numbers)."""
    import sets as S
    import views as V
    from PIL import Image
    cam, x, z, h, (Xf, Yf, s, e, c), sp = _scene()
    img = img or Image.new('RGBA', (1080 * _ss(), 1920 * _ss()), (255, 255, 255, 255))
    V.person(img, S.FLAT, Xf, Yf - 928 * s, s, sp, 0.0, yaw, j, None, tilt=(e, c))
    return img


def _ss():
    import body
    return body.SS


def _disc_prop(cam, W, r_m=0.06, colour=(220, 20, 20, 255)):
    """A held 'prop': a red disc at world point W, drawn through the real camera."""
    from PIL import ImageDraw

    def draw(p, j2):
        (X, Y), k = cam.project(W)
        f = p.img.size[0] / 1080.0
        r = r_m * k * f
        ImageDraw.Draw(p.img).ellipse((X * f - r, Y * f - r, X * f + r, Y * f + r), fill=colour)
    draw.held = True
    return draw


@test
def held_prop_over_head():
    """Fault 1: views_d drew held props BEFORE the head, so the axe blade 60 cm in front of his face was covered by
    his head and neck. A prop marked over_head (held3d.prop_marks, from its points) is drawn again after the head."""
    import held3d
    import views as V
    cam, x, z, h, place, sp = _scene()
    W = (x, held3d.HEAD_UP * h / 1.75, z - 0.6)              # a blade at his face's height, 60 cm nearer us
    (X, Y), _ = cam.project(W)

    def red_at(fix):
        j = V.standing(sp)
        d = _disc_prop(cam, W)
        held3d.prop_marks(d, cam, x, z, [W], h)
        j['props'], j['grip'] = [d], {'R'}
        keep = V._props_over_head
        if not fix:
            V._props_over_head = lambda *a, **k: None
        try:
            img = _draw(j)
        finally:
            V._props_over_head = keep
        f = img.size[0] / 1080.0
        px = img.getpixel((int(X * f), int(Y * f)))
        return px[0] > 180 and px[1] < 80, d.over_head
    new, marked = red_at(True)
    old, _ = red_at(False)
    return marked and new and not old, f'marked over the head {marked}; blade seen over his face: fixed {new}, ' \
                                       f'as before {old}'


def _rec(film, marks3d=True):
    import cover
    r = cover.begin('cover')
    r.film, r.strict, r.marks3d = film, not cover.finished_before(film), marks3d
    cover.OPEN[0] = 0
    return r


@test
def held_prop_recorded():
    """Fault 2a: the axe was drawn by the film's own function and the picture check never recorded it. A held prop is
    now recorded as its own thing (judged against him): at its depth (held3d.prop_marks), or, flat in his hands, at
    his gripping wrists' real depth. A film finished before 17 Dec records as it always did (nothing)."""
    import cover
    import held3d
    import views as V
    cam, x, z, h, place, sp = _scene()
    W = (x + 0.15, 1.1, z - 0.4)
    got = {}
    for name, depth, film in (('with depth', True, 'kittest-new-film'), ('flat in hand', False, 'kittest-new-film'),
                              ('finished film', False, 'midterminal')):
        j = V.standing(sp)
        d = _disc_prop(cam, W)
        if depth:
            held3d.prop_marks(d, cam, x, z, [W], h)
        j['props'], j['grip'] = [d], {'R'}
        r = _rec(film)
        try:
            cover.at('trump', 6.4)
            _draw(j, img=_blank())
        finally:
            cover.end()
        got[name] = [(i['owner'], tuple(round(v, 2) for v in i['rng'])) for i in r.items if 'held' in i['name']]
    near = math.dist(cam.pos, W)
    ok = (got['with depth'] and abs(got['with depth'][0][1][0] - near) < 0.01 and got['flat in hand']
          and got['flat in hand'][0][0] != 'trump' and not got['finished film'])
    return ok, f'recorded: {got}'


def _blank():
    from PIL import Image
    return Image.new('RGBA', (1080 * _ss(), 1920 * _ss()), (255, 255, 255, 255))


@test
def true_distance_not_guessed():
    """Fault 2b: people not in a places view had their depth GUESSED from drawn size (Trump read 4.2 m, truly 6.4 m),
    so real faults were called false alarms. Since 18 Dec (Sam: "none of these tools should be opt-in") a person a 3D
    set's tool placed on a floor point is read at the true distance with nothing given (placed.py); drawn with no
    floor point seen, a strict film's guess is still COULD NOT TEST; cover.at still wins. A film finished before
    17 Dec keeps its old reading."""
    import cover
    import placed
    import views as V
    cam, x, z, h, place, sp = _scene()
    out, dist = {}, {}
    for name, film, give, hide in (('placed', 'kittest-new-film', False, False),
                                   ('guessed', 'kittest-new-film', False, True),
                                   ('given', 'kittest-new-film', True, True),
                                   ('finished film', 'midterminal', False, True)):
        r = _rec(film)
        keep = placed.match
        try:
            if hide:
                placed.match = lambda *a: None          # no floor point seen: as a film's own drawing would be
            if give:
                cover.at('trump', 6.4)
            _draw(V.standing(sp), img=_blank())
        finally:
            placed.match = keep
            cover.end()
        out[name] = any('guessed' in b for b in r.blind)
        dist[name] = [round(d['d'], 2) for d in r.drawn if d.get('d')]
    ok = not out['placed'] and dist['placed'] and 6.0 < dist['placed'][0] < 6.8 and out['guessed'] and \
        not out['given'] and not out['finished film']
    return ok, f'placed with nothing given at {dist["placed"]} m (guess named {out["placed"]}); no floor point: ' \
               f'guess named {out["guessed"]}; with cover.at {out["given"]}; finished film {out["finished film"]}'


@test
def thin_inside_caught():
    """Fault 3: clipcheck.overlap measured how far two solids must part, so a 2 cm blade wholly inside a desk read
    2 cm (under TOUCH) and passed. Now its depth inside counts (deep), and points_inside tests a DRAWN shape."""
    import clipcheck as C
    desk = C.box('desk', 'top', (-0.95, 0.0, 2.5), (0.95, 0.76, 3.5))
    blade = C.capsule('axe', 'blade', (0.0, 0.5, 2.9), (0.1, 0.5, 2.9), 0.01)      # 26 cm under the top
    old = C._overlap(blade, desk)
    new = C.overlap(blade, desk)
    pts = C.points_inside([(0.05, 0.5, 2.9), (0.05, 0.9, 2.9)], [desk])
    touching = C.overlap(C.capsule('axe', 'blade', (0.0, 0.775, 2.9), (0.1, 0.775, 2.9), 0.01), desk)
    ok = old <= C.TOUCH < new and pts and touching <= C.TOUCH
    return ok, f'blade inside: as before {old * 100:.0f} cm (passed), now {new * 100:.0f} cm; drawn points inside ' \
               f'{pts}; a blade resting on the top {touching * 100:.1f} cm (a touch)'


def _temp_moves():
    import moveplan as M
    d = tempfile.mkdtemp()
    keep = M._path
    M._path = lambda film: os.path.join(d, f'{film}.json')
    return keep


@test
def drawn_pose_is_judged():
    """Fault 4: the film fitted the plan's arms onto its own body, so it drew poses the plan never judged.
    moveplan.as_judged refuses a drawn pose that is not the judged one at that drawing."""
    import moveplan as M
    import views as V
    cam, x, z, h, place, sp = _scene()
    j = V.standing(sp)
    V.arm_to(j, 'R', (60.0, 300.0, 120.0), 'down', 'fist')
    keep = _temp_moves()
    try:
        film = 'kittest-new-film'
        M.record(film, 'reach', {('a', 0): ('ok', 1.0)}, [('a', 0)], span=(1.0, 1.0), poses={1.0: j}, phases=[],
                 gated={}, source=os.path.abspath(__file__))
        same = M.as_judged(film, 'reach', 1.0, dict(j)) is not None
        other = dict(j, elR=(j['elR'][0] + 15.0, j['elR'][1], j['elR'][2]), lean=4.0)
        try:
            M.as_judged(film, 'reach', 1.0, other)
            refused = False
        except M.PoseMismatch:
            refused = True
    finally:
        M._path = keep
    return same and refused, f'the judged pose drawn: passes {same}; another lean and elbow: refused {refused}'


@test
def judge_runs_drawing_checks():
    """Fault 5: the plan passed a carry that the film's 3D arm test (views.check_arm3) then refused. The shared judge
    now runs the drawing's checks on the pose it is given, on screen or off."""
    import moveplan as M
    import views as V
    j = V.standing({})
    sh = j['shR']
    j['elR'] = (sh[0] + 5.0, sh[1] + V.F.UPPER * 0.97, sh[2])
    j['wrR'] = (sh[0] + 8.0, sh[1] + V.F.UPPER * 0.97 - V.F.FORE * 0.97, sh[2] + 6.0)   # folded tight, < 25 degrees
    new, _ = M.judge_with(lambda: j)
    old, _ = M.judge_with(lambda: None)                  # as before: the drawn pose was never looked at
    return new != 'ok' and old == 'ok', f'tight elbow: judged now "{new[:70]}"; as before "{old}"'


@test
def judge_at_frame_rate():
    """Fault 6: the axe's path judge tried 16 even steps and missed a fault the every-frame scan found; and a lambda
    kept from a loop read the loop's last value. Judge and gate now share moveplan.samples (every drawing), and
    record() refuses a planning file with a late-binding lambda."""
    import moveplan as M
    hit = lambda t: ['THROUGH 2 cm'] if 0.66 <= t <= 0.67 else []         # one drawing (8/12 s) only
    sixteen = any(hit(1.5 * i / 16) for i in range(17))
    judge = any(hit(t) for t in M.samples(0.0, 1.5, 12))
    gate = M.gate(hit, 0.0, 1.5, 12)
    agree = judge == bool(gate)
    d = tempfile.mkdtemp()
    bad, good = os.path.join(d, 'bad.py'), os.path.join(d, 'good.py')
    src = ('def segs(T):\n    out = []\n    for k in range(3):\n        s_top = T[k]\n'
           '        out.append((0, 1, lambda u{}: on(s_top * u)))\n    return out\n')
    open(bad, 'w').write(src.format(''))
    open(good, 'w').write(src.format(', s_top=s_top'))
    late = M.late_lambdas(bad), M.late_lambdas(good)
    ok = not sixteen and judge and agree and late[0] and not late[1]
    return ok, f'16 steps saw it {sixteen}; every drawing {judge}; gate agrees {agree}; late lambda caught ' \
               f'{late[0]}, bound version clean {not late[1]}'


@test
def held_poses_own_keys():
    """Fault 7: the carry was a pose of the swing, never searched as its own (a carry search existed and was never
    connected). Every held phase (carry, hold, rest, ready) names its own key, judged alone; record() refuses
    otherwise."""
    import moveplan as M
    phases = [('walk in', 'carry', 0.0, 1.2, None), ('swing', 'action', 1.2, 2.0, 'top')]
    tied = M.phase_faults(phases, {'top': ('ok', 1.0)})
    own = M.phase_faults([('walk in', 'carry', 0.0, 1.2, 'carry'), phases[1]], {'carry': ('ok', 1.0)})
    keep = _temp_moves()
    try:
        try:
            M.record('kittest-new-film', 'axe', {}, [], span=(0, 2), poses={0.0: {'lean': 0.0}}, phases=phases,
                     keys={'top': ('ok', 1.0)}, gated={}, source=os.path.abspath(__file__))
            refused = False
        except ValueError:
            refused = True
    finally:
        M._path = keep
    return bool(tied) and not own and refused, f'carry tied to the swing: {tied}; its own key: {own or "clean"}; ' \
                                               f'record refused {refused}'


@test
def allowance_as_narrow():
    """Fault 8: Sam OK'd the axe across his FACE mid-swing; a chat widened it to "any part of him". An Allowance holds
    Sam's words and waives only faults naming a part those words name."""
    import moveplan as M
    words = ("It's not a problem if an item goes across the face or the hair while he's swinging an axe")
    a = M.Allowance(words, ['face', 'hair'])
    kept, gone = M.waive(['LAYER the axe over his face', 'THROUGH the axe into his neck by 4 cm',
                          'THROUGH the axe into his forearmR by 3 cm'], [a])
    try:
        M.Allowance(words, ['any part', 'neck'])
        wide = False
    except ValueError:
        wide = True
    ok = len(gone) == 1 and len(kept) == 2 and wide
    return ok, f'waived {gone}; kept {kept}; a wider allowance refused {wide}'


@test
def no_send_without_gate():
    """Fault 9: faulty frames went to Sam on a look alone, twice. A recorded complex move's clip is not sendable
    without its every-frame gate (clipstamp.stamp adds moveplan.send_faults to what it could not test)."""
    import json
    import clipstamp
    import moveplan as M
    keep = _temp_moves()
    try:
        film = 'kittest-new-film'
        p = M._path(film)
        json.dump({'chop': dict(span=[17.0, 24.3])}, open(p, 'w'))
        ungated = clipstamp.moves_gate(type('F', (), {'__name__': film})(), [17.5, 18.0])
        json.dump({'chop': dict(span=[17.0, 24.3], gate=dict(faults=0))}, open(p, 'w'))
        gated = M.send_faults(film, [17.5, 18.0])
        old = M.send_faults('midterminal', [17.5])
    finally:
        M._path = keep
    return bool(ungated) and not gated and not old, f'no gate: {ungated}; gated clean: {gated or "sendable"}'


@test
def nobody_vanishes_in_view():
    """Patriot Christmas note 24 (Sam, 23 Dec: "the green jacketed man disappears suddenly from frame"): the queue was left out by where
    each had stood before the shove. Now the picture alone decides, by where he is: at the moment each of them is first or last left
    out, he is drawn by himself and must leave the picture blank. The old rule dropped the dad with part of him still in it."""
    import numpy as np
    import patriot_christmas as P
    import patriot_christmas_leap as L
    import patriot_christmas_shove as S
    end = S.DUR + L.HIT - L.UP

    def at(t):
        q = t - S.when(L.X0) + L.UP
        return S.actors(t) if t < S.DUR else L.actors(q)

    def camera(t):
        v = P.push(t)
        P.desc()['views'][v]['camera']['at'] = (S.cam_on(t), 0.0)
        return v

    def inked(a, t):
        img, cam = P.B.canvas((255, 255, 255)), P.B.Cam(1.0, 540, 960)
        a(camera(t))[1](img, cam)
        return int((np.asarray(img.convert('L')) < 250).sum())
    ts = [i / 12 for i in range(int(end * 12))]
    seen, drawn, asked = {}, [], 0
    for t in ts:
        for a in at(t):
            v = camera(t)
            now = P.in_sight(v, *a.at)
            was = seen.get(a.who)
            if was and was[0] != now:                      # he comes in or goes out here: whichever of the two pictures left him out
                b, tb = (a, t) if not now else was[1:]
                asked += 1
                n = inked(b, tb)
                if n:
                    drawn.append(f'{b.who} at {tb:.2f} s: {n} dots of him were in the picture')
            seen[a.who] = (now, a, t)
    assert len(seen) == 14, sorted(seen)                   # everybody is handed over in every picture
    r = next(q for q in S.QUEUE if q['name'] == 'dad1')
    t = next(t for t in ts if t > S.hit(r) and S.cam_on(t) - r['x'] > 2.4)
    old = inked(S.grown(r, t), t)
    return not drawn and asked > 12 and old > 500, '; '.join(drawn) or f'{asked} comings and goings, nobody cut off; the old rule cut {old} dots of the dad'


@test
def faint_lines_hold_still():
    """Patriot Christmas note 32 (Sam, 23 Dec: "shading or lines pop in and out ... this happens a lot in the films"): a line was a whole
    number of dots wide with hard edges, so a wrinkle broke into dashes that changed with every small move once the picture was made
    smaller. With body.SMOOTH its darkness along its length hardly changes; without, it does."""
    import numpy as np
    import body as B
    from PIL import Image

    from scipy.ndimage import shift

    def restless(on, size, lw):
        """How much each drawing differs from the one before once the line's own true move is taken out, against the line's strength."""
        was, ss, B.SMOOTH[0], B.SS = B.SMOOTH[0], B.SS, on, 1
        try:
            got, k = [], size / 300
            for i in range(12):                            # a nearly level wrinkle, sinking .3 of a dot a drawing
                img = Image.new('RGBA', (300, 90), (238, 186, 164, 255))
                B.Pen(img, B.Cam(1.0, 540, 960)).line([(20, 30 + .3 * i), (150, 26 + .3 * i), (280, 31 + .3 * i)], (150, 110, 95), lw)
                a = np.asarray(img.resize((size, size * 3 // 10), Image.LANCZOS).convert('L'), float)
                got.append(a[0, 0] - a)
            return sum(np.abs(shift(a, (.3 * k, 0), order=1) - b).sum() for a, b in zip(got, got[1:])) / sum(b.sum() for b in got[1:])
        finally:
            B.SMOOTH[0], B.SS = was, ss
    rows = {(size, lw): (restless(True, size, lw), restless(False, size, lw)) for size in (300, 200) for lw in (1.2, 1.5, 2.4)}
    return all(n < .67 * o for n, o in rows.values()), 'change beyond the line\'s own move (picture size, line): now / before: ' + ', '.join(f'{k}: {n:.2f} / {o:.2f}' for k, (n, o) in rows.items())


@test
def santa_has_one_pair_of_brows():
    """Patriot Christmas note 30 (Sam, 23 Dec: "Santa looks like he has two eyebrows"): the pair inked over the hat's fur was tipped with
    his head and then again with the hat, so on any lean or nod the face's own pair showed under it."""
    import faces as FA
    import patriot_christmas_cast as C
    import people_christmas as PX
    import body as B
    face, over, seen = FA.brows, PX._brows_over, {}

    def a(p, f, L, c, *x, **k):
        seen['on'] = [p.cam.P(*q) for sg in (-1, 1) for q in f.pts([(sg * u, v) for u, v in FA.brow_uv(L, x[0], x[1], *x[2:])])]
        return face(p, f, L, c, *x, **k)

    def b(p, sp):
        got, old = [], B.Pen.poly
        B.Pen.poly = lambda self, pts, *q, **k: got.extend(self.cam.P(*v) for v in pts)
        try:
            over(p, sp)
        finally:
            B.Pen.poly = old
        seen['over'] = got
        return over(p, sp)
    FA.brows, PX._brows_over = a, b
    off = {}
    try:
        for pose in ({}, dict(lean=-4), dict(lean=-9, nod=1), dict(lean=21, nod=3), dict(nod=-1.2, head_roll=6)):
            sp, j = C.who('santa', brow_up=.03, frown=-.1)
            j.update(pose)
            C.V.person(C.B.canvas((255, 255, 255)), C.B.Cam(1.0, 540, 960), 540, 700, 1.0, sp, 0.0, 0, j)
            off[str(pose)] = max(min(math.dist(p, q) for q in seen['over']) for p in seen['on'])
    finally:
        FA.brows, PX._brows_over = face, over
    return max(off.values()) < 3, f'dots between the two pairs: { {k: round(v, 1) for k, v in off.items()} }'


@test
def queue_is_whole_families():
    """Patriot Christmas note 29 (Sam, 23 Dec: "more consistent family units (same race per family unless mixed race, all with young
    children)"): the queue was cast one by one."""
    import patriot_christmas_cast as C
    import patriot_christmas_shove as S
    x = {r['name']: r['x'] for r in S.QUEUE + S.KIDS}
    bad = [f'{n} has no family' for n in x if sum(n in f for f in S.FAMILIES) != 1]
    for f in S.FAMILIES:
        skins = [C.who(n)[0]['skin'] for n in f]
        far = max(sum(abs(a - b) for a, b in zip(p, q)) for p in skins for q in skins)
        if far > 40:
            bad.append(f'{f}: skins {far} apart')
        if not any(n.startswith('kid') and C.who(n)[0]['height'] <= 1.25 for n in f) or not any(n[0] in 'md' for n in f):
            bad.append(f'{f}: no parent with a young child')
        lo, hi = min(x[n] for n in f), max(x[n] for n in f)
        bad += [f'{n} stands inside {f}' for n in x if n not in f and lo < x[n] < hi]
    return not bad, '; '.join(bad) or f'{len(S.FAMILIES)} families'


@test
def one_take_carries_his_pose_on():
    """Patriot Christmas note 28 (Sam, 23 Dec: "Shot 9 and 10 need a smoother transition, his poses aren't fluid between them"): shot 10
    opened with his body turned, his hands lower and his eyes elsewhere. Across 1 to 2, 9 to 10 and 10 to 11 nothing of him jumps."""
    import patriot_christmas as P
    import patriot_christmas_fabric as FA
    import patriot_christmas_leap as L
    import patriot_christmas_shove as S
    import patriot_christmas_talk as K
    long = dict(K.T.LENGTH)['10']
    him = lambda got: next(a for a in got if getattr(a, 'who', '') == 'patriot').pose
    far = {}
    for name, a, b in (('1 to 2', S.actors(S.DUR), L.actors(K.T.LATE['2'])), ('9 to 10', FA.actors(FA.DUR), K.s10(0.0)[1]), ('10 to 11', K.s10(long)[1], K.s11(0.0)[1])):
        (y0, h0, j0), (y1, h1, j1) = him(a), him(b)
        far[name] = 999 if (y0, y0 if h0 is None else h0) != (y1, y1 if h1 is None else h1) else max(math.dist(j0[k + s], j1[k + s]) for k in ('wr', 'el', 'foot') for s in 'LR')
    return max(far.values()) < 45, f'the furthest any hand, elbow or foot jumps: { {k: round(v) for k, v in far.items()} }'


@test
def turned_face_takes_its_colour_now():
    """Patriot Christmas note 26 (found while building the angry stare, 23 Dec): a turned head was registered with the skin it was first
    drawn in, so a face gone red with anger stayed red, or never went red, depending on which drawing came first."""
    import numpy as np
    import patriot_christmas_cast as C

    def of(skin):
        sp, j = C.who('patriot', skin=skin)
        img = C.B.canvas((255, 255, 255))
        C.V.person(img, C.B.Cam(1.0, 540, 960), 540, 700, 1.0, sp, 0.0, -45, j)
        a = np.asarray(img.convert('RGB')).astype(int)[:760]
        return [int((abs(a - c).sum(2) < 8).sum()) for c in (calm, red)]
    calm, red = C.who('patriot')[0]['skin'], (230, 60, 50)
    first, angry, after = of(calm), of(red), of(calm)
    return angry[1] > 1000 and after[1] == 0 and first == after, f'calm, red dots: {first}, {angry}, {after}'


@test
def look_goes_the_way_the_picture_needs():
    """Patriot Christmas note 19 (Sam, 23 Dec: "the Patriot doesn't look at Santa much"): facing left is the right-facing drawing
    mirrored, and the pupils went with it, so every look at Santa on his own side was drawn looking away. Through views.screen_look
    the pupils go our left for -1 and our right for +1 at every turn; the raw number went the wrong way when mirrored."""
    import patriot_christmas_cast as C
    import views as V

    def off(yaw, head, want, fix=True):
        sp, j = C.who('patriot', look=V.screen_look(want, yaw, head) if fix else want, wide=1.0)
        img = C.B.canvas((255, 255, 255))
        d = V.person(img, C.B.Cam(1.0, 540, 960), 540, 700, 1.0, sp, 0.0, yaw, j, head_yaw=head)['_drawn']['eyes']
        return sum(e['off'][0] for e in d) / len(d)
    for yaw, head in ((0, None), (-45, None), (-45, 0), (0, -45), (45, None)):
        assert off(yaw, head, -1.0) < off(yaw, head, 1.0) - .1, (yaw, head)
    assert off(-45, None, -1.0, False) > off(-45, None, 1.0, False), 'the raw look is no longer mirrored: screen_look must go'
    return True, 'eyes go our left and our right as asked, at five turns'


@test
def aim_not_mirrored_front_on():
    """Fault 10 (Vetoed pour, 17 Dec): at yaw -2.7 views.snap said 'mirrored' but the drawing never mirrors a front-on
    person, so held3d aimed a fist meant for world x -0.42 at +0.33. Aimed through views.drawn_snap, the drawn wrist
    lands on the aim (within a fist's size); through the old snap it landed far off."""
    import held3d
    import views as V
    cam, x, z, h, place, sp = _scene()
    W = (-0.3, 1.15, 3.2)

    def miss(fix):
        j = V.standing(sp)
        keep = V.drawn_snap
        if not fix:
            V.drawn_snap = V.snap
        try:
            V.arm_to(j, 'R', held3d.body_point(cam, x, z, -2.7, j, place, h)(W), 'down', 'fist')
        finally:
            V.drawn_snap = keep
        got = {}
        tap = V.TAP[0]
        V.TAP[0] = lambda st, img, **k: got.update(k) if st == 'start' else None
        try:
            _draw(j, -2.7)
        finally:
            V.TAP[0] = tap
        LT = V.Tilted(got['L'], place[4], 928.0 - j.get('bob', 0.0))
        sx, sy = [v / _ss() for v in LT.P(*got['j2']['wrR'])]
        (wx, wy), _ = cam.project(W)
        return math.hypot(sx - wx, sy - wy)
    new, old = miss(True), miss(False)
    return new < 40 and old > 5 * new, f'drawn wrist off the aim: {new:.0f} px now, {old:.0f} px as before'
