#!/usr/bin/env python3
"""MAP  pounce: any leap, pounce or attack by an animal or a person: a wolf's spring, a dog, a big cat, a man leaping
from a rooftop, a tackle (Sam, 4 Dec, Right first time, "Cause and effect": Open Wounds note 13, the wolves jumped OVER
the man and went past him, yet he fell; "it really is a job about all pouncing, leaping, animal attack, not just wolves").

The tool holds what the film used to place by hand (rule 5, physical things behave physically; the tools hold the limits):

  plan(kind, start, target, t_launch, t_hit)   a Pounce: coil, spring, ballistic flight that ENDS on the target's strike
                                               spot at t_hit (so it cannot go past), then `ride` on the target.
  Pounce.at(t)                                 the strike point (the paws, jaws, hands or shoulder that make contact):
                                               (x, depth, height) in metres in the film's own world, every frame.
  Pounce.phase(t)                              'wait', 'coil', 'air', 'ride' (never 'air' outside launch..hit: no float).
  Pounce.body_drop(t)                          how far the body crouches (m) in the coil, for the drawing to squash.
  knock(p, mass, strike_h)                     the VICTIM's side (Fall): how hard the hit shoves them (momentum), whether it
                                               topples them, how far they slide, how long the fall takes, every frame
  check_fall(f, falls, t_react, ...)           [faults]: they move only after contact, no faster than the attacker, a fall
                                               no quicker than gravity, and a drawn fall matches what the hit could do
                                               (too light to knock a man down; too heavy to stay up)
  check(p, target_at, t_react)                 [faults in plain words]: the strike lands on the target at t_hit; it never
                                               passes the target first; the victim reacts only after contact; the ride
                                               stays on the target; the jump is one the kind of animal can make; the
                                               coil and flight last long enough to be read (readtime).

`target_at(t)` is the target's strike spot (x, depth, height) at time t: the film gives where the victim's chest, hips or
back is, from the victim's own drawing (touching.spot gives the picture point of a place on a drawn body).
A kind the tool does not know raises NeedsLearning with a plain sentence (what it would first need), never a guess.

    python3 source/pounce.py demo            prints the arcs of a wolf, a cat and a man
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

G = 9.81                      # m/s squared
TOL = 0.25                    # m: the strike lands this near its spot (about a hand's width across: forepaws, hands)
RIDE_TOL = 0.35               # m: while riding the victim down, the strike spot stays this near their spot
# what each kind can do (m, m/s): longest leap on the flat, launch speed it can give, how long it needs to coil
KINDS = {
    'wolf':     dict(reach=4.0, speed=8.5, coil=0.35, mass=40),
    'dog':      dict(reach=3.0, speed=7.5, coil=0.30, mass=30),
    'cat':      dict(reach=5.5, speed=10.0, coil=0.45, mass=100),    # lion, leopard, tiger
    'monkey':   dict(reach=3.0, speed=7.0, coil=0.30, mass=20),
    'bird':     dict(reach=8.0, speed=14.0, coil=0.25, mass=3),      # a swoop (it glides: the arc is a dive)
    'human':    dict(reach=2.8, speed=6.5, coil=0.40, mass=80),      # a tackle, a leap onto someone, a flying kick
    'snake':    dict(reach=1.0, speed=5.0, coil=0.40, mass=10),
    # blows (see blow()): `mass` is what actually arrives, the fist or foot plus the arm or leg and some body behind it
    'jab':      dict(blow=True, speed=6.0, mass=2.5),
    'punch':    dict(blow=True, speed=8.0, mass=5.0),
    'haymaker': dict(blow=True, speed=9.0, mass=8.0),      # a big swing with the whole body behind it
    'kick':     dict(blow=True, speed=10.0, mass=6.0),
    'flying kick': dict(blow=True, speed=11.0, mass=20.0),  # a leap with a foot out: the body arrives with the foot
}


class NeedsLearning(Exception):
    """A kind of attack the tool cannot do yet. str() is a plain sentence for Sam."""


class Pounce:
    def __init__(self, kind, start, target, t_launch, t_hit, ride=0.0, target_at=None):
        self.kind, self.start, self.target = kind, tuple(start), tuple(target)
        self.t_launch, self.t_hit, self.ride, self.target_at = t_launch, t_hit, ride, target_at
        self.coil = KINDS[kind]['coil']
        T = t_hit - t_launch
        self.T = T
        dz = target[2] - start[2]
        self.vz = dz / T + G * T / 2                      # the vertical launch speed that ends at the target's height

    def phase(self, t):
        if t < self.t_launch - self.coil:
            return 'wait'
        if t < self.t_launch:
            return 'coil'
        if t < self.t_hit:
            return 'air'
        return 'ride' if t <= self.t_hit + self.ride else 'done'

    def at(self, t):
        """The strike point at time t."""
        if t <= self.t_launch:
            return self.start
        if t >= self.t_hit:
            if self.target_at is not None and t <= self.t_hit + self.ride:
                return tuple(self.target_at(t))            # riding them down: the strike stays on their body
            return self.target if self.target_at is None else tuple(self.target_at(min(t, self.t_hit + self.ride)))
        s = (t - self.t_launch) / self.T
        x = self.start[0] + (self.target[0] - self.start[0]) * s
        d = self.start[1] + (self.target[1] - self.start[1]) * s
        u = t - self.t_launch
        z = self.start[2] + self.vz * u - G * u * u / 2
        return (x, d, z)

    def body_drop(self, t):
        """How far the body sinks (m) as it coils to spring; 0 when not coiling; springs back up in the last 0.1 s."""
        if self.phase(t) != 'coil':
            return 0.0
        f = (t - (self.t_launch - self.coil)) / self.coil
        return 0.25 * math.sin(min(1.0, f) * math.pi / 2) ** 2 * (1.0 if f < 0.8 else max(0.0, (1.0 - f) / 0.2))

    def apex(self):
        return max(self.at(self.t_launch + self.T * k / 40)[2] for k in range(41))


def plan(kind, start, target, t_launch, t_hit, ride=0.0, target_at=None):
    """A Pounce from `start` to the target's strike spot, landing at t_hit. `target` is the spot AT t_hit (a film whose
    victim moves gives target_at(t) too, for the ride). A kind the tool does not know, or a leap that kind cannot
    make, raises NeedsLearning (a plain sentence for Sam: what to learn or change), never a stretched jump."""
    if kind not in KINDS or KINDS[kind].get('blow'):
        raise NeedsLearning(f"The pounce tool can't yet do a '{kind}': it would first need what that animal can do "
                            f"(how far it leaps, how fast it launches, how long it coils); it knows {', '.join(KINDS)}.")
    if t_hit <= t_launch:
        raise NeedsLearning('A leap needs time in the air: the strike must come after the launch.')
    p = Pounce(kind, start, target, t_launch, t_hit, ride, target_at)
    k = KINDS[kind]
    run = math.dist(start[:2], target[:2])
    if run > k['reach'] + 1e-6:
        raise NeedsLearning(f"A {kind} cannot leap {run:.1f} m (about {k['reach']:.1f} m at most): stand them closer, or "
                            "have it run in first and spring the last stretch.")
    return p


def check(p, target_at, t_react, read_min=0.5, fps=30):
    """Plain-words faults for a Pounce `p` against the victim's own spot `target_at(t)` and the time they start to react."""
    faults = []
    k = KINDS[p.kind]
    miss = math.dist(p.at(p.t_hit), target_at(p.t_hit))
    if miss > TOL:
        faults.append(f'the strike lands {miss:.2f} m from the body at {p.t_hit:.2f} s (at most {TOL}): it does not land on them')
    # never past the target before contact: the horizontal run to the target only shrinks; and it ends at it
    last = math.dist(p.start[:2], target_at(p.t_launch)[:2])
    n = max(2, int((p.t_hit - p.t_launch) * fps))
    for i in range(1, n):
        t = p.t_launch + (p.t_hit - p.t_launch) * i / n
        a, b = p.at(t), target_at(t)
        d = math.dist(a[:2], b[:2])
        va = (p.target[0] - p.start[0], p.target[1] - p.start[1])
        to_t = (b[0] - a[0], b[1] - a[1])
        if va[0] * to_t[0] + va[1] * to_t[1] < -1e-9 and d > TOL:      # it is beyond them now: it went past
            faults.append(f'at {t:.2f} s it is {d:.2f} m past the body before it has struck: it jumped over them')
            break
        last = d
    if t_react < p.t_hit - 1e-6:
        faults.append(f'the victim reacts at {t_react:.2f} s, before the strike lands at {p.t_hit:.2f} s')
    if p.ride and p.target_at is not None:
        for i in range(0, 11):
            t = p.t_hit + p.ride * i / 10
            m = math.dist(p.at(t), target_at(t))
            if m > RIDE_TOL:
                faults.append(f'riding them down, at {t:.2f} s it is {m:.2f} m off the body: it floats off them')
                break
    v = math.hypot(p.vz, math.dist(p.start[:2], p.target[:2]) / p.T)
    if v > k['speed'] * 1.25:
        faults.append(f"a {p.kind} launches at {v:.1f} m/s here (about {k['speed']:.1f} at most): longer in the air, or closer")
    air = [t for t in (p.t_launch + p.T * i / 30 for i in range(31)) if p.at(t)[2] < p.start[2] - 0.02 and
           p.at(t)[2] < p.target[2] - 0.02]
    if air and p.at(p.t_launch + p.T * 0.5)[2] < min(p.start[2], p.target[2]) - 0.02:
        faults.append('it dips under both its start and the target in mid-leap: it is not springing (too long in the air)')
    if p.T + p.coil < read_min:
        faults.append(f'the coil and leap last {p.T + p.coil:.2f} s: too quick to read (at least {read_min})')
    return faults


