#!/usr/bin/env python3
"""MAP  humancheck: is every person in every frame a human body? (proposal big-body-moves, Change 1; Sam's Y 20 Nov,
GTA shot 4: "Limbs, neck, torso, all curled around each other ... Utterly inhuman. It really worries me that this
wasn't caught by anything we have so far implemented.")

Why: the old checks measured the skeleton (views.check_arm3: bone lengths, folds) and single joints against solids.
Shot 4's skeleton measured human at every moment (notes/proposals/big-body-moves/learn.md); the horror was in the
DRAWN picture: arms drawn over his back while they reached in front of him, an arm drawn apart from its shoulder, the
gun drawn pointing away from its target. So this tests what is drawn, where it is drawn, every person, every frame.

  hook ............ views._person and lying_flat.draw report each person as they are drawn (HOOK, set while ON)
  frame_begin/end . a writer wraps each drawing; frame_end(t) returns that drawing's faults
  _order .......... an arm drawn over the body while both its elbow and hand are behind the body (an arm out of
                    the back), or hidden behind the body while both are well in front of it (a stump)
  _crossed ........ both forearms crossing, each hand on the other arm's side (Lucia's wheel grip, GTA v4/v7 note 1)
  _joined ......... the person redrawn alone (no props): one joined shape; a piece apart = a limb off its joint
  _lying .......... skeleton-route people (lying_flat): lying.body_faults (arm on its own side, a neck shows)
  _reach .......... flat people: an upper arm further behind the body than a shoulder goes (reach); a forearm
                    pointing away from the lens drawn as a stump (stub); GTA v4 notes 6 and 15 (1.00 and 4.92 s)
  _limbs .......... the drawn arm's proportions against the rig: stretched past 1.25x (the sausage), a forearm
                    end-on to the lens (a stub); GTA v7 notes 4 and 10
  headless ........ in frame_end: every person reported has a head drawn after it (views.head_view reports each
                    head); GTA chat 20: a drawing the figure guard stopped halfway showed a body with no head
  _backview ....... a person seen from behind (turned more than BACK_DEG from the lens), big in frame: Seeing like
                    Sam 4, a view our flat drawings cannot carry (GTA v3 F1, F5, F7: Jason's back, "a tube with a
                    round end", "the back of his head, huge"; F6: the big passer-by with his back to us)
  aim ............. a film reports a fired gun as drawn (muzzle, barrel and target on screen): more than 10 degrees
                    off its target is a fault
  Writer .......... per clip: collects faults per person and kind, writes OUT.bodycheck.txt, refuses (holds the
                    video aside) on an unnamed fault
  critiqued ....... rule 89: records that a fresh critique looked at this video (its pack, newer than the video)
  sendgate ........ PreToolUse hook on SendUserFile: a video made since START reaches Sam only with a body check
                    record that is clean or named, and a critique record

    python3 source/humancheck.py critiqued VIDEO PACKDIR     after the critic's result.md for this video
    python3 source/humancheck.py name VIDEO --film FILM   (each line answered in the film's notes, named-lines)
    python3 source/humancheck.py show VIDEO
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

START = 1795212000.0          # 20 Nov 2026 22:00 UTC: videos made before the gate are not asked for a record
ON = [False]
_ENTRIES = []
_AIMS = []
_BUSY = [False]               # a redraw by this check is not itself recorded
AIM_DEG = 10.0
MIN_PX = 220                  # a person drawn shorter than this (canvas pixels) is too small for the joined test


def _hook(e):
    if _BUSY[0]:
        return
    f = sys._getframe(2)
    for _ in range(6):                                 # people_hats.head_box measuring a bare head: not a drawing
        if f is None:
            break
        if f.f_code.co_name == 'head_box':
            return
        f = f.f_back
    _ENTRIES.append(e)


def install():
    import views as V
    V.HC_HOOK[0] = _hook
    try:
        import lying_flat as LF
        LF.HC_HOOK[0] = _hook
    except ImportError:
        pass
    ON[0] = True


def asked():
    """Checks on request (Sam, 26 Nov: "advise whether you want to run a certain suite of checks ... sometimes I just
    need an animatic or a clip to see how something moves"): the body check runs only when asked (BODYCHECK=1, or a
    final film). Off, a render draws each person once: the check's redraws cost 3-4x (pose-test chat 1)."""
    return os.environ.get('BODYCHECK') == '1'


