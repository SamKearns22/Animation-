#!/usr/bin/env python3
"""MAP  coaster_practice: the grey practice clip of the coaster's last shot (Dumbsday coaster practice, chat 3, 18 Dec;
Sam's Y to Q7 option 1, part (b); rule 86). Four grey stand-in riders from the crowd pack in the front car, arms up,
screaming, jolted by the bumps and the drop, hair and capes blown back; the camera ahead of the train. Uses
coaster.py (track, car, camera, riders' springs) and cloth.py (capes, cloak, hood, hair). No film's file is loaded.

  riders() ............ four grey men: row 1 (nearest, hair blown back), row 2 (raised 0.15 m: a red cape, a green
                        hooded cloak, so the cloth streams back into empty air, not into anyone's face)
  poses(ts) ........... each rider's seated pose and frame (cloth.Frame in the world) at each drawing
  simulate() .......... the cloth for the whole clip, worked out first (settled 3 s in the head wind of the lift)
  draw(i) ............. sky, ground, track behind, then the car and riders (back row first) turned by the bump roll
  clip(OUT) ........... checks (cloth.faults, the springs' ranges) then the MP4 at 1080 x 1920, 24 a second

    python3 source/coaster_practice.py clip OUT.mp4 [secs]
    python3 source/coaster_practice.py still OUT.png T [T ...]      (a sheet of drawings at those times)
"""
import math
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cloth as CL            # noqa: E402
import coaster as CO          # noqa: E402
import people as PK           # noqa: E402
import people_parts as PPt    # noqa: E402
import sitting as S           # noqa: E402

B, V = PPt.B, PPt.V
W, H, FPS = 1080, 1920, 24
SECS = 5.0
U = V.M_PER_UNIT
GREY, GREY_D = (150, 150, 156), (118, 118, 124)
CAPE_RED = (176, 46, 44)
CLOAK_GREEN = (58, 82, 62)
SKY, SKY_LO = (214, 218, 222), (236, 236, 234)
GROUND, GROUND_FAR = (176, 178, 168), (196, 198, 190)
STEEL, STEEL_D = (96, 98, 106), (70, 72, 80)
CAR, CAR_D, CAR_L = (128, 130, 138), (92, 94, 102), (160, 162, 170)
INK = (24, 20, 22)

FLOOR_UP = 0.25                       # m: the car's floor above the track's top
STAND_NECK = 890 * U                  # the kit's seated person is placed at his standing neck (j['bob'] drops it)
# (name, across m, forward m, raised m, what he wears)
SEATS = [('row2 L', -0.38, -0.88, 0.25, 'cape'), ('row2 R', 0.38, -0.88, 0.25, 'cloak'),
         ('row1 L', -0.36, 0.0, 0.0, 'short hair'), ('row1 R', 0.36, 0.0, 0.0, 'short hair')]


def riders():
    PK.install(PK.load('brexit-is-done'))      # the crowd pack's heads (never the old bald default)
    men, i = [], 0
    while len(men) < 4:
        m = PK.pooled(i, 'london')
        i += 1
        if m.get('figure') in V.WOMAN_LEGS or m.get('hat_c') or not 1.72 <= m.get('height', 1.78) <= 1.88:
            continue
        men.append(dict(m, jacket=GREY, sleeve=GREY, trousers=GREY_D, name='grey %d' % len(men), seat_solid='body'))
    assert not any(PK.head_faults(m) for m in men)
    return men


SEAT = S.Seat('office')
SUBX = 4                     # cloth steps per drawing x SUB: at 18 m/s the wind load needs 1/960 s steps


def pose(sp, mo, i, scream):
    """The seated pose at drawing i from the rider's springs (coaster.rider_motion)."""
    base = S.spec_upright(sp, SEAT)
    hand = (float(mo['hx'][i]), float(mo['hy'][i]), float(mo['hz'][i]))
    base = dict(base, arms={s: S.arm_free(hand, (1.0, 0.2, -0.3), 'palm') for s in 'LR'})
    j = S.realize(sp, SEAT, base)
    j['chair_draw'] = lambda *a, **k: None          # the coaster car is drawn instead of the office chair
    j['mid'] = []
    j['head_dy'] = float(mo['head_dy'][i])
    j['nod'] = float(mo['nod'][i])
    j['head_roll'] = float(mo['roll'][i])
    return j


