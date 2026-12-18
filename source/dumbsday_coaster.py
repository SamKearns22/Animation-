#!/usr/bin/env python3
"""Dumbsday, shot 11: the coaster ride (the practice chat's ride, coaster.py and coaster_practice.py, passed by Sam 18
Dec), with the heroes in place of the grey riders and the bright sunny theme park Sam picked (Q5: 1) in place of the
practice's grey field. Front row: Steve and Doom (Sam's Q6); row 2: Thor (his red cape, the practice's cape) and Reed;
two more cars behind for the other seven (animatic chat 1).

    python3 source/dumbsday_coaster.py still OUT.jpg T [T ...]   stills at these shot times (0-5 s)
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import coaster as CO              # noqa: E402
import coaster_practice as CP     # noqa: E402

SECS = 5.0
# the bright park: a clear blue sky, green grass, a red train (the practice's greys recoloured; the same drawing)
CP.SKY, CP.SKY_LO = (120, 182, 236), (176, 214, 242)
CP.GROUND, CP.GROUND_FAR = (112, 176, 84), (138, 190, 110)
CP.CAR, CP.CAR_D, CP.CAR_L = (204, 44, 40), (150, 30, 30), (236, 92, 80)
CP.STEEL, CP.STEEL_D = (236, 196, 40), (60, 60, 70)
CP.CAPE_RED = (176, 32, 36)
# (name, across m, forward m, raised m, what they wear): the practice's two-row car, three of them now (board chat:
# only 4 of the 11 fitted; Sam's Q6: Doom and Steve in the front row, everyone else behind). Each seat names its car
# (CAR_OF, 0 = the front car); forward is in that car's own frame. Car 2's row 2 right seat is empty.
CP.SEATS = [('thor', -0.38, -0.88, 0.25, 'cape'), ('reed', 0.38, -0.88, 0.25, 'short hair'),
            ('steve', -0.36, 0.0, 0.0, 'short hair'), ('doom', 0.36, 0.0, 0.0, 'cloak'),
            ('gambit', -0.38, -0.88, 0.25, 'short hair'), ('nightcrawler', 0.38, -0.88, 0.25, 'short hair'),
            ('samw', -0.36, 0.0, 0.0, 'short hair'), ('cyclops', 0.36, 0.0, 0.0, 'short hair'),
            ('shangchi', -0.38, -0.88, 0.25, 'short hair'),
            ('mystique', -0.36, 0.0, 0.0, 'short hair'), ('yelena', 0.36, 0.0, 0.0, 'short hair')]
CAR_OF = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2]
CARS = 3
GAP = 2.55          # m from one car's front row to the next's (the car is 2.4 m nose to tail; a short coupling)


def riders():
    import dumbsday as D
    import dumbsday_doom as DD
    out = []
    for name, *_ in CP.SEATS:
        sp = dict(DD.DOOM) if name == 'doom' else dict(D.CAST[name])
        out.append(dict(sp, name=name, seat_solid='body'))
    return out


CP.riders = riders
_SIM = {}


def car_at(c, tc):
    """Car c's state at clip time tc: the same track GAP * c metres further back (it meets each bump and the drop
    later, as a real train does): the front car's time when it stood where car c stands now."""
    import numpy as np
    if c == 0:
        return CO.car(tc)
    tr, t0 = CO.track(), CO.clip_t0()
    s_now = float(np.interp(tc + t0, tr['t'], tr['s']))
    return CO.car(float(np.interp(s_now - GAP * c, tr['s'], tr['t'])) - t0)


def _frame_of(k, t, j=None):
    """coaster_practice.frame_of, in the rider's own car."""
    R = CP._RUN
    _, ax, fw, raised, _ = CP.SEATS[k]
    cs = car_at(CAR_OF[k], t)
    fi = min(len(R['fine']) - 1, max(0, int(round(t * CP.FPS * CP.CL.SUB))))
    heave = float(R['motion'][k]['heave'][fi])
    bob = (j or R['poses'][k][0])['bob'] * CP.U
    up = CP.FLOOR_UP + raised + CP.STAND_NECK - bob + heave
    return CP.CL.Frame(CO.car_point(cs, ax, up, fw), CO.car_axes(cs)), cs


CP.frame_of = _frame_of


def _simulate(secs=SECS):
    """coaster_practice.simulate, but one job after another inside a render worker (animatic chat 1: the engine's
    workers are daemon processes, which may not start a pool of their own; the ride's frames came out black)."""
    import multiprocessing as mp
    if not mp.current_process().daemon:
        return _SIM_POOL(secs)
    CP.setup(secs)
    jobs = [(k, c) for k in range(len(CP.SEATS)) for c in range(len(CP.make_cloths(k, CP._RUN['poses'][k][0])))]
    sims, faults = {}, []
    for k, c, s_, f in map(CP._sim_one, jobs):
        sims[(k, c)] = s_
        faults += f
    CP._RUN['sims'] = sims
    CP._RUN['cloths'] = {(k, c): CP.make_cloths(k, CP._RUN['poses'][k][0])[c] for k, c in jobs}
    return sims, faults


