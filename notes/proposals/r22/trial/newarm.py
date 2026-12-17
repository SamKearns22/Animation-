"""R22 trial (Sam's Y, 17 Dec): the planned arm, patched in at run time; source/ untouched.
`install()` swaps three things inside limbs while a trial picture is drawn:
  1. _arm_spine's widths: the measured body's profile per view (notes/plans/r22-arms.md): front on even from the
     shoulder to the elbow, the forearm as wide as the elbow for its top half, then in to the wrist; side on the top
     (the shoulder muscle) 1.6 x the elbow. Turned views blend by how far round they are. Clothes add their ease.
  2. _one_line: the arm's fill is no longer faded into the body over its top: the whole arm shows, shoulder to wrist.
     Its ink over the body still starts only at the armpit (no line across the top: one flowing body).
  3. ARMPIT: the line over the body starts at the armpit fold (0.2 of the upper arm), full by 0.35.
Circle hands kept (Sam, 17 Dec)."""
import math
import sys
sys.path.insert(0, 'source')
import numpy as np
import limbs

YAW = [0.0]                  # set by the sheet before each person is drawn
EASE = {'suit': 1.15, 'jacket': 1.15, 'hoodie': 1.15}   # loose sleeves; shirt, polo, dress 1.08 (pattern ease)
# the measured profile, as multiples of the front mid-upper-arm half width, at: shoulder joint, deltoid (0.3 of the
# upper arm), mid upper arm, elbow, forearm (0.3 down it), wrist
FRONT = [1.15, 1.05, 1.00, 0.95, 0.97, 0.62]   # 1.15 at the joint: the body's shoulder rounds over it (body.ARM_TOP)
SIDE = [1.35, 1.60, 1.22, 1.00, 0.94, 0.66]
UP_SIDE = 0.45            # side on the shoulder muscle reaches up to the shoulder's top: the arm starts this x w higher
W_FRONT = {}
FAR = {45: 1, 135: -1}     # turned views: the side (sign of the shoulder's x) whose arm is behind the body                 # person -> front mid-upper half width (person units), from the measured shares


def target_w(sp, sw):
    """Half width of the upper arm, front on: 0.177 (man) / 0.165 (woman) of the shoulder width, plus clothes."""
    share = 0.165 if sp.get('sex') == 'woman' else 0.177
    return 0.5 * share * sw * EASE.get(sp.get('outfit'), 1.08)


_old = {}


def _arm_spine(sh, el, wr, w, bulge=0.0):
    spine, hw, fold, k_el, turn = _old['spine'](sh, el, wr, w, bulge)
    s = np.linspace(0, 1, len(spine))
    s_el = k_el / (len(spine) - 1)
    k = abs(math.sin(math.radians(YAW[0])))
    far = FAR.get(int(YAW[0])) == (1 if sh[0] > 0 else -1)
    prof = [(1 - k) * f + k * sd for f, sd in zip(FRONT, SIDE)]
    if abs(YAW[0]) > 150:                        # from behind: the back's own outline rounds over today's arm top
        top = 34.5 / w                           # (body.ARM_TOP); the arm fills out to its new width lower down
        prof = [top, min(top * 1.0, prof[1])] + prof[2:]
    if far:                                      # the far arm, turned: its top tucks under the far shoulder's line
        prof = [0.80, 0.90] + FRONT[2:]          # (the body's outline is the shoulder there; no hump over it)
    at = [0.0, 0.3 * s_el, 0.55 * s_el, s_el, s_el + 0.3 * (1 - s_el), 1.0]
    new = w * np.interp(s, at, prof)
    fold_k = 1 - 0.22 * fold * np.exp(-((s - s_el) / 0.1) ** 2)
    hw = new * fold_k
    up = k ** 4 * UP_SIDE * w                  # side on only: turned, the far arm would poke over the shoulder
    if up > 1:                                   # extend the arm's top up its own line (above the joint)
        d = spine[1] - spine[0]; d = d / (np.linalg.norm(d) or 1.0)
        n = 4
        ext = np.array([spine[0] - d * up * (n - i) / n for i in range(n)])
        spine = np.vstack([ext, spine]); hw = np.r_[np.full(n, hw[0]), hw]; k_el += n
    return spine, hw, fold, k_el, turn


def _one_line(a, fill, zone, taper, inside, band, ow):
    out, kept = _old['one'](a, fill, zone, taper, inside, band, ow)
    # undo the fill's fade: keep the arm's fill fully wherever it is fill (its edge ink stays as the kit decided)
    import cv2
    d = cv2.distanceTransform(fill.astype(np.uint8), cv2.DIST_L2, 3)
    solid = fill & (d > band)
    out = out.copy()
    out[solid] = a[solid]
    return out, kept


def install():
    if _old:
        return
    _old['spine'], _old['one'], _old['armpit'] = limbs._arm_spine, limbs._one_line, limbs.ARMPIT
    limbs._arm_spine, limbs._one_line, limbs.ARMPIT = _arm_spine, _one_line, (0.2, 0.35)


def uninstall():
    if _old:
        limbs._arm_spine, limbs._one_line, limbs.ARMPIT = _old['spine'], _old['one'], _old['armpit']
        _old.clear()


ARMPIT_FRONT = (0.2, 0.35)       # front on: the line over the body starts at the armpit fold
ARMPIT_SIDE = (-0.12, -0.05)     # side on: both edges run up into the shoulder; only the arm's very top stays open


def set_yaw(yaw):
    """Before each person: the view's widths, and where the arm's edges over the body start."""
    YAW[0] = yaw
    if _old:
        k = abs(math.sin(math.radians(yaw))) ** 2
        limbs.ARMPIT = tuple((1 - k) * f + k * s for f, s in zip(ARMPIT_FRONT, ARMPIT_SIDE))