# ------------------------------------------------------------------------------------------------ the victim (cause and effect)
MU = 0.6                      # sliding friction of feet and body on the ground
BALANCE = 20.0                # a person's own balance and muscles: they resist tipping about 20 times what a stiff post would
FOOT = 0.15                   # m: half a foot's length, the post's tipping edge
CM_HEIGHT = 0.9               # m: a standing adult's centre of mass


class Blow:
    """A punch or kick that lands at t_hit, `T` seconds after it starts, from `start` to `target` (x, depth, height).
    Shaped like a Pounce for knock() and check_fall(): start, target, t_hit, T, kind."""
    def __init__(self, kind, start, target, t_hit, T):
        self.kind, self.start, self.target, self.t_hit, self.T = kind, tuple(start), tuple(target), t_hit, T
        self.t_launch = t_hit - T


def blow(kind, start, target, t_hit, T=None, reach=0.9):
    """A punch, haymaker or kick that ends on the target at t_hit. The fist or foot cannot have come from further than a
    person's reach (a step in is not part of the blow: say so, and give the step as a walk), and cannot go faster than
    a real blow: `T` is how long it takes (default: just fast enough, about 0.15 s for a jab)."""
    k = KINDS.get(kind)
    if not k or not k.get('blow'):
        raise NeedsLearning(f"The blow tool can't yet do a '{kind}': it would first need how fast it arrives and how much "
                            f"weight is behind it; it knows {', '.join(n for n, v in KINDS.items() if v.get('blow'))}.")
    run = math.dist(start[:2], target[:2])
    if run > reach + 1e-6 and kind != 'flying kick':
        raise NeedsLearning(f"A {kind} cannot reach {run:.1f} m (about {reach:.1f} m at most): stand them closer, or "
                            "have the attacker step in first.")
    T = T or max(0.12, run / k['speed'])
    if run / T > k['speed'] * 1.25:
        raise NeedsLearning(f"A {kind} here arrives at {run / T:.1f} m/s (about {k['speed']:.1f} at most): give it more time.")
    return Blow(kind, start, target, t_hit, T)


