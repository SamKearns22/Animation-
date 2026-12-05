#!/usr/bin/env python3
"""MAP  attack: a leap onto someone, drawn: the attacker's path (pounce.plan), the victim's fall (pounce.knock) and the
drawing of both, as ONE piece a film calls (Right first time, cause and effect, 5 Dec: the tool was done but no film's
drawing used it, so each film still placed the wolf and the fall by hand, as Open Wounds did; Sam's notes 13: the wolves
went past the man yet he fell).

    a = Attack('wolf', sp, (x, d), t_hit, face=-1)   the victim sp stands at (x, d) facing -1 (left: the attacker comes
                                                     from the left) or +1; t_hit when the strike lands. Options: leap (m,
                                                     the spring's length), run (s of running in before the coil), mass
                                                     (kg), strike ('chest' or 'hips'), attacker_d (m nearer the lens).
    a.faults()                                       [plain words]: pounce.check and pounce.check_fall on what is drawn,
                                                     so the drawing and the checks can never disagree
    a.actors(t, L)                                   [(depth, draw(img))] for places.paint_with, or a.draw(img, L, t)
    a.victim_at(t) / a.strike_at(t)                  where the victim is, where the strike point is (x, d, z), metres

The strike spot is read off the victim's OWN drawn skeleton each frame (lying.from_views on the flat pose, or the 3D
body once lying), so the paws ride the chest down instead of a guessed line. Only a wolf is drawn (wolf.py): another kind
raises pounce.NeedsLearning with what the drawing would first need.

    python3 source/attack.py sheet OUT.png          the test strip (full size; a phone-size copy beside it)
"""
import math
import os
import sys

import numpy as np
from PIL import ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pounce as P          # noqa: E402

FEET = 928.0
WOLF_SHOULDER = 0.85        # m: the dire wolves' shoulder (Open Wounds: half a man)
UNITS = 200.0 / WOLF_SHOULDER   # wolf units a metre (the kit's s = 1 wolf stands 200 units at the shoulder)
PAW_AHEAD = 220.0           # wolf units: the forepaws ahead of the body middle at full stretch (wolf.pose 'leap', v 1)
PAW_UP = 110.0              # wolf units: the forepaws above the ground at lift 0 (leap, v 1)
RUN_V = 7.0                 # m/s: running in
DRAWN = ('wolf',)
RIDE_HI = 70.0   # wolf units of lift: riding his chest down below this, the wolf starts finding its feet
FIND = 0.3       # s it takes (it drops with him; a wolf's own legs reach the ground)


def mix_pose(a, b, k):
    """A wolf pose between a and b (wolf.pose dicts): numbers, pairs and dicts of pairs mixed; anything else from the
    nearer one."""
    def m(x, y):
        if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
            return x + (y - x) * k
        if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
            return tuple(m(p, q) for p, q in zip(x, y))
        if isinstance(x, dict) and isinstance(y, dict):
            return {n: m(x[n], y[n]) if n in x and n in y else (y.get(n, x.get(n))) for n in set(x) | set(y)}
        return y if k >= 0.5 else x
    return m(a, b)


def _ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


