#!/usr/bin/env python3
"""MAP  touching: one person's hand on another person, any film, any turn (Sam's Y, 5 Dec, Huang-derful note 27: Jensen's
hand floated on Barlow's chest for the whole hug, because it was pasted over him by the scene's own code, with no idea
where his shoulder was; Sam: "a broader 'characters touching' tool ... so it can adapt to any situation", and "it would
need to advise me when it is time to learn something new").

How it works, for each frame:
  1. The touched person is placed and drawn first; `Placed` knows exactly how their body points land on the picture
     (the kit's own view maths: views.snap / views.project, the tile's sway turn, its shrink and paste).
  2. `spot()` finds the named place on that drawing (a shoulder, elbow, hand, hip, the neck, the back; left, right,
     near or far from the toucher) as a point on the picture, every frame, wherever they stand and however they turn.
  3. `reach()` turns that picture point back into a hand target in the toucher's own body frame (the inverse of the
     same maths) and puts the hand there (views.arm_to).
  4. After the toucher is drawn, `check()` measures where the hand really landed; more than TOL off the spot raises
     TouchFault and the frame is not made (no silent fallback: note 22's lesson). Too far to reach is a fault too.
  5. `on_top(...)`: when the toucher stands behind the touched person, the arm is hidden behind them and only the hand
     is drawn again over them (an arm round the shoulders; a hand on a back seen from in front stays hidden).
  6. `pull()`: the touched person gives a little with the touch (pulled in, pushed away): rule 5, weight.
  7. `thing_spot()` / `check_thing()`: the same for a thing in the set (armrest, ledge, bar, paper), given as the picture
     point or edge where it is drawn; reach, check, log and the full-size sheet are shared with people.
  8. `spread()` / `check_apart()`: two hands given one target are staggered, never mirrored on one dot. `check_side()`:
     a contact is met from the side the plan names, as the camera sees it.
  9. `glow()`: the see-through view (Sam, 6 Dec, note 61): the toucher's parts hidden behind or inside the other
     person tinted and outlined in a glow over the finished frame; `log(..., tile=, at=)` keeps what it needs, and
     the touch sheet shows every touch twice, as drawn and in the glow view (an arm through a chest shows at once).
  NEEDS LEARNING: a place or a kind of touch the tool cannot do yet raises NeedsLearning with a plain sentence for Sam
  (what it would first need to learn) and logs it in notes/learn/touching/needs.md; never a faked stand-in.

Rule 98 (Sam's Y, 5 Dec): before a clip goes to Sam, every moment where two people touch is saved full size and looked
at. `log()` records each touch (frames folder, time, point) as the frames are drawn; `sheet()` crops every logged
touch at full size into one picture; `looked()` marks it seen; humancheck's send gate refuses any video while a touch
record is unlooked (send_faults).

    python3 source/touching.py sheet FRAMES_DIR        the full-size touch sheet (FRAMES_DIR/touch-sheet.png)
    python3 source/touching.py looked FRAMES_DIR       after looking at it (refused until the sheet is newer than the log)
    python3 source/touching.py pending                 touch records not yet looked at
    (the glow view on any frame: glow(frame, the person's tile as pasted, x, y))
"""
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import views as V            # noqa: E402

TOL = 0.45                   # how far a hand may land from its spot, in hand widths (the house hand: 26 units across)
HAND_R = 26                  # the house circle hand's radius, person units
REC = os.path.join(ROOT, 'notes', 'logs', 'touch-sheets.jsonl')
NEEDS = os.path.join(ROOT, 'notes', 'learn', 'touching', 'needs.md')

# The places on a body the drawing knows (views.person's returned points), each with a lift (person units, up = -)
# so a hand rests ON the place, not inside it.
SPOTS = {'shoulder': (('shL', 'shR'), -16), 'elbow': (('elL', 'elR'), 0), 'hand': (('wrL', 'wrR'), 0),
         'hip': (('hipL', 'hipR'), 0), 'neck': (None, -40), 'back': (None, 150)}
WHICH = ('left', 'right', 'near', 'far', None)
LEARN = {   # places and touches asked for that the drawing does not know yet: what it would first need to learn
    'head': "the drawing does not report where the top of a person's head is, so a hand on a head (a pat, a ruffle) "
            "would first need the head's outline from every side",
    'face': "a hand on a face (a slap, a cheek held) would first need the face's outline turned with the head",
    'waist': "an arm round a waist would first need the body's sides at waist height, from every side",
    'pocket': "a hand in a pocket would first need pockets the hand can go into (drawn over the hand)",
    'wrist': "fingers wrapped round a wrist would first need hands with fingers, not the house circle hands",
    'knee': "a hand on a knee would first need where the knees are when someone sits",
}