def is_final(video):
    """A finished film for posting: in animations/ (not drafts), not an animatic or clip. Only these are held at the
    send without a body check and critique; every clip, animatic and practice video goes to Sam as it is (Sam, 26 Nov).
    SENDGATE_ALL=1 treats every video as final (kit tests of the gate itself)."""
    if os.environ.get('SENDGATE_ALL') == '1':
        return True
    p = os.path.realpath(video)
    an = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'animations'))
    b = os.path.basename(p).lower()
    # tool-health-fix 17 Dec, 3: the acting library's practice videos are saved as animations/acting-*.mp4 (the
    # talking strip, the re-timed startle) and read as finished films with no body check
    return p.startswith(an + os.sep) and os.sep + 'drafts' + os.sep not in p and not b.startswith('acting-') and not any(
        w in b for w in ('animatic', 'clip', 'draft', 'practice', 'test'))


def frame_begin():
    if not asked():
        del _ENTRIES[:]
        del _AIMS[:]
        return
    if not ON[0]:
        install()
    del _ENTRIES[:]
    del _AIMS[:]


def aim(who, muzzle, barrel, target, firing=True):
    """A fired gun as drawn, in canvas pixels: muzzle (x, y), barrel direction (dx, dy), target (x, y)."""
    _AIMS.append((who, muzzle, barrel, target, firing))


def frame_end(t):
    if not asked():
        return []
    out = []
    open_ = []                                     # people drawn, waiting for their head (_headless)
    for e in list(_ENTRIES):
        who = ((e.get('sp') or {}).get('name') or e.get('who') or 'someone').split(' (')[0]
        if e['kind'] == 'head':
            if open_:
                open_.pop()
            continue
        open_.append(who)
        try:
            if e['kind'] == 'flat':
                out += [(who, k, x) for k, x in _order(e)]
                out += [(who, k, x) for k, x in _joined(e)]
                out += [(who, k, x) for k, x in _crossed(e)]
                out += [(who, k, x) for k, x in _backview(e)]
                out += [(who, k, x) for k, x in _reach(e)]
            elif e['kind'] == 'skeleton':
                out += [(who, k, x) for k, x in _lying(e)]
                out += [(who, k, x) for k, x in _backview(e)]
        except Exception as ex:                    # a check that cannot run is said, never silent
            out.append((who, 'check', f'body check could not run ({type(ex).__name__}: {ex})'))
    out += [(who, 'head', 'drawn with no head (the drawing stopped before it, or the head was skipped)')
            for who in open_]
    for who, (mx, my), (dx, dy), (tx, ty), firing in _AIMS:
        if not firing:
            continue
        a1, a2 = math.atan2(dy, dx), math.atan2(ty - my, tx - mx)
        off = abs((math.degrees(a1 - a2) + 180) % 360 - 180)
        if off > AIM_DEG:
            out.append((who, 'aim', f'the gun points {off:.0f} degrees off its target as drawn'))
    del _ENTRIES[:]
    del _AIMS[:]
    return [(t, w, k, x) for w, k, x in out]


# ---------------------------------------------------------------------------------------------- the tests
def _surface(j, sd, vd, lean, sp, key):
    """The torso's surface depths (nearest, farthest) along the screen line through this joint, the torso an ellipse
    (half-width the shoulders, half-depth 0.6 of them: torso_outline's side view); None where the joint's screen x
    misses the torso (beside it: drawing order does not matter there)."""
    import views as V
    x, y, z = j[key + sd]
    (px, _), _ = V.project(V.leaned((x, y, z), lean), vd)
    a, b = sp.get('shoulders', 150) - 14, 0.6 * sp.get('shoulders', 150)
    ds = []
    for i in range(72):
        th = math.radians(i * 5)
        (qx, _), dq = V.project(V.leaned((a * math.cos(th), y, b * math.sin(th)), lean), vd)
        if abs(qx - px) < 10:
            ds.append(dq)
    return (max(ds), min(ds)) if ds else None


