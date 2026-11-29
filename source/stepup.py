#!/usr/bin/env python3
"""stepup: a flat people-kit body (views.person) placed in a places room with its feet planted on room points, so
anyone can turn on the spot, step up onto something (a bunk, a chair, a kerb) or down, seen from any places camera,
turned or not (The Patriot 5 chat 14, shot 2: Danny climbs onto his bunk; Sam's brief row 5).

MAP
  yaw_for(cam_facing, heading) ...... the views yaw of a body heading `heading` (plan degrees, 0 = +depth) in a camera
                                      facing `cam_facing` (0 when the camera is not turned)
  Room(desc, view, height) .......... the view's camera: plan -> camera metres (cam_xd), the level lens (L), metres per
                                      person unit for someone `height` m tall (mpu)
  place(room, j, R, heading, feet, planted) .. fills j's feet from room points (x, d, sole height m) with the drawn
                                      view's own turn (views snaps to 5 drawings), then puts the drawing on screen so
                                      the planted feet land exactly on their room points; returns (X, neck_y, s, yaw, j)
  arc(p0, p1, u, clear) ............. a foot's path from p0 to p1 (room points) lifted over `clear` m (a step up)
  slides(track, tol) ................ faults: a planted foot that moved on screen (the check: kittest stepup_feet_planted)

Why: views.person draws a body about its neck point, its feet in its own frame; moving the body (a turn, a step)
slid the feet over the floor. Here the room is the truth: each foot is a room point; the body is solved to it.
"""
import math

import views as V


def yaw_for(cam_facing, heading):
    return ((cam_facing - heading + 180.0 + 180.0) % 360.0) - 180.0


class Room:
    def __init__(self, desc, view, height):
        import places as PL
        self.v = desc['views'][view]
        self.L = PL.LevelCam.of(desc, view)
        self.facing = float(self.v['camera'].get('facing', 0.0))
        ps = [p for p in PL.pieces(desc, view) if p.turned]
        self._p = ps[0] if ps else None
        self.mpu = height * 0.84 / 928.0

    def cam_xd(self, x, d):
        return self._p.cam_xd(x, d) if self._p is not None else (x, d)

    def screen(self, x, d, h):
        cx, cd = self.cam_xd(x, d)
        return self.L.p(cx, cd, h)

    def scale(self, x, d):
        return self.L.ppm(self.cam_xd(x, d)[1]) * self.mpu


def _body_xz(room, R, p, view_deg, mirror):
    u0, w0 = room.cam_xd(*R)
    u, w = room.cam_xd(p[0], p[1])
    sx = (u - u0) / room.mpu * (-1 if mirror else 1)
    dep = -(w - w0) / room.mpu
    a = math.radians(view_deg)
    return sx * math.cos(a) - dep * math.sin(a), sx * math.sin(a) + dep * math.cos(a)


ANKLE_UP = 928.0 - V.ANKLE_Y          # the ankle above the sole, person units


def place(room, j, R, heading, feet, planted=('L', 'R')):
    """j: a views pose (its hips, arms, bob, lean, dz kept). R: the body's root on the plan (x, d) under its hips.
    feet: {'L': (x, d, h), 'R': ...} room points of each SOLE (h metres above the floor). planted: the feet that are
    on something now; the drawing is moved so they land exactly (the others go where the pose puts them)."""
    yaw = yaw_for(room.facing, heading)
    view_deg, mirror = V.snap(yaw)
    if view_deg in (0, 180):
        mirror = False
    m = -1 if mirror else 1
    j = dict(j)
    bob, dz = j.get('bob', 0.0), j.get('dz', 0.0)
    leg = {'L': 'R', 'R': 'L'} if mirror else {'L': 'L', 'R': 'R'}   # a flipped drawing's legs swap sides: each
    for sd, p in feet.items():                                       # room foot goes to the leg on its side
        x, z = _body_xz(room, R, p, view_deg, mirror)
        j['foot' + leg[sd]] = (x, V.ANKLE_Y - p[2] / room.mpu - bob, z - dz)
    s = room.scale(*R)
    X, fy = room.screen(R[0], R[1], 0.0)
    neck_y = fy - 928.0 * s
    if planted:
        (ox, oy), _ = V.project((0.0, 0.0, dz), view_deg)
        ex = ey = 0.0
        for sd in planted:
            (px, py), _ = V.project(j['foot' + leg[sd]], view_deg)
            drawn = (X + m * (px + ox) * s, neck_y + (bob + py + oy) * s)
            fx, fd, fh = feet[sd]
            tx, ty = room.screen(fx, fd, fh)
            ty -= ANKLE_UP * room.scale(fx, fd)          # the ankle above the sole at the foot's own depth
            ex += tx - drawn[0]
            ey += ty - drawn[1]
        X += ex / len(planted)
        neck_y += ey / len(planted)
    a = math.radians(view_deg)                     # then each foot onto its own room point exactly (the body's own
    (ox, oy), _ = V.project((0.0, 0.0, dz), view_deg)   # frame is flat: two feet apart were right only on average)
    for sd, (fx, fd, fh) in feet.items():
        k = 'foot' + leg[sd]
        (px, py), _ = V.project(j[k], view_deg)
        tx, ty = room.screen(fx, fd, fh)
        dx = (tx - (X + m * (px + ox) * s)) / s * m
        dy = (ty - ANKLE_UP * room.scale(fx, fd) - (neck_y + (bob + py + oy) * s)) / s
        x, y, z = j[k]
        j[k] = (x + dx * math.cos(a), y + dy, z + dx * math.sin(a))
    return X, neck_y, s, yaw, j


def arc(p0, p1, u, clear=0.06):
    """A foot from room point p0 to p1 (x, d, h), u 0-1: it rises first, travels, then sets down (never dragged
    through an edge it steps over: the top of the path is `clear` m over the higher end)."""
    u = max(0.0, min(1.0, u))
    e = u * u * (3 - 2 * u)
    top = max(p0[2], p1[2]) + clear
    rise = min(1.0, u / 0.35)
    fall = min(1.0, (1 - u) / 0.35)
    h = min(p0[2] + (top - p0[2]) * math.sin(0.5 * math.pi * rise), p1[2] + (top - p1[2]) * math.sin(0.5 * math.pi * fall))
    k = max(0.0, min(1.0, (u - 0.15) / 0.7))                    # across only once lifted, down only once over
    k = k * k * (3 - 2 * k)
    return (p0[0] + (p1[0] - p0[0]) * k, p0[1] + (p1[1] - p0[1]) * k, h if 0 < u < 1 else (p0[2] if u <= 0 else p1[2]))


def slides(track, tol=1.5):
    """track: [(t, {'L': (x, y) or None, ...})] the drawn ankles on screen with None while a foot is lifted. Faults:
    a foot that stays down from one drawing to the next but moved more than tol px."""
    out = []
    for (t0, a), (t1, b) in zip(track, track[1:]):
        for sd in a:
            if a[sd] is not None and b.get(sd) is not None:
                d = math.hypot(b[sd][0] - a[sd][0], b[sd][1] - a[sd][1])
                if d > tol:
                    out.append(f'{t1:.2f} s: the {sd} foot slid {d:.1f} px while planted')
    return out