class TouchFault(Exception):
    """A hand did not land on its spot: the frame is not made."""


class NeedsLearning(Exception):
    """A touch the tool cannot do yet. str() is a plain sentence for Sam."""


def needs_learning(what, why):
    msg = f"The touching tool can't yet do {what}: {why}."
    os.makedirs(os.path.dirname(NEEDS), exist_ok=True)
    seen = open(NEEDS, encoding='utf-8').read() if os.path.exists(NEEDS) else '# Touches asked for that need learning first (tell Sam)\n'
    if msg not in seen:
        with open(NEEDS, 'w', encoding='utf-8') as f:
            f.write(seen + f'- {time.strftime("%Y-%m-%d")}: {msg}\n')
    return NeedsLearning(msg)


class Placed:
    """One person as drawn on the picture: the tile they were drawn on (views.person at (fx, fy - 928 sr), scale sr,
    turned `yaw`, leaning `lean`, bobbing `bob`), turned `sway` degrees about (fx, fy), shrunk by k, pasted at (ox, oy).
    pts: views.person's returned points (person units about the neck base) once drawn."""

    def __init__(self, fx, fy, sr, yaw, sway=0.0, k=1.0, ox=0.0, oy=0.0, lean=0.0, bob=0.0, pts=None, name=''):
        self.fx, self.fy, self.sr, self.yaw, self.sway, self.k, self.ox, self.oy = fx, fy, sr, yaw, sway, k, ox, oy
        self.lean, self.bob, self.pts, self.name = lean, bob, pts, name
        self.ny = fy - 928 * sr + bob * sr                    # the neck base on the tile (held3d.body_point's Yn)
        deg, mir = V.snap(yaw)                                # facing left: the drawing is mirrored (views.person draws
        self.mir = -1.0 if mir and deg not in (0, 180) else 1.0   # it through a flipped frame, but returns the points
        # unflipped: Coplifting chat 9, the robber facing left: his hand drew ON the product, the check read it as 10
        # hand widths off). Front and back views are never mirrored (chat 8).

    def _turn(self, x, y, back=False):
        a = math.radians(self.sway if not back else -self.sway)        # PIL turns the tile anticlockwise on screen
        dx, dy = x - self.fx, y - self.fy
        return self.fx + dx * math.cos(a) + dy * math.sin(a), self.fy - dx * math.sin(a) + dy * math.cos(a)

    def screen(self, X, Y):
        """Person units (as views.person returns them) -> picture pixels."""
        x, y = self._turn(self.fx + X * self.mir * self.sr, self.ny + Y * self.sr)
        return self.ox + x * self.k, self.oy + y * self.k

    def units(self, sx, sy):
        """Picture pixels -> person units (the inverse of screen)."""
        x, y = self._turn((sx - self.ox) / self.k, (sy - self.oy) / self.k, back=True)
        return (x - self.fx) / self.sr * self.mir, (y - self.ny) / self.sr

    def body(self, sx, sy, depth=0.0):
        """Picture pixels -> a hand target in this person's torso frame (before the lean), `depth` units nearer the
        lens than the body's middle: the inverse of views.project for the drawn view."""
        X, Y = self.units(sx, sy)          # (units undoes the left-facing mirror; front and back are never mirrored)
        deg = V.snap(self.yaw)[0]
        a = math.radians(deg)
        x = X * math.cos(a) - depth * math.sin(a)
        z = X * math.sin(a) + depth * math.cos(a)
        y = Y - V._E[0] * depth
        return V.leaned((x, y, z), -self.lean)

    def point(self, key):
        return self.screen(*self.pts[key][:2])


PERCH_IN = 0.3      # a hand perched on a shoulder sits this share of the way from the shoulder joint to the neck
PERCH_SINK = 0.3    # its middle this many hand radii below the shoulder's drawn top line (the fingers over the top)


