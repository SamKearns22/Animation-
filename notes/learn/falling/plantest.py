"""A fall written in a real plan (the engine's proof office): python3 plantest.py OUT.jpg. Prints what the plan refuses and where the thuds land."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, '../../../source')
sys.path.insert(0, S)
import numpy as np
from PIL import Image
import film_plan as FP
R = os.path.join(S, '../story/engine-proof-')
PLAN = """line 1 Clive: Priya, this is Dale. | at 0.3, takes 1.5

## shot room: to end +4.5
view: office
people: Clive, Dale
camera: view
Clive: at -0.6 4.3, faces us
Clive looks: at Dale
Dale: at -1.0 2.7, faces right
Dale does: slip, drops mug from 1.0
"""
F = FP.Film('engine-proof', plan=PLAN, people=open(R + 'people.txt').read(), places=open(R + 'places.txt').read().replace('lens 2150', 'lens 1000'))
print('faults', F.faults())
d = FP._act('Dale', 'slip, drops mug', 'right')
print('thuds', [(round(1.0 + t, 2), g) for t, g in d['hits']], 'down', round(1 + d['down'], 2))
P = []
for t in (.9, 1.3, 1.6, 1.8, 2.0, 2.2, 2.6, 4.0):
    im = F.paint(F.state(t), t)
    P.append(np.asarray((im if isinstance(im, Image.Image) else Image.fromarray(np.asarray(im))).convert('RGB').resize((270, 480))))
Image.fromarray(np.hstack(P)).save(sys.argv[1], quality=88)
