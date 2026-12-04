"""The DWP error screen as a character (Sam, 30 Nov): the real 'Temporary disruption to some DWP online services'
page (references/dwp-screen/, Sam's four photos) on a big widescreen laptop-style lid with a thin black bezel, with
the house's human arms (limbs.py tube, circle hands) and legs. It has no face: it acts by rocking itself back and
forth on its feet (towards us to speak, `lean`) and with its arms and legs.

MAP
  page() ......... the web page itself, flat, 1600 x 1000 (16:10), drawn once from the photos' text and layout
  Rig ............ one view of the character: yaw (0 front, 90 side facing right, 180 back), lean (degrees, + = top
                   towards where the screen faces), arm pose, stance; draw(img, cam) paints it
  POSES .......... arm poses in the lid's own frame (shoulder, elbow, wrist per side)
  sheet() ........ the cast sheet (rule 38): front, side, back at one scale, then the talking rock as a numbered
                   strength row and two arm poses

    python3 source/dwp_screen.py sheet OUT.jpg
    python3 source/dwp_screen.py talk OUT.mp4     (a silent 5 s movement test: talking rock, shrug, hands up)
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import body as B          # noqa: E402  (the house limbs and circle hands are installed on import)
import limbs              # noqa: E402
from ink import curve     # noqa: E402

INK = (20, 16, 16)
SKIN = (233, 187, 152)
SHOE = (22, 20, 22)
SHIRT = (164, 192, 220)        # a faded blue casual shirt (Sam, 30 Nov: 'casual shirt and trousers')
TROUSERS = (178, 162, 130)     # stone-coloured chinos
BEZEL = (14, 14, 16)
LID_BACK = (58, 60, 66)        # the back of the lid: dark grey metal
LID_EDGE = (96, 98, 106)     # the lid's thin edges: lighter metal, so side-on it reads as a slab, not a pole
GOV_BLUE = (29, 112, 184)      # GOV.UK's blue (#1d70b8)
FONT = '/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf'

# The lid, in the character's own units (a standing person is about 1100 tall in these units)
HW, TOP, BOT, D = 330, 20, 440, 16          # half width, top, bottom (where the legs come out), half thickness
INSET = (11, 13, 24)                         # bezel: sides, top, chin (a laptop's thicker bottom edge)
PIVOT = (BOT, 0.0)                           # the lean turns about the bottom edge, over the hips
F = 1800.0                                   # how strong the perspective is (distance to the camera)


# ------------------------------------------------------------------------------------------------ the page
def _font(style, size):
    return ImageFont.truetype(FONT % style, size)


def _wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) > width and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    return lines + [cur]


def _crown(d, x, y, s, col):
    """The GOV.UK crown, simplified: a band, five points with balls, a cross on top."""
    d.rectangle([x, y + 0.62 * s, x + s, y + 0.8 * s], fill=col)
    pts = [(x, y + 0.62 * s)]
    for i, (px, py) in enumerate([(0.0, 0.25), (0.25, 0.42), (0.5, 0.18), (0.75, 0.42), (1.0, 0.25)]):
        pts += [(x + px * s, y + py * s)]
        if i < 4:
            pts += [(x + (px + 0.125) * s, y + 0.5 * s)]
    pts += [(x + s, y + 0.62 * s)]
    d.polygon(pts, fill=col)
    for px, py in [(0.0, 0.25), (0.25, 0.42), (0.75, 0.42), (1.0, 0.25)]:
        r = 0.06 * s
        d.ellipse([x + px * s - r, y + py * s - r - r, x + px * s + r, y + py * s + r - r], fill=col)
    d.rectangle([x + 0.46 * s, y - 0.02 * s, x + 0.54 * s, y + 0.2 * s], fill=col)
    d.rectangle([x + 0.4 * s, y + 0.04 * s, x + 0.6 * s, y + 0.1 * s], fill=col)


_PAGE = []


def page():
    """The page as Sam's photos show it: browser bar, the black GOV.UK header with 'Universal Credit', the blue line,
    the BETA banner, the heading in two lines and the four paragraphs, word for word, then white page."""
    if _PAGE:
        return _PAGE[0]
    Wp, Hp = 1600, 1000
    im = Image.new('RGB', (Wp, Hp), (255, 255, 255))
    d = ImageDraw.Draw(im)
    # browser: a tab strip and the address bar
    d.rectangle([0, 0, Wp, 34], fill=(222, 225, 230))
    d.rounded_rectangle([14, 6, 260, 40], 8, fill=(255, 255, 255))
    d.text((40, 13), 'Service unavailable', font=_font('Regular', 15), fill=(60, 64, 67))
    d.rectangle([0, 34, Wp, 74], fill=(255, 255, 255))
    for i, cx in enumerate((22, 50, 78)):
        d.ellipse([cx - 7, 47, cx + 7, 61], outline=(120, 124, 128), width=2)
    d.rounded_rectangle([104, 41, Wp - 120, 68], 13, fill=(241, 243, 244))
    d.text((126, 46), 'universal-credit.service.gov.uk/sign-in', font=_font('Regular', 16), fill=(60, 64, 67))
    d.line([0, 74, Wp, 74], fill=(210, 212, 216), width=2)
    # GOV.UK header
    d.rectangle([0, 75, Wp, 160], fill=(11, 12, 12))
    _crown(d, 214, 98, 34, (255, 255, 255))
    d.text((258, 95), 'GOV.UK', font=_font('Bold', 36), fill=(255, 255, 255))
    d.text((620, 102), 'Universal Credit', font=_font('Bold', 28), fill=(255, 255, 255))
    d.rectangle([200, 160, Wp - 200, 170], fill=GOV_BLUE)
    # BETA banner
    d.rectangle([200, 186, 262, 214], fill=GOV_BLUE)
    d.text((209, 190), 'BETA', font=_font('Bold', 19), fill=(255, 255, 255))
    f = _font('Regular', 19)
    x = 276
    for part, link in (('This is a new service - your ', False), ('feedback', True),
                       (' will help us to improve it.', False)):
        d.text((x, 190), part, font=f, fill=GOV_BLUE if link else (11, 12, 12))
        w = d.textlength(part, font=f)
        if link:
            d.line([x, 213, x + w, 213], fill=GOV_BLUE, width=2)
        x += w
    d.line([200, 228, Wp - 200, 228], fill=(177, 180, 182), width=2)
    # heading
    fh = _font('Bold', 92)                       # Sam, 3 Dec: pixelated from a distance: the joke must read at once
    y = 250
    for line in ('Temporary disruption', 'to some DWP online', 'services'):
        d.text((140, y), line, font=fh, fill=(11, 12, 12))
        y += 104
    # body
    fb = _font('Regular', 30)
    y += 30
    for para in ('We have taken some DWP online services offline as a precaution after we identified a cyber '
                 'incident affecting our systems.',
                 'We are working closely with the National Cyber Security Centre and Government Cyber Coordination '
                 'Centre to investigate and to bring services back online as quickly as possible and to minimise '
                 'any disruption.',
                 'Regular benefit and pension payments are not affected and will be paid as normal.',
                 'If an online service you need is unavailable, please try again later. As always, we will never '
                 'message you to ask for bank details or ask you to click on links.'):
        for line in _wrap(d, para, fb, 1320):
            d.text((140, y), line, font=fb, fill=(11, 12, 12))
            y += 38
        y += 20
    _PAGE.append(im)
    return im


# ------------------------------------------------------------------------------------------------ geometry
def _rot_lid(p, lean):
    """A point of the lid (or anything fixed to it: the arms) after the lean about the bottom edge."""
    x, y, z = p
    a = math.radians(lean)
    dy, dz = y - PIVOT[0], z - PIVOT[1]
    return (x, PIVOT[0] + dy * math.cos(a) + dz * math.sin(a), PIVOT[1] + dz * math.cos(a) - dy * math.sin(a))


def _view(p, yaw):
    """(x, y, z) in the character's frame (z out of the screen) to picture (X, Y) and depth (+ = nearer us)."""
    x, y, z = p
    a = math.radians(yaw)
    X, depth = x * math.cos(a) + z * math.sin(a), z * math.cos(a) - x * math.sin(a)
    k = F / (F - depth) if abs(math.cos(a)) > 0.8 else 1.0   # near side-on: flat (the rock shows as a tilt)
    # the house camera looks down a little (views._E, 0.14): nearer points sit lower, as the sitting kit draws them
    return (X * k, PIVOT[0] + (y + _elev() * depth - PIVOT[0]) * k), depth