def mouth_at(t):
    """Screaming with excitement: a round gasp over the crest, then wide open (the house heads' mouth shapes)."""
    return 'v:O' if t < 1.1 else 'v:AI'


_RUN = {}


def setup(secs=SECS):
    """Riders, their springs per drawing (and per cloth step), poses per drawing."""
    if _RUN.get('secs') == secs:
        return _RUN
    men = riders()
    n = int(round(secs * FPS))
    ts = np.arange(n + 1) / FPS
    fine = np.arange(int(round(secs * FPS * CL.SUB)) + 1) / (FPS * CL.SUB)
    motion = [CO.rider_motion(fine, seed=k + 3, hx0=165.0 if SEATS[k][4] == 'cloak' else 200.0)
              for k in range(len(SEATS))]
    step = CL.SUB
    poses = [[pose(men[k], {kk: vv[::step] for kk, vv in motion[k].items()}, i, None) for i in range(n + 1)]
             for k in range(len(SEATS))]
    _RUN.update(secs=secs, men=men, ts=ts, fine=fine, motion=motion, poses=poses, n=n)
    return _RUN


def frame_of(k, t, j=None):
    """cloth.Frame of rider k at clip time t: his neck base in the world, the car's axes (bump roll included)."""
    R = _RUN
    _, ax, fw, raised, _ = SEATS[k]
    cs = CO.car(t)
    fi = min(len(R['fine']) - 1, max(0, int(round(t * FPS * CL.SUB))))
    heave = float(R['motion'][k]['heave'][fi])
    bob = (j or R['poses'][k][0])['bob'] * U
    up = FLOOR_UP + raised + STAND_NECK - bob + heave
    return CL.Frame(CO.car_point(cs, ax, up, fw), CO.car_axes(cs)), cs


def _blend(a, b, u):
    out = dict(a)
    for key, v in b.items():
        if key in a and isinstance(v, tuple) and isinstance(a[key], tuple) and len(v) == len(a[key]) and \
                all(isinstance(x, (int, float)) for x in v):
            out[key] = tuple(x + (y - x) * u for x, y in zip(a[key], v))
        elif key in a and isinstance(v, (int, float)) and not isinstance(v, bool) and isinstance(a[key], (int, float)):
            out[key] = a[key] + (v - a[key]) * u
    return out


def j_at(k, t):
    P = _RUN['poses'][k]
    x = min(len(P) - 1.0, max(0.0, t * FPS))
    i = int(x)
    if i >= len(P) - 1:
        return P[-1]
    return _blend(P[i], P[i + 1], x - i)


def make_cloths(k, j):
    kind = SEATS[k][4]
    sp = _RUN['men'][k]
    hair = tuple(sp.get('hair_c', (40, 34, 30)))
    if kind == 'cape':
        return [CL.cape(j, colour=CAPE_RED, name='cape')]
    if kind == 'cloak':
        return [CL.cloak(j, colour=CLOAK_GREEN, name='cloak'), CL.hood(j, colour=CLOAK_GREEN, name='hood')]
    return []                                           # short hair barely moves at 18 m/s: no locks (they read as
    #                                                     spikes from the front; long hair waits for the heroes' cuts)


def _head_pins(cl):
    """Hair locks follow the drawn head's roll and drop (the kit turns the head about (0, -50))."""
    orig = cl.pin_at

    def pin_at(jj):
        P = np.array(orig(jj), float)
        r = math.radians(jj.get('head_roll', 0.0))
        c, s = math.cos(r), math.sin(r)
        x, y = P[:, 0], P[:, 1] + 50.0
        P[:, 0], P[:, 1] = x * c - y * s, x * s + y * c - 50.0
        P[:, 1] += jj.get('head_dy', 0.0)
        return P
    cl.pin_at = pin_at
    return cl


