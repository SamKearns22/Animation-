"""kittests_bob: the solid bob (DWP'd's work coach, Sam's "1 Y", 2 Dec 2026; notes/bob-3d-job.md).

MAP
  bob_face_tipped() her face shows on a tipped turned head (chat 7)
  hair_fits_photos() Huang chat 3 (note 14): his hair traced off the photos and the drawing's laid over it fit
  hair_reads_as_his_cut() Huang chat 4 (note 20): his cut's four points (tight sides, parting, sweep lines, wedge)
  hair_covers_the_sides() Huang chat 5 (note 25): no skin where his photos have hair over, in front of, behind the ears
  parting_keeps_its_side() Huang chat 3: a person drawn flipped (turned left) keeps the parting on its own side
  grin_small_same() Huang chat 2: the grin on the full figure keeps the close-up's look (its lines' share)
  solid_haircut() rule 97: Jensen's swept-back hair is one solid 3D cut (hair3d) from every side; the old flat pieces
                 are flagged for a new film (hair3d.flat_hair)
  tied_hair_solid() Coplifting (7 Dec): the low ponytail is hidden by the neck from the front and seen from the side;
                 a high bun is round on top, never cut flat by the hair's box (both faults seen while practising)
  work_clothes_every_view() Coplifting cast (7 Dec): the polo, police vest and hoodie drawn in every turn; side-on
                 the vest has its own drawing (no broken POLICE); the robber's grey stubble is the same grey turned
  solid_bob() .. the bob check (bob3d.faults) catches the old pieced-together bob Sam called "terrible" and passes the
                 solid one; the solid bob's front keeps the people kit's front shape (bob3d.front_match)
"""
import os
import sys

from kittests import test


@test
def solid_bob():
    """Sam, 2 Dec, on the work coach's turned bob: "This angle is incorrect." then "No, it's terrible. Doesn't match
    at all. Looks weird." The old turned bob (pieces placed per view: hair_flat on) must be flagged (lines inside the
    hair, no hair beside the far cheek, the fringe line off the front's); the solid bob (bob3d) must pass, and its
    front must keep the kit's front bob shape (under 5% of the hair's area differs)."""
    import people as PE
    import bob3d
    sp = PE.install(dict(PE.load('dwpd')))['coach']
    assert not sp['kit_face'].get('hair_flat'), 'a bob is solid for everyone (one kit route)'
    new = bob3d.faults(sp)
    sp['kit_face']['hair_flat'] = True
    old = bob3d.faults(sp)
    sp['kit_face']['hair_flat'] = False
    d = bob3d.front_match(sp)
    caught = any('lines inside' in f for f in old) and any('far side' in f for f in old) and \
        any('fringe line' in f for f in old)
    ok = caught and not new and d < 0.05
    return ok, f'old bob: {len(old)} faults (caught: {caught}); solid bob: {new or "none"}; front differs {d:.1%}'


@test
def bob_face_tipped():
    """DWP'd chat 7: her head acting (a 3-degree tip, headlife) on her turned three-quarter head showed the back of
    the bob over her face in the wide shot (bob3d read the screen scale as upright); nothing looked at a tipped head.
    In the film's own wide shot her face must keep at least 70% of its untipped skin at tips of -4 .. +4 degrees."""
    import numpy as np
    import dwpd as F

    class Tip:
        def __init__(self, r):
            self.r = r

        def at_time(self, t):
            return (self.r, 0.0)
    real = F.coach_sp
    skin = np.array(F._setup()['P']['coach']['skin'])

    def face(r):                                 # her head in the wide two-shot (seated, mirrored three-quarter)
        F.coach_sp = lambda sp, t: dict(real(sp, t), head_life=Tip(r))
        try:
            a = np.asarray(F.frame('two', 9.0).crop((640, 560, 840, 760)), int)
        finally:
            F.coach_sp = real
        return int((np.abs(a - skin).sum(-1) < 30).sum())
    bad = []
    base = face(0)
    for r in (-4, -2, 2, 4):
        n = face(r)
        if n < 0.7 * base:
            bad.append(f'tip {r}: face {n} px of {base} untipped')
    return not bad, '; '.join(bad) or 'her face shows at every tip'