def _elev():
    import views
    return views._E[0]


def _flat(p, yaw):
    """_view without perspective."""
    x, y, z = p
    a = math.radians(yaw)
    return (x * math.cos(a) + z * math.sin(a), y + _elev() * (z * math.cos(a) - x * math.sin(a)))


def _hull(pts):
    pts = sorted(set(pts))
    if len(pts) < 3:
        return pts
    def half(seq):
        h = []
        for q in seq:
            while len(h) >= 2 and ((h[-1][0] - h[-2][0]) * (q[1] - h[-2][1])
                                   - (h[-1][1] - h[-2][1]) * (q[0] - h[-2][0])) <= 0:
                h.pop()
            h.append(q)
        return h
    lo, up = half(pts), half(pts[::-1])
    return lo[:-1] + up[:-1]


def _perspective_coeffs(src, dst):
    """PIL's PERSPECTIVE data mapping the picture quad dst back onto the page quad src."""
    A, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    return np.linalg.solve(np.array(A, float), np.array(b, float)).tolist()


# ------------------------------------------------------------------------------------------------ arm poses
# per side (sx = -1 our left in the front view, +1 our right): shoulder, elbow, wrist in the lid's frame. Each shoulder
# sits ON the lid's side edge, its round top against the black side (Sam, 2 Dec: "the arms should come forward and
# attach to the black screen side itself. Currently they are behind the screen and liable to clip through it"; they
# started 14 inside the edge, behind the lid). Drawn after the lid when they come towards us (draw); arm_faults
ARMS_FRONT = True        # from the front the arms are drawn over the lid (False: behind it, as before 2 Dec)
SH_X = HW + 34             # the arm (w 31: about 70 units across) touches the side with its inner edge, never over the page


def _pose_down(sx):
    return (sx * SH_X, 250, 0), (sx * (HW + 46), 440, 24), (sx * (HW + 52), 596, 76)


def _pose_open(sx):          # palms out at waist height: 'what can I do?'
    return (sx * SH_X, 250, 0), (sx * (HW + 70), 430, 40), (sx * (HW + 210), 360, 80)


def _pose_up(sx):            # both hands up beside the top corners: the panicked 'I've been hacked'
    return (sx * SH_X, 230, 0), (sx * (HW + 150), 120, 30), (sx * (HW + 190), -40, 50)


def _pose_hips(sx):          # fists on the lid's bottom corners: indignant
    return (sx * SH_X, 250, 0), (sx * (HW + 140), 370, -20), (sx * (HW + 8), 420, 30)


# the talking rock's strengths (degrees the lid tips towards us about its bottom edge): Sam picks a number
LEAN = {1: 5, 2: 10, 3: 14, 4: 18, 5: 22, 6: 26}

def _pose_lap(sx):          # seated, hands resting on the thighs (drawn in front of the screen)
    return (sx * SH_X, 230, 0), (sx * (HW + 40), 400, 40), (sx * 150, LAP - 20, 110)   # hands resting on the seat beside the thighs, under the page


def _pose_chest(sx):        # both hands pressed to its chest: over the page's middle (line 2, "serious")
    return (sx * SH_X, 250, 0), (sx * 280, 362, 70), (sx * 99, 194, 15)   # flat on the page's middle


# Chat 5 poses: each was searched against the screen acting check (screencheck.py) and the house arm rules
# (elbow open past 45 degrees, no arm squashed, in front of the lid's face) in its own shot. The singles and the close-up fill the frame with the lid, so a hand out past its side is out of the picture: the
# gestures there come FORWARD, in front of the page's lower corners, towards her (drawn after the lid)
def _pose_explain(sx):      # one hand raised beside the lid, palm up, at the page's middle (line 4, "Well, I can-");
    # the film raises the hand on the side with room in the single (our left)
    return (sx * SH_X, 250, 0), (sx * 290, 340, 180), (sx * 250, 140, 230)


def _pose_shrug(sx):        # small shrug, palms up and out: elbows in at its sides, forearms out just past its sides
    # (held close, not forward: forward, the far hand hid behind the lid; wide, the near one left the single)
    return (sx * SH_X, 250, 0), (sx * 209, 588, 42), (sx * 493, 317, 80)