THROW_V = 1.2                 # m/s: a shove faster than a quick step back can catch throws them (feet swept), not a collapse


class Fall:
    """What a hit does to the person struck: pushed back along the strike, then a stagger (stays up), a collapse (legs
    go: a knock-out, or caught off balance by a light shove: moves.fall) or a throw (a heavy hit to the body shoves them
    faster than a step can catch: feet swept, over onto the back, moves.thrown; `thrown`, 5 Dec)."""
    def __init__(self, p, mass, strike_h, v_h, impulse, v0, falls, t_fall, thrown=False):
        self.p, self.mass, self.strike_h = p, mass, strike_h
        self.v_h, self.impulse, self.v0, self.falls, self.t_fall = v_h, impulse, v0, falls, t_fall
        self.thrown = thrown
        dx, dy = p.target[0] - p.start[0], p.target[1] - p.start[1]
        n = math.hypot(dx, dy) or 1.0
        self.dir = (dx / n, dy / n)
        self.stop_after = v0 / (MU * G)                      # seconds until the slide stops
        self.slide = v0 * v0 / (2 * MU * G)                  # metres in all

    def dist(self, t):
        """How far (m) the victim's body has been pushed along the strike direction at film time t."""
        u = max(0.0, t - self.p.t_hit)
        u = min(u, self.stop_after)
        return self.v0 * u - 0.5 * MU * G * u * u

    def shift(self, t):
        """(x, depth) the body is pushed by, added to where it stood."""
        d = self.dist(t)
        return (self.dir[0] * d, self.dir[1] * d)

    def pose(self, sp, t):
        """(pose, on_floor, (dx, dy)) for the drawer at film time t: the flat drawing's fall (moves.fall) paced by this
        hit, and the body's push along the strike. A stagger is not a fall: it returns (None, False, shift) and the
        film draws the step back (moves.stagger)."""
        if not self.falls:
            return None, False, self.shift(t)
        import moves
        if self.thrown:
            pose, down = moves.thrown(sp, t, self.p.t_hit)
            return pose, down, self.shift(t)
        pose, down = moves.fall(sp, t, self.p.t_hit, span=self.t_fall)
        return pose, down, self.shift(t)

    def lean(self, t):
        """Degrees the body has tipped over, away from the attacker: 0 upright, 90 lying. A stagger leans a little and
        recovers; a topple starts slowly and speeds up (gravity), taking t_fall seconds."""
        u = t - self.p.t_hit
        if u <= 0:
            return 0.0
        if not self.falls:
            return 12.0 * math.sin(min(1.0, u / 0.5) * math.pi)      # a step back, the weight caught
        return 90.0 * min(1.0, u / self.t_fall) ** 2


