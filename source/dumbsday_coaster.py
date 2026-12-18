#!/usr/bin/env python3
"""Dumbsday, shot 11: the coaster ride (the practice chat's ride, coaster.py and coaster_practice.py, passed by Sam 18
Dec), with the heroes in place of the grey riders and the bright sunny theme park Sam picked (Q5: 1) in place of the
practice's grey field. Front row: Steve and Doom (Sam's Q6); row 2: Thor (his red cape, the practice's cape) and Reed.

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
# (name, across m, forward m, raised m, what they wear): the practice's seats, the heroes in them
CP.SEATS = [('thor', -0.38, -0.88, 0.25, 'cape'), ('reed', 0.38, -0.88, 0.25, 'short hair'),
            ('steve', -0.36, 0.0, 0.0, 'short hair'), ('doom', 0.36, 0.0, 0.0, 'cloak')]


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


def _ready():
    if not _SIM:
        CP.setup(SECS)
        _, faults = CP.simulate(SECS)
        _SIM['faults'] = faults + CP.checks()
    return CP._RUN


def camera(tc):
    return CO.camera(CO.car(max(0.0, min(SECS, tc))), SECS)


def frame(tc):
    """The shot's frame at shot time tc (s), RGBA 1080 x 1920."""
    _ready()
    i = min(CP._RUN['n'], max(0, int(round(tc * CP.FPS))))
    return CP.draw(i, label=False).convert('RGBA')


if __name__ == '__main__':
    if len(sys.argv) >= 4 and sys.argv[1] == 'still':
        from PIL import Image
        ims = [frame(float(x)) for x in sys.argv[3:]]
        print('\n'.join(_SIM['faults']) or 'coaster checks: no faults')
        sh = Image.new('RGB', (540 * len(ims), 960), (255, 255, 255))
        for k, im in enumerate(ims):
            sh.paste(im.convert('RGB').resize((540, 960)), (540 * k, 0))
        sh.save(sys.argv[2], quality=88)
    else:
        print(__doc__)