def _pose_plead(sx):        # both hands open, offered forward to her in front of the page's foot (line 8): the
    # close-up has no room beside the lid, and the 26-degree lean swings forward hands down, so they start high
    return (sx * SH_X, 250, 0), (sx * 250, 380, 150), (sx * 100, 180, 230)


def _pose_note(sx):         # holding the note out to her with both hands (line 10, Sam's pick 1, 3 Dec: half
    # risen, leaning over the desk): the hands at the note's near corners in front of the page's lower middle, the
    # arms nearly straight (the arms are short beside the lid: hands this close together reach only about 0.3 m
    # forward of its sides, so the reach comes from the rise and the lean; dwpd_note.py gap)
    # the far hand (+x) a little higher than the near one, so the sheet's face tips towards the lens (held level,
    # it showed edge-on as a thin strip at phone size)
    # (searched against screencheck's squashed-arm rule in the two-shot: the far arm, reaching in round the lid to
    # the page's middle, points nearly at the lens; its elbow high and back, its hand further out, it reads at 0.45)
    if sx > 0:
        # the far arm's elbow hangs DOWN and a little forward, the forearm up to the hand (Sam, 3 Dec: it was bent the
        # wrong way, the elbow up and back); searched for the least foreshortened arm with the elbow low in the two-shot (0.66 of its length)
        wr = (52, 290, 60)
        return (SH_X, 250, 0), ik((SH_X, 250, 0), wr, (0, 1, 1.5))[0], wr
    return (-SH_X, 250, 0), (-190, 320, 70), (-52, 334, 128)


ARM_UP, ARM_FORE = 188.0, 152.0
PICK = {}                   # sx: (elbow, wrist) in the lid frame, set by the film for the frame it draws (reaching to
#                             a thing it holds: dwpd's note on the desk); 'pick' falls back to the note pose


def _pose_pick(sx):
    if sx in PICK:
        return ((sx * SH_X, 250, 0),) + tuple(PICK[sx])
    return _pose_note(sx)


def ik(sh, target, pole):
    """Two-bone arm (ARM_UP, ARM_FORE) from the shoulder to the wrist target, the elbow bent towards `pole`: the
    (elbow, wrist) the rig keeps (a target out of reach: the straight arm towards it)."""
    S, T, P = (np.asarray(v, float) for v in (sh, target, pole))
    d = T - S
    L = np.linalg.norm(d) or 1e-9
    u = d / L
    if L >= ARM_UP + ARM_FORE - 1e-6:
        E = S + u * ARM_UP
        return tuple(E), tuple(E + u * ARM_FORE)
    a = (ARM_UP ** 2 - ARM_FORE ** 2 + L ** 2) / (2 * L)
    h = math.sqrt(max(0.0, ARM_UP ** 2 - a * a))
    p = P - u * (P @ u)
    p = p / (np.linalg.norm(p) or 1e-9)
    E = S + u * a + p * h
    return tuple(E), tuple(T)


# The sitting kit's 'upright' pose, moved into the screen's frame: its body frame has the hips at y 450, z 0. The lid
# is the body: it stands over the hips (z 0), its bottom edge on top of the kit's bottom (hips - R7 rise 70), so the
# thighs come forward IN FRONT of the screen and the lap shows (sat mid-lap, the lid hid the lap: legs read standing).
WAIST_INTO = 25             # the seated legs are cut this far up inside the lid, which is laid back over them


def _seat_sp():
    """Sam, 2 Dec: "Just take the legs you've built already before for a male character. Spray them this colour. And
    stick the screen on top where the torso is." Huw's own seated body from Disgraced (passed there, on the solid
    sitting body), his trousers and shoes in the screen's colours, cut clean at the screen's bottom edge."""
    import people
    sp = dict(people.load('disgraced')['huw'])
    sp.update(trousers=TROUSERS, shoe=SHOE, cut_top=BOT - WAIST_INTO)   # the waist runs up into the lid (Sam, 2 Dec:
    # "a gap" under the screen: cut at BOT + 4 its round top dropped below the edge; _seated_under_lid, waist_gap)
    # Sam, 2 Dec (notes/bare-seated-body-job.md): the bare seated male lower body kit, painted its chinos and shoes
    # (Huw's body drawn bare had a torn waist, a flat shelf bottom, splayed sagging thighs: its shirt is tucked, so the
    # bottom shows). solid_seat bare_seat; the sheet: source/bare_seat_sheet.py; kittest bare_seated_body
    sp.update(seat_solid='legs', bare_seat=True)
    return sp


SEAT_SP = _seat_sp()
LAP_DY, LAP_DZ = BOT + 70 - 450, 0
_JOINTS = {}
RISE_U = 0.6        # the half-rise (Sam's pick 1, 3 Dec: the screen half stands to hold the note out over the desk):
#                     the sitting kit's stand_up at this part, hips up 0.27 m and forward 0.25 m at the film's 1.5x


def seated_joints(rise=0.0):
    """The seated legs under the lid (rise 0), or half risen (rise 1: stand_up at RISE_U; in between, that far
    along). The floor stays put: the kit's own frame keeps the hips still and moves the floor (bob) and the feet (dz),
    so here the whole body is moved up by the hips' lift and forward by dz instead. '_off' is (up, forward) in units:
    the lid rides the hips by it (Rig)."""
    key = round(float(rise), 3)
    if key not in _JOINTS:
        import sitting as S
        sp = dict(SEAT_SP)
        seat = S.seat_for('office')
        if key <= 0:
            j = S.pose(sp, 'upright')
            up = fwd = 0.0
        else:
            j = S.realize(sp, seat, S.stand_up(sp, seat, RISE_U * key))
            up, fwd = seat.bob - j['bob'], j['dz']
            j['lean'], j['bob'], j['dz'] = 0.0, seat.bob, 0.0     # the lid is the trunk: it leans on its own
        for k, v in list(j.items()):                     # every 3D POINT of the pose, moved under the lid; never the
            # knee poles: they are directions (which way a knee bends); moved, the knees bent down to the floor
            if (isinstance(v, tuple) and len(v) == 3 and not k.startswith('knee_pole')
                    and all(isinstance(c, (int, float)) for c in v)):
                j[k] = (v[0], v[1] + LAP_DY - up, v[2] + LAP_DZ + fwd)
        if SEAT_SP.get('bare_seat'):                     # the kit's knees together and its seat under the thighs
            import solid_seat as SS                      # (kit_seat_y: the chair is drawn at the same seat)
            if key > 0:
                j['seat'] = None                         # risen: the thighs have left the seat
            j = SS.kit_joints(j, SEAT_SP)
        j['_off'] = (up, fwd)
        _JOINTS[key] = j
    return _JOINTS[key]


