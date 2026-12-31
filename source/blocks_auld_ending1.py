"""MAP  blocks_auld_ending1: the New Year crowd under the London Eye (Auld Lang Syne, 31 Dec 2026). crowd(film, t) for a film's extra(t): invented people in winter coats, each drawn once as a card
(front: singing, two mouths; back: watching the fireworks, which is most of them), standing at their own places on the plan, so any camera, moving or not, sees them where they are; they sway with the song.
WHERE: rows (depth on the plan, how many, gap in metres, 'front': beyond the two leads, 'back': on our side of them, seen as the camera leaves). The aisle in front of the two leads is left clear.
"""
import hashlib
import math
import os
import pickle

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = ((3.1, 7, .80, 'front'), (3.9, 9, .82, 'front'), (4.9, 11, .86, 'front'), (6.1, 13, .9, 'front'), (7.6, 15, .95, 'front'), (9.4, 17, 1., 'front'), (11.6, 19, 1.05, 'front'), (14.4, 23, 1.1, 'front'), (18., 27, 1.2, 'front'), (23., 33, 1.3, 'front'), (30., 40, 1.45, 'front'), (39., 48, 1.6, 'front'), (52., 56, 1.9, 'front'),
        (.4, 8, 1.0, 'back'), (-1.4, 8, 1.0, 'back'), (-3.4, 8, 1.0, 'back'), (-5.6, 7, 1.0, 'back'), (-7.8, 6, 1.0, 'back'))
COATS = ((150, 52, 58), (46, 60, 104), (176, 142, 92), (84, 88, 102), (40, 100, 104), (178, 86, 50), (128, 104, 148), (72, 104, 76), (196, 160, 60), (62, 74, 112), (150, 84, 112), (66, 62, 74))
SCARVES = ((226, 214, 190), None, (206, 70, 66), None, (86, 140, 170), (222, 176, 80), None)
NF, NB, PPM = 14, 46, 620
HAZE = (40, 46, 90)
_C = {}


def lean_glasses():
    """These two stand closer than the pair in blocks_auld_moscow: their glasses lean in to meet at a shorter reach, so the rims touch (only once the hand is up) and not the fists."""
    import blocks_auld_moscow as MO
    import blocks_flat as FL

    def flute(S, G, sd, how):
        h, (c, ax, up) = G['hand' + sd], FL._on(G, .25)
        out, high = (h - c) @ ax / G['k'], abs((h - c) @ up) / G['k']
        if G['view'] == 'front':
            e = lambda a, w: (lambda u: u * u * (3 - 2 * u))(float(np.clip((abs(out) - a) / w, 0, 1)))      # noqa: E731
            how = dict(how, tilt=how.get('tilt', 0.) + 20.5 * (float(np.clip((high - .08) / .07, 0, 1)) - e(.285, .05)) * (1 if out > 0 else -1))
        MO.champagne(S, G, sd, how)
    FL.HELD['champagne'] = flute