def _sim_one(args):
    k, c_i = args
    j0 = _RUN['poses'][k][0]
    cl = make_cloths(k, j0)[c_i]
    if cl.name == 'hair':
        _head_pins(cl)
    fr0, cs0 = frame_of(k, 0.0)
    cl.start(fr0, j0)
    head = -cs0.v * cs0.F                                   # the lift's own head wind while it settles
    cl.run(lambda t: (fr0, j0, head), -3.0, 0.0, keep=False, sub=CL.SUB * SUBX)
    cl.log.clear()

    def at(t):
        j = j_at(k, t)
        fr, _ = frame_of(k, t, j)
        return fr, j, np.zeros(3)
    sims = cl.run(at, 0.0, _RUN['secs'], sub=CL.SUB * SUBX)
    return k, c_i, [(t, Ub) for t, Ub, _ in sims], CL.faults(cl, SEATS[k][0])


def simulate(secs=SECS):
    setup(secs)
    jobs = [(k, c) for k in range(len(SEATS)) for c in range(len(make_cloths(k, _RUN['poses'][k][0])))]
    from multiprocessing import Pool
    with Pool(min(len(jobs), os.cpu_count() or 1)) as pool:
        got = pool.map(_sim_one, jobs)
    sims, faults = {}, []
    for k, c, s, f in got:
        sims[(k, c)] = s
        faults += f
    _RUN['sims'] = sims
    _RUN['cloths'] = {(k, c): make_cloths(k, _RUN['poses'][k][0])[c] for k, c in jobs}
    return sims, faults


# ------------------------------------------------------------------------------------------------ the picture
def _clip_seg(cam, a, b):
    """The part of the world segment a-b in front of the camera's near plane, as screen points (or None)."""
    da, db = cam.depth(tuple(a)), cam.depth(tuple(b))
    n = cam.NEAR + 0.05
    if da < n and db < n:
        return None
    if da < n:
        a = a + (b - a) * ((n - da) / (db - da))
    elif db < n:
        b = b + (a - b) * ((n - db) / (da - db))
    return cam.P(tuple(a)), cam.P(tuple(b))


def _poly(cam, pts):
    """A world polygon clipped at the near plane, as screen points."""
    n = cam.NEAR + 0.05
    out = []
    m = len(pts)
    for i in range(m):
        a, b = np.asarray(pts[i], float), np.asarray(pts[(i + 1) % m], float)
        da, db = cam.depth(tuple(a)), cam.depth(tuple(b))
        if da >= n:
            out.append(cam.P(tuple(a)))
        if (da >= n) != (db >= n):
            q = a + (b - a) * ((n - da) / (db - da))
            out.append(cam.P(tuple(q)))
    return out


def background(cam, cs):
    img = Image.new('RGBA', (W, H), SKY + (255,))
    g = ImageDraw.Draw(img)
    # the sky a little lighter towards the horizon: bands by the screen height of the horizon
    far = 3000.0
    hz = [cam.P((x, 0.0, cs.pos[2] + far)) for x in (-far, far)] + \
         [cam.P((x, 0.0, cs.pos[2] - far)) for x in (-far, far)]
    gq = _poly(cam, [(-far, 0.0, cs.pos[2] - far), (far, 0.0, cs.pos[2] - far), (far, 0.0, cs.pos[2] + far),
                     (-far, 0.0, cs.pos[2] + far)])
    if len(gq) >= 3:
        g.polygon(gq, fill=GROUND)
    # field lines on the ground (every 6 m across, every 6 m along), near ones darker
    z0 = math.floor(cs.pos[2] / 6.0) * 6.0
    for xx in np.arange(-60, 61, 6.0):
        seg = _clip_seg(cam, np.array([xx, 0.0, z0 - 90.0]), np.array([xx, 0.0, z0 + 150.0]))
        if seg:
            g.line(seg, fill=(160, 162, 152), width=2)
    for zz in np.arange(z0 - 90.0, z0 + 150.0, 6.0):
        seg = _clip_seg(cam, np.array([-60.0, 0.0, zz]), np.array([60.0, 0.0, zz]))
        if seg:
            g.line(seg, fill=(160, 162, 152), width=2)
    # far hills on the horizon (a ring at 400 m), for where the sky meets the ground
    hill = []
    for a in np.linspace(-1.2, 1.2, 60):
        d = 420.0
        x, z = d * math.sin(a), cs.pos[2] + d * math.cos(a)
        y = 14 + 10 * math.sin(a * 7.0) + 6 * math.sin(a * 17.0 + 1.0)
        hill.append((x, y, z))
    pts = _poly(cam, [hill[0][:1] + (0.0,) + hill[0][2:]] + hill + [hill[-1][:1] + (0.0,) + hill[-1][2:]])
    if len(pts) >= 3:
        g.polygon(pts, fill=GROUND_FAR)
    return img