LAP = 508 + LAP_DY          # the seat's top (the kit's seat under the hips: hips 450 + R7 drop 58)
SEAT_H = 242                # the claimant chair's seat above the floor, in these units (0.45 m; 1 m is about 510)
FRONT_POSES = {'chest', 'plead', 'note', 'pick'}      # arms that cross in front of the screen: drawn after it

POSES = {'explain': _pose_explain, 'shrug': _pose_shrug, 'plead': _pose_plead, 'lap': _pose_lap, 'chest': _pose_chest, 'note': _pose_note, 'pick': _pose_pick, 'down': _pose_down, 'open': _pose_open, 'up': _pose_up, 'hips': _pose_hips}


# ------------------------------------------------------------------------------------------------ the character
def pose_of(p):
    """An arm pose: a name in POSES, or a move between two (from, to, u 0..1) as the film's acting eases them."""
    return _blend(*p) if isinstance(p, tuple) else POSES[p]


def is_front(p):
    """Does this arm cross in front of the screen (drawn after it)? A move counts as its nearer end."""
    if isinstance(p, tuple):
        return (p[1] if p[2] >= 0.5 else p[0]) in FRONT_POSES
    return p in FRONT_POSES


class Cam:
    """Character units to sheet pixels: (ox, oy) is where the character's (0, PIVOT) lands, k the scale."""
    def __init__(self, ox, oy, k):
        self.ox, self.oy, self.k, self.s, self.z = ox, oy, k, k, k

    def P(self, x, y):
        return self.ox + x * self.k, self.oy + (y - PIVOT[0]) * self.k

    def S(self, v):
        return v * self.k