class Attack:
    def __init__(self, kind, sp, at, t_hit, face=-1, leap=2.6, run=0.8, mass=80.0, strike='chest', attacker_d=-0.25,
                 pal=0, seed=3):
        if kind not in DRAWN:
            raise P.NeedsLearning(f"The attack drawing can't yet draw a '{kind}': it would first need that animal drawn "
                                  f"side on in the kit's leap, ride and land poses (only {', '.join(DRAWN)} is drawn).")
        import lying
        self.lying = lying
        self.kind, self.sp, self.x0, self.d = kind, dict(sp), float(at[0]), float(at[1])
        self.face, self.t_hit, self.run, self.pal, self.seed = face, t_hit, run, pal, seed
        self.h = sp.get('height', 1.75)
        self.ad = self.d + attacker_d
        self.strike = strike
        self.facing = (float(face), 0.0)                    # lying's (fx, fz): x across, z = depth
        self._standing = self._spot_of(lying.from_views(__import__('views').standing(self.sp), self.sp, self.x0,
                                                        self.d, self.facing))
        tx, _, tz = self._standing
        start = (tx + face * leap, self.ad, 0.3)
        T = 0.45 * leap / 2.6 + 0.15                        # a longer spring takes longer in the air
        self.p = P.plan(kind, start, (tx, self.ad, tz), t_hit - T, t_hit, ride=2.0, target_at=self._target)
        self.fall = P.knock(self.p, mass, tz)
        self.fall.p = self.p
        self._t_find = None

    # ------------------------------------------------------------------ where things are
    def _spot_of(self, k):
        """The strike spot on a 3D body (lying.Body): the front of the chest (or the hips), (x, depth, height)."""
        pel, neck = np.asarray(k['pelvis'], float), np.asarray(k['neck'], float)
        u = 0.62 if self.strike == 'chest' else 0.05
        c = pel + (neck - pel) * u + np.asarray(k['fwd'], float) * 0.12
        return float(c[0]), float(c[2]), float(c[1])

    def victim_x(self, t):
        return self.x0 + self.fall.shift(t)[0] if t > self.t_hit else self.x0

    def victim_body(self, t):
        """('views', j) or ('3d', Body, surfaces): what the victim's drawing is at film time t."""
        x = self.victim_x(t)
        f = self.fall
        if t <= self.t_hit or not f.falls:
            import moves
            if t <= self.t_hit:
                return ('views', __import__('views').standing(self.sp))
            return ('views', moves.hit_react(self.sp, t, self.t_hit)[0])
        if f.thrown:
            return self.lying.thrown(self.sp, t, self.t_hit, x, self.d, self.facing)
        return self.lying.fall(self.sp, t, self.t_hit, x, self.d, self.facing, span=f.t_fall + 0.25)

    def _target(self, t):
        got = self.victim_body(t)
        k = self.lying.from_views(got[1], self.sp, self.victim_x(t), self.d, self.facing) if got[0] == 'views' else got[1]
        x, _, z = self._spot_of(k)
        return (x, self.ad, z)

    def strike_at(self, t):
        return self.p.at(t)

    def victim_at(self, t):
        return (self.victim_x(t), self.d)

    # ------------------------------------------------------------------ the checks, on what is drawn
    def faults(self, fps=30):
        f = self.fall
        down = None
        if f.falls:
            import moves
            down = self.t_hit + (moves.throw_times(self.h)[1] if f.thrown else f.t_fall)
        out = P.check(self.p, self._target, self.t_hit, fps=fps)
        out += P.check_fall(f, f.falls, self.t_hit, t_down=down, v_react=f.v0)
        return out

    # ------------------------------------------------------------------ drawing
    def _wolf_pose(self, t):
        """(body middle x, pose P) for the wolf at film time t."""
        import wolf as WF
        p, ph = self.p, self.p.phase(t)
        sx, _, sz = p.at(t)
        mid = lambda x_: x_ - (-self.face) * PAW_AHEAD / UNITS        # it faces the victim: -self.face
        if ph == 'wait':
            x_coil = mid(p.start[0])
            t_coil = p.t_launch - p.coil
            if t < t_coil - self.run:
                return x_coil - (-self.face) * RUN_V * self.run, WF.pose('stand')
            back = RUN_V * (t_coil - t)
            return x_coil - (-self.face) * back, WF.pose('run', (self.run * RUN_V - back) * UNITS)
        if ph == 'coil':
            return mid(p.start[0]), WF.pose('leap', 0.0, lift=-p.body_drop(t) * UNITS)
        if ph == 'air':
            v = (t - p.t_launch) / p.T
            return mid(sx), WF.pose('leap', 0.3 + 0.7 * v, lift=sz * UNITS - PAW_UP)
        lift = sz * UNITS - PAW_UP                                     # riding: paws on the chest
        t_find = self._find_feet()                                     # his chest down past RIDE_HI: the wolf's hind
        k = (t - t_find) / FIND                                        # paws find the ground over FIND seconds (it
        if k <= 0:                                                     # falls too: never a one-frame drop)
            return mid(sx), WF.pose('leap', 1.0, lift=lift)
        if k < 1:
            return mid(sx), mix_pose(WF.pose('leap', 1.0, lift=max(lift, 0.0)), WF.pose('land', 0.0), _ease(k))
        return mid(sx), WF.pose('land', min(1.0, (t - t_find - FIND) / 0.5))

    def _find_feet(self):
        if self._t_find is None:
            t = self.t_hit
            while t < self.t_hit + 3.0 and self.p.at(t)[2] * UNITS - PAW_UP > RIDE_HI:
                t += 1 / 120
            self._t_find = t
        return self._t_find

    def _draw_wolf(self, img, L, t):
        import wolf as WF
        from satire_style import Cam as SCam, Ctx
        x, Pw = self._wolf_pose(t)
        s = WOLF_SHOULDER * L.ppm(self.ad) / 200.0
        px, py = L.p(x, self.ad, 0.0)
        X = WF.house_ctx(Ctx(ImageDraw.Draw(img), SCam(540, 960, 1.0, 1), ol=max(1.0, 5.0 * s)), s, s * 200.0 / WOLF_SHOULDER)
        WF.shadow(X, px, py, s, -self.face, Pw)
        WF.draw(X, px, py, s, -self.face, self.pal, Pw, seed=self.seed)
        if self.p.phase(t) in ('air', 'ride', 'done') and t >= self.p.t_launch:      # the spring's dust
            WF.dust(X, L.p(self.p.start[0], self.ad, 0)[0], py, s, t - self.p.t_launch, seed=self.seed)

    def _draw_victim(self, img, cam3, t):
        got = self.victim_body(t)
        x = self.victim_x(t)
        if got[0] == 'views':
            self.lying.stand(img, cam3, self.sp, x, self.d, self.facing, got[1], t)
        else:
            self.lying.draw(img, cam3, got[1], self.sp, t, surfaces=got[2])

    def actors(self, t, L):
        cam3 = level3d(L)
        return [(self.d, lambda img: self._draw_victim(img, cam3, t)), (self.ad, lambda img: self._draw_wolf(img, L, t))]

    def draw(self, img, L, t):
        for _d, fn in sorted(self.actors(t, L), key=lambda a: -a[0]):
            fn(img)