AHEAD = 30.0                # m of track drawn ahead of the front car (clipped at the lens's near plane)


def track_lines(img, cam, cs):
    """The track behind the train, under it and AHEAD of it to the lens (Dumbsday, Sam 19 Dec: "ensure the front of
    the tracks can be seen, that there is a rail before the cart": drawn only behind, the car looked to float): two
    rails, ties, and supports to the ground."""
    tr = CO.track()
    g = ImageDraw.Draw(img)
    s0 = cs.s
    idx = np.flatnonzero((tr['s'] > s0 - 70.0) & (tr['s'] < s0 + AHEAD))[::10]
    P = np.stack([np.zeros(len(idx)), tr['y'][idx], tr['z'][idx]], axis=1)
    th = tr['th'][idx]
    Up = np.stack([np.zeros(len(idx)), np.cos(th), np.sin(th)], axis=1)
    # supports every 4 m (two legs splayed out to the ground), far first
    for si in np.arange(math.ceil((s0 - 70) / 4.0) * 4.0, s0 + AHEAD, 4.0)[::1]:
        k = int(np.argmin(np.abs(tr['s'] - si)))
        y, z = tr['y'][k], tr['z'][k]
        if y < 0.8:
            continue
        for sx in (-1, 1):
            seg = _clip_seg(cam, np.array([sx * 0.55, y - 0.2, z]), np.array([sx * (0.9 + 0.08 * y), 0.0, z]))
            if seg:
                ppm = cam.project((0.0, y, z))[1]
                g.line(seg, fill=STEEL_D, width=max(2, int(0.14 * ppm)))
    # ties
    for a in range(len(idx)):
        if a % 2:
            continue
        p = P[a] - 0.06 * Up[a]
        seg = _clip_seg(cam, p + np.array([-0.7, 0, 0]), p + np.array([0.7, 0, 0]))
        if seg:
            ppm = cam.project(tuple(p))[1]
            g.line(seg, fill=STEEL_D, width=max(1, int(0.08 * ppm)))
    # rails
    for sx in (-0.55, 0.55):
        for a in range(len(idx) - 1):
            seg = _clip_seg(cam, P[a] + np.array([sx, 0, 0]), P[a + 1] + np.array([sx, 0, 0]))
            if seg:
                ppm = cam.project(tuple(P[a]))[1]
                g.line(seg, fill=STEEL, width=max(2, int(0.07 * ppm)))


def _face(g, cam, cs, pts, fill, outline=INK, w=4):
    q = [cam.P(tuple(CO.car_point(cs, *p))) for p in pts]
    g.polygon(q, fill=fill)
    g.line(q + [q[0]], fill=outline, width=w, joint='curve')


TOP = 0.92                  # m: the car's sides and nose top above the track (about a seated rider's waist)