class Rig:
    def __init__(self, yaw=0, lean=0.0, pose='down', stance=0, pose_r=None, seated=False, rise=0.0, twist=0.0,
                 between=None):
        self.yaw, self.lean, self.pose, self.stance, self.seated = yaw, lean, pose, stance, seated
        self.pose_r = pose_r or pose
        self.rise, self.twist, self.between = rise, twist, between   # between(p): drawn after the lid, before
        #                                                             the arms in front of it (the held note)
        self.up, self.fwd = seated_joints(rise)['_off'] if (seated and rise > 0) else (0.0, 0.0)

    def _rl(self, q):
        """A point of the lid (or the arms on it) after the lean, carried up and forward on the risen hips, and
        turned by `twist` degrees about the upright through the hips (towards her as it rises)."""
        x, y, z = _rot_lid(q, self.lean)
        y, z = y - self.up, z + self.fwd
        if self.twist:
            a = math.radians(self.twist)
            dz = z - self.fwd
            x, z = x * math.cos(a) + dz * math.sin(a), self.fwd + dz * math.cos(a) - x * math.sin(a)
        return (x, y, z)

    def _rl_inv(self, q):
        """The lid-frame point that _rl carries to the character-frame point q."""
        x, y, z = q
        if self.twist:
            a = math.radians(self.twist)
            dz = z - self.fwd
            x, dz = x * math.cos(a) - dz * math.sin(a), x * math.sin(a) + dz * math.cos(a)
            z = self.fwd + dz
        y, z = y + self.up, z - self.fwd
        a = math.radians(self.lean)
        dy, dz = y - PIVOT[0], z - PIVOT[1]
        return (x, PIVOT[0] + dy * math.cos(a) - dz * math.sin(a), PIVOT[1] + dz * math.cos(a) + dy * math.sin(a))

    def _arm3(self, sx):
        pose = pose_of(self.pose_r if sx > 0 else self.pose)
        sh, el, wr = (np.array(q, float) for q in pose(sx))
        # one true arm length in every pose (upper 188, forearm 152: under the rig's 210 / 170 with room for the
        # perspective of a hand reaching towards us); the poses give only the directions
        el = sh + (el - sh) / np.linalg.norm(el - sh) * 188
        wr = el + (wr - el) / max(np.linalg.norm(wr - el), 1e-9) * 152
        return [self._rl(tuple(q)) for q in (sh, el, wr)]

    def _leg3(self, sx):
        o = self.stance
        if self.seated:     # the lid's bottom edge on the seat; thighs forward along the seat, shins down (SEAT_H)
            return (sx * 64, BOT + 44, 10), (sx * 72, BOT + 52, 230), (sx * 68, LAP + SEAT_H - 34, 250)   # the lid stands on its lap
        return (sx * 62, BOT + 6, 0), (sx * (66 + o * 0.6), BOT + 230, 6), (sx * (62 + o), BOT + 440, 0)

    # one leg: limbs.py's own leg shape (thigh, knee, calf, ankle widths), through the projected joints
    def _tube(self, p, a, b, w0, w1, cap_b=False):
        a, b = np.array(a, float), np.array(b, float)
        d = b - a
        L = np.hypot(*d) or 1.0
        n = np.array([-d[1], d[0]]) / L
        pts = [a + n * w0, b + n * w1, b - n * w1, a - n * w0]
        B.Pen.poly(p, [tuple(q) for q in pts], TROUSERS, INK, 2.6)
        if cap_b:                                         # the round knee: a disc over the joint, outline outside only
            B.Pen.ell(p, b[0], b[1], w1 + 2, w1 + 2, TROUSERS, INK, 2.6)
            B.Pen.poly(p, [tuple(a + n * (w0 - 2.5) + d * 0.02), tuple(b + n * (w1 - 2.5)),
                           tuple(b - n * (w1 - 2.5)), tuple(a - n * (w0 - 2.5) + d * 0.02)], TROUSERS, None)

    def _seated_leg(self, p, sx):
        """Sam, 30 Nov: "Please ensure it has legs/butt/lower body compliant with our up to date sitting kit". The
        sitting kit's own seated lower body (views.seated_lower, R7: the bottom on the seat, thighs flat on it, the
        knee the thigh's round end, shins, shoes, one outline), on the kit's 'upright' pose, moved so the lid's bottom
        edge stands on the middle of the lap. Both legs at once (the first call)."""
        if sx != -1:
            return
        import views as V
        j = seated_joints(self.rise)
        order = 'RL' if math.sin(math.radians(self.yaw)) > 0 else 'LR'     # far leg first
        V.seated_lower(p, j, self.yaw, dict(SEAT_SP, cut_top=SEAT_SP['cut_top'] - self.up), order)

    def _shoe(self, p, sx):
        ax, ay, az = self._leg3(sx)[2]
        prof = [(-30, -6), (-30, 34), (92, 34), (100, 24), (86, 8), (40, 0), (14, -10)]   # (along, down): heel to toe
        pts = [_view((ax + bx, ay + dy, az + dz), self.yaw)[0] for bx in (-26, 26) for dz, dy in prof]
        hull = _hull([tuple(round(c, 2) for c in q) for q in pts])
        B.Pen.poly(p, curve(hull, 3), SHOE, INK, 2.4)

    def _chair(self, p):
        """The claimant's blue cantilever chair (Sam's photo 1): blue seat, chrome tube running down from the seat's
        front to the floor and back along it. The back rest rises behind the seat (Sam, 4 Dec)."""
        import solid_seat as SS                                     # the seat the legs rest on (S3e, 2 Dec: drawn
        st = seated_joints()['seat']                                # 78 lower, the knees hung over air)
        y0, fl = SS._seat_y(seated_joints()), LAP + SEAT_H
        V = lambda x, y, z: _view((x, y, z), self.yaw)[0]          # noqa: E731
        z0, z1 = LAP_DZ + st.rear, LAP_DZ + st.front + 20                         # the seat under the bottom and thighs
        for sx in (1, -1):                                          # far tube first
            x = sx * 120
            tube = [V(x, y0 + 14, z1 - 10), V(x, y0 + 60, z1 + 10), V(x, fl - 4, z1), V(x, fl - 4, z0 - 40)]
            B.Pen.line(p, tube, INK, 9.5)
            B.Pen.line(p, tube, (196, 200, 206), 6.0)
        # the back rest (Sam, 4 Dec: "the screen's chair doesn't have a back to it ... half complete"; photo 1: a tall
        # blue panel behind the sitter, rising from the seat's rear). It was left out because the big screen hides it;
        # its edges and top still show, and a chair is whole whether or not the page covers it. Drawn before the seat.
        back = [V(x, y, z) for x in (-150, 150) for y in (y0 - 320, y0 - 20) for z in (z0 - 30, z0 - 6)]
        B.Pen.poly(p, _hull([tuple(round(c, 2) for c in q) for q in back]), (62, 98, 176), INK, 2.4)
        for sx in (1, -1):                                          # the chrome stays holding the back to the seat (photo 1)
            post = [V(sx * 96, y0 + 18, z0 + 10), V(sx * 96, y0 + 4, z0 - 6), V(sx * 96, y0 - 70, z0 - 12)]
            B.Pen.line(p, post, INK, 9.5)
            B.Pen.line(p, post, (196, 200, 206), 6.0)
        seat = [V(x, y, z) for x in (-140, 140) for y in (y0, y0 + 26) for z in (z0, z1)]
        B.Pen.poly(p, _hull([tuple(round(c, 2) for c in q) for q in seat]), (62, 98, 176), INK, 2.4)

    def _leg(self, p, sx):
        if self.seated:
            return self._seated_leg(p, sx)
        hip, knee, ankle = (np.array(_view(q, self.yaw)[0]) for q in self._leg3(sx))
        u = np.linspace(0, 1, 40)[:, None]
        spine = (1 - u) ** 2 * hip + 2 * (1 - u) * u * (2 * knee - (hip + ankle) / 2) + u ** 2 * ankle
        s = np.linspace(0, 1, len(spine))
        hw = np.interp(s, [0, 0.2, 0.48, 0.62, 0.78, 1.0], [50, 48, 37, 39, 34, 27])   # limbs.py's own
        n = limbs._normals(spine)
        left, right = spine + n * hw[:, None], spine - n * hw[:, None]
        # the top of the leg is rounded (a hip under the lid's thin bottom edge): side-on the thigh is wider than
        # the lid is thick, and a flat-cut top showed beside it
        B.Pen.poly(p, [tuple(v) for v in np.vstack([left, right[::-1]])], TROUSERS, INK, 2.6)
        c0, r = spine[0], hw[0] - 1
        arc = [tuple(c0 + r * np.array([math.cos(t), math.sin(t)])) for t in np.linspace(math.pi, 2 * math.pi, 16)]
        B.Pen.poly(p, arc + [tuple(c0 + (r, 3)), tuple(c0 + (-r, 3))], TROUSERS, None)
        B.Pen.line(p, [tuple(c0 + (-hw[0], 0))] + arc + [tuple(c0 + (hw[0], 0))], INK, 2.6)
        # the shoe: a box from the ankle forward (towards where the screen faces), seen from this view
        ax, ay, az = self._leg3(sx)[2]
        prof = [(-30, -6), (-30, 34), (92, 34), (100, 24), (86, 8), (40, 0), (14, -10)]   # (along, down): heel to toe
        pts = [_view((ax + bx, ay + dy, az + dz), self.yaw)[0] for bx in (-26, 26) for dz, dy in prof]
        hull = _hull([tuple(round(c, 2) for c in q) for q in pts])
        B.Pen.poly(p, curve(hull, 3), SHOE, INK, 2.4)

    def _arm(self, p, sx):
        # the arm takes the perspective of its shoulder only (one scale for the whole arm): the strong perspective
        # that makes the rock read on the lid stretched hands reaching towards us past the arm check (forearm 182)
        j3 = self._arm3(sx)
        sh = _view(j3[0], self.yaw)[0]
        depth = _view(j3[0], self.yaw)[1]
        k = F / (F - depth) if abs(math.cos(math.radians(self.yaw))) > 0.8 else 1.0
        f0 = _flat(j3[0], self.yaw)
        el, wr = (tuple(a + (b - c) * k for a, b, c in zip(sh, _flat(q, self.yaw), f0)) for q in j3[1:])
        limbs.NO_CREASE[0] = True               # Sam, 3 Dec: a stray line at the elbow (the house crease sat outside the bend)
        try:
            B.arm(p, sh, el, wr, SHIRT, w=31)   # w=27 read thin beside the house legs (hunt 2)
        finally:
            limbs.NO_CREASE[0] = False
        B.gesture_hand(p, el, wr, 'open', SKIN)

    def arm_2d(self, sx):
        """One arm's shoulder, elbow and wrist in the character's picture units, exactly as _arm draws them."""
        j3 = self._arm3(sx)
        sh, depth = _view(j3[0], self.yaw)
        k = F / (F - depth) if abs(math.cos(math.radians(self.yaw))) > 0.8 else 1.0
        f0 = _flat(j3[0], self.yaw)
        el, wr = (tuple(a + (b - c) * k for a, b, c in zip(sh, _flat(q, self.yaw), f0)) for q in j3[1:])
        return sh, el, wr

    def arm_in_front(self, sx):
        """Is this arm drawn over the lid (so a hand inside its outline still shows)? The same order as draw()."""
        if 45 <= self.yaw % 360 <= 135:
            return sx < 0 or is_front(self.pose_r)
        return (ARMS_FRONT and math.cos(math.radians(self.yaw)) > 0) or is_front(self.pose_r if sx > 0 else self.pose)

    def marks(self, cam):
        """Where things land in the picture (for the acting check): the lid's top and bottom centres and each hand
        (L = our left in the front view, R = our right), by the same sums the drawing uses."""
        out = {k: cam.P(*_view(self._rl((0, y, D)), self.yaw)[0]) for k, y in (('top', TOP), ('bottom', BOT))}
        out['lid'] = [cam.P(*_view(self._rl((x, y, D)), self.yaw)[0])
                      for x, y in ((-HW, TOP), (HW, TOP), (HW, BOT), (-HW, BOT))]
        k = 1.0
        for name, sx in (('L', -1), ('R', 1)):
            j3 = self._arm3(sx)
            sh, depth = _view(j3[0], self.yaw)
            k = F / (F - depth) if abs(math.cos(math.radians(self.yaw))) > 0.8 else 1.0
            f0 = _flat(j3[0], self.yaw)
            wr = tuple(a + (b - c) * k for a, b, c in zip(sh, _flat(j3[2], self.yaw), f0))
            out[name] = cam.P(*wr)
        return out

    def _faces(self):
        """The lid's six faces (corners in the character's frame) with their outward directions."""
        xs, ys, zs = (-HW, HW), (TOP, BOT), (-D, D)
        c = lambda i, j, k: (xs[i], ys[j], zs[k])          # noqa: E731
        def rounded(z, flip, r=16):                      # a laptop lid's slightly rounded corners
            out = []
            for cx_, cy_, a0 in ((HW - r, TOP + r, -90), (HW - r, BOT - r, 0), (-HW + r, BOT - r, 90),
                                 (-HW + r, TOP + r, 180)):
                for a in np.linspace(a0, a0 + 90, 5):
                    out.append((flip * (cx_ + r * math.cos(math.radians(a))), cy_ + r * math.sin(math.radians(a)), z))
            return out
        return {'front': (rounded(D, 1), (0, 0, 1)),
                'back': (rounded(-D, -1), (0, 0, -1)),
                'left': ([c(0, 0, 0), c(0, 0, 1), c(0, 1, 1), c(0, 1, 0)], (-1, 0, 0)),
                'right': ([c(1, 0, 1), c(1, 0, 0), c(1, 1, 0), c(1, 1, 1)], (1, 0, 0)),
                'top': ([c(0, 0, 0), c(1, 0, 0), c(1, 0, 1), c(0, 0, 1)], (0, -1, 0)),
                'bottom': ([c(0, 1, 1), c(1, 1, 1), c(1, 1, 0), c(0, 1, 0)], (0, 1, 0))}

    def _lid(self, p):
        for name, (corners, nrm) in self._faces().items():
            n3 = self._rl(nrm)
            n3 = tuple(a - b for a, b in zip(n3, self._rl((0, 0, 0))))
            if _view(n3, self.yaw)[1] - _view((0, 0, 0), self.yaw)[1] <= 0.02:
                continue                                   # turned away from us
            pts = [_view(self._rl(q), self.yaw)[0] for q in corners]
            col = {'front': BEZEL, 'back': LID_BACK}.get(name, LID_EDGE)
            B.Pen.poly(p, pts, col, INK, 2.6)
            if name == 'front':
                self._screen(p)
            if name == 'back':                              # a thin hinge line along the bottom of the back
                y = BOT - 26
                B.Pen.line(p, [_view(self._rl(q), self.yaw)[0]
                               for q in ((HW - 40, y, -D), (-HW + 40, y, -D))], (44, 46, 51), 2.0)

    def _screen(self, p):
        sx_, st, sb = INSET
        corners = [(-HW + sx_, TOP + st, D), (HW - sx_, TOP + st, D), (HW - sx_, BOT - sb, D), (-HW + sx_, BOT - sb, D)]
        dst = [p.cam.P(*_view(self._rl(q), self.yaw)[0]) for q in corners]
        pg = page()
        x0, y0 = int(min(x for x, _ in dst)), int(min(y for _, y in dst))
        x1, y1 = int(max(x for x, _ in dst)) + 1, int(max(y for _, y in dst)) + 1
        tw = max(8, 2 * (x1 - x0))                      # Sam, 3 Dec: pixelated far off: shrink the page smoothly first
        if pg.width > tw:
            pg = pg.resize((tw, int(pg.height * tw / pg.width)), Image.LANCZOS)
        src = [(0, 0), (pg.width, 0), (pg.width, pg.height), (0, pg.height)]
        if x1 - x0 < 4 or y1 - y0 < 4:
            return
        local = [(x - x0, y - y0) for x, y in dst]
        warped = pg.transform((x1 - x0, y1 - y0), Image.PERSPECTIVE, _perspective_coeffs(src, local),
                              Image.BICUBIC).convert('RGBA')
        m = Image.new('L', warped.size, 0)
        ImageDraw.Draw(m).polygon(local, fill=255)
        warped.putalpha(m)
        p.img.alpha_composite(warped, (x0, y0))

    def _seated_under_lid(self, p):
        """The lid, then the seated legs in front of it, the waist reaching up INTO the lid: the legs are cut
        WAIST_INTO above the lid's bottom edge and the lid laid back over them, so the waist meets the screen along
        its whole width in every view (Sam, 2 Dec: "Make sure the waist connects to the screen, currently there is a
        gap": cut just under the edge, the waist's rounded top dropped away from the edge at its sides). Checked:
        waist_gap."""
        from scipy import ndimage
        before = np.asarray(p.img).copy()
        self._lid(p)
        lidded = np.asarray(p.img).copy()
        self._leg(p, -1)
        sil = ndimage.binary_fill_holes(np.abs(lidded.astype(int) - before).sum(-1) > 0)
        import solid_seat as SO                 # only what the lid really hides: the waist above its bottom edge (in
        L = SO.LAST                             # it), and the body behind its plane (z the far side of the lid); the
        m = L['m']                              # bottom seen from behind, the lap from the front stay over it
        far = np.cos(math.radians(self.yaw)) * np.where(m, L['zk'] - self.fwd, 0) < -D
        hid = m & ((np.where(m, L['ky'], 1e9) < BOT - self.up) | far)
        under = sil & ndimage.binary_dilation(hid, iterations=max(2, int(round(p.w(2.6)))) + 1)
        a = np.asarray(p.img).copy()
        a[under] = lidded[under]
        p.img.paste(Image.fromarray(a))

    def draw(self, img, cam):
        p = B.Pen(img, cam)
        limbs.NOJOIN[0] = True                     # the arms come from behind the lid's edge, not out of a body
        try:
            if self.seated:
                self._chair(p)
            if 45 <= self.yaw % 360 <= 135:               # side view (facing our right): far arm, legs, lid, near arm
                self._arm(p, 1)                    # (its +x side is the far one from this side)
                if not self.seated:
                    for sx in (1, -1):
                        self._leg(p, sx)
                self._seated_under_lid(p) if self.seated else self._lid(p)
                if self.between:
                    self.between(p)
                self._arm(p, -1)
                if is_front(self.pose_r):     # far arm crossing in front of the screen: over it, after
                    self._arm(p, 1)
            else:                                  # front and back: legs, then the arms on the lid's sides (in front
                for sx in (-1, 1):                 # of it from the front: they come forward; behind it from behind)
                    if not self.seated:
                        self._leg(p, sx)
                facing = ARMS_FRONT and math.cos(math.radians(self.yaw)) > 0
                front = [sx for sx in (-1, 1) if facing or is_front(self.pose_r if sx > 0 else self.pose)]
                for sx in (-1, 1):
                    if sx not in front:
                        self._arm(p, sx)
                self._seated_under_lid(p) if self.seated else self._lid(p)   # the lap comes forward in front
                if self.between:
                    self.between(p)
                for sx in front:
                    self._arm(p, sx)
        finally:
            limbs.NOJOIN[0] = False



