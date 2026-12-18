#!/usr/bin/env python3
"""MAP  coaster: a rollercoaster ride, front on, by numbers (Dumbsday coaster practice, chat 3, 18 Dec; Sam's Y to Q7
option 1, part (b); rule 86 learn first, rule 102 moves by numbers; Right first time 5: physical things behave
physically). Shared kit: no film's file is loaded. Plan and findings: notes/learn/coaster/README.md.

  1 the track ...... built from the forces it should give, not drawn by eye: a 30 degree lift hill at chain speed
                     (3 m/s), a pushover over the crest shaped for near-weightlessness (the felt load held at 0.15 g,
                     no tighter than R_MIN), a straight drop at DROP_DEG, a pull-out at PULL_G, then flat. Speed from
                     energy (v^2 = v0^2 + 2 g h). track() -> arrays over arc length s.
  2 the car ........ at time t: where it is, its pitch, speed, curvature; the felt load (v^2 k + g cos(pitch), the
                     seat's push on a rider) plus bumps: small kinks in the track as damped jolts along the car's up
                     and roll (bump_at); car(t) -> CarState.
  3 the camera ..... a rig ahead of the train in the car's smooth frame (it rides the smooth track, not the bumps, so
                     the bumps shake the train in frame), a little above the riders (the kit cannot draw people from
                     below), closing in through the ride: camera(cs).
  4 the riders ..... spring-and-damper bodies driven by the felt load: the body sinks into the seat when heavy and
                     floats against the lap bar when light; the head lags the body; the arms float up when light,
                     sag when heavy and are pushed back by the wind; the head rolls a little after a roll jolt.
                     rider_motion(...) -> per drawing the body's heave (m), head drop, nod, roll and the hands' place.
  5 the cloth ...... cloth.Frame per rider in the WORLD (still air, real gravity): the wind, the weightless crest and
                     the heavy pull-out all come from the car's own motion (cloth.py).
  6 the picture .... sky, ground, the track behind the train with its supports (world lines through the camera), then
                     the car and riders on one layer (back row first) turned by the bump roll.

    python3 source/coaster.py track        the track's numbers: heights, speeds, loads through the clip
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

G = 9.81
V0 = 3.0                   # m/s on the lift chain
LIFT_DEG = 30.0
AIR_G = 0.15               # felt load held over the crest (near weightless: capes and hair float up)
R_MIN = 5.0                # m: the crest no tighter than this
DROP_DEG = 55.0
PULL_G = 3.2               # felt load in the pull-out (a real coaster's 3-3.5 g)
BOTTOM_Y = 1.2             # m: the track's height above the ground at the bottom
DROP_H = 17.0              # m: crest to bottom
DS = 0.02


def _build(straight):
    """Integrate the track from the lift's foot. Returns s, y, z (world: the train travels towards -z), pitch, v."""
    s, y, z, th, v = 0.0, 0.0, 0.0, math.radians(LIFT_DEG), V0
    lift_len = (DROP_H + 2.0) / math.sin(th)
    S, Y, Z, TH, VV, KK = [], [], [], [], [], []
    phase = 'lift'
    y_top = None
    run = 0.0
    while True:
        S.append(s), Y.append(y), Z.append(z), TH.append(th), VV.append(v)
        if phase == 'lift':
            k = 0.0
            if s > lift_len:
                phase = 'crest'
        if phase == 'crest':
            k = max(-1.0 / R_MIN, (AIR_G * G - G * math.cos(th)) / (v * v))
            if th <= -math.radians(DROP_DEG):
                th = -math.radians(DROP_DEG)
                phase, run = 'drop', 0.0
        if phase == 'drop':
            k = 0.0
            run += DS
            if run >= straight:
                phase = 'pull'
        if phase == 'pull':
            k = (PULL_G * G - G * math.cos(th)) / (v * v)
            if th >= 0.0:
                th, phase, run = 0.0, 'flat', 0.0
        if phase == 'flat':
            k = 0.0
            run += DS
            if run > 140.0:
                break
        KK.append(k)
        th += k * DS
        y += math.sin(th) * DS
        z -= math.cos(th) * DS
        s += DS
        if y_top is None and th < 0:
            y_top = y
        if y_top is None:
            v = V0                                          # the chain holds it
        else:
            v = math.sqrt(max(V0 * V0 + 2 * G * (y_top - y), 0.01))
    KK.append(0.0)
    return [np.array(a) for a in (S, Y, Z, TH, VV, KK[:len(S)])], y_top


_TR = {}