def car_back(g, cam, cs):
    """The car's tub behind and between the rows: the back wall, the floor, the seats' backs."""
    hw = 0.80
    _face(g, cam, cs, [(-hw, 0.0, -1.50), (hw, 0.0, -1.50), (hw, TOP + 0.25, -1.50), (-hw, TOP + 0.25, -1.50)], CAR_D)
    for sx in (-1, 1):            # the sides, before every rider: their raised arms are nearer than the walls' tops
        _face(g, cam, cs, [(sx * hw, 0.05, -1.50), (sx * hw, TOP + 0.25, -1.50), (sx * hw, TOP, 0.35),
                           (sx * hw, 0.05, 0.60)], CAR)
    b = -0.88 - 0.30                                       # row 2's seat back
    top = FLOOR_UP + 0.25 + 0.95
    _face(g, cam, cs, [(-0.72, top, b - 0.12), (0.72, top, b - 0.12), (0.72, top, b), (-0.72, top, b)], CAR_L)
    _face(g, cam, cs, [(-0.72, 0.6, b), (0.72, 0.6, b), (0.72, top, b), (-0.72, top, b)], CAR)


def row1_back(g, cam, cs):
    """Row 1's seat back, drawn after row 2 (it hides row 2's legs) and before row 1."""
    b, top = -0.30, FLOOR_UP + 0.95
    _face(g, cam, cs, [(-0.72, top, b - 0.12), (0.72, top, b - 0.12), (0.72, top, b), (-0.72, top, b)], CAR_L)
    _face(g, cam, cs, [(-0.72, 0.6, b), (0.72, 0.6, b), (0.72, top, b), (-0.72, top, b)], CAR)


def car_front(g, cam, cs):
    """Over the riders: the lap bars and the wedge nose in front of row 1, the wheels under it."""
    hw = 0.80
    # wheels and the bogie under the car (dark), on the rails
    _face(g, cam, cs, [(-0.62, -0.12, -1.2), (0.62, -0.12, -1.2), (0.62, -0.12, 0.6), (-0.62, -0.12, 0.6)], STEEL_D)
    for k, (_, ax, fw, raised, _) in enumerate(SEATS):     # lap bars: a padded bar across each front rider's lap
        if fw < 0:
            continue
        y = FLOOR_UP + raised + 0.58
        _face(g, cam, cs, [(ax - 0.18, y, fw + 0.26), (ax + 0.18, y, fw + 0.26), (ax + 0.18, y + 0.10, fw + 0.30),
                           (ax - 0.18, y + 0.10, fw + 0.30)], STEEL_D, w=3)
    # the nose's two sides, joining the tub's sides to the front face (Dumbsday, Sam 19 Dec: "you can see the sides of
    # the carriage separate from the main body as it goes down": seen from above on the drop, the nose had no sides,
    # so the front face floated apart from the tub's walls)
    for sx in (-1, 1):
        _face(g, cam, cs, [(sx * hw, TOP, 0.35), (sx * 0.66, 0.74, 0.72), (sx * 0.60, 0.05, 0.86), (sx * hw, 0.05, 0.60)],
              CAR_D)
    # the nose: its top deck slopes down and forward from the riders' waists, then the front face
    _face(g, cam, cs, [(-hw, TOP, 0.35), (hw, TOP, 0.35), (0.66, 0.74, 0.72), (-0.66, 0.74, 0.72)], CAR_L)
    _face(g, cam, cs, [(-0.66, 0.74, 0.72), (0.66, 0.74, 0.72), (0.60, 0.05, 0.86), (-0.60, 0.05, 0.86)], CAR)
    _face(g, cam, cs, [(-0.5, 0.36, 0.80), (0.5, 0.36, 0.80), (0.5, 0.46, 0.78), (-0.5, 0.46, 0.78)], CAR_D, w=3)