# ------------------------------------------------------------------------------------------------ waist meets the lid
WAIST_GAP = 2           # picture dots: background showing between the lid's bottom edge and the waist under it
WAIST_TOP = 20          # units: the waist is the body this close under its cut (cut_top)
WAIST_BAND = 15         # units: the waist is the legs' dots this close under the lid's edge (the hips below it
                        # narrow in to the waist on their own: not a gap)


def waist_gap(yaw, lean=0.0, pose='lap', k=1.2, pose_r=None):
    """Sam, 2 Dec (the five-sides sheet on the bare seated kit): "Make sure the waist connects to the screen,
    currently there is a gap." Measured on the picture: drawn three times (whole; no legs; no legs and no lid), so the
    legs and the lid are each known dot by dot. A gap is the waist's top edge (the body within WAIST_TOP of its cut) seen open to the background
    (background straight above a leg dot that has legs either side) within WAIST_BAND units under the lid's bottom
    edge: the waist's rounded top showing below the edge. Returns (the deepest gap in dots, how many columns show one,
    the faults)."""
    from scipy import ndimage

    def pic(legs=True, lid=True):
        r = Rig(yaw, lean, pose, seated=True, pose_r=pose_r)
        if not legs:
            r._seated_leg = lambda p, sx: None
        if not lid:
            r._lid = lambda p: None
        img = Image.new('RGBA', (int(900 * k), int(1100 * k)), (238, 234, 226, 255))
        r.draw(img, Cam(450 * k, 520 * k, k))
        return np.asarray(img.convert('RGB')).astype(int)
    import solid_seat as SO
    full = pic()
    L = SO.LAST                                 # the legs' own dots as just drawn: the waist is the body within
    waist = ndimage.binary_dilation(            # WAIST_TOP units under its cut (the thighs' tops below are not it)
        L['m'] & (L['ky'] < SEAT_SP.get('cut_top', BOT) + WAIST_TOP), iterations=4)
    nol, none = pic(legs=False), pic(legs=False, lid=False)
    leg = np.abs(full - nol).sum(-1) > 40
    lid = ndimage.binary_fill_holes(np.abs(nol - none).sum(-1) > 40)
    # the legs' top edge facing up into the open: a leg dot with background straight above it and legs either side
    # (a side's outline has background beside it, so a waist narrowing up into the lid is no gap)
    bg = ~leg & ~lid
    up = np.zeros_like(leg)
    up[1:-1, 1:-1] = leg[1:-1, 1:-1] & bg[:-2, 1:-1] & leg[1:-1, :-2] & leg[1:-1, 2:]
    lb = np.where(lid.any(0), lid.shape[0] - 1 - np.argmax(lid[::-1], 0), -1)     # the lid's lowest dot per column
    yy = np.arange(leg.shape[0])[:, None]
    near = up & waist & (lb[None, :] >= 0) & (yy > lb[None, :]) & (yy <= lb[None, :] + WAIST_BAND * k)
    cols = np.where(near.any(0))[0]
    n = len(cols)
    depth = int(max((np.where(near[:, x])[0].min() - lb[x] - 1 for x in cols), default=0))
    if n <= WAIST_GAP:
        n, depth = 0, 0
    faults = ['waist gap: %d columns show background under the screen (up to %d dots)' % (n, depth)] if n else []
    return depth, n, faults