def perch(touched, tile, x, y):
    """Huang-derful note 61 (Sam, 6 Dec: "Huang's hands clip through the senator's shoulders rather than perch on top
    of them"): the shoulder joint lies at the shoulder's outer corner, so a hand put there (lifted a fixed amount) sat
    half off the body, cut by the outline. On the touched person's own drawing (their tile as pasted at (ox, oy)): the
    point PERCH_IN of the way in towards the neck, at the top line of the shoulder as drawn there, PERCH_SINK hand
    radii down: the hand rests ON the top of the shoulder. None if the drawing shows no shoulder line there."""
    import numpy as np
    (ax, ay), (bx, by) = touched.point('shL'), touched.point('shR')
    nx = (ax + bx) / 2
    px = x + (nx - x) * PERCH_IN
    a = np.asarray(tile)[..., 3]
    col = int(round(px - touched.ox))
    if not 0 <= col < a.shape[1]:
        return None
    r = HAND_R * touched.sr * touched.k
    top = int(max(0, y - touched.oy - 6 * r))
    rows = np.nonzero(a[top:int(y - touched.oy + 3 * r), col] > 128)[0]
    if not len(rows):
        return None
    return px, touched.oy + top + rows[0] + PERCH_SINK * r


def glow(frame, tile, ox, oy, col=(0, 230, 255)):
    """Note 61 (Sam, 6 Dec: "apply your glow visual tool to his arms so you can actually see how it goes through
    them"): the see-through view. Where the toucher's drawing (tile, pasted at (ox, oy)) is covered in the finished
    frame by someone else, its hidden part is tinted and outlined in a bright glow over the frame, so an arm's real
    path behind or through another body can be judged by eye. Returns a new RGB image (the frame is not changed)."""
    import numpy as np
    from PIL import Image, ImageFilter
    f = np.asarray(frame.convert('RGB')).astype(np.int16)
    t = np.asarray(tile.convert('RGBA'))
    H, W = f.shape[:2]
    x0, y0 = max(0, int(ox)), max(0, int(oy))
    x1, y1 = min(W, int(ox) + t.shape[1]), min(H, int(oy) + t.shape[0])
    sub = t[y0 - int(oy):y1 - int(oy), x0 - int(ox):x1 - int(ox)]
    mine = sub[..., 3] > 128
    seen = mine & (np.abs(f[y0:y1, x0:x1] - sub[..., :3].astype(np.int16)).max(-1) <= 40)   # (the paper look)
    hid = np.zeros((H, W), bool)
    hid[y0:y1, x0:x1] = mine & ~seen
    m = Image.fromarray((hid * 255).astype('uint8'))
    hid = np.asarray(m.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5))) > 0   # specks off
    full = np.zeros((H, W), bool)
    full[y0:y1, x0:x1] = mine
    fm = Image.fromarray((full * 255).astype('uint8'))
    edge = (np.asarray(fm.filter(ImageFilter.MaxFilter(5))) > 0) & ~(np.asarray(fm.filter(ImageFilter.MinFilter(3))) > 0)
    edge &= np.asarray(Image.fromarray((hid * 255).astype('uint8')).filter(ImageFilter.MaxFilter(7))) > 0
    out = f.astype(np.float32)
    c = np.array(col, np.float32)
    out[hid] = out[hid] * 0.55 + c * 0.45
    halo = np.asarray(Image.fromarray((edge * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(4))) / 255.0
    out = out * (1 - halo[..., None] * 0.8) + c * halo[..., None] * 0.8
    out[edge] = c
    return Image.fromarray(np.clip(out, 0, 255).astype('uint8'))


def spot(touched, where, which=None, toucher=None, tile=None):
    """The picture point of `where` on the touched person's drawing (they must be drawn: touched.pts).
    which: 'left' / 'right' (their own), 'near' / 'far' (from the toucher, a Placed), or None for the middle ones.
    tile: the touched person's drawing as pasted; a shoulder is then found as drawn (perch: on top, note 61)."""
    if where in LEARN:
        raise needs_learning(f'a hand on the {where}', LEARN[where])
    if where not in SPOTS:
        raise needs_learning(f"a touch on '{where}'", 'it is not a place the drawing knows (it knows: '
                             + ', '.join(SPOTS) + '); it would first need that place found on the body from every side')
    if which not in WHICH:
        raise needs_learning(f"'{which}' as a side", "sides are left, right, near or far")
    if touched.pts is None:
        raise TouchFault(f'{touched.name}: drawn first, so the touch can find the spot')
    keys, lift = SPOTS[where]
    if keys is None:                                          # the neck and the back: between the shoulders
        (ax, ay), (bx, by) = touched.point('shL'), touched.point('shR')
        x, y = (ax + bx) / 2, (ay + by) / 2
    else:
        pa, pb = touched.point(keys[0]), touched.point(keys[1])
        if which in ('near', 'far'):
            if toucher is None:
                raise TouchFault('near or far needs the toucher')
            tx = toucher.screen(0, 0)[0]
            near = min((pa, pb), key=lambda p: abs(p[0] - tx))
            x, y = near if which == 'near' else (pb if near is pa else pa)
        else:
            x, y = pa if which in ('left', None) else pb
    if where == 'shoulder' and tile is not None:
        p = perch(touched, tile, x, y)
        if p is not None:
            return p
    return x, y + lift * touched.sr * touched.k


def reach(j, side, toucher, target, shape='palm', pole='down', depth=0.0, amount=1.0):
    """Put the toucher's hand (side 'L' or 'R') on the picture point `target`; returns the target in body units.
    A spot further than the arm reaches is a fault (move them closer), never a stretched arm. `amount` below 1: the
    hand on its way there from where it hangs (the reach and the check apply once it lands: amount 1)."""
    p = toucher.body(target[0], target[1], depth)
    sh = j['sh' + side]
    if amount < 1.0:
        w = j.get('wr' + side) or sh
        p = tuple(a + (b - a) * amount for a, b in zip(w, p))
        far, arm = math.dist(p, sh), (V.F.UPPER + V.F.FORE) * 0.98
        if far > arm:
            p = tuple(a + (b - a) * arm / far for a, b in zip(sh, p))
        V.arm_to(j, side, p, pole, shape)
        return p
    far = math.dist(p, sh)
    arm = (V.F.UPPER + V.F.FORE) * 0.98 + V.F.HAND.get(shape, 14) if hasattr(V, 'F') else 1e9
    if far > arm * 1.04:
        raise TouchFault(f'{toucher.name}: the {"left" if side == "L" else "right"} hand cannot reach its spot '
                         f'({far * V.M_PER_UNIT:.2f} m from the shoulder, the arm reaches {arm * V.M_PER_UNIT:.2f} m): '
                         'stand them closer')
    V.arm_to(j, side, p, pole, shape)
    return p


SLEEVE = 30.0      # person units: half an arm's drawn width (the sleeve lies ON a shoulder line, not across it)


def drape(j, side, toucher, target, over, shape='palm', amount=1.0):
    """Note 61 (Sam, 6 Dec: the hands "clip through the senator's shoulders rather than perch on top of them"; the
    glow view showed both arms running down through the senators' chests, the elbows bent down by the 'down' pole).
    An arm laid over someone's shoulders from behind: the hand on `target` (perch() on the far shoulder), the elbow
    bent towards `over` (a picture point on the near shoulder's top line, perch() on the near side), raised by half a
    sleeve so the arm rests along the top of the shoulders. Returns the hand target in body units (as reach)."""
    lift = SLEEVE * toucher.sr * toucher.k
    p_over = toucher.body(over[0], over[1] - lift)
    p_hand = toucher.body(target[0], target[1])
    sh = j['sh' + side]
    mid = tuple((a + b) / 2 for a, b in zip(sh, p_hand))
    d = tuple(a - b for a, b in zip(p_over, mid))
    sg = -1 if side == 'L' else 1
    pole = (d[0] * sg, d[1], d[2] - 0.5 * (abs(d[0]) + abs(d[1])))     # and a little back: behind their neck
    return reach(j, side, toucher, target, shape=shape, pole=pole, amount=amount)


def hand_point(toucher, side):
    """The middle of the drawn hand on the picture: views.person reports the wrist; the hand's contact point lies
    figure.HAND[shape] further along the forearm (views.arm_to puts THAT point on the target)."""
    (wx, wy), (ex, ey) = toucher.pts['wr' + side][:2], toucher.pts['el' + side][:2]
    shape = (toucher.pts.get('hand') or {}).get(side, 'fist')
    off = V.F.HAND.get(shape, 14)
    n = math.hypot(wx - ex, wy - ey) or 1.0
    return toucher.screen(wx + (wx - ex) / n * off, wy + (wy - ey) / n * off)


# BUILT-IN 98 | A touch between two people is placed by the touching tool on the other person's own drawing; a missed hand is not drawn. | test: touching_lands_or_refuses
def check(toucher, side, target, who=''):
    """After the toucher is drawn (toucher.pts): the hand must be on its spot. Raises TouchFault (the frame is not made)."""
    if toucher.pts is None or ('wr' + side) not in toucher.pts:
        raise TouchFault(f'{toucher.name}: no hand drawn to check')
    hx, hy = hand_point(toucher, side)
    off = math.dist((hx, hy), target) / (2 * HAND_R * toucher.sr * toucher.k)
    if off > TOL:
        raise TouchFault(f"{toucher.name}'s {'left' if side == 'L' else 'right'} hand landed {off:.1f} hand widths "
                         f"from {who or 'its spot'} (at most {TOL}): the touch did not land")
    return off


def thing_spot(a, b=None, at=0.5):
    """A hand's spot on a THING in the set (Right first time, limit 2, Sam 5 Dec: "this does the same job between
    characters: combine them"). The thing is given as the picture point where it is drawn (a window's middle, a paper's
    corner) or as the two ends of its drawn edge (an armrest's front, a ledge, a bar), `at` how far along it (0..1;
    the middle by default). Returns the picture point to hand to reach(), check() and log(), the same as a place on a
    person. A span is met in its middle third only, so a hand never sits at the very end of an armrest."""
    if b is None:
        return a
    if not 0.33 <= at <= 0.67:
        raise TouchFault(f'a hand on a drawn edge belongs in its middle third (asked {at:.2f}): move it, or tell Sam the '
                         'edge is too short for the hand')
    return a[0] + (b[0] - a[0]) * at, a[1] + (b[1] - a[1]) * at


def check_thing(toucher, side, a, b=None, who=''):
    """After the toucher is drawn: the hand's middle must be on the thing, within TOL hand widths of the point, or of
    the middle third of the edge when two ends are given. Raises TouchFault (the frame is not made)."""
    if toucher.pts is None or ('wr' + side) not in toucher.pts:
        raise TouchFault(f'{toucher.name}: no hand drawn to check')
    if b is None:
        return check(toucher, side, a, who)
    hx, hy = hand_point(toucher, side)
    p, q = thing_spot(a, b, 0.33), thing_spot(a, b, 0.67)
    dx, dy = q[0] - p[0], q[1] - p[1]
    n2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((hx - p[0]) * dx + (hy - p[1]) * dy) / n2))
    off = math.dist((hx, hy), (p[0] + dx * t, p[1] + dy * t)) / (2 * HAND_R * toucher.sr * toucher.k)
    if off > TOL:
        raise TouchFault(f"{toucher.name}'s {'left' if side == 'L' else 'right'} hand landed {off:.1f} hand widths "
                         f"from the middle of {who or 'the thing it should be on'} (at most {TOL}): the touch did not land")
    return off


