#!/usr/bin/env python3
"""placed: what the 3D-set tools placed, read as they draw it (checks-from-the-start plan, steps A-B; Sam, 17 Dec:
"the existing tools and checks assemble what they need ... none of these tools should be opt-in").

Why: the clipping check (cover.py) and the solid room (world.py) only knew the places kit's camera. A set drawn with
sets.Cam and sets.draw_parts (midterminal_set and every set like it) told them nothing, so a person's distance was
guessed from their drawn size at the wrong lens (Vetoed: Trump read 3.8 m away, truly 6.4 m) and the solid room
could place no one ("no pose or no places camera"). The film knew every true position; the checks never asked.

How: while a check records a frame (cover.REC or world.REC on), sets.Cam.project is watched. A set tool places a
person by projecting their floor point and then drawing them there with views.person (midterminal_set.put,
newsdesk_set, power_crime, prepper ...). When the people kit starts a person, `match(x, y, s)` finds the floor point
whose projection is where the soles were put: that is the person's true floor point and the camera that drew them.
Nothing is drawn differently: recording only reads.

  match(sx, sole_y) ...... (cam, floor point) of the person whose soles were just put at (sx, sole_y), or None
  chest_distance(cam, p) . the person's true distance from the lens (as vetoed._lens_d: the chest, 1.3 m up)
  level(cam) ............. the camera as the solid room reads it (up, horizon, lens, centre), or (None, why):
                           the solid room's geometry is a level camera; a camera tipped more than TILT_MAX degrees is
                           said, never guessed
  to_level(cam, p) ....... a world point in that camera's level metres (X across, Y up, Z away)
  watching() ............. the watch on sets.Cam.project, for the time a check records one frame

    python3 source/placed.py test      the shared parts on made-up cameras
"""
import contextlib
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

TILT_HARD = 60.0      # degrees: past this (a camera looking almost straight down or up) the room is not read at all
TILT_MAX = 8.0        # degrees: a camera looking up or down more than this is not a level camera (said, not guessed)
FLOOR_MAX = 1.6       # m: a projected point this low (a floor point, or a float's lift) can be a person's feet
#                       (0.6 until Dumbsday animatic chat 2: Doom floats 1 m up with a bob and was never placed)
NEAR_PX = 2.5         # px: how close the soles must be to that point's projection
RING = 96             # the last projections kept

SEEN = []             # (cam, world point, screen point) while watching
USED = {}             # camera key -> how many points it projected while watching (the frame's camera: the most)
_ON = [0]


_ORIG = [None]


def start():
    """Begin watching sets.Cam.project (nested starts are counted: cover inside world)."""
    import sets
    _ON[0] += 1
    if _ON[0] > 1:
        return
    orig = sets.Cam.project
    _ORIG[0] = orig
    del SEEN[:]
    USED.clear()

    def project(self, p, _orig=orig):
        out = _orig(self, p)
        try:
            k = cam_key(self)
            USED[k] = USED.get(k, 0) + 1
            if p[1] <= FLOOR_MAX:
                SEEN.append((self, (float(p[0]), float(p[1]), float(p[2])), out[0]))
                if len(SEEN) > RING:
                    del SEEN[:len(SEEN) - RING]
        except Exception:
            pass
        return out
    sets.Cam.project = project


def stop():
    import sets
    if _ON[0] <= 0:
        return
    _ON[0] -= 1
    if _ON[0] == 0 and _ORIG[0] is not None:
        sets.Cam.project = _ORIG[0]
        _ORIG[0] = None
        del SEEN[:]


@contextlib.contextmanager
def watching():
    """Watch sets.Cam.project while one frame is recorded."""
    start()
    try:
        yield
    finally:
        stop()


def new_film(name):
    """True unless `name` is a film finished before 17 Dec (cover.finished_before: the project's one list, never added
    to): those keep the checks' old reading, so their saved results never move. PLACED_ALL=1 reads one as new
    (advice runs only)."""
    if not name or os.environ.get('PLACED_ALL'):
        return True
    import cover
    return not cover.finished_before(name)


def cam_key(cam):
    """A camera's numbers, rounded (two cameras with the same key draw the same picture)."""
    return (tuple(round(float(v), 3) for v in cam.pos), tuple(round(float(v), 3) for v in cam.at),
            round(float(cam.focal), 1))


def frame_camera_fault(film, t):
    """After a frame drawn while watching: a line if the camera that drew most of it is not the film's camera for
    that time (cam_for(t)), else None. (Vetoed's parallel final: 4 frames at 17.08-17.5 s came out as a wide view of
    the room, in the workers only; the render's drawing pass reads every frame, so it is seen there.)"""
    fn = getattr(film, 'cam_for', None)
    if fn is None or not USED:
        return None
    try:
        want = fn(t)
    except Exception:
        return None
    if not hasattr(want, 'pos') or not hasattr(want, 'focal'):
        return None
    got = max(USED, key=USED.get)
    if got == cam_key(want):
        return None
    return (f'{t:6.2f} s: CAMERA: the frame was drawn through another camera (at {got[0]}, lens {got[2]}) than the '
            f'shot\'s (at {cam_key(want)[0]}, lens {cam_key(want)[2]})')


def soles(kw):
    """(x, y) on the 1080 x 1920 frame where views.person puts the soles (its tap's start: x, y, s, cam)."""
    cam = kw.get('cam')
    z = getattr(cam, 'z', 1.0)
    return (kw['x'] - getattr(cam, 'cx', 540.0)) * z + 540.0, (kw['y'] + 928.0 * kw['s'] - getattr(cam, 'cy', 960.0)) * z + 960.0