def arm_faults(yaw, lean=0.0, pose='lap', seated=True, k=0.62, pose_r=None):
    """Sam, 2 Dec: "the arms should come forward and attach to the black screen side itself. Currently they are
    behind the screen and liable to clip through it." Measured on the picture (drawn with and without arms, with and
    without the lid): seen from the front half (the page towards us), none of an arm may be hidden behind the lid;
    from every side, each arm seen must touch the lid (its shoulder on the lid's side, never floating free). Returns
    the faults."""
    from scipy import ndimage

    def pic(arms=True, lid=True):
        r = Rig(yaw, lean, pose, seated=seated, pose_r=pose_r)   # pose_r: the other arm's pose (the film's rows)
        if not arms:
            r._arm = lambda p, sx: None
        if not lid:
            r._lid = lambda p: None
        img = Image.new('RGBA', (int(1300 * k), int(1300 * k)), (238, 234, 226, 255))
        r.draw(img, Cam(650 * k, 620 * k, k))
        return np.asarray(img.convert('RGB')).astype(int)
    full, noarm, nolid, bare = pic(), pic(arms=False), pic(lid=False), pic(arms=False, lid=False)
    arm = np.abs(nolid - bare).sum(-1) > 40
    seen = np.abs(full - noarm).sum(-1) > 40
    lid = ndimage.binary_fill_holes(np.abs(noarm - bare).sum(-1) > 40)
    out = []
    if math.cos(math.radians(yaw)) > 0.2:
        inner = ndimage.binary_erosion(arm, iterations=4)     # the arm's own fill (its black outline on the black
        hid = int((inner & ~seen & lid).sum())                # frame changes nothing: not a hidden arm)
        if hid > 0.01 * max(1, arm.sum()):
            out.append('arms behind the screen: %d%% of the arms hidden by it' % round(100 * hid / arm.sum()))
    near = ndimage.binary_dilation(lid, iterations=3)
    lab, n = ndimage.label(seen)
    for i in range(1, n + 1):
        part = lab == i
        if part.sum() > 200 * k * k and not (part & near).any():
            out.append('arm off the screen: an arm seen not touching it')
    return out

