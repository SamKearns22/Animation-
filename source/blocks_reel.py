#!/usr/bin/env python3
"""MAP  blocks_reel: the moves, put together and filmed (building-blocks trial, job C, Dec 2026). A trial: no film uses it.

  fall_flat ....... after a trip: hands out, chest down, legs kicked up, a skid, still (posed; no recording has it)
  MOVES ........... name -> how to make it: (who, move facing the way it goes, notes)
  strip / clip .... a picture strip, or a clip with a camera that follows

    python3 source/blocks_reel.py strip OUT.jpg NAME ...
    python3 source/blocks_reel.py clip OUTDIR NAME ...
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_body as BB                          # noqa: E402
import blocks_moves as M                          # noqa: E402
from blocks_moves import FPS, fit, join, key, move, pose, posed, turned   # noqa: E402

DOWN = ((0, -.15, 1), (0, -1, 0))                 # a palm flat on the floor, fingers ahead


def going(m):
    """The way a move travels, in degrees (0 towards us, 90 to our right)."""
    v = m.root[-1] - m.root[0]
    return math.degrees(math.atan2(v[0], v[2]))


def ahead(m, i=0):
    """The move set down at the middle, travelling straight ahead (+z)."""
    return m.turn(-going(m)).place(0, 0, i=i)


def fall_flat(z0, speed, lead='L'):
    """Key poses of falling flat, hips at z0 when it starts, speed (m/s) carried in. The foot 'lead' was the one caught."""
    o, a = ('L', 'R') if lead == 'L' else ('R', 'L')
    z = lambda t: z0 + speed * t * (1 - .42 * t)
    P = lambda t, y, **k: (t, y, k)
    A = [
        P(.15, .80, spine=(36, 46, 54), head=20, legL=(-38, -72), legR=(34, -34), armL=(96, 118), armR=(62, 96), out=(26, 30), footL=78, footR=44, g='spread'),
        P(.29, .60, spine=(62, 66, 64), head=16, legL=(-52, -84), legR=(-8, -78), armL=(104, 92), armR=(98, 84), out=(16, 18), footL=80, footR=74, g='spread'),
        P(.40, .37, spine=(82, 76, 66), head=20, legL=(-72, -92), legR=(-58, -88), armL=(92, 34), armR=(88, 30), out=(20, 20), footL=80, footR=74, g='spread'),
        P(.48, .16, spine=(94, 90, 82), head=48, legL=(-92, -146), legR=(-86, -126), armL=(100, 66), armR=(96, 60), out=(44, 44), footL=150, footR=130, g='spread'),
        P(.60, .15, spine=(98, 88, 78), head=70, legL=(-98, -128), legR=(-92, -150), armL=(118, 108), armR=(108, 100), out=(48, 52), footL=135, footR=152, g='spread'),
        P(.76, .13, spine=(92, 91, 90), head=80, legL=(-88, -94), legR=(-90, -100), armL=(126, 122), armR=(116, 118), out=(46, 50), footL=80, footR=88, g='spread'),
    ]
    out = []
    for t, y, k in A:
        if lead == 'R':
            for n in ('leg', 'arm', 'foot'):
                k[n + 'L'], k[n + 'R'] = k[n + 'R'], k[n + 'L']
            k['out'] = k['out'][::-1]
        out.append((t, pose(root=(0, y, z(t)), yaw=0, **k)))
    return out


def trip_fall(run_t=.75, getup=True):
    """Run, catch a foot, two lurching steps, fall flat, lie, get up."""
    r = ahead(move('run'))
    r = join(r, r.cut(0, run_t), .2) if run_t > 0 else r
    st = move('stumble').cut(1.02, 1.62)
    st = st.turn(-st.yaw(0))
    a = join(r, st, .30)
    v = np.linalg.norm((a.root[-1] - a.root[-4])[[0, 2]]) * FPS / 3
    keys = fall_flat(a.root[-1, 2], max(2.2, v), 'L')
    f0 = key(a, len(a) - 1)
    dx = f0['root'][0]
    ks = [(0, f0)] + [(t, dict(F, root=F['root'] + [dx, 0, 0])) for t, F in keys]
    b = posed(ks)
    m = join(a, b, .16, place=False)
    if getup:
        g = move('getup_front').cut(.6, 5.0)
        g = g.turn(-g.yaw(0))
        m = join(m, g.retime([(0, 0), (.5, .75), (4.4, 4.0)]), .5)
    return m