def spread(target, toucher, sides='LR', gap=1.7):
    """Right first time, limit 2 item 3 (Patriot 5 note 38: both hands drawn mirrored on one spot). Two hands given ONE
    target are not placed on the same dot: each gets its own, `gap` hand widths apart across the picture, the hand
    whose shoulder is further left on the picture taking the left one. Returns {side: picture point}."""
    if len(sides) == 1:
        return {sides[0]: target}
    w = gap * 2 * HAND_R * toucher.sr * toucher.k
    xs = {sd: toucher.screen(*toucher.pts['sh' + sd][:2])[0] if toucher.pts else (0 if sd == 'L' else 1) for sd in sides}
    left, right = sorted(sides, key=lambda sd: xs[sd])
    return {left: (target[0] - w / 2, target[1]), right: (target[0] + w / 2, target[1])}


def check_apart(toucher, sides='LR', least=1.0):
    """Two hands drawn on top of each other (a mirrored pose) are refused: their middles must be at least `least`
    hand widths apart on the picture."""
    if len(sides) < 2:
        return None
    (ax, ay), (bx, by) = (hand_point(toucher, sd) for sd in sides[:2])
    d = math.dist((ax, ay), (bx, by)) / (2 * HAND_R * toucher.sr * toucher.k)
    if d < least:
        raise TouchFault(f"{toucher.name}'s two hands landed {d:.1f} hand widths apart (at least {least}): "
                         'they are drawn mirrored on one spot')
    return d