_SIM_POOL = CP.simulate
CP.simulate = _simulate


def _ready():
    if not _SIM:
        CP.setup(SECS)
        _, faults = CP.simulate(SECS)
        _SIM['faults'] = faults + CP.checks()
    return CP._RUN


def draw(i):
    """The train at drawing i: the back car first, each car's tub, its row 2, row 1's seat back, row 1, then its
    nose and bars over them (coaster_practice.draw's order, per car), each rider at their true distance from the
    lens (cover.person), each car turned by its own bump roll."""
    import math
    import numpy as np
    from PIL import Image, ImageDraw
    import body as B
    import cover
    import views as V
    R = CP._RUN
    t = i / CP.FPS
    cs0 = CO.car(t)
    cam = CO.camera(cs0, R['secs'])
    img = CP.background(cam, cs0)
    CP.track_lines(img, cam, cs0)
    ss = B.SS
    B.SS = 1
    try:
        for c in reversed(range(CARS)):
            cs = car_at(c, t)
            lay = Image.new('RGBA', (CP.W, CP.H), (0, 0, 0, 0))
            CP.car_back(ImageDraw.Draw(lay), cam, cs)
            seats = [k for k in range(len(CP.SEATS)) if CAR_OF[k] == c]
            seats.sort(key=lambda k: CP.SEATS[k][2])                # row 2 (further back) first
            backed = False
            for k in seats:
                if CP.SEATS[k][2] > -0.5 and not backed:
                    CP.row1_back(ImageDraw.Draw(lay), cam, cs)
                    backed = True
                j = dict(R['poses'][k][i])
                fr, _ = _frame_of(k, t, j)
                stand = fr.pos + CO.car_axes(cs) @ np.array([0.0, -j['bob'] * CP.U, 0.0])
                (X, Y), ppm = cam.project(tuple(stand))
                d = np.asarray(cam.pos) - fr.pos
                upv = CO.car_axes(cs)[:, 1] * -1
                e = float(np.clip(np.dot(d, upv) / np.linalg.norm(d), 0.05, 0.5))
                sp = dict(R['men'][k], mouth=CP.mouth_at(t), sing_smile=t >= 1.1)
                cl = [(R['cloths'][(k, q)], R['sims'][(k, q)][min(i, len(R['sims'][(k, q)]) - 1)][1])
                      for q in range(len(CP.make_cloths(k, j))) if (k, q) in R['sims']]
                old = V._E[0]
                V._E[0] = e
                try:
                    with cover.person(lay, CP.SEATS[k][0], float(np.linalg.norm(d))):
                        CP.CL.person(lay, B.Cam(1.0, 540, 960), X, Y, ppm * CP.U, sp, t, 0.0, j, cl,
                                     tilt=(e, math.sqrt(1 - e * e)))
                finally:
                    V._E[0] = old
            if not backed:
                CP.row1_back(ImageDraw.Draw(lay), cam, cs)
            CP.car_front(ImageDraw.Draw(lay), cam, cs)
            piv = cam.P(tuple(CO.car_point(cs, 0.0, 1.0, 0.0)))
            if abs(cs.roll) > 1e-4:
                lay = lay.rotate(math.degrees(cs.roll), resample=Image.BICUBIC, center=piv)
            img.alpha_composite(lay)
    finally:
        B.SS = ss
    return img.convert('RGB')


def camera(tc):
    return CO.camera(CO.car(max(0.0, min(SECS, tc))), SECS)


def frame(tc):
    """The shot's frame at shot time tc (s), RGBA 1080 x 1920."""
    _ready()
    i = min(CP._RUN['n'], max(0, int(round(tc * CP.FPS))))
    return draw(i).convert('RGBA')


if __name__ == '__main__':
    if len(sys.argv) >= 4 and sys.argv[1] == 'still':
        from PIL import Image
        import house_look                    # rule S7: stills for Sam carry the paper look, on the whole frame
        ims = [house_look.for_sam(frame(float(x)).convert('RGB')) for x in sys.argv[3:]]
        print('\n'.join(_SIM['faults']) or 'coaster checks: no faults')
        sh = Image.new('RGB', (540 * len(ims), 960), (255, 255, 255))
        for k, im in enumerate(ims):
            sh.paste(im.convert('RGB').resize((540, 960)), (540 * k, 0))
        sh.save(sys.argv[2], quality=88)
    else:
        print(__doc__)