# ------------------------------------------------------------------------------------------------ the sheet
def sheet(out):
    k = 0.62
    cells = [('Front', Rig(0)), ('Side', Rig(90)), ('Back', Rig(180))]
    cells += [(f'{n}  talking rock, front', Rig(0, LEAN[n])) for n in (1, 3, 6)]
    cells += [(f'{n}  talking rock, three-quarter', Rig(62, LEAN[n])) for n in (1, 3, 6)]
    cells += [("Shrug: 'what can I do?'", Rig(0, 6, 'open')), ("Hands up: 'hacked!'", Rig(0, -6, 'up')),
              ('Fists on corners: indignant', Rig(0, 0, 'hips', stance=14)),
              ("'Eye contact': turned to her, talking", Rig(22, LEAN[3])), ('Same, between words', Rig(22, 0)),
              ("Pleading to her: 'I am very damaged'", Rig(22, LEAN[6], 'open'))]
    cw, ch = 760, 900
    img = Image.new('RGBA', (cw * 3, ch * 5 + 60), (238, 234, 226, 255))
    d = ImageDraw.Draw(img)
    ft = _font('Bold', 44)
    d.text((24, 14), 'The DWP error screen: cast sheet (talking = rocking; arms and legs act)', font=ft, fill=INK)
    for i, (label, rig) in enumerate(cells):
        cx, cy = (i % 3) * cw + cw // 2, 60 + (i // 3) * ch
        oy = cy + 120 + (BOT - TOP + 60) * k
        rig.draw(img, Cam(cx, oy, k))
        d.text((cx - d.textlength(label, font=ft) / 2, cy + ch - 90), label, font=ft, fill=INK)
        d.line([((i % 3) * cw, cy), ((i % 3) * cw, cy + ch)], fill=(200, 196, 188), width=2)
    img.convert('RGB').save(out, quality=92)
    return out


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'sheet':
        print(sheet(sys.argv[2]))
    elif not (len(sys.argv) >= 3 and sys.argv[1] in ('talk', 'seated')):
        print(__doc__)


# ------------------------------------------------------------------------------------------------ movement test
def _blend(pa, pb, u):
    def f(sx):
        return tuple(tuple(a + (b - a) * u for a, b in zip(qa, qb)) for qa, qb in zip(pose_of(pa)(sx), pose_of(pb)(sx)))
    return f


def talk_test(out, seconds=5.0, fps=12):
    """A silent movement test (540 x 960, drawn on 12s like the films): it talks by rocking in on each burst of
    words (strength 3, 14 degrees), shrugs 'what can I do?', then throws its hands up."""
    import subprocess
    import tempfile
    tmp = tempfile.mkdtemp()
    keys = [(0.0, 'down'), (2.2, 'down'), (2.7, 'open'), (3.4, 'open'), (3.9, 'up'), (5.0, 'up')]
    for i in range(int(seconds * fps)):
        t = i / fps
        burst = max(0.0, math.sin(t * 2 * math.pi * 1.6)) * (1.0 if t < 3.6 else 0.3)
        lean = LEAN[3] * burst - (6 if t > 3.9 else 0)          # in on the words, back again between them
        for (t0, a), (t1, b) in zip(keys, keys[1:]):
            if t0 <= t <= t1:
                u = (t - t0) / (t1 - t0)
                u = u * u * (3 - 2 * u)
                break
        POSES['_now'] = _blend(a, b, u)
        img = Image.new('RGBA', (1080, 1920), (226, 230, 236, 255))
        ImageDraw.Draw(img).rectangle([0, 1352, 1080, 1920], fill=(196, 190, 180))   # the floor under its soles
        Rig(0, lean, '_now').draw(img, Cam(540, 950, 0.85))   # hands up stay in frame
        img.convert('RGB').resize((540, 960), Image.LANCZOS).save(f'{tmp}/{i:04d}.png')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(fps), '-i', f'{tmp}/%04d.png',
                    '-vf', 'fps=24', '-pix_fmt', 'yuv420p', '-c:v', 'libx264', out], check=True)
    return out


if __name__ == '__main__' and len(sys.argv) >= 3 and sys.argv[1] == 'talk':
    print(talk_test(sys.argv[2]))


def seated_test(out):
    """The screen seated on a plain seat block, turned so the page reads (the two-shot's risk: side-on it is a stick)."""
    tiles = [(35, 0, 'lap', None), (35, LEAN[3], 'chest', None), (35, LEAN[3], 'lap', 'note'), (35, LEAN[6], 'open', None)]
    img = Image.new('RGBA', (700 * len(tiles), 1000), (238, 234, 226, 255))
    for i, (yaw, lean, pose, pose_r) in enumerate(tiles):   # the note in the near hand only: the far one
        # reaching towards her ran end-on to the camera (forearm 48 of 152)
        cam = Cam(350 + 700 * i, 560, 0.62)
        p = B.Pen(img, cam)
        Rig(yaw, lean, pose, pose_r=pose_r, seated=True).draw(img, cam)
    img.convert('RGB').save(out, quality=90)
    return out


if __name__ == '__main__' and len(sys.argv) >= 3 and sys.argv[1] == 'seated':
    print(seated_test(sys.argv[2]))