def _order(e):
    import views as V
    j, vd, depth, j2, behind = e['j'], e['view_deg'], e['depth'], e['j2'], e['behind']
    view = V.VIEWS[vd]
    if view == 'front':
        return []
    lean = j.get('lean', 0.0)
    (cx, cy), dc = V.project(V.leaned((0.0, 225.0, 0.0), lean), vd)
    (fx, _), _ = V.project(V.leaned((0.0, 225.0, 100.0), lean), vd)
    face = 1 if fx > cx + 1 else -1 if fx < cx - 1 else 0     # the screen side his chest faces (0: back on)
    sp = e['sp']
    half = (sp.get('shoulders', 150) - 14) * (0.55 if view == 'side' else 0.8)
    hem = min(sp.get('bottom', V.JACKET), 470.0)
    out = []
    for sd in 'LR':
        de, dw = depth['el' + sd], depth['wr' + sd]
        sh, el, wr = j2['sh' + sd], j2['el' + sd], j2['wr' + sd]
        pts = [(el[0] + (wr[0] - el[0]) * u, el[1] + (wr[1] - el[1]) * u) for u in (0.0, 0.25, 0.5, 0.75, 1.0)]
        pts += [(sh[0] + (el[0] - sh[0]) * u, sh[1] + (el[1] - sh[1]) * u) for u in (0.5, 0.75)]
        over = sum(1 for x, y in pts if abs(x - cx) < half and 40 < y < hem)
        far_side = sd in behind and (wr[0] - cx) * (sh[0] - cx) < 0 and abs(wr[0] - cx) > half
        # a hand just peeking past the side his chest faces is a far arm reaching forward (arms folded from
        # three-quarter back); a long forearm out there with its shoulder hidden on the other side reads as an arm out
        # of his back (GTA v4 1.67 s, Sam's notes 3, 6, 7: wrist 80 px past his outline)
        far_side = far_side and not (face and (wr[0] - cx) * face > 0 and abs(wr[0] - cx) < half + 45)
        if over < 2 and not far_side:
            continue
        if sd not in behind and de < dc - 40 and dw < dc - 40:
            out.append(('order', f'{sd} arm drawn over the body though its elbow and hand are behind it (an arm out '
                                 f'of the {"back" if "back" in view else "side"})'))
        elif far_side:
            out.append(('order', f'{sd} arm hidden behind the body comes out on the far side, away from its own '
                                 f'shoulder (reads as an arm out of the {"back" if "back" in view else "body"})'))
        elif sd in behind and sd not in j.get('on_face', ()) and 'el' + sd in j:   # (on_face: redrawn over him)
            # hidden, but the elbow and hand are nearer us than the torso's own near surface where they cross it
            # (pose gallery, 20 Nov: a hanging near arm beside the body, nearer than its centre, is not in front)
            sel, swr = _surface(j, sd, vd, lean, sp, 'el'), _surface(j, sd, vd, lean, sp, 'wr')
            if sel and swr and de > sel[0] + 25 and dw > swr[0] + 25:
                out.append(('order', f'{sd} arm hidden behind the body though its elbow and hand are in front of it'))
    return out


def _crossed(e):
    """Both forearms drawn crossing each other, each hand over on the other arm's side (GTA v4 note 1 and v7 note 1,
    Lucia "arms crossed on the steering wheel": the hands were set by the car's left and right, but the kit's 'L' arm is
    the one on the picture's left when a person faces us, so from the front each hand reached across). Folded arms on
    purpose say j['folded'] = True."""
    j, j2 = e['j'], e['j2']
    if j.get('folded') or not all(k in j2 for k in ('shL', 'shR', 'elL', 'elR', 'wrL', 'wrR')):
        return []
    if abs(abs(e.get('view_deg', 0)) % 180 - 90) < 1:     # side on, the shoulders one over the other: a walker's arms
        return []                                         # swinging fore and aft are not crossed (GTA chat 27: 8 flags)
    mid = (j2['shL'][0] + j2['shR'][0]) / 2
    side = lambda sd: (j2['sh' + sd][0] - mid) * (j2['wr' + sd][0] - mid) < 0
    def cut(a, b, c, d):
        f = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
        return f(a, b, c) * f(a, b, d) < 0 and f(c, d, a) * f(c, d, b) < 0
    half = abs(j2['shR'][0] - j2['shL'][0]) / 2 or 1.0
    far = lambda sd: abs(j2['wr' + sd][0] - mid) > 0.3 * half    # hands meeting in the middle (a held thing) pass
    if side('L') and side('R') and (far('L') and far('R') or cut(j2['elL'], j2['wrL'], j2['elR'], j2['wrR'])):
        return [('crossed', 'forearms drawn crossed, each hand on the other side of the body (hands given to the '
                            'wrong arms? folded arms on purpose: folded=True)')]
    return []


