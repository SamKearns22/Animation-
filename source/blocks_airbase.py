"""MAP  blocks_airbase: the crew of the UAE air base and how they run under attack (This Again, shot 4, 2 Jan 2027). Invented people, plain desert clothes, no badge, name or country.

  crew(i) .................. the i-th of them as a person of the kit ('airbase_I' in the cast): three in four a soldier in sand shirt and trousers, body armour and helmet; the others ground crew in a bright vest
  RUNS ..................... who runs when and where: one row a person
  people(t, strike) ........ [(how far away, who, frame, x, view)] for one moment; places_airbase paints them among everything else, far to near
What they do: run; `dive` (at the blast, flat on the ground, and stays down); `stumble` (trips at the blast, gets going again); `stop` (pulls up short). Nobody is hit.
"""
import functools

import numpy as np

import blocks_body as B
import blocks_flat as FL
import blocks_folk as FO
import blocks_uniforms as UN

SAND, SAND2, KHAKI, VEST, BOOT = (186, 164, 126), (172, 150, 112), (140, 124, 92), (232, 176, 52), (118, 94, 68)


def _mute(fn):
    """The reporter's armour and helmet (blocks_uniforms `press`) with no word on them."""
    def go(*a):
        was, UN.letters = UN.letters, lambda *q, **k: None
        try:
            return fn(*a)
        finally:
            UN.letters = was
    return go


FL.KIT['airbase'] = {k: (_mute(v) if callable(v) else v) for k, v in FL.KIT['press'].items()}


@functools.lru_cache(None)
def crew(i):
    name = f'airbase_{i}'
    s = FO.someone(300 + i, sex='w' if i % 4 == 2 else 'm', wear='jumper', age=30)
    s.pop('short', None)
    ground = i % 4 == 3
    sand = SAND if i % 2 else SAND2
    s.update(wear='plain_jumper', top=sand, legs=sand if not ground else KHAKI, shoe=BOOT, kit='airbase',
             uni=dict(kind='press', armour=VEST if ground else KHAKI, helmet='press' if not ground else False))
    B.CAST[name] = s
    return name


# start and secs: seconds from the shot's first drawing; from and to: (metres across, metres away). More across than away: side on; else from the front or from behind.
# After the strike nobody is on the fire's way out of the door (x under 2, 19 to 30 m away).
#       who start secs  from            to              does      (happens at the strike, and seconds after it)
RUNS = [(0,  -1.6, 4.4, (-10.5, 18.2), (10.0, 18.2),  'run', 0),
        (1,  -1.2, 4.0, (9.5, 16.4),   (-9.0, 16.4),  'run', 0),
        (2,  -2.4, 5.0, (-13.0, 26.5), (12.5, 26.5),  'run', 0),
        (3,  -0.8, 4.6, (12.0, 21.0),  (-11.0, 21.0), 'run', 0),
        (4,  -0.9, 3.2, (-6.0, 30.5),  (-3.6, 15.0),  'run', 0),
        (5,   0.6, 3.6, (-9.5, 19.6),  (9.5, 19.6),   'run', 0),
        (6,   1.2, 3.4, (1.9, 17.5),   (1.6, 36.0),   'run', 0),
        (7,   1.5, 4.3, (11.0, 17.3),  (-9.0, 17.3),  'run', 0),
        (8,   2.1, 4.0, (-12.5, 25.0), (1.7, 25.0),   'run', 0),
        (9,   2.6, 3.3, (-8.6, 15.6),  (8.4, 15.6),   'run', 0),
        (10,  3.3, 3.2, (9.6, 19.8),   (-3.0, 19.8),  'dive', -.1),
        (11,  4.3, 2.6, (-8.0, 17.0),  (4.5, 17.0),   'stumble', .1),
        (12,  4.6, 2.6, (9.0, 16.2),   (-2.0, 16.2),  'dive', .2),
        (13,  5.3, 3.4, (9.8, 18.4),   (3.4, 18.4),   'stumble', .25),
        (14,  6.4, 3.0, (1.6, 21.3),   (11.0, 21.3),  'run', 0),
        (15,  5.9, 3.6, (-8.4, 15.2),  (8.6, 15.2),   'run', 0),
        (16,  7.1, 3.2, (9.0, 16.8),   (-7.0, 16.8),  'run', 0),
        (17,  3.0, 3.4, (17.0, 52.0),  (2.5, 52.0),   'run', 0),
        (18,  0.2, 4.6, (4.0, 56.0),   (22.0, 56.0),  'run', 0),
        (19,  5.0, 4.0, (3.0, 50.0),   (19.0, 50.0),  'run', 0),
        (20,  7.4, 3.4, (6.6, 28.0),   (5.2, 14.5),   'run', 0)]


@functools.lru_cache(None)
def _run(who, way, secs):
    import film_plan as FP
    return FP._walk(who, 'runs', way, secs)[:2]


@functools.lru_cache(None)
def _move(who, name, a, b):
    """A recorded move going straight ahead: (frames with the ground taken out, how far along each is)."""
    import blocks_acts as AC
    import blocks_moves as M
    F = M.fit(who, AC._recorded(who, name, a, b))
    z = np.array([f['root'][2] for f in F])
    return [dict(f, R=np.array(f['R']), root=np.array(f['root'], float) * [1, 1, 0]) for f in F], z - z[0]


AFTER = {'dive': ('diveroll', .55, 1.45), 'stumble': ('stumble', .6, 3.6)}         # the recording, and which part of it


def people(t, strike=6.):
    """[(metres away, who, frame, metres across, view)]"""
    import film_plan as FP
    out = []
    for i, t0, secs, p0, p1, what, late in RUNS:
        cut = strike + late if what != 'run' else 1e9
        if t < t0:
            continue
        p0, p1 = np.array(p0), np.array(p1)
        way = float(np.linalg.norm(p1 - p0))
        u = (p1 - p0) / way
        view = ('right' if u[0] > 0 else 'left') if abs(u[0]) > abs(u[1]) else 'front' if u[1] < 0 else 'back'
        who = crew(i)
        F, go = _run(who, way, secs)
        if t < min(cut, t0 + secs):
            k = min(len(F) - 1, int(round((t - t0) * 24)))
            f, g = F[k], go[k]
        elif what == 'run':
            continue
        else:
            k0 = min(len(F) - 1, int(round((cut - t0) * 24)))
            G, on = _move(who, *AFTER[what])
            k = int(round((t - cut) * 24))
            if k >= len(G) and what == 'stumble':                       # back on their feet and away
                R, g2 = _run(who, 16., 3.3)
                f, g = R[min(k - len(G), len(R) - 1)], go[k0] + on[-1] + g2[min(k - len(G), len(R) - 1)]
            else:                                                       # a dive ends low, arms in, and stays
                k = min(k, len(G) - 1)
                f, g = G[k], go[k0] + on[k]
                if k < 4:                                               # one into the other over four drawings
                    f = FP.between(F[k0], f, (k + 1) / 5)
        q = p0 + u * g
        out.append((float(q[1]), who, f, float(q[0]), view))
    return out