@test
def solid_haircut():
    """Rule 97 (Sam, 3 Dec, Jensen Huang's cast v1: "you are clearly using the wrong tool for the hair"). The old hair
    was flat pieces per view; nothing flagged the tool itself, and the drawn pixels of both read alike to a measurer
    (one piece, no ink inside: checked, chat 2). So the guard reads how the hair is BUILT: a new film's person whose
    hair has no solid cut must be flagged, Jensen's solid cut must not be, and the solid cut's views must each be one
    shape with one outline, its top the same height from every side (hair3d.faults)."""
    import people as PE
    import hair3d
    ppl = PE.install(dict(PE.load('huang')))
    sp = ppl['huang']
    new = hair3d.flat_hair('huang', ppl) + hair3d.faults(sp)
    cut = sp['kit_house'].pop('cut')
    old = hair3d.flat_hair('huang', ppl)
    sp['kit_house']['cut'] = cut
    ok = bool(old) and not new
    return ok, f'old flat pieces flagged: {bool(old)}; solid cut: {new or "fine"}'


def _grin_lines(sp, s):
    """The share of the drawn mouth (front, person scale s) that is outline or lip line: not teeth, not the dark
    inside. Returns (share, teeth share)."""
    import numpy as np
    import cv2
    import people_parts as PP
    from PIL import Image
    from satire_style import install_circle_hands
    B, V = PP.B, PP.V
    install_circle_hands(B)
    B.SS = 1
    t = Image.new('RGBA', (1080, 1920), (232, 228, 222, 255))
    V.person(t, B.Cam(1.0, 540, 960), 540, 1500 - 928 * s * 0.25, s, dict(sp), 0.0, 0)
    a = np.asarray(t.convert('RGB')).astype(int)
    sk = (np.abs(a - np.array(sp['skin'])).sum(2) < 30).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(sk)
    face = np.zeros_like(sk)
    cs, _ = cv2.findContours((lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(face, cs, -1, 1, -1)
    ys = np.nonzero(face.any(1))[0]
    band = np.zeros_like(sk)
    band[int(ys.min() + 0.68 * (ys.max() - ys.min())):int(ys.min() + 0.92 * (ys.max() - ys.min()))] = 1
    m = cv2.erode(cv2.dilate(((face > 0) & (sk == 0) & (band > 0)).astype(np.uint8), np.ones((3, 3))), np.ones((3, 3)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    mm = lab == 1 + np.argmax(st[1:, 4])
    teeth = (mm & (a.min(2) > 230)).sum()
    lines = (mm & (a.min(2) < 230) & (np.abs(a - [70, 26, 30]).sum(2) >= 40)).sum()
    return lines / mm.sum(), teeth / mm.sum()


@test
def grin_small_same():
    """Sam on Jensen's cast v2 (3 Dec): "why does the lower mouth look too wide and weird? Upper one looks okay." The
    house's lines shrink slower than the drawing, so on the full figure the grin's outline and top lip took twice the
    close-up's share of the mouth (24% against 11%) and covered the teeth: a flat wide band. Nothing compared a face
    part between the close-up and the full figure. A new film's grin (grin_scaled) must keep its lines' share within
    1.7 times the close-up's on the full figure; the old way must be caught."""
    import people as PE
    sp = PE.install(dict(PE.load('huang')))['huang']
    assert sp['kit_house'].get('grin_scaled'), 'a new film grin keeps its look small (people.install)'
    near, _ = _grin_lines(sp, 2.6)
    new, _ = _grin_lines(sp, 0.75)
    sp['kit_house']['grin_scaled'] = False
    old, _ = _grin_lines(sp, 0.75)
    ok = new <= 1.7 * near < old
    return ok, f'lines share: close-up {near:.0%}, full figure now {new:.0%}, the old way {old:.0%}'


@test
def hair_fits_photos():
    """Sam on Jensen's cast v4 (3 Dec): "good enough", the hair could be truer (note 14); his hair is traced off each
    photo and laid over the drawing's on one grid (hairfit). Chat 4 (Sam on cast v5, note 20, and his Y to the new
    plan): fitting the outline closely is what made v5 "a little old lady's haircut" (a round cap fills the same
    outline), and the cartoon head is not his head, so the outline is now a guard against BIG misses only: every
    photo's outline gap under 0.18 of a face and the hairline's under 0.15. What the hair must read as is
    hair_reads_as_his_cut. Caught: a cut with half the top's height (a flat cap)."""
    import people as PE
    import hairfit as HF
    import hair3d
    sp = PE.install(dict(PE.load('huang')))['huang']

    def worst(cut):
        sp['kit_house']['cut'] = cut
        g = HF.gaps(sp, 'huang', {})
        return max(v['outline'] for v in g.values()), max(v['hairline'] for v in g.values())
    flat = dict(hair3d.CUTS['swept_side'])
    flat['top'] = [(w, t * 0.4) for w, t in flat['top']]
    flat['bumps'] = []
    hair3d.CUTS['_flat_test'] = flat
    try:
        new, old = worst('swept_side'), worst('_flat_test')
    finally:
        hair3d.CUTS.pop('_flat_test', None)
    fits = lambda w: w[0] < 0.18 and w[1] < 0.15   # noqa: E731
    ok = fits(new) and not fits(old)
    return ok, f'worst outline / hairline gap: now {new[0]:.3f} / {new[1]:.3f}, a flat cap {old[0]:.3f} / {old[1]:.3f}'


@test
def hair_reads_as_his_cut():
    """Sam on Jensen's cast v5 (3 Dec, note 20): "The hair isn't reading his parting, the swept back look. Instead
    it is like a little old lady's haircut." Nothing measured what the hair reads as. hairfit.cut_points checks his
    cut's four points against his front photo: (a) tight sides, (b) the parting shows at phone size, (c) the lines
    follow the sweep, (d) a wedge with one bare temple. The cut and its two pushed versions must pass all four;
    v5's cut must fail every one."""
    import people as PE
    import hairfit as HF
    sp = PE.install(dict(PE.load('huang')))['huang']
    got = {}
    for cut in ('swept_side', 'swept_side_b', 'swept_side_c', 'swept_side_v5'):
        sp['kit_house']['cut'] = cut
        pts, _ = HF.cut_points(sp, 'huang', {})
        got[cut] = [k[0] for k, (ok, _) in pts.items() if not ok]
    ok = not any(got[c] for c in ('swept_side', 'swept_side_b', 'swept_side_c')) and len(got['swept_side_v5']) == 4
    return ok, 'points failed: ' + '; '.join(f"{c}: {''.join(v) or 'none'}" for c, v in got.items())


@test
def hair_covers_the_sides():
    """Sam on the three versions of Jensen's rebuilt hair (3 Dec, note 25): "there are parts of the head where the
    hair doesn't cover". Every check read the hair off the front (outline, the cut's points); from the side a wedge
    of skin ran from the temple down past the ear, no hair in front of it and little behind. hairfit.bare_patches
    looks at each drawn view where his photos have hair (over the ear tops, a short sideburn in front, behind them)
    and flags skin there. All three versions must be clean; chat 4's edge (the sides cut high) must be caught."""
    import people as PE
    import hairfit as HF
    import hair3d
    sp = PE.install(dict(PE.load('huang')))['huang']
    got = {}
    old = dict(hair3d.CUTS['swept_side'])
    old['edge'] = [(0, -0.25), (14, -0.25), (26, -0.235), (36, -0.21), (44, -0.17), (52, -0.1), (60, 0.0),
                   (68, 0.12), (76, 0.24), (88, 0.29), (102, 0.31), (118, 0.42), (145, 0.58), (180, 0.64)]
    old['edge_side'] = [(-60, -0.04), (-48, -0.04), (-40, 0.0), (-31, -0.045), (-22, 0.0), (0, 0.0), (30, 0.03),
                        (42, 0.12), (54, 0.2), (66, 0.14), (80, 0.04), (95, 0.0), (180, 0.0)]
    hair3d.CUTS['_sides_high_test'] = old
    try:
        for cut in ('swept_side', 'swept_side_b', 'swept_side_c', '_sides_high_test'):
            sp['kit_house']['cut'] = cut
            got[cut] = HF.bare_patches(sp)
    finally:
        hair3d.CUTS.pop('_sides_high_test', None)
    ok = not any(got[c] for c in ('swept_side', 'swept_side_b', 'swept_side_c')) and len(got['_sides_high_test']) >= 3
    return ok, 'bare places: ' + '; '.join(f'{c}: {len(v)}' + (f' {v[:2]}' if v else '') for c, v in got.items())


@test
def parting_keeps_its_side():
    """Huang chat 3: the film draws a person turned to our left as the right turn flipped (views.snap), so a side
    parting jumped to his other side whenever he turned left. A cut is drawn mirrored first when the person is
    flipped (hair3d.mirror_cut): his turned-left hair must differ from his turned-right hair flipped (more than 0.8% of
    the hair, slivers along the outline left out), and with the mirroring switched off (the old way) the two must be the same."""
    import numpy as np
    import people as PE
    import hairfit as HF
    import hair3d
    sp = PE.install(dict(PE.load('huang')))['huang']
    hc = np.array(sp['hair_c'])

    def diff():
        import cv2
        a, b = (hair3d._hair_px(HF._render(sp, y).astype(int), hc) for y in (45, -45))
        x = cv2.morphologyEx((a ^ b[:, ::-1]).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        return float(x.sum() / max(1, a.sum()))   # (slivers along the outline, a pixel's rounding, left out)
    new = diff()
    keep = hair3d._mirrored
    hair3d._mirrored = lambda cam, f: False
    try:
        old = diff()
    finally:
        hair3d._mirrored = keep
    ok = new > 0.008 and old < 0.002
    return ok, f'turned left against turned right flipped: {new:.1%} of the hair differs now, {old:.1%} the old way'


@test
def grin_standard_width():
    """Sam, 4 Dec (Huang chat 6, his grin 3 of three widths): "Make that mouth size standard in our project, as the wide
    grin problem is an old one" (his mouth noted three times: notes 12, 13, 29). Every shared grin (faces.house_mouth,
    the house heads; people_famous.open_mouth, the showman's beam) is faces.GRIN_WIDE (0.76) of the mouth measured off
    the photos, read from that one setting. Measured on what each draws (a pen that records the shapes): the opening's
    width over the measured mouth. Caught: the old 1.12 and 1.15."""
    import faces as FA
    import people_famous as PF

    class Pen:
        def __init__(self):
            self.xs = []

        def poly(self, pts, *a, **k):
            self.xs += [x for x, _ in pts]

        def line(self, pts, *a, **k):
            pass

        def __getattr__(self, name):
            return lambda *a, **k: None

    class F:
        def pts(self, ps):
            return [(x, y) for x, y in ps]

        def __call__(self, x, y):
            return (x, y)

    L = dict(mw=0.4, lip0=0.0, lip13=0.02, lip17=0.06)
    got = {}
    for name, draw in (('house', lambda p: FA.house_mouth(p, F(), L, 'grin')),
                       ('famous', lambda p: PF.open_mouth(p, F(), L, 'grin'))):
        p = Pen()
        try:
            draw(p)
        except Exception as e:      # a drawing step this pen lacks: say so, never pass quietly
            return False, f'{name}: {type(e).__name__}: {e}'
        got[name] = (max(p.xs) - min(p.xs)) / L['mw'] if p.xs else 0.0
    ok = FA.GRIN_WIDE == 0.76 and all(abs(v - FA.GRIN_WIDE) < 0.08 for v in got.values())
    return ok, f'standard {FA.GRIN_WIDE}; drawn width over the measured mouth: ' + ', '.join(f'{k} {v:.2f}' for k, v in got.items())


@test
def grin_turned_in_proportion():
    """Sam, 4 Dec (Huang chat 6, on grin 3): "It's out of proportion on the 3/4 image -- too small", then "Much better,
    please make that standard". The turned view put every mouth on the closed lips' narrow cap (turnhead.TURN_MW), so
    an open grin drew 0.36 of the front's share of the face. Now turnhead.grin_frame gives a turned grin the measured
    width (house heads and famous faces both). Measured on his drawn sheet: the grin's share of the face across its
    row, turned over front, at least 0.75 (a 3/4 turn foreshortens a little; caught: the old 0.36); and the famous
    faces' turned route asks grin_frame (a recording pen: the grin as wide as the measured mouth, not the cap)."""
    import numpy as np
    from scipy import ndimage as nd
    import castsheet as C
    import people_famous as PF
    import turnhead as TH
    cast, PP = C._setup('huang', None)
    sp = list(cast.values())[0]
    share = []
    for a, b in C.pair(sp, PP):
        hb = C._head(a, b, sp)[1]
        sub = a[hb[1]:hb[3], hb[0]:hb[2]].astype(int)
        lab, n = nd.label(np.abs(sub - (250, 248, 240)).sum(2) < 20)
        if not n:
            return False, 'no teeth found'
        ys, xs = np.nonzero(lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1)
        row = np.nonzero(np.abs(sub[int(ys.mean())] - sub[sub.shape[0] // 2, sub.shape[1] // 2]).sum(1) < 40)[0]
        share.append((xs.max() - xs.min()) / max(1, row.max() - row.min()))
    ratio = share[1] / share[0]

    class Pen:
        def __init__(self):
            self.xs = []

        def poly(self, pts, *a, **k):
            self.xs += [x for x, _ in pts]

        def __getattr__(self, name):
            return lambda *a, **k: None

    class F:
        s = 1

        def at(self, u, v, dz=0.0, clamp=True):
            return (u, v)

        def __call__(self, u, v):
            return (u, v)

        def pts(self, ps):
            return [(x, y) for x, y in ps]

    L = dict(mw=0.5, lip0=0.0, lip13=0.02, lip17=0.06)
    fm, Lm = TH.mouth_frame(F(), L)
    p = Pen()
    fam = dict(kit_famous=dict(lip=(150, 90, 90)), look='showman')
    keep = PF.look_of
    try:
        PF.look_of = lambda s: dict(keep(s), mouth='grin')
        PF._rest(p, fm, Lm, fam, 0, 0)
    except Exception as e:
        return False, f'famous route: {type(e).__name__}: {e}'
    finally:
        PF.look_of = keep
    fam_w = (max(p.xs) - min(p.xs)) / L['mw'] if p.xs else 0.0
    ok = ratio >= 0.75 and fam_w > 0.6
    return ok, f'his grin turned/front share {ratio:.2f} (want 0.75+); famous turned grin {fam_w:.2f} of the mouth (cap gives {Lm["mw"] / L["mw"] * 0.76:.2f})'


@test
def tipped_head_whole():
    """Huang-derful note 32 (Sam's Y, 5 Dec, question 10: "teach the shared tools a head that tips down and up";
    saved example: animations/drafts/huang-derful-bow-learning.jpg, the three-quarter bow's head breaking past a nod
    of 10). views.tip_faults refuses a broken tipped head: green on Jensen tipped -40..75 degrees from five sides,
    red on two broken heads made on purpose (the head left off its neck; the face slid off the skull)."""
    import importlib.util
    import views as V
    import turnhead as TH
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notes', 'learn', 'head-tip', 'practice.py')
    spec = importlib.util.spec_from_file_location('tip_practice', p)
    PR = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(PR)
    bad = []
    for yaw in (0, -40, 40, -90, 135):
        for tip in (-40, 0, 45, 75):
            try:
                PR.tile(yaw, tip, hat=True)
            except ValueError as e:
                bad.append(f'{yaw}/{tip}: {e}')
    broken = []
    orig = V._Shifted.__init__
    V._Shifted.__init__ = lambda self, L, d: orig(self, L, (d[0] + 60, d[1] - 90))
    try:
        PR.tile(-40, 30)
    except ValueError as e:
        broken.append(str(e))
    finally:
        V._Shifted.__init__ = orig
    at3 = TH.TurnFace._at3
    TH.TurnFace._at3 = lambda self, u, v, dz, clamp: (lambda q: (q[0] + 120, q[1]))(at3(self, u, v, dz, clamp))
    try:
        PR.tile(-40, 30)
    except ValueError as e:
        broken.append(str(e))
    finally:
        TH.TurnFace._at3 = at3
    return not bad and len(broken) == 2, f'whole heads refused: {bad}; broken heads refused: {len(broken)} of 2 {broken}'


@test
def tip_switch_off_unchanged():
    """Note 32: the head-tip kit was behind a switch (j['tip3d'] / sp['tip3d']), and without it every head (nods,
    leans, a bow, turns, the flat Santa hat, May of a posted film) stayed pixel-identical to the main line before the
    kit. One kit route (20 Dec): there is no switch; posted films are kept by their saved copies (freeze.py). So the
    same heads (notes/learn/head-tip/locked.py) and Huang-derful's Huang without the switch in his own description (nodding, three views)
    are drawn as they are and with the old switch asked for: pixel-identical (the switch reads nothing). The old way
    (ONE_ROUTE_BEFORE, run by kittests_dumbsday_lessons.old_way): the switch changed Huang's nodding head, which this
    test must see as red (the lock set did not show it: Huang's own description asked for the switch, the others
    had no solid head there; Brexit's May and Dumbsday's Steve neither)."""
    import json
    import subprocess
    import kittests_dumbsday_lessons as KD
    here = os.path.dirname(os.path.abspath(__file__))
    locked = os.path.abspath(os.path.join(here, '..', 'notes', 'learn', 'head-tip', 'locked.py'))

    def heads(src, tip):
        return json.loads(subprocess.run([sys.executable, locked, src] + (['tip'] if tip else []),
                                         capture_output=True, text=True, check=True).stdout)
    plain, asked = heads(here, False), heads(here, True)
    diff = [k for k in plain if plain[k] != asked.get(k)]
    may = """import hashlib, numpy as np, views as V, body as B
import huangderful as HD
from PIL import Image
sp0 = HD.CAST['huang']
def may_heads(tip):
    got = []
    for yaw in (0, -40, 90):
        sp = dict(sp0)
        sp.pop('tip3d', None)
        j = V.standing(sp)
        j['nod'] = 6.0
        if tip:
            sp['tip3d'] = j['tip3d'] = True
        img = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))     # the film's own canvas: a smaller one drew nothing
        V.person(img, B.Cam(), 540, 700, 1.0, sp, 0.0, yaw, j)
        assert np.asarray(img)[..., 3].any(), 'nothing drawn'
        got.append(hashlib.md5(np.asarray(img).tobytes()).hexdigest())
    return got
MAY = sum(a != b for a, b in zip(may_heads(False), may_heads(True)))
"""
    ns = {}
    exec(may, ns)
    was = KD.old_way('tip_switch_off_unchanged', may + 'OUT(MAY)\n')
    bad = []
    if diff or ns['MAY']:
        bad.append(f'the old switch still changes {len(diff)} of {len(plain)} heads {diff[:3]} and {ns["MAY"]} of '
                   f'Huang\'s 3')
    if was is None:
        bad.append(f'COULD NOT TEST the old way: {KD.ONE_ROUTE_BEFORE} is not in this copy')
    elif not was:
        bad.append('the old way\'s switch did not change Huang either (the red proof proves nothing)')
    return not bad, '; '.join(bad) or (f'{len(plain)} heads and Huang\'s 3 alike with and without the old switch; the '
                                       f'old way: {was} of Huang\'s 3 changed by it')


@test
def far_collar_wing_turned():
    """Huang-derful note 38 (Sam, 5 Dec: "a stray line above his collar"): turned three-quarter, the leather jacket's
    far collar wing rose above the body's top beside the neck, where the wrap has no body, and was drawn as a thin
    spike standing apart from the neck. Now no collar-coloured shape of the jacket's far side (beyond the front's
    middle) reaches above the body's top in the three-quarter view (both ways); and the old drawing is refused."""
    import huangderful as HD
    import people_famous as PF
    from people_parts import dk
    from PIL import Image
    V = HD.V
    sp = dict(HD.CAST['huang'])
    col = dk(sp['jacket'], 0.92)

    def spikes(fn):
        found = []
        orig, poly = PF.leather_top, V.WrapPen.poly

        def rec(self, pts, fill, line=None, lw=4):
            q, seen = self._pts(pts, True)
            if self.view == 'three' and seen and tuple(fill[:3]) == tuple(col[:3]):
                found.extend(p for p in q if p[1] < -8 and p[0] > self.mid + 10)
            return poly(self, pts, fill, line, lw) if line is not None else poly(self, pts, fill)
        PF.leather_top, V.WrapPen.poly = fn, rec
        try:
            for yaw in (-40.0, 40.0):
                j = V.standing(sp)
                V.person(Image.new('RGBA', (420, 520)), HD.CAM2, 210, 330, 0.5, sp, 0.0, yaw, j)
        finally:
            PF.leather_top, V.WrapPen.poly = orig, poly
        return found
    now = spikes(PF.leather_top)
    src = open(PF.__file__).read().replace("turned = getattr(p, 'view', '') == 'three'", 'turned = False')
    ns = dict(vars(PF))
    exec(compile(src, PF.__file__, 'exec'), ns)
    before = spikes(ns['leather_top'])
    return not now and bool(before), f'far wing points above the body beside the neck: now {len(now)}, old drawing {len(before)}'


@test
def tied_hair_solid():
    """Coplifting chat 2 (7 Dec; Statement Two: the ponytail and the braided bun learned before the cast). Two faults
    seen while practising, (a) held by the tool: the tail was drawn over the neck and jumper where the body is nearer
    (the body's depth measured wrong); from the front a low ponytail must not be seen below the chin, and from the
    side it must be (below the jaw); the old fault (no body in front of it) is caught; (b) a high bun looked cut
    flat on the practice sheet: that was the sheet's own crop (fixed in hairpractice), not the hair's working box,
    which now also grows to fit any bun; its top rows must stay narrow (round)."""
    import numpy as np
    import people as PE
    import hair3d
    import hairpractice as HP
    from satire_style import install_circle_hands
    import people_parts as PP
    install_circle_hands(PP.B)
    PP.B.SS = 1
    ppl = PE.install(dict(PE.load('coplifting')))

    def hair_px(who, cut, yaw):
        sp = dict(ppl[who])
        sp['kit_face'] = dict(sp['kit_face'], cut=cut)
        _, g = HP._render(sp, yaw, 2.2 * sp['height'] / 1.75)
        a = g['clean']
        m = np.abs(a - np.array(sp['hair_c'])).sum(2) < 20
        chin = hair3d._screen(g['cam'], g['f'], np.array([[0.0, 1.08, 0.0]]))[1][0]
        return m, int(chin)

    def pony():
        m0, c0 = hair_px('manager', 'pony_low', 0)
        m9, c9 = hair_px('manager', 'pony_low', 90)
        return int(m0[c0:].sum()), int(m9[c9:].sum())

    def bun_top():
        m, _ = hair_px('employee', 'braid_bun_3', 90)
        rows = np.nonzero(m.any(1))[0]
        w = m.sum(1)
        return float(w[rows[0]:rows[0] + 3].mean() / max(1, w.max()))
    front, side = pony()
    top = bun_top()
    keep_body, keep_box = hair3d._body_points, hair3d._box
    hair3d._body_points = lambda S: np.array([[0.0, 9.0, -9.0]])
    try:
        old_front, _ = pony()
    finally:
        hair3d._body_points = keep_body
    hair3d._box = lambda img_size, cam, f, low=None, high=None: keep_box(img_size, cam, f, low, None)
    try:
        old_top = bun_top()
    finally:
        hair3d._box = keep_box
    ok = front < 30 and side > 800 and old_front > 300 and top < 0.4 and old_top < 0.4
    return ok, (f'ponytail below the chin: front {front} px (old fault {old_front}), side {side} px; bun top rows '
                f'{top:.2f} of its width (without the taller box {old_top:.2f})')


@test
def work_clothes_every_view():
    """Coplifting chat 3 (7 Dec; people_work.py): each new piece shows in every turn (front, three-quarter, side,
    behind); side-on the vest is its own drawing, so POLICE is never wrapped into 'LICE' / 'POL' (cast picture 1);
    the arm hangs whole over the hi-vis (limbs.KEEP_OVER: no yellow glow under the arm); the robber's stubble is his
    own grey in the front and the side (the old turned stubble was a brown patch with no grain)."""
    import numpy as np
    from PIL import Image
    import people as PE
    import people_parts as PP
    import people_work as PW
    import limbs
    from satire_style import install_circle_hands
    install_circle_hands(PP.B)
    PP.B.SS = 1
    ppl = PE.install(dict(PE.load('coplifting')))
    cam = PP.B.Cam(1.0, 540, 960)

    def px(who, yaw, col, tol=24):
        tile = Image.new('RGBA', (1080, 1920), (232, 228, 222, 255))
        PP.V.person(tile, cam, 540, 700, 1.2, dict(ppl[who]), 0.0, yaw)
        a = np.asarray(tile.convert('RGB')).astype(int)
        return int((np.abs(a - np.array(col)).sum(2) < tol).sum())
    out = []
    vest = [px('officer1', y, PW.HIVIS) for y in (0, 45, 90, 180)]
    out.append(min(vest) > 3000)
    out.append(PE.turned()['police'].get('own', {}).get('side') is PW.police_side)
    out.append(PW.HIVIS in limbs.KEEP_OVER)
    rob = ppl['robber']
    grey = PP.stub_tone(rob['skin'], rob['kit_face'])
    stub = [px('robber', y, grey, 8) for y in (0, 90)]
    out.append(min(stub) > 300)
    polo = [px('employee', y, PP.dk(tuple(ppl['employee']['jacket']), 1.0), 6) for y in (0, 90, 180)]
    out.append(min(polo) > 2000)
    return all(out), f'vest yellow px by turn {vest}; side own drawing {out[1]}; arm kept whole {out[2]}; grey stubble px front, side {stub}; polo px {polo}'