def _joined(e):
    import numpy as np
    from PIL import Image
    from scipy import ndimage
    import body as B
    import views as V
    s = e['s']
    if s * B.SS * 1150 < MIN_PX:
        return []
    j = dict(e['j'])
    j['props'], j['pre'], j['mid'] = [], [], []   # held things and set pieces (a desk, a chair) are not his body
    j['chair_draw'] = lambda *a, **k: None        # (Milburn: the PM's dispatch box read as a limb apart)
    W = int(1700 * s * B.SS) + 8
    H = int(1700 * s * B.SS) + 8
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    _BUSY[0] = True
    try:
        V.person(lay, B.Cam(1.0), 850 * s, 450 * s, s, e['sp'], e['t'], e['yaw'], j, e.get('head_yaw'),
                 e.get('tilt'))
    finally:
        _BUSY[0] = False
    al = np.asarray(lay.getchannel('A')) > 60
    lab, n = ndimage.label(al, structure=np.ones((3, 3)))
    if n < 2:
        return []
    areas = np.bincount(lab.ravel())[1:]
    big = areas.max()
    apart = [a for a in areas if a != big and a > max(0.02 * areas.sum(), 40)]
    if apart:
        return [('joined', f'{len(apart)} piece(s) drawn apart from the body ({int(max(apart))} px): a limb off its '
                           f'joint')]
    return []


STRETCH = (0.35, 1.25)        # a drawn arm piece shorter or longer than this x its rig length (after perspective)


BACK_DEG = 100.0      # turned further than this from the lens: we see his back (v3 F1 at 15.4 s measured 107)
HEAD_BACK_DEG = 120.0 # a face turned further than this from the lens: we see the back of the head
BIG_SKEL = 0.10       # skeleton people: neck to pelvis longer than this share of the frame's height is big (a
                      # whole body about a third of the frame: rule 24's Glimpse limit)
BIG_FLAT = 0.11       # flat people: head to soles taller than this share of the frame's height (v3 F6: the man
                      # with his back to us at 20.1 s is 12%; far people are drawn once at 9.4% and only shrunk)
FIG_UNITS = 1128.0    # a flat figure's whole height in its own units (views: head top to soles)


def _backview(e):
    """A person turned away from the lens, big in frame and on screen, must be DRAWN to read from behind (Sam, 21 Nov:
    "a great shot but a broken drawing"; CLAUDE.md "Fix the drawing, never the shot": the camera of an approved shot
    never moves). The fault names what a back view needs: real hands (fingers, not a circle), the arm narrowing to an
    elbow and a wrist, and the back of the head with a hairline and the neck running into the shoulders. Skeleton people: the trunk's turn from the lens (and the face's); flat people: their
    drawn turn. Returns [(kind, text)]."""
    import numpy as np
    out = []
    if e['kind'] == 'skeleton':
        import lying_flat as LF
        k, cam = e['k'], e['cam']
        X, up, fwd = LF.frame(k)
        mid = (k['neck'] + k['pelvis']) / 2
        yaw = abs(LF.yaw_seen(LF._unit(np.asarray(cam.pos, float) - mid), X, fwd))
        dh = LF._unit(np.asarray(cam.pos, float) - k['head'])
        hoff = math.degrees(math.acos(float(np.clip(np.dot(LF._unit(k['hfwd']), dh), -1, 1))))
        n, pv = np.array(cam.P(tuple(k['neck']))), np.array(cam.P(tuple(k['pelvis'])))
        hd = np.array(cam.P(tuple(k['head'])))
        share = float(np.linalg.norm(n - pv)) / 1920.0
        r = max(float(np.linalg.norm(n - pv)), float(np.linalg.norm(hd - n)))   # the drawing reaches this far past
        seen = any(-r < q[0] < 1080 + r and -r < q[1] < 1920 + r for q in (n, hd, pv))   # its joints (F5: a head cut by the edge)
    elif e['kind'] == 'flat':
        if e.get('size') is None or e.get('x') is None:
            return out
        w, h = e['size']
        if w * 16 != h * 9:                    # drawn into a cache picture (far people), not the frame: too small
            return out
        yaw = abs((float(e.get('yaw', e['view_deg'])) + 180) % 360 - 180)
        hy = e.get('head_yaw')
        hoff = abs((float(yaw if hy is None else hy) + 180) % 360 - 180)
        share = e['s'] * FIG_UNITS / h
        seen = -0.05 * w < e['x'] < 1.05 * w and -0.05 * h < e['y'] < 1.05 * h
    else:
        return out
    big = share > (BIG_SKEL if e['kind'] == 'skeleton' else BIG_FLAT)
    if seen and big and yaw > BACK_DEG:
        out.append(('back view', f'seen from behind ({yaw:.0f} degrees turned from the lens, {share:.0%} of the '
                                 f'frame tall): fix the DRAWING, never the camera: from behind it must show real hands (hand3d_film), '
                                 f'arms narrowing to elbow and wrist, a hairline at the nape and the neck into the shoulders'))
    elif seen and big and hoff > HEAD_BACK_DEG:
        out.append(('back view', f'the back of the head to the lens ({hoff:.0f} degrees), big in frame: draw the '
                                 f'back of the head (hairline at the nape, ears, the neck into the shoulders); never move the camera'))
    return out