def level3d(L):
    """A level camera (places.LevelCam) as a 3D set camera (lying's bodies and floor-placed people need one)."""
    import sets
    return sets.Cam((0.0, L.up, 0.0), (0.0, L.up, 1.0), focal=L.L, shake=(L.c - 540.0, L.hz - 960.0))


# ---------------------------------------------------------------------------------------------- the test strip
def test_frame(t, a=None, L=None):
    """One 1080 x 1920 frame of the test attack (Huang-derful's Huang, a wolf from the left) at time t."""
    from PIL import Image
    import places as PL
    a = a or test_attack()
    L = L or PL.LevelCam(1.0, 1150.0, 1400.0)
    img = Image.new('RGBA', (1080, 1920), (226, 220, 206, 255))
    d = ImageDraw.Draw(img)
    gy = L.p(0, a.d, 0)[1]
    d.rectangle([0, int(L.hz), 1080, 1920], fill=(176, 160, 132, 255))
    d.line([(0, gy), (1080, gy)], fill=(150, 134, 108), width=2)
    a.draw(img, L, t)
    return img.convert('RGB')


def test_attack():
    import castsheet as C
    cast, _ = C._setup('huang', None)
    return Attack('wolf', cast['huang'], (0.35, 4.2), 1.5, face=-1)


def sheet(out, times=(0.6, 1.0, 1.2, 1.4, 1.5, 1.62, 1.75, 1.9, 2.1, 2.5)):
    from PIL import Image
    a = test_attack()
    tiles = [test_frame(t, a).crop((0, 600, 1080, 1500)) for t in times]
    W, H = tiles[0].size
    full = Image.new('RGB', (W * 5, H * 2), 'white')
    for i, tl in enumerate(tiles):
        full.paste(tl, ((i % 5) * W, (i // 5) * H))
        ImageDraw.Draw(full).text(((i % 5) * W + 12, (i // 5) * H + 12), f'{times[i]:.2f} s', fill=(0, 0, 0))
    full.save(out)
    return a.faults()


if __name__ == '__main__':
    if sys.argv[1:2] == ['sheet']:
        print('\n'.join(sheet(sys.argv[2])) or 'checks: fine')
    else:
        print(__doc__)