def match(sx, sole_y):
    """(cam, floor point) of the most recent projection landing where the soles were put, or None."""
    for cam, p, (X, Y) in reversed(SEEN):
        if abs(X - sx) <= NEAR_PX and abs(Y - sole_y) <= NEAR_PX:
            return cam, p
    return None


def chest_distance(cam, p):
    return math.dist(cam.pos, (p[0], p[1] + 1.3, p[2]))


def _basis(cam):
    fx, fz = cam.f[0], cam.f[2]
    n = math.hypot(fx, fz) or 1.0
    fh = (fx / n, 0.0, fz / n)
    rh = (fh[2], 0.0, -fh[0])            # sets.Cam: r = up x f (east is screen right looking north)
    return fh, rh


def level(cam):
    """(the solid room's camera dict, None) or (None, why)."""
    pitch = math.degrees(math.asin(max(-1.0, min(1.0, cam.f[1]))))
    if abs(pitch) > TILT_HARD:
        return None, f'its camera looks {"down" if pitch < 0 else "up"} {abs(pitch):.0f} degrees (the solid room ' \
                     f'reads cameras tilted up to {TILT_HARD:.0f})'
    if getattr(cam, 'roll', 0.0):
        return None, 'its camera is rolled (the solid room reads level cameras)'
    fh, _ = _basis(cam)
    far = (cam.pos[0] + fh[0] * 1000.0, cam.pos[1], cam.pos[2] + fh[2] * 1000.0)
    hz = cam.project(far)[0][1]
    sh = getattr(cam, 'shake', (0.0, 0.0))
    # Dumbsday animatic chat 1 (Sam's close-ups look down 23-26 degrees, from Doom's side and above: his framing, so
    # the tool learns it): the room keeps true heights and depths along the level ground; a tilted camera carries its
    # tilt (radians, + looking up) and its picture's middle, and world._screen turns the level point by the tilt
    # before projecting (level_screen). Level cameras (tilt under TILT_MAX) read exactly as before.
    out = dict(up=float(cam.pos[1]), horizon=float(hz), lens=float(cam.focal), centre=540.0 + float(sh[0]),
               at=(0.0, 0.0), facing=0.0, sets_cam=True)
    if abs(pitch) > TILT_MAX:
        out.update(tilt=math.radians(pitch), middle=960.0 + float(sh[1]))
    return out, None


def level_screen(c, p):
    """Screen point of a level-room point p (across, height, ahead along the ground) for camera dict c, tilt and
    all; None behind the lens."""
    lens, up, cen = float(c['lens']), float(c['up']), float(c.get('centre', 540.0))
    if 'tilt' not in c:
        if p[2] < 0.05:
            return None
        return cen + p[0] * lens / p[2], float(c['horizon']) - (p[1] - up) * lens / p[2]
    a = float(c['tilt'])
    dy, dz = p[1] - up, p[2]
    zc = dz * math.cos(a) + dy * math.sin(a)
    yc = dy * math.cos(a) - dz * math.sin(a)
    if zc < 0.05:
        return None
    return cen + p[0] * lens / zc, float(c['middle']) - yc * lens / zc


def to_level(cam, p):
    fh, rh = _basis(cam)
    d = (p[0] - cam.pos[0], p[2] - cam.pos[2])
    return (d[0] * rh[0] + d[1] * rh[2], float(p[1]), d[0] * fh[0] + d[1] * fh[2])


def _test():
    import sets
    c = sets.Cam((0.3, 1.38, -3.0), (0.3, 1.22, 3.0), focal=2750)
    with watching():
        (X, Y), _ = c.project((0.62, 0.0, 2.36))
        m = match(X, Y)
        assert m is not None and m[0] is c and abs(m[1][2] - 2.36) < 1e-9, m
        assert match(X + 10, Y) is None
    assert sets.Cam.project.__name__ == 'project' and not SEEN
    cd, why = level(c)
    assert why is None and abs(cd['up'] - 1.38) < 1e-9, why
    X3, Y3, Z3 = to_level(c, (0.62, 0.0, 2.36))
    sx = cd['centre'] + X3 * cd['lens'] / Z3          # the level camera puts the point where the real one did
    sy = cd['horizon'] + (cd['up'] - Y3) * cd['lens'] / Z3
    assert abs(sx - X) < 4 and abs(sy - Y) < 12, (sx, X, sy, Y)
    hi = sets.Cam((-1.5, 4.9, -2.6), (0.3, 0.2, 1.4), focal=520)
    hc, _ = level(hi)                                 # looking down 47 degrees: read with its tilt, to the pixel
    assert hc is not None and 'tilt' in hc
    for q in ((0.3, 0.0, 1.4), (0.0, 1.5, 0.5), (1.0, 0.8, 2.5)):
        (X2, Y2), _ = hi.project(q)
        sx2, sy2 = level_screen(hc, to_level(hi, q))
        assert abs(sx2 - X2) < 0.5 and abs(sy2 - Y2) < 0.5, (q, sx2, X2, sy2, Y2)
    assert level(sets.Cam((0.0, 9.0, 0.0), (0.1, 0.0, 0.5), focal=520))[0] is None     # straight down: not read
    print('placed: test passed (match, level camera within', round(abs(sy - Y), 1), 'px of the true one)')


if __name__ == '__main__':
    if sys.argv[1:] == ['test']:
        _test()
    else:
        print(__doc__)
