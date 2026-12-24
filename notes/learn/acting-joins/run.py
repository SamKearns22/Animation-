"""Acting and joins, tried on one short scene with one thing written wrong at a time (24 Dec). python3 notes/learn/acting-joins/run.py: each row must say what is in the third column, and the clean scene nothing."""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'source'))
import film_plan as FP
import playing as PY

READ = lambda k: open(os.path.join(FP.ROOT, 'story', f'engine-proof-{k}.txt'), encoding='utf-8').read()        # noqa: E731
CLEAN = """
line 1 Clive: You came in late again today. | at .5, takes 2.0
line 2 Dale: I live in the stationery cupboard. | after .3, takes 2.0
line 3 Clive: That explains the smell. | after .3, takes 1.8

## shot two: to line 2 -.1
view: office
people: Clive, Dale
camera: knees Clive Dale
Clive: at -0.45 3.6, faces us
Dale: at 0.45 3.6, faces us
Clive arms: folded
Clive face: irritated
Dale face: calm | sheepish from "late"

## shot closer: to line 3 -.1
people: Clive, Dale
camera: waist Clive Dale
Clive arms: hips
Dale face: hopeful from "live"
Clive face: exasperated from "cupboard"

## shot end: to end +.6
people: Clive, Dale
camera: knees Clive Dale
Clive face: furious
Dale face: sad from "smell"
"""
TRY = [('clean', lambda s: s, None),
       ('a new spot after the cut', lambda s: s.replace('camera: waist Clive Dale', 'camera: waist Clive Dale\nDale: at 1.2 3.6, faces us'), 'stands 0.8 m'),
       ('sides swapped', lambda s: s.replace('camera: waist Clive Dale', 'camera: waist Clive Dale\nDale: at -0.45 3.6\nClive: at 0.45 3.6'), 'swap sides'),
       ('sat down in the cut', lambda s: s.replace('Clive arms: hips', 'Clive sits: 0.44 on a chair'), 'sat down'),
       ('a mug from nowhere', lambda s: s.replace('Clive arms: hips', 'Clive holds: L mug'), 'holds nothing before'),
       ('gone at the cut', lambda s: s.replace('people: Clive, Dale\ncamera: waist Clive Dale', 'people: Dale\ncamera: view'), 'Clive is gone'),
       ('turned in the cut', lambda s: s.replace('camera: waist Clive Dale', 'camera: waist Clive Dale\nDale: at 0.45 3.6, faces away'), 'is turned'),
       ('the camera hardly moved', lambda s: s.replace('camera: waist Clive Dale', 'camera: whole Clive Dale').replace('camera: knees Clive Dale', 'camera: view', 1), 'hardly changes'),
       ('time has passed', lambda s: s.replace('camera: waist Clive Dale', 'join: later\ncamera: waist Clive Dale\nDale: at 1.2 3.6'), None),
       ('no feeling', lambda s: s.replace('Clive face: irritated\n', ''), 'no feeling written'),
       ('nobody listens', lambda s: s.replace('Dale face: calm | sheepish from "late"\n', ''), 'nothing while Clive'),
       ('a slight look, far off', lambda s: s.replace('Clive face: irritated\n', 'Clive face: irritated slight\n').replace('camera: knees Clive Dale', 'camera: view', 1).replace('at -0.45 3.6', 'at -0.45 9.5').replace('at 0.45 3.6', 'at 0.45 9.5'), 'too small for slight')]
bad = 0
for name, broke, want in TRY:
    F = FP.Film('engine-proof', plan=broke(CLEAN), people=READ('people'), places=READ('places'))
    got = [*PY.joins(F), *PY.acting(F)]
    ok = (not got) if want is None else any(want in q for q in got)
    bad += not ok
    print('ok ' if ok else 'BAD', name, '|', ' || '.join(got) or 'nothing')
# the cut itself: the same scene with changes there all at once (as it was) and carried over
for how, fn in (('all at once', lambda F: None), ('carried over', PY.over_the_cut)):
    keep, PY.over_the_cut = PY.over_the_cut, fn
    F = FP.Film('engine-proof', plan=CLEAN, people=READ('people'), places=READ('places'))
    PY.over_the_cut = keep
    print(f'{how}:', [q for q in PY.joins(F)] or 'no jump')
# whose eyes go where
F = FP.Film('engine-proof', plan=CLEAN, people=READ('people'), places=READ('places'))
for t in (1.5, 3.8, 6.):
    s = F.shot(t)
    print(f'{t} s eyes across (- our left, + our right):', {w: round(F.eyes(s, w, F.mark(w, t), t, "front")[0][0], 2) for w in ('Clive', 'Dale')})
sys.exit(bad)