def _limbs(e):
    """The drawn arm's proportions (GTA v7 notes 4 and 10, "a gross distended sausage", "the forearm folds back into an
    L of flesh"): each arm piece as drawn on screen against the rig's length at the size the arm is drawn (lying_flat
    draws a near arm bigger). Longer than 1.25x reads as a sausage; shorter than 0.35x points at the lens and the flat
    drawing shows a stub. In an approved shot the camera never moves (Sam, 21 Nov): fix the pose or the drawing. Off-screen: skipped."""
    import numpy as np
    import body as B
    import figure as F
    import lying as L
    import lying_flat as LF
    k, cam = e['k'], e.get('cam')
    if cam is None:
        return []
    W, H = getattr(B, 'FRAME', (1080, 1920))
    dm = cam.depth(tuple((np.asarray(k['neck'], float) + np.asarray(k['pelvis'], float)) / 2))
    if dm <= cam.NEAR:
        return []
    s = cam.focal / dm * L.M
    out = []
    for sd in 'LR':
        pts = [k[n + sd] for n in ('sh', 'el', 'wr')]
        if any(cam.depth(tuple(q)) <= cam.NEAR for q in pts):
            continue
        P = [np.asarray(cam.project(tuple(q))[0], float) for q in pts]
        if not any(0 <= x <= W and 0 <= y <= H for x, y in P[1:]):
            continue
        da = cam.depth(tuple((np.asarray(pts[1], float) + np.asarray(pts[2], float)) / 2))
        f = min(max(dm / da, LF.PERSP[0]), LF.PERSP[1])
        for nm, a, b, rig in (('upper arm', P[0], P[1], F.UPPER), ('forearm', P[1], P[2], F.FORE)):
            r = float(np.linalg.norm(b - a)) / (s * f * rig)
            if r > STRETCH[1]:
                out.append(('limb', f'{sd} {nm} drawn {r:.1f}x its length (a stretched sausage: camera too close, '
                                    f'or the drawing cannot show this angle)'))
            elif r < STRETCH[0] and nm == 'forearm':
                out.append(('limb', f'{sd} {nm} drawn {r:.1f}x its length (end-on to the lens: reads as a stub)'))
    return out


BACK_REACH = 60.0     # degrees an upper arm can point behind the body's side plane (shoulder extension stops near 60)
STUB = 0.35           # a flat forearm drawn shorter than this x its length, pointing away from the lens: a stump


