#!/usr/bin/env python3
"""The House of Commons full: hundreds of MPs seated on the stepped benches (construction plan section 6: "a packed
chamber from high up", the practice shot from camera 2 before any film uses cameras 1, 2 or 8).

MAP
  seats() .......... every seat place: (side, row, x, platform height, z), about 0.62 m a person, gangway left clear
  put_on_bench() ... one person seated at a seat place through a set camera (newsdesk_set.put_seated, lifted onto
                     the row's platform)
  full() ........... the chamber through a camera with every seat filled from the MPs crowd (story/commons-people.txt): drawn
                     back row first; after each row the bench of the row in front is drawn again over its legs, as
                     the real benches hide them in the stills
  `python3 source/commons_crowd.py still OUT.png [CAM]`  the practice frame (house look), default camera 2
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import commons_set as CS                                                               # noqa: E402
from sets import draw_parts, FLAT                                                     # noqa: E402

SKIPPED = [0]       # MPs too small to draw in the last full() (see put_on_bench)
PITCH = 0.62          # m of bench per seated MP (shoulder to shoulder, as the packed stills show)


def seats():
    S = CS.SPEC
    out = []
    for s in (-1, 1):
        for k in range(5):
            x = s * (S['bench_x'] + k * S['row_d'] + 0.04 + S['seat_d'] * 0.55)
            yp = S['step0'] + k * S['rise']
            for z0, z1 in CS._segments():
                n = int((z1 - z0 - 0.2) / PITCH)
                for i in range(n):
                    out.append((s, k, x, yp, z0 + 0.1 + PITCH * (i + 0.5)))
    return out


def put_on_bench(img, cam, sp, x, yp, z, facing, t=0.0):
    import views as V
    import moves
    M = V.M_PER_UNIT
    f = sp.get('height', 1.75) / 1.75
    neck = 928 * M * f
    (Xn, Yn), k = cam.project((x, yp + neck, z))
    (Xf, Yf), _ = cam.project((x, yp, z))
    sc = max(1e-3, (Yf - Yn) / 928.0)
    fd = (math.sin(math.radians(facing)), math.cos(math.radians(facing)))
    yaw = cam.yaw_of((x, yp, z), fd)
    j = moves.seated(sp)
    j['seated'] = False                                  # the bench is the set's
    if sc * 928 < 40:                   # under 40 px tall (the far rows through a wide TV lens): too small for the
        SKIPPED[0] += 1                 # kit's hands and ink to draw (it raised); counted, never silently lost
        return None
    return V.person(img, FLAT, Xf, Yf - 928 * sc, sc, dict(sp, full=True, pose='custom'), t, yaw, j)


def full(cam, img=None, limit=None):
    import people
    st = seats()
    if limit:
        st = st[::max(1, len(st) // limit)]
    mps = people.crowds('commons')['mps']                # story/commons-people.txt: suits, ties, no hats
    cast = {p: people.crowd_person(mps, i) for i, p in enumerate(sorted(st, key=lambda q: (q[4], q[1], q[0])))}
    people.install({str(i): sp for i, sp in enumerate(cast.values())})
    img = CS.draw(cam, img)
    for k in range(4, -1, -1):
        for side in (-1, 1):
            row = [p for p in st if p[0] == side and p[1] == k]
            row.sort(key=lambda p: -math.dist((p[2], p[3] + 1.0, p[4]), cam.pos))
            for p in row:
                s, kk, x, yp, z = p
                put_on_bench(img, cam, cast[p], x, yp, z, 90.0 if s < 0 else -90.0)
            if k > 0:                                    # the bench in front hides this row's legs
                only = {(side, k - 1)}
                draw_parts(img, cam, CS.bench_rows(only) + CS.bench_end_posts(only), per_pixel=True)
    return img


if __name__ == '__main__':
    if sys.argv[1:2] == ['still']:
        import house_look
        CS.B.SS = 1
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 2
        lim = int(sys.argv[4]) if len(sys.argv) > 4 else None
        im = full(CS.film_cam(n), limit=lim)
        house_look.for_sam(im.convert('RGB')).save(sys.argv[2])
        print('saved', sys.argv[2], len(seats()), 'seats')