def knock(p, mass=80.0, strike_h=1.2, t_fall=None, head=False, off_balance=False):
    """The Fall of a victim of mass `mass` (kg) struck at height `strike_h` (m) by Pounce p. The shove is the attacker's
    momentum shared between the two (they ride them: one body moving on). It topples only if the hit's turning push
    about the toes beats what the person's own balance holds. A topple cannot be quicker than free fall.
    `off_balance`: caught mid-step, drunk or asleep: balance holds only what a post does. `head`: a punch or kick that
    lands on the head can knock someone out (legs go, they drop where they stand): that topples them whatever their balance."""
    am = KINDS[p.kind]['mass']
    v_h = math.dist(p.start[:2], p.target[:2]) / p.T
    impulse = am * v_h
    v0 = impulse / (am + mass)
    inertia = mass * (1.75 ** 2) / 3.0                       # a person tipping about the toes, as a rod
    rot = (impulse * strike_h) ** 2 / (2 * inertia)
    barrier = BALANCE * mass * G * (math.hypot(CM_HEIGHT, FOOT) - CM_HEIGHT)
    if off_balance:
        barrier /= BALANCE
    falls = rot > barrier or (head and KINDS[p.kind].get('blow') and p.kind != 'jab')
    free = math.sqrt(2 * CM_HEIGHT / G)                      # about 0.43 s: the fastest a body can drop
    knocked_out = head and KINDS[p.kind].get('blow') and p.kind != 'jab'
    thrown = bool(falls and not knocked_out and v0 >= THROW_V)
    if thrown and not t_fall:
        import moves
        t_fall = moves.throw_times()[1]                      # the hips land under gravity, then the back and legs
    return Fall(p, mass, strike_h, v_h, impulse, v0, falls, t_fall if t_fall else 1.6 * free, thrown)


def check_fall(f, falls, t_react, t_down=None, v_react=None):
    """Plain-words faults for a drawn reaction. `falls`: the film draws them going down; `t_react`: when they start
    to move; `t_down`: when they are lying; `v_react`: the speed (m/s) the film shoves them at."""
    faults = []
    p = f.p
    if t_react < p.t_hit - 1e-6:
        faults.append(f'they move at {t_react:.2f} s, before the strike lands at {p.t_hit:.2f} s')
    if v_react is not None and v_react > f.v_h + 1e-6:
        faults.append(f'they are thrown at {v_react:.1f} m/s, faster than the attacker came ({f.v_h:.1f}): a hit cannot '
                      'give more speed than it has')
    elif v_react is not None and v_react > f.v0 * 1.5 + 1e-6:
        faults.append(f'thrown at {v_react:.1f} m/s, but the {p.kind} and this man share the push: about {f.v0:.1f} m/s')
    if falls and not f.falls:
        faults.append(f'a {p.kind} this size ({KINDS[p.kind]["mass"]} kg) hits too lightly to knock a {f.mass:.0f} kg man down '
                      f'(it would push him back {f.slide:.1f} m and he would catch himself): make it a stagger, a heavier attacker, a blow to the head, or have him caught off balance')
    if not falls and f.falls:
        faults.append(f'the hit is hard enough to knock him down ({f.impulse:.0f} kg m/s): he cannot stay standing')
    if falls and t_down is not None and t_down - p.t_hit < 0.43 - 1e-6:
        faults.append(f'they are down {t_down - p.t_hit:.2f} s after the hit: a body cannot drop faster than gravity (about 0.4 s)')
    return faults


def _demo():
    for kind, a, b in (('wolf', (0, 0, 0.5), (3.0, 0, 1.2)), ('cat', (0, 0, 0.7), (4.5, 0, 1.4)),
                       ('human', (0, 0, 1.0), (2.2, 0, 1.2))):
        p = plan(kind, a, b, 1.0, 1.0 + (0.45 if kind != 'cat' else 0.6))
        print(kind, 'apex %.2f m' % p.apex(), check(p, lambda t, b=b: b, p.t_hit) or 'fine')
        f = knock(p, 80.0, 1.2)
        print('   victim:', 'topples' if f.falls else 'staggers', 'pushed %.2f m, %.1f m/s' % (f.slide, f.v0),
              'down in %.2f s' % f.t_fall if f.falls else '')


if __name__ == '__main__':
    if sys.argv[1:] == ['demo']:
        _demo()
    else:
        print(__doc__)