def side_of(point, centre):
    """Which side of `centre` (a picture point: the middle of a seat, a body, a face) `point` lies, as the camera sees:
    'screen-left' or 'screen-right'."""
    return 'screen-left' if point[0] < centre[0] else 'screen-right'


def check_side(point, centre, want, who=''):
    """Right first time, limit 2 item 4 (Patriot 5 note 45, second; Open Wounds 27): a contact names the side it is met
    from as the camera sees it ('screen-left' / 'screen-right'): the head on the seat's left, the point to the side we
    face. Raises TouchFault when it is on the other side."""
    if want not in ('screen-left', 'screen-right'):
        raise needs_learning(f"a side called '{want}'", "sides here are 'screen-left' or 'screen-right', as the camera sees")
    got = side_of(point, centre)
    if got != want:
        raise TouchFault(f'{who or "the contact"} is on the {got} of its mark, it should be {want}')
    return got


def on_top(toucher_depth, touched_depth):
    """True when the toucher is further from the lens than the touched person: their arm goes behind them and only
    the hand is drawn again on top (an arm round the shoulders seen from in front)."""
    return toucher_depth > touched_depth


def hand_over(tile_img, toucher, sides, r=None):
    """A drawing (img -> None) of only the toucher's hands, cut from their own drawn tile, to lay over the touched person.
    tile_img: the toucher's tile as pasted (after the turn and shrink), pasted at (toucher.ox, toucher.oy)."""
    from PIL import Image, ImageDraw
    r = r or 1.15 * HAND_R * toucher.sr * toucher.k
    pts = [hand_point(toucher, s) for s in sides]

    def draw(img):
        m = Image.new('L', tile_img.size, 0)
        d = ImageDraw.Draw(m)
        for hx, hy in pts:
            x, y = hx - toucher.ox, hy - toucher.oy
            d.ellipse((x - r, y - r, x + r, y + r), fill=255)
        part = Image.new('RGBA', tile_img.size, (0, 0, 0, 0))
        part.paste(tile_img, (0, 0), m)
        img.alpha_composite(part, (int(toucher.ox), int(toucher.oy)))
    return draw


