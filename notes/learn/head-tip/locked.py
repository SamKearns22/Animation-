#!/usr/bin/env python3
"""Note 32's locked proof: heads drawn WITHOUT the tip switch (every locked film) are pixel-identical before and after
the head-tip kit. Draws a fixed set of heads (nods, leans, three-quarter and side turns, the flat Santa hat, May of
a posted film) and prints one fingerprint per picture.

    python3 notes/learn/head-tip/locked.py [SOURCE_DIR] [tip] > out.json     (SOURCE_DIR: a copy of source/ to draw
                                                                             with; tip: every head asks for the old
                                                                             switch, j['tip3d'] and sp['tip3d'])
"""
import hashlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', '..', 'source')
TIP = len(sys.argv) > 2 and sys.argv[2] == 'tip'
sys.path.insert(0, os.path.abspath(SRC))
import numpy as np
from PIL import Image
import huangderful as HD
import santa_hat
V = HD.V


def case(who, yaw, nod=0.0, lean=0.0, bend=False, hat=False, roll=0.0):
    sp = dict(who) if isinstance(who, dict) else dict(HD.CAST[who])
    j = V.standing(sp)
    j['nod'], j['lean'], j['head_roll'] = nod, lean, roll
    if TIP:
        sp['tip3d'] = j['tip3d'] = True
    if bend:
        j['bend'] = True
    if hat:
        j['head_props'] = [santa_hat.santa_prop(0.0)]
    img = Image.new('RGBA', (420, 520), (0, 0, 0, 0))
    V.person(img, HD.CAM2, 210, 330, 0.5, sp, 0.0, yaw, j)
    return hashlib.md5(np.asarray(img).tobytes()).hexdigest()


def may():
    import brexit_is_done as F
    return F.CAST['may'] if hasattr(F, 'CAST') else None


out = {}
for who in ('huang', 'barlow'):
    for yaw in (0, -40, 40, -90, 90, 135):
        for nod, lean, bend in ((0, 0, False), (4, 0, False), (-3, 0, False), (10, 38, False), (6, 45, True)):
            out[f'{who} yaw{yaw} nod{nod} lean{lean}{" bend" if bend else ""}'] = case(who, yaw, nod, lean, bend)
    out[f'{who} hat front'] = case(who, 0, hat=True)
    out[f'{who} hat three'] = case(who, -40, 2, hat=True)
    out[f'{who} roll'] = case(who, -40, 2, roll=-6)
m = may()
if m:
    for yaw in (0, -40, 90):
        out[f'may yaw{yaw} nod3'] = case(m, yaw, 3)
print(json.dumps(out, indent=1, sort_keys=True))