def track():
    """The track arrays (cached): s, y, z, pitch, v, curvature, t (time from the crest's start), with the straight
    drop's length found so the bottom sits DROP_H under the crest."""
    if _TR:
        return _TR
    lo, hi = 0.0, 40.0
    for _ in range(30):
        mid = (lo + hi) / 2
        (S, Y, Z, TH, VV, KK), top = _build(mid)
        if top - Y[-1] < DROP_H:
            lo = mid
        else:
            hi = mid
    (S, Y, Z, TH, VV, K), top = _build(hi)
    Y = Y - Y[-1] + BOTTOM_Y
    T = np.concatenate([[0.0], np.cumsum(DS / (0.5 * (VV[1:] + VV[:-1])))])
    _TR.update(s=S, y=Y, z=Z, th=TH, v=VV, k=K, t=T)
    return _TR


# ------------------------------------------------------------------------------------------------ the car
T_START_DEG = 14.0          # the clip starts with the car's front still climbing this steeply into the crest
BUMPS = [  # (clip time s, jolt up m, roll degrees): kinks and joints in the track
    (0.55, 0.004, 0.0), (1.85, 0.007, -1.0), (2.35, 0.008, 1.2), (3.05, 0.010, 0.0), (3.55, 0.009, -1.8),
    (4.05, 0.008, 1.5), (4.55, 0.010, -1.2),
]


def clip_t0():
    tr = track()
    idx = np.flatnonzero(tr['th'] < math.radians(T_START_DEG))      # the crest's rounding, below T_START_DEG
    return float(tr['t'][idx[0]])


def _jolt(u, f=6.0, tau=0.11):
    """A damped jolt: 0 before, a sharp kick then rings out (units of its size)."""
    return np.where(u > 0, np.exp(-u / tau) * np.sin(2 * math.pi * f * u), 0.0)


def bump_at(t):
    """(up m, roll rad) from the bumps at clip time t, plus the track joints' rattle tied to the speed."""
    up, roll = 0.0, 0.0
    for tb, a, r in BUMPS:
        up += a * float(_jolt(t - tb))
        roll += math.radians(r) * float(_jolt(t - tb - 0.02, 5.0, 0.16))
    cs = _smooth(t)
    up += 0.0008 * math.sin(cs['s'] / 1.6 * 2 * math.pi) * min(1.0, cs['v'] / 10.0)
    return up, roll


def _smooth(t):
    tr = track()
    tt = t + clip_t0()
    out = {k: float(np.interp(tt, tr['t'], tr[k])) for k in ('s', 'y', 'z', 'th', 'v', 'k')}
    return out


class CarState:
    pass


def car(t, h=1.0 / 240):
    """The car at clip time t: smooth place (pos, F forward, U up), bump (up, roll) and the felt load in g along the
    car's up (the seat's push) and forward."""
    c = _smooth(t)
    cs = CarState()
    cs.t, cs.v, cs.th, cs.k, cs.s = t, c['v'], c['th'], c['k'], c['s']
    cs.pos = np.array([0.0, c['y'], c['z']])
    cs.F = np.array([0.0, math.sin(c['th']), -math.cos(c['th'])])
    cs.U = np.array([0.0, math.cos(c['th']), math.sin(c['th'])])
    cs.up, cs.roll = bump_at(t)
    upp = (bump_at(t + h)[0] - 2 * cs.up + bump_at(t - h)[0]) / (h * h)
    cs.load = (c['v'] ** 2 * c['k'] + G * math.cos(c['th']) + upp) / G
    chain = c['s'] < track()['s'][np.argmax(track()['th'] < 0)] and c['v'] <= V0 + 1e-6
    cs.fwd = (G * math.sin(c['th']) / G) if chain else 0.0     # on the chain the seat back pushes (felt backwards)
    return cs


def car_axes(cs, roll=True):
    """World directions of the kit's x (across), y (down) and z (forward) for a rider in this car (the bump roll
    turns x and up about the car's forward)."""
    r = cs.roll if roll else 0.0
    X = np.array([1.0, 0.0, 0.0])
    Up = cs.U
    X2 = X * math.cos(r) + Up * math.sin(r)
    Up2 = Up * math.cos(r) - X * math.sin(r)
    return np.stack([X2, -Up2, cs.F], axis=1)


def car_point(cs, across, up, fwd, bumped=True):
    """A world point from car coordinates (m: across, up from the track's top, forward)."""
    R = car_axes(cs, bumped)
    b = cs.up if bumped else 0.0
    return cs.pos + R @ np.array([across, -(up + b), fwd])


