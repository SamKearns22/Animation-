"""MAP  places_auld_musk: a hall of computers (Auld Lang Syne, "musk" group, 31 Dec 2026). Drawn from what every data hall has (tall doored cabinets in long rows, small lights, cable trays overhead, a raised
tiled floor); no maker's name or logo anywhere. Settings, so straight lines (houseline).

  server racks ..... a row of tall cabinets side by side, .6 m each (`wide` 5.4 is nine of them, 1.05 deep, 2.2 high): each a door with its units, handle and small lights; `shine` K: how strongly the row is mirrored in
                     the polished floor (0 none). `faces right` stands it along the left side of an aisle
  cable tray ....... an open ladder tray hung from the ceiling (`ceiling`: how high that is), bundles of cable lying in it (set `at X Z`: Z its height off the floor; `faces right`: it runs away from us)
  hologram projector a small round projector on the floor; `beam` H: a flat pale see-through fan of light up to H metres, hard-edged (no glow)
"""
import math

import numpy as np

from places_furniture import DT, Fr, lt, piece, tint
from setparts import dk, mix

CASE, DOOR, UNIT = (118, 130, 150), (62, 70, 90), (78, 88, 110)
LIGHTS = ((126, 226, 178), (126, 226, 178), (120, 196, 246), (120, 196, 246), (246, 196, 96))


@piece('server racks', (5.4, 1.05, 2.2), params={'shine': 'n'}, defaults={'shine': .20})
def server_racks(p, img, cam, a, t):
    F = Fr(a, p)
    c, door = a['colour'] or CASE, a['second'] or DOOR
    n = max(1, int(round(F.w / .6)))
    g, x0 = F.w / n, -F.w / 2
    b = (x0, F.w / 2, -F.d / 2, F.d / 2, 0, F.h)
    if a['shine'] > 0 and F.lens[1] < -F.d / 2 and F.lens[2] > 0:                          # mirrored in the polished floor: the same face, upside down below it
        v = -F.d / 2
        tint(img, cam, F.two([(x0, v, 0), (F.w / 2, v, 0), (F.w / 2, v, -F.h), (x0, v, -F.h)]), dk(door, .9), a['shine'])
    F.shadow(img, cam)
    F.box(b, c)
    if not F.seen(b, 'front'):
        return
    at = F.on(b, 'front')
    for i in range(n):
        s = i * g
        far = F.near(x0 + s + g / 2, -F.d / 2, 1.2)
        F.rect(at, s + .035, s + g - .035, .09, F.h - .07, door)
        rows, z0, z1 = 11, .15, F.h - .13
        h = (z1 - z0) / rows
        for k in range(rows):
            z = z0 + k * h
            kind_ = F.rnd.choice('uuuvb')                                                   # a plain unit, one with slots, or a blank plate
            if kind_ != 'b':
                F.rect(at, s + .070, s + g - .070, z + .014, z + h - .014, UNIT if kind_ == 'u' else mix(UNIT, door, .45), lw=DT * .8, line=dk(door, .72))
            if kind_ == 'v' and far < 7:
                for q in (.38, .62):
                    F.line([at(s + .11, z + h * q), at(s + g * .56, z + h * q)], dk(door, .72), .8)
            if kind_ != 'b':
                for q in range(F.rnd.choice((1, 2, 2, 3))):                                  # its small lights, on the right of it
                    u, r = s + g - .115 - q * .048, .0135
                    col = F.rnd.choice(LIGHTS)
                    F.poly([at(u - r, z + h * .5 - r), at(u + r, z + h * .5 - r), at(u + r, z + h * .5 + r), at(u - r, z + h * .5 + r)], col, None)
        F.rect(at, s + .042, s + .056, .98, 1.24, lt(c, .35), .8)                            # the door's handle
        if i:
            F.line([at(s, 0), at(s, F.h)], dk(c, .55), DT)
    F.rect(at, 0, F.w, 0, .055, dk(c, .55))


@piece('cable tray', (6., .5, .10), params={'ceiling': 'n'}, defaults={'ceiling': 3.7})
def cable_tray(p, img, cam, a, t):
    F = Fr(a, p)
    c = a['colour'] or (170, 178, 190)
    w, d = F.w / 2, F.d / 2
    for u in np.arange(-w + .6, w, 1.8):                                                    # hung from the ceiling on thin rods
        for v in (-d, d):
            F.leg((u, v, 0), (u, v, a['ceiling'] - F.z), .008, dk(c, .72), DT)
    below = F.lens[2] < 0
    F.poly([(-w, -d, 0), (w, -d, 0), (w, d, 0), (-w, d, 0)], dk(c, .70))
    for i, col in enumerate(((58, 88, 150), (206, 160, 74), (62, 66, 80), (150, 74, 70))):   # the cables, in bundles, seen between the rungs
        v = -d + .08 + i * .115
        F.poly([(-w, v, 0), (w, v, 0), (w, v + .075, 0), (-w, v + .075, 0)], col, dk(col, .6), DT * .8)
    if below:
        for u in np.arange(-w, w, .30):
            F.poly([(u, -d, 0), (u + .045, -d, 0), (u + .045, d, 0), (u, d, 0)], c, dk(c, .55), DT * .8)
    for v in ((d, -d) if F.lens[1] < 0 else (-d, d)):
        F.poly([(-w, v, 0), (w, v, 0), (w, v, F.h), (-w, v, F.h)], c)


@piece('hologram projector', (.32, .32, .06), params={'beam': 'n'}, defaults={'beam': .0})
def hologram_projector(p, img, cam, a, t):
    F = Fr(a, p)
    F.shadow(img, cam, .02, round_=True)
    c = a['colour'] or (74, 80, 96)
    F.drum(0, 0, 0, F.h * .62, F.w / 2, F.w / 2, c)
    F.drum(0, 0, F.h * .62, F.h, F.w * .38, F.w * .34, lt(c, .10), top=(178, 230, 252))
    if a['beam'] > F.h:
        s = F.lens[0], F.lens[1]
        m = math.hypot(*s) or 1.
        r = (s[1] / m, -s[0] / m)                                                          # across the line of sight, so the fan is the same width from anywhere
        q = lambda w, z: (r[0] * w, r[1] * w, z)                                            # noqa: E731
        tint(img, cam, F.two([q(-F.w * .30, F.h), q(F.w * .30, F.h), q(F.w * .84, a['beam']), q(-F.w * .84, a['beam'])]), (150, 214, 250), .34)