def _reach(e):
    """Flat people (rule 41; GTA v4 notes 6 and 15, Sam 20 Nov: "Limbs, neck, torso, all curled around each other and
    in the wrong place", "the horror show in reverse"; v4 at 1.00 and 4.92 s, both passed by every check then):
      reach . an upper arm pointing further behind the body than a shoulder can take it (v4 1.00 s: the near arm
              straight back at shoulder height, 74 degrees behind him, the fist behind his neck);
      stub .. a hand behind his back with its forearm pointing straight AWAY from the lens: drawn under a third of
              its length, the hand hidden behind the elbow, it reads as a stump ending in a ball (v4 4.92 s: 0.26 of
              its length). Tested on the pose gallery from 8 views: a forearm pointing AT the lens (rule 41's allowed
              case), a hand in front of him (patting the air, hands on a table), a hand drawn over the face (phone at
              the ear) and an arm hidden behind the body all pass.
    Works on the pose in the body's own frame (x across, y down, z forward) and the joints as drawn (j2)."""
    j, j2, depth = e['j'], e.get('j2') or {}, e.get('depth') or {}
    out = []
    for sd in 'LR':
        if not all(k + sd in j for k in ('sh', 'el', 'wr')):
            continue
        sh, el, wr = (j[k + sd] for k in ('sh', 'el', 'wr'))
        up = [el[i] - sh[i] for i in range(3)]
        n = math.sqrt(sum(v * v for v in up)) or 1.0
        back = math.degrees(math.asin(max(-1.0, min(1.0, -up[2] / n))))
        if back > BACK_REACH:
            out.append(('reach', f'{sd} upper arm points {back:.0f} degrees behind the body (a shoulder stops near '
                                 f'{BACK_REACH:.0f}): the arm is in the wrong place, curled behind him; fix the pose'))
        fore = math.sqrt(sum((wr[i] - el[i]) ** 2 for i in range(3)))
        if fore < 1 or not all(k + sd in j2 for k in ('el', 'wr')):
            continue
        d2 = math.hypot(j2['wr' + sd][0] - j2['el' + sd][0], j2['wr' + sd][1] - j2['el' + sd][1])
        away = depth.get('wr' + sd, 0.0) < depth.get('el' + sd, 0.0) - 0.5 * fore   # the hand well behind the elbow
        on_back = wr[2] < -0.6 * (e.get('sp') or {}).get('shoulders', 150)         # behind his back's surface
        shown = sd not in (e.get('behind') or ()) and sd not in (j.get('on_face') or ())
        if d2 / fore < STUB and away and on_back and shown:
            out.append(('stub', f'{sd} hand behind his back with the forearm pointing away from the lens, drawn '
                                f'{d2 / fore:.2f} of its length: reads as a stump; fix the pose or draw the turn'))
    return out


def _lying(e):
    import lying as L
    out = []
    for f in L.body_faults(e['k'], e['sp'], cam=e.get('cam'), who=''):
        out.append(('skeleton', f.lstrip(': ')))
    out += _limbs(e)
    return out


# ---------------------------------------------------------------------------------------------- per clip
class Writer:
    """Collects one clip's faults: one line per person and kind (first time, how many drawings)."""

    def __init__(self, label=''):
        self.label, self.found = label, {}
        frame_begin()

    def frame(self, t, faults):
        for t0, who, kind, text in faults:
            k = (who, kind, text.split(' (')[0])
            if k not in self.found:
                self.found[k] = [t0, 0, f'{who}: {text}']
            self.found[k][1] += 1

    def lines(self):
        return [f'BODY: {self.label} {t0:.2f} s: {text} ({n} drawing{"s" if n > 1 else ""})'
                for t0, n, text in sorted(self.found.values())]

    def finish(self, out, named=False, notes=None):
        """Write OUT.bodycheck.txt; a fault without its own written answer holds the video aside and stops.
        named-lines change 2 (Sam's Y, 23 Nov; rule 59): `named` alone no longer passes the list (GTA's 11 named in one
        go); each line needs its row in the film's notes ("## Exceptions"), read from `notes` (the notes' text)."""
        import waivers
        lines = self.lines()
        done, left = waivers.split(lines, notes or '') if lines else ([], [])
        rec = dict(video=os.path.basename(out), faults=lines, named=bool(lines and not left), critique=None, checked=asked(),
                   answered=len(done), made=os.path.getmtime(out) if os.path.exists(out) else None)
        _save(out, rec)
        print('\n'.join(lines) or f'body check ({self.label}): clean, every person, every drawing', flush=True)
        if lines and left:                        # rule 93: advice, never a stop; the video stays where it is
            print(f'Concerns (advice only, rule 93): {len(left)} of {len(lines)} body line(s) above, shown under the '
                  f'animatic; circled stills with why on Sam\'s ask', flush=True)