# ------------------------------------------------------------------------------------------------ the camera
CAM_D = (4.3, 2.9)          # m ahead of the front row: start, end (closing in)
CAM_UP = 1.25 + 1.25        # m above the track's top (the riders' necks sit about 1.25 up): about 15 degrees down
CAM_FOCAL = 1850.0


def camera(cs, clip_len=5.0):
    import sets
    u = min(1.0, max(0.0, cs.t / clip_len))
    d = CAM_D[0] + (CAM_D[1] - CAM_D[0]) * (u * u * (3 - 2 * u))
    pos = car_point(cs, 0.0, CAM_UP + 0.15 * (1 - u), d, bumped=False)
    at = car_point(cs, 0.0, 0.95, -0.35, bumped=False)       # aimed at the waist: the faces in the upper third
    return sets.Cam(tuple(pos), tuple(at), focal=CAM_FOCAL)


# ------------------------------------------------------------------------------------------------ the riders
def spring(drive, dt, w, zeta, x0=0.0):
    """x'' = -w^2 x - 2 zeta w x' + drive(t) (semi-implicit Euler over the samples)."""
    x, v = x0, 0.0
    out = np.zeros(len(drive))
    for i, f in enumerate(drive):
        v += (-w * w * x - 2 * zeta * w * v + f) * dt
        x += v * dt
        out[i] = x
    return out


def rider_motion(ts, seed=0, hx0=200.0):
    """Per time in ts: body heave (m, + up), head drop (kit units, + down), nod (deg), head roll (deg), hands (kit
    x, y, z of the right hand; the left mirrored). Driven by the felt load (car()) through springs, each rider a
    little different (seed). hx0: how wide the hands are held (a wide V; a hooded cloak's rider a little
    narrower: wide arms pull the cloak's collar, narrow ones squash the hood)."""
    rng = np.random.RandomState(seed)
    dt = ts[1] - ts[0]
    cars = [car(t) for t in ts]
    load = np.array([c.load for c in cars])
    v = np.array([c.v for c in cars])
    roll = np.array([c.roll for c in cars])
    rollpp = np.gradient(np.gradient(roll, dt), dt)
    lag = int(rng.randint(0, 3))
    if lag:
        load = np.concatenate([np.full(lag, load[0]), load[:-lag]])
    # body on the seat cushion: 2.5 cm down per extra g, floats up against the lap bar when light (held at 4 cm)
    wb = 2 * math.pi * (3.0 + 0.4 * rng.rand())
    heave = spring(-(load - 1.0) * G, dt, wb, 0.35)
    heave = np.clip(heave * (0.025 * wb * wb / G), -0.06, 0.04)
    # the head on the neck: lags the body, drops when heavy
    wh = 2 * math.pi * (1.9 + 0.3 * rng.rand())
    head = spring(-(load - 1.0) * G, dt, wh, 0.28)
    head = np.clip(head * (0.012 * wh * wh / G), -0.04, 0.03)
    head_dy = -head / 0.00152
    nod = np.clip(-head / 0.02 * 4.0, -3.0, 6.0)
    hroll = np.degrees(spring(-rollpp, dt, 2 * math.pi * 1.6, 0.3)) * 1.6 + np.degrees(roll) * 0.5
    # the arms: up in a V, float up when light, sag when heavy, pushed back by the wind, shaken by the jolts
    wa = 2 * math.pi * (1.4 + 0.2 * rng.rand())
    arm = spring(-(load - 1.0) * G, dt, wa, 0.32)
    arm = arm * (wa * wa / G)                                       # in g, lagged
    hx = hx0 + 25 * rng.rand() + np.clip(-arm, -1.0, 1.0) * 18          # a wide V: clear of a hood
    hy = -275.0 + np.clip(arm, -1.2, 2.4) * 22.0                    # kit y down: heavy -> the hands lower
    hz = 25.0 - np.clip(0.30 * v * v, 0, 75)
    return dict(heave=heave, head_dy=head_dy, nod=nod, roll=hroll, hx=hx, hy=hy, hz=hz, load=load, v=v)


def report():
    tr = track()
    t0 = clip_t0()
    print('crest %.1f m above the ground, bottom %.1f m; drop straight found; t0 = %.2f s into the track' %
          (tr['y'].max(), BOTTOM_Y, t0))
    for t in np.arange(0.0, 5.01, 0.25):
        c = car(t)
        print('t %.2f  y %5.1f  pitch %6.1f  v %5.1f m/s  load %5.2f g  bump %+.3f m roll %+.1f' %
              (t, c.pos[1], math.degrees(c.th), c.v, c.load, c.up, math.degrees(c.roll)))


if __name__ == '__main__':
    if sys.argv[1:2] == ['track']:
        report()