def _one(job):
    import places_parts              # noqa: F401
    import blocks_auld_protest as PR
    import blocks_body as B
    import blocks_flat as FL
    import blocks_poses as PO
    import blocks_uniforms as UN
    import rustic
    rustic.wear(rustic.look_of('auld_ending1'))
    cv2.setNumThreads(1)
    i, side, ppm = job
    r = np.random.default_rng(500 + 31 * i)
    sex = 'mw'[(i + i // 5) % 2]
    s = PR.FO.someone(7300 + i, sex, None, str(r.choice(['average', 'heavy', 'slim', 'stocky'] if sex == 'm' else ['full', 'straight', 'slim', 'hourglass'])), 'jumper')
    s.pop('short', None), s.pop('seam', None)
    up = i % 4 == 1                                                      # one in four has an arm in the air
    c, sc = COATS[(i * 5 + 2) % len(COATS)], SCARVES[(i * 3 + i // 4) % len(SCARVES)]
    s = UN.dress_as(s, ('puffer' if i % 3 == 0 else 'overcoat') + f' {c[0]} {c[1]} {c[2]}' + (f', scarf {sc[0]} {sc[1]} {sc[2]}' if sc else ''))
    who = f'reveller_{side}_{i}'
    B.CAST[who] = s
    out = []
    for q in range(2 if side == 'front' else 1):
        g = PO.stand(who)
        g['ex'] = dict(say=(1, 5)[q], jaw=.6 * q, smile=.9)
        if up:
            g['arms'] = {'RL'[i % 2]: 'raise', 'LR'[i % 2]: 'hang'}
        G = FL.track(who, [g], view=side)[0]
        im, x0, y0 = PR._wide(None, G, ppm, 0., 0., tall_=up)
        out.append((im, -x0, -y0))                                     # where his feet are on the card
    return (i, side), out


def cards():
    if not _C:
        f = os.path.join(os.path.dirname(HERE), 'out', 'auld_ending1-crowd-%s.pkl' % hashlib.md5(repr((NF, NB, PPM, COATS, SCARVES, 6)).encode()).hexdigest()[:10])
        if not os.path.exists(f):
            import multiprocessing
            from concurrent.futures import ProcessPoolExecutor
            jobs = [(i, 'front', PPM) for i in range(NF)] + [(100 + i, 'back', PPM) for i in range(NB)]
            if multiprocessing.parent_process() is not None:
                raw = [_one(j) for j in jobs]
            else:
                with ProcessPoolExecutor(4, mp_context=multiprocessing.get_context('forkserver')) as ex:
                    raw = list(ex.map(_one, jobs, chunksize=2))
            os.makedirs(os.path.dirname(f), exist_ok=True)
            tmp = f'{f}.{os.getpid()}'
            pickle.dump(dict(raw), open(tmp, 'wb'))
            os.replace(tmp, f)
        for k, L in pickle.load(open(f, 'rb')).items():
            _C[k] = []
            for im, ox, oy in L:
                a = im.astype(np.float32)
                a[..., :3] *= a[..., 3:] / 255.                         # weighed by how solid each dot is: no dark rim when it is made smaller
                _C[k].append((a, ox, oy, PPM))
    return _C


def places():
    """[(x, depth, card, flipped, late, beat)]"""
    out, n = [], dict(front=0, back=0)
    for d, k, gap, side in ROWS:
        r = np.random.default_rng(int(abs(d) * 10) + 3)
        for j in range(k):
            if side == 'front':
                x = (j - (k - 1) / 2) * gap + (gap * .25 if k % 4 == 1 else -gap * .25)
            else:
                x = (1.25 + (j // 2) * gap) * (1 if j % 2 else -1)
            way = 'back' if side == 'back' or (j * 5 + int(d * 10)) % 7 or abs(x) < .16 * d else 'front'      # most watch the fireworks behind the Eye, about one in seven has turned round, nobody between the two leads (Sam, 31 Dec)
            i = n[way]
            n[way] += 1
            if 0 < d < 4.5 and abs(x - .02) < .42 * d / 3.1:             # nobody right behind the glasses
                continue
            who = (i % NF, way) if way == 'front' else (100 + i % NB, way)
            out.append((x + float(r.uniform(-.1, .1)), d + float(r.uniform(-.15, .15)), who, bool((i // (NF if way == 'front' else NB)) % 2), float(r.uniform(-.2, .2)), float(r.random())))
    return out


def crowd(F, t):
    """For extra(t): one entry a person."""
    import body as BY
    st = F.state(t)
    cam, _ = F.level(st['view'])
    z, cx, cy = st['cam']
    n = int(round(t * 12)) // 2
    T, ss, out = n / 6., BY.SS, []

    def one(q, d, X, Y, m):
        x, _, who, flip, late, beat = q

        def go(img):
            L = cards()[who]
            im, ox, oy, ppm = L[int((T * 2.2 + beat * 3) % 2) if len(L) > 1 else 0]
            k = m * z * ss / ppm
            px, py = (540 + (X - cx) * z) * ss, (960 + (Y - cy) * z) * ss
            a = math.radians(2.4 * float(F.song.sway(T + late * .3)) * (1 + late))
            c, s_ = math.cos(a) * k, math.sin(a) * k
            f = -1 if flip else 1
            M = np.float32([[c * f, -s_, px - c * f * ox + s_ * oy], [s_ * f, c, py - s_ * f * ox - c * oy]])
            w, h = img.size
            e = np.array([[u, v, 1] for u in (0, im.shape[1]) for v in (0, im.shape[0])]) @ M.T
            x0, y0 = max(0, int(e[:, 0].min()) - 1), max(0, int(e[:, 1].min()) - 1)
            x1, y1 = min(w, int(e[:, 0].max()) + 2), min(h, int(e[:, 1].max()) + 2)
            if x1 <= x0 or y1 <= y0:
                return
            src = im
            if k < .5:                                                   # much smaller: halved first, so thin lines do not break up
                g = max(k * 1.0, .02)
                src = cv2.resize(im, None, fx=g, fy=g, interpolation=cv2.INTER_AREA)
                gx, gy = src.shape[1] / im.shape[1], src.shape[0] / im.shape[0]
                M = M @ np.diag([1 / gx, 1 / gy, 1]).astype(np.float32)
            M = M.copy()
            M[:, 2] -= (x0, y0)
            p = cv2.warpAffine(src, M.astype(np.float32), (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR)
            al = p[..., 3:] / 255.
            far = float(np.clip(d / 34., 0, 1))
            col = p[..., :3] * (1 - (.20 + .22 * far)) + np.float32(HAZE) * al * (.20 + .22 * far)
            box = np.asarray(img.crop((x0, y0, x1, y1)).convert('RGB')).astype(np.float32)
            from PIL import Image
            img.paste(Image.fromarray((box * (1 - al) + col).round().clip(0, 255).astype(np.uint8)), (x0, y0))
        return go
    for q in places():
        x, d = F.seen(st['view'], q[0], q[1])
        if d < 1.0:
            continue
        X, Y = cam.foot(x, d, 0., 0.)
        m = cam.ppm(d, 0.)
        if abs(X - 540) - 540 > .7 * m:
            continue
        out.append((d, one(q, d, X, Y, m), ('reveller', round(q[0], 2), n)))
    return out