def _side(video):
    return video + '.bodycheck.json'


def _save(video, rec):
    with open(_side(video), 'w') as fh:
        json.dump(rec, fh, indent=1)


def load(video):
    try:
        return json.load(open(_side(video)))
    except (OSError, ValueError):
        return None


def copy_record(src, dst):
    """finish.py: the finished video carries its clean render's record (faults, names, critique)."""
    rec = load(src)
    if rec is not None:
        _save(dst, dict(rec, video=os.path.basename(dst), made=os.path.getmtime(dst)))


# BUILT-IN 103 | A story post (a scene cut from a finished film) needs no new checks or sign-off. | test: story_post_needs_no_checks
def send_faults(video):
    """Why this video may not go to Sam yet ([] = it may)."""
    if not os.path.exists(video) or os.path.getmtime(video) < START or not is_final(video):
        return []
    if os.path.basename(video).endswith('-story.mp4'):      # rule 96 (Sam, 2 Dec): a story post is cut from a finished film
        return []
    rec = load(video)
    if rec is None:
        return [f'{video}: body check DID NOT RUN on this video (advice only, rule 93)']
    out = []
    if rec.get('faults') and not rec.get('named'):
        out.append(f'{video}: {len(rec["faults"])} body fault(s) (advice only): say each under the animatic ("Checks:" line).')
    if not rec.get('critique'):
        out.append(f'{video}: no fresh-eye critique yet (advice only; rule 89)')
    return out


PLAIN_OK = ('diagram', 'chart', 'plain-ok')     # a file name holding one of these is not a film picture


def paper_faults(path):
    """Rule S7 while building (Sam, 3 Dec, permanent: "make sure that the paper filter that we use on our movies is
    present when you're building"): a still, crop or board for Sam must carry the paper look (house_look.for_sam on
    the whole frame, then crop; a film's still()). Measured on the picture itself (paperlook.grain_of: laid paper
    about 4 on a whole frame, 1.8 on a 2x crop; a clean drawing 0). [] or the one line saying why it is refused."""
    if os.path.splitext(path)[1].lower() not in ('.png', '.jpg', '.jpeg', '.webp'):
        return []
    if any(w in os.path.basename(path).lower() for w in PLAIN_OK) or not os.path.exists(path):
        return []
    import paperlook
    from PIL import Image
    g = paperlook.grain_of(Image.open(path).convert('RGB'))
    if g >= paperlook.MIN_GRAIN:
        return []
    return [f'{os.path.basename(path)}: no paper look (grain {g:.1f}, needs {paperlook.MIN_GRAIN}; rule S7, Sam 3 Dec): '
            'make it with house_look.for_sam on the whole frame (a film\'s still()), then crop']