def pull(x, z, toward, amount):
    """The touched person's feet moved `amount` metres toward (+) or away from (-) the toucher at `toward` (x, z)."""
    dx, dz = toward[0] - x, toward[1] - z
    n = math.hypot(dx, dz) or 1.0
    return x + amount * dx / n, z + amount * dz / n


# ------------------------------------------------------------------------------- rule 98: every touch seen full size
def log(frames, t, point, who, tile=None, at=None, size=420):
    """Record a touch drawn into a frame (any process; one line each). The first in a folder opens a record that the
    send gate holds until the sheet is made and looked at. tile, at: the toucher's own drawing as pasted at `at`
    (Sam, 6 Dec, note 61: "build that into the project and make sure it's used for similar layering situations"): a
    window of it round the point is kept, so the sheet shows each touch again in the glow view (glow())."""
    os.makedirs(frames, exist_ok=True)
    first = not os.path.exists(os.path.join(frames, 'touches.jsonl'))
    row = {'t': round(t, 4), 'x': round(point[0], 1), 'y': round(point[1], 1), 'who': who}
    if tile is not None and at is not None:
        h = size // 2
        x0, y0 = int(point[0]) - h, int(point[1]) - h
        d = os.path.join(frames, 'touch-tiles')
        os.makedirs(d, exist_ok=True)
        name = f"{int(round(t * 10000)):08d}-{''.join(c if c.isalnum() else '_' for c in who)}.png"
        tile.crop((x0 - int(at[0]), y0 - int(at[1]), x0 - int(at[0]) + size, y0 - int(at[1]) + size)).save(
            os.path.join(d, name))
        row.update(tile=name, tx=x0, ty=y0)
    with open(os.path.join(frames, 'touches.jsonl'), 'a', encoding='utf-8') as f:
        f.write(json.dumps(row) + '\n')
    if first:
        _rec_add({'frames': os.path.abspath(frames), 'made': time.time(), 'looked': False})


def _recs():
    if not os.path.exists(REC):
        return []
    return [json.loads(ln) for ln in open(REC, encoding='utf-8') if ln.strip()]


def _rec_add(r):
    os.makedirs(os.path.dirname(REC), exist_ok=True)
    rs = [x for x in _recs() if x.get('frames') != r['frames']] + [r]
    with open(REC, 'w', encoding='utf-8') as f:
        f.write(''.join(json.dumps(x) + '\n' for x in rs))