def draw(i, label=True):
    R = _RUN
    t = i / FPS
    cs = CO.car(t)
    cam = CO.camera(cs, R['secs'])
    img = background(cam, cs)
    track_lines(img, cam, cs)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(lay)
    car_back(g, cam, cs)
    B.SS = 1
    for k in range(len(SEATS)):
        j = dict(R['poses'][k][i])
        fr, _ = frame_of(k, t, j)
        stand = fr.pos + CO.car_axes(cs) @ np.array([0.0, -j['bob'] * U, 0.0])   # the kit's placing point
        (X, Y), ppm = cam.project(tuple(stand))
        nk = cam.project(tuple(fr.pos))[0]
        d = np.asarray(cam.pos) - fr.pos
        upv = CO.car_axes(cs)[:, 1] * -1
        e = float(np.clip(np.dot(d, upv) / np.linalg.norm(d), 0.05, 0.5))
        sp = dict(R['men'][k], mouth=mouth_at(t), sing_smile=t >= 1.1)
        cl = [(R['cloths'][(k, c)], R['sims'][(k, c)][min(i, len(R['sims'][(k, c)]) - 1)][1])
              for c in range(len(make_cloths(k, j))) if (k, c) in R['sims']]
        old = V._E[0]
        V._E[0] = e
        try:
            CL.person(lay, B.Cam(1.0, 540, 960), X, Y, ppm * U, sp, t, 0.0, j, cl,
                      tilt=(e, math.sqrt(1 - e * e)))
        finally:
            V._E[0] = old
        if k == 1:
            row1_back(ImageDraw.Draw(lay), cam, cs)
    car_front(ImageDraw.Draw(lay), cam, cs)
    piv = cam.P(tuple(CO.car_point(cs, 0.0, 1.0, 0.0)))
    if abs(cs.roll) > 1e-4:
        lay = lay.rotate(math.degrees(cs.roll), resample=Image.BICUBIC, center=piv)
    img.alpha_composite(lay)
    if label:
        g = ImageDraw.Draw(img)
        g.rectangle([0, 0, W, 40], fill=(255, 255, 255))
        g.text((12, 12), 'PRACTICE (grey): coaster, last shot  %.2f s  %.0f km/h  %.1f g' %
               (t, cs.v * 3.6, cs.load), fill=(20, 20, 20))
    return img.convert('RGB')


def _run(args):
    idx, tmp = args
    for i in idx:
        draw(i).save(os.path.join(tmp, '%04d.png' % i))


def checks():
    """The riders' springs stay in their ranges (no body through the seat or over the bar); cloth faults."""
    out = []
    for k, m in enumerate(_RUN['motion']):
        if m['heave'].min() < -0.061 or m['heave'].max() > 0.041:
            out.append('%s: body heave out of range' % SEATS[k][0])
        for i, j in enumerate(_RUN['poses'][k]):
            if j.get('_faults'):
                out.append('%s at %.2f s: %s' % (SEATS[k][0], i / FPS, j['_faults']))
                break
    return out


def clip(out, secs=SECS):
    setup(secs)
    sims, faults = simulate(secs)
    faults += checks()
    print('\n'.join(faults) or 'checks: no faults')
    tmp = tempfile.mkdtemp(prefix='coaster-')
    from multiprocessing import Pool
    w = min(4, os.cpu_count() or 1)
    with Pool(w) as pool:
        pool.map(_run, [(list(range(r, _RUN['n'], w)), tmp) for r in range(w)])
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(tmp, '%04d.png'),
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', out], check=True)
    print(out, tmp)
    return faults, tmp


def still(out, times, secs=None):
    secs = secs or SECS
    setup(secs)
    _, faults = simulate(secs)
    print('\n'.join(faults + checks()) or 'checks: no faults')
    ims = [draw(min(_RUN['n'], int(round(t * FPS)))) for t in times]
    sheet = Image.new('RGB', (W // 2 * len(ims), H // 2), (255, 255, 255))
    for a, im in enumerate(ims):
        sheet.paste(im.resize((W // 2, H // 2)), (a * W // 2, 0))
    sheet.save(out)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'clip':
        clip(a[1], float(a[2]) if len(a) > 2 else SECS)
    elif a[0] == 'still':
        ts = [float(x) for x in a[2:]]
        still(a[1], ts)
