#!/usr/bin/env python3
"""The House of Commons full: hundreds of MPs seated on the stepped benches (construction plan section 6: "a packed
chamber from high up", the practice shot from camera 2 before any film uses cameras 1, 2 or 8).

MAP
  seats() .......... every seat place: (side, row, x, platform height, z), PITCH (0.52 m) a person, gangway clear
  bench_seat(), seated_pose()  the bench as the sitting kit's Seat at the room's size; the kit's seated pose on it
  put_on_bench() ... one person seated at a seat place through a set camera, at the room's size (CS.PEOPLE),
                     hips on the cushion; near_camera(): no one sits where a TV camera stands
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
PITCH = 0.52          # m of bench per seated MP: shoulder to shoulder, as camera 4's still measures the packed bench
#                       (build chat 14: Burghart to the woman two seats on, 0.51 m a seat; their shoulders 0.43 m)
HIP_IN = 0.22         # m from the seat's front edge to the hip: the kit's thigh (0.28 m at the room's size) just
#                       reaches past the edge, so the knee bends over it (the sitting kit's check_legs passes)
SMALLEST = 16         # px: the smallest MP drawn (build chat 14: the solid seated body draws cleanly down to 16 px;
#                       the old 40 px limit, from when the kit raised on small hands, left camera 2's far benches empty)
CAMERA_ROOM = 1.3     # m: nobody sits this near a TV camera, standing in their place (camera 6's one huge head)


def seats():
    S = CS.SPEC
    out = []
    for s in (-1, 1):
        for k in range(5):
            x = s * (S['bench_x'] + k * S['row_d'] + 0.04 + HIP_IN)
            yp = S['step0'] + k * S['rise']
            for z0, z1 in CS._segments():
                n = int((z1 - z0 - 0.2) / PITCH)
                for i in range(n):
                    out.append((s, k, x, yp, z0 + 0.1 + PITCH * (i + 0.5)))
    return out


CUSHION = 0.04        # m the hips sink into the bench's deep buttoned leather


def bench_seat(f, hip_in=None, cushion=None):
    """The bench as the sitting kit's Seat for someone drawn at size f (kit units of V.M_PER_UNIT * f metres): the
    seat's height over the platform (SPEC seat_h), its front edge HIP_IN ahead of the hip, the back where the bench's
    back stands; nothing drawn (the set draws the bench)."""
    import sitting as ST
    import views as V
    S = CS.SPEC
    u = V.M_PER_UNIT * f
    hi = HIP_IN if hip_in is None else hip_in
    cu = CUSHION if cushion is None else cushion
    return ST.Seat('office', h=S['seat_h'] / u, front=(hi + 0.03) / u, rear=-(S['seat_d'] - hi) / u,
                   width=PITCH / 2 / u, back_top=(S['back_h'] - S['seat_h']) / u, back_z=-(S['seat_d'] - hi) / u,
                   cushion=cu / u, swivel=False, col=CS.GREEN, top=CS.GREEN_L)


def seated_pose(sp, f, name='upright'):
    """The sitting kit's pose on the bench: hips on the cushion, the thighs over the front edge, feet on the
    platform, hands on the thighs (front on the lap and knees show, rule 80). ST.check_frame and check_legs pass."""
    import sitting as ST
    seat = bench_seat(f)
    spec = ST.spec_upright(sp, seat, apart=True) if name == 'upright' else ST.POSES[name][0](sp, seat)
    j = ST.realize(sp, seat, spec)        # 'upright, apart' (R7 chat 11): each thigh sloped until its foot finds the
    #                                       floor, the shin straight down: on the high bench the default feet put
    #                                       the shins through the seat (the kit's check_legs, build chat 14)
    j['chair_draw'] = lambda *a, **k: None          # the set draws the bench
    j['mid'], j['pre'] = [], []
    return j


def put_on_bench(img, cam, sp, x, yp, z, facing, t=0.0, pose='upright'):
    """One MP seated at a seat place (x, platform yp, z) through a set camera, at the room's size (CS.PEOPLE)."""
    import views as V
    import people
    M = V.M_PER_UNIT
    f = sp.get('height', 1.75) / 1.75 * CS.PEOPLE
    S = CS.SPEC
    hip = (x, yp + S['seat_h'] - CUSHION, z)
    (Xh, Yh), _ = cam.project(hip)
    _, k = cam.project((x, yp + S['seat_h'] + 0.3 * f, z))     # px a metre at the body's middle
    sc = k * M * f                      # build chat 14: true size from the distance, not from a standing height's
    #                                     span on screen (camera 2 looks 41 deg down: the near MPs came out a fifth
    #                                     of their size)
    fd = (math.sin(math.radians(facing)), math.cos(math.radians(facing)))
    yaw = cam.yaw_of((x, yp, z), fd)
    W, H = img.size
    if Xh + 500 * sc < 0 or Xh - 500 * sc > W or Yh - 800 * sc > H or Yh + 500 * sc < 0 or cam.depth(hip) < 0.3:
        return None                     # wholly outside the picture (a long lens sees a few seats): not drawn
    if sc * 928 < SMALLEST:             # a speck (the far rows through a wide TV lens): counted, never silently lost
        SKIPPED[0] += 1
        return None
    j = seated_pose(sp, f, pose)
    sp = people.seat_body(dict(sp, full=True, pose='custom'))      # the seated body tool (the spec Sam passed)
    y0 = Yh - (V.HIP_Y + j['bob']) * sc  # pinned by the hips to the seat (from a high camera the floor point
    #                                     lies far below them on screen: drawn upright, the kit's eye-level view)
    return V.person(img, FLAT, Xh, y0, sc, sp, t, yaw, j)


def near_camera(p, cam):
    """Is seat place p where a TV camera stands (within CAMERA_ROOM across the floor)?"""
    return math.hypot(p[2] - cam.pos[0], p[4] - cam.pos[2]) < CAMERA_ROOM


def full(cam, img=None, limit=None):
    import people
    st = [p for p in seats() if not near_camera(p, cam)]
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