def sheet(frames, fps=None, size=420, per_row=6):
    """Every logged touch cropped at full size round its point, in time order, into FRAMES/touch-sheet.png."""
    from PIL import Image, ImageDraw
    import glob
    logp = os.path.join(frames, 'touches.jsonl')
    rows = [json.loads(ln) for ln in open(logp, encoding='utf-8') if ln.strip()]
    files = sorted(glob.glob(os.path.join(frames, 'f*.png')))
    if fps is None:                                            # the frame number is t * fps: find fps from the names
        ns = [int(os.path.basename(f)[1:6]) for f in files]
        fps = next((c for c in (12, 24, 30, 10, 1000) if all(abs(r['t'] * c - round(r['t'] * c)) < 0.01 for r in rows)), 12)
        #  (0.01, was 1e-3: times are logged to 4 places, so a 30 fps render's 14.8333 x 30 missed by 0.001 and the
        #   sheet looked for 12 fps frames that were not there: "no touches logged", 5 Dec, scene-2 chat 4)
    crops = []
    for r in sorted(rows, key=lambda r: (r['t'], r['who'])):
        p = os.path.join(frames, f"f{int(round(r['t'] * fps)):05d}.png")
        if not os.path.exists(p):
            continue
        im = Image.open(p).convert('RGB')
        h = size // 2
        c = im.crop((int(r['x']) - h, int(r['y']) - h, int(r['x']) + h, int(r['y']) + h))
        g = None
        tp = os.path.join(frames, 'touch-tiles', r.get('tile', ''))
        if r.get('tile') and os.path.exists(tp):            # the same moment in the glow view: what of the toucher
            g = glow(im, Image.open(tp), r['tx'], r['ty'])  # is hidden behind or inside the other person
            g = g.crop((int(r['x']) - h, int(r['y']) - h, int(r['x']) + h, int(r['y']) + h))
            ImageDraw.Draw(g).text((6, 6), 'glow: hidden parts', fill=(255, 255, 255))
        ImageDraw.Draw(c).text((6, 6), f"{r['t']:.2f}s {r['who']}", fill=(255, 255, 255))
        crops.append((c, g))
    if not crops:
        return None
    n = len(crops)
    tall = 2 * size if any(g is not None for _, g in crops) else size
    out = Image.new('RGB', (size * min(per_row, n), tall * math.ceil(n / per_row)), (60, 60, 60))
    for i, (c, g) in enumerate(crops):
        out.paste(c, ((i % per_row) * size, (i // per_row) * tall))
        if g is not None:
            out.paste(g, ((i % per_row) * size, (i // per_row) * tall + size))
    dst = os.path.join(frames, 'touch-sheet.png')
    out.save(dst)
    blind = sum(1 for _, g in crops if g is None)
    if blind:                                       # note 61: every touch is seen in the glow view too
        print(f'touching: COULD NOT GLOW {blind} of {n} touches: logged without the toucher\'s drawing; pass '
              f'tile= (their tile as pasted) and at= (where) to touching.log')
    return dst


def looked(frames):
    frames = os.path.abspath(frames)
    s, lg = os.path.join(frames, 'touch-sheet.png'), os.path.join(frames, 'touches.jsonl')
    if not os.path.exists(s) or os.path.getmtime(s) < os.path.getmtime(lg):
        raise SystemExit('touching: make the sheet first (python3 source/touching.py sheet FRAMES), then look at it')
    rs = [r for r in _recs() if r.get('frames') == frames]
    _rec_add(dict(rs[0] if rs else {'frames': frames, 'made': time.time()}, looked=True, at=time.time()))


def send_faults():
    """humancheck's send gate: any video is held while a touch record is not looked at (rule 98)."""
    return [f"touches drawn in {r['frames']} not looked at full size (rule 98): python3 source/touching.py sheet "
            f"{r['frames']}, look at it, then python3 source/touching.py looked {r['frames']}"
            for r in _recs() if not r.get('looked') and os.path.exists(r.get('frames', ''))]


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['sheet']:
        print(sheet(a[1]) or 'touching: no touches logged there')
    elif a[:1] == ['looked']:
        looked(a[1]); print('touching: marked as looked at')
    elif a[:1] == ['pending']:
        print('\n'.join(send_faults()) or 'touching: nothing waiting')
    else:
        print(__doc__)