def sendgate():
    """PreToolUse hook (SendUserFile): exit 2 with the reasons when a video may not go to Sam yet."""
    try:
        data = json.load(sys.stdin)
    except ValueError:
        return 0
    files = (data.get('tool_input') or {}).get('files') or []
    root = data.get('cwd') or os.getcwd()
    why = []
    for f in files:
        if os.path.splitext(f)[1].lower() in ('.mp4', '.mov', '.gif', '.webm'):
            why += send_faults(f if os.path.isabs(f) else os.path.join(root, f))
        why += paper_faults(f if os.path.isabs(f) else os.path.join(root, f))
        why += __import__('clipstamp').send_faults(f if os.path.isabs(f) else os.path.join(root, f))   # rule 99
        try:                                     # Vetoed lessons fix 1 (Sam's Y, 18 Dec): the pop finder's line
            why += __import__('popcheck').send_faults(f if os.path.isabs(f) else os.path.join(root, f))
        except Exception as e:
            why.append(f'pop record unreadable ({type(e).__name__}): python3 source/popcheck.py stamp CLEAN.mp4 VIDEO.mp4 1.1')
        try:                                     # Statement Three (Sam's Y, 23 Dec): flat 2D, circle hands
            why += __import__('flat2d').send_faults(f if os.path.isabs(f) else os.path.join(root, f))
        except Exception as e:
            why.append(f'house style record unreadable ({type(e).__name__}): python3 source/flat2d.py FILE')
        try:                                     # the prop sheet rule (Sam's Y, 7 Dec): new prop kinds looked at first
            why += __import__('propsheet').send_faults(f if os.path.isabs(f) else os.path.join(root, f))
        except Exception as e:
            why.append(f'prop sheet record unreadable ({type(e).__name__}): python3 source/propsheet.py status FILM')
        try:                                     # rule 104 (Sam, 17 Dec): clothes beside a real photo, full size
            why += __import__('garmentcheck').send_faults(f if os.path.isabs(f) else os.path.join(root, f))
        except Exception as e:
            why.append(f'garment record unreadable ({type(e).__name__}): python3 source/garmentcheck.py status')
    for f in files:                              # Sam, 21 Dec: every note's fix checked by its own detector before
        try:                                     # it goes to him; a FAIL is never sent as fixed
            why += __import__('fixcheck').send_faults(f if os.path.isabs(f) else os.path.join(root, f))
        except Exception as e:
            why.append(f'fix check unreadable ({type(e).__name__}): python3 source/fixcheck.py status FILM')
    if any(os.path.splitext(f)[1].lower() in ('.mp4', '.mov', '.gif', '.webm') for f in files):
        try:                                     # rule 98 (Sam's Y, 5 Dec): every touch looked at full size first
            why += __import__('touching').send_faults()
        except Exception as e:                   # the gate cannot read the touch record: that is itself a reason
            why.append(f'touch record unreadable ({type(e).__name__}): python3 source/touching.py pending')
    if why:                                      # rule 93 (Sam, 26 Nov; 9 Dec): the send always goes; concerns are listed
        print('Concerns under this send (advice only, rule 93; the file is sent):\n' + '\n'.join(why), file=sys.stderr)
        print(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'additionalContext':
              'ADVICE sent with the file (rule 93: nothing blocks a send). Put each concern in your message to Sam in plain words, '
              'on a "Checks:" line:\n' + '\n'.join(why)}}))
    return 0


def main(a):
    if a and a[0] == 'sendgate':
        __import__('hookran').ran('humancheck.py sendgate')
        sys.exit(sendgate())
    if len(a) >= 3 and a[0] == 'critiqued':
        video, pack = a[1], a[2]
        res = os.path.join(pack, 'result.md')
        rec = load(video)
        if rec is None:
            sys.exit(f'humancheck: {video} has no body check record')
        if not os.path.exists(res) or os.path.getmtime(res) < os.path.getmtime(video):
            sys.exit(f'humancheck: {res} is missing or older than the video: the critique must look at THIS video')
        rec['critique'] = os.path.relpath(pack, os.path.dirname(HERE))
        _save(video, rec)
        print(f'humancheck: critique recorded for {video}')
        return
    if len(a) >= 3 and a[0] == 'name':          # named-lines change 2: each line answered in the film's notes
        rec = load(a[1])
        if rec is None:
            sys.exit(f'humancheck: {a[1]} has no body check record')
        if '--film' not in a:
            sys.exit('humancheck: one reason for the whole list no longer names it (rule 59, Sam 23 Nov): answer each '
                     'line in the film\'s notes, then: humancheck.py name VIDEO --film FILM')
        import waivers
        film = a[a.index('--film') + 1]
        notes_p = os.path.join(os.path.dirname(HERE), 'notes', f'{film}.md')
        done, left = waivers.split(rec.get('faults') or [], open(notes_p).read() if os.path.exists(notes_p) else '')
        if left:
            print('\n'.join(waivers.todo_rows(left)))
            sys.exit(f'humancheck: {len(left)} line(s) without their own answer in {notes_p} (rows to fill above)')
        rec['named'], rec['answered'] = True, len(done)
        video = a[1]
        if rec.get('out') and video.endswith('.held.mp4'):   # every line answered: the held video goes back
            os.replace(video, rec['out'])
            if os.path.exists(_side(video)):
                os.remove(_side(video))
            video = rec['out']
            rec['video'] = os.path.basename(video)
        _save(video, rec)
        print(f'humancheck: {len(done)} line(s), each answered in the notes; say each in the message to Sam')
        return
    if len(a) >= 2 and a[0] == 'show':
        print(json.dumps(load(a[1]), indent=1))
        return
    print(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
