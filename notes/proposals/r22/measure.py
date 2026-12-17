"""R22 learning step: measure the arm's proportions per view on (a) the measured 3D body and (b) today's drawing
(sleeves painted red, body blue, so the arm can be found). Everything as a share of the upper arm's length L
(shoulder joint to elbow). No film code changed. python3 notes/proposals/r22/measure.py OUT.json"""
import json
import sys
sys.path.insert(0, 'source')
import numpy as np
from PIL import Image

RED = np.array([204, 84, 64]); KRED = np.array([220, 40, 40]); KBLUE = np.array([40, 90, 220])
YAWS = [0, 45, 90, 135, 180]


def runs(mask_row):
    idx = np.flatnonzero(mask_row)
    if not len(idx):
        return []
    cut = np.flatnonzero(np.diff(idx) > 2)
    starts = np.r_[idx[0], idx[cut + 1]]; ends = np.r_[idx[cut], idx[-1]]
    return list(zip(starts, ends))


def measure(arm, fig, sh, el, wr, L):
    """arm, fig: boolean images; sh, el, wr: joint rows (px); L: upper arm length (px)."""
    out = {}
    rows = {'deltoid': sh + 0.15 * L, 'mid upper arm': sh + 0.5 * L, 'elbow': el,
            'forearm swell': el + 0.3 * (wr - el), 'wrist': wr - 0.05 * (wr - el)}
    for k, r in rows.items():
        rr = runs(arm[int(round(r))])
        out['arm at ' + k] = round(max((b - a + 1 for a, b in rr), default=0) / L, 3)
    band = range(int(sh - 0.1 * L), int(sh + 0.3 * L))
    out['outer shoulder width'] = round(max(np.ptp(np.flatnonzero(fig[r])) if fig[r].any() else 0 for r in band) / L, 3)
    rch = int(sh + 0.4 * L)
    out['body width at chest (with arms)'] = round(np.ptp(np.flatnonzero(fig[rch])) / L, 3)
    # where background first shows between the screen-left arm and the body, going down from the shoulder
    opens = None
    for r in range(int(sh), int(wr)):
        rr = runs(fig[r])
        if len(rr) >= 2 and arm[r, rr[0][0]:rr[0][1] + 1].mean() > 0.5:
            opens = r; break
    out['gap opens below shoulder joint'] = None if opens is None else round((opens - sh) / L, 3)
    rr = runs(fig[int(el)])
    out['gap at elbow'] = round((rr[1][0] - rr[0][1]) / L, 3) if len(rr) >= 2 else 0.0
    out['wrist below shoulder'] = round((wr - sh) / L, 3)
    return out


def measured(od):
    J = json.load(open(od + '/joints.json'))
    res = {}
    for name in J:
        j = J[name]; px = lambda y: (9 - y) * 75 * 1.0
        sh = px(j['shL'][1]); el = px(j['elL'][1]); wr = px(j['wrL'][1]); L = el - sh
        for yaw in YAWS:
            a = np.asarray(Image.open(f"{od}/{name.replace(' ', '_')}_{yaw}.png").convert('RGB')).astype(int)
            arm = np.abs(a - RED).sum(2) < 60
            fig = np.abs(a - 255).sum(2) > 40
            res[f'3D {name} {yaw}'] = measure(arm, fig, sh, el, wr, L)
        res[f'3D {name} 0']['stature/L'] = round((j['top'] - j['floor']) * 75 / L, 2)
    return res


def kit():
    import body as B
    import people
    import views as V
    B.SS = 2
    C = people.load('coplifting'); Hh = people.load('huangderful')
    cast = {'man': C['officer2'], 'woman': C['manager'], 'stout': C['officer1'], 'suit': Hh['barlow']}
    people.install(cast)
    cam = B.Cam(1.0, 540, 960)
    res = {}
    for name, sp in cast.items():
        sp = dict(sp, sleeve=tuple(KRED), jacket=tuple(KBLUE), shirt=tuple(KBLUE), kit_extras=[])
        j = V.standing(sp)
        sh, el, wr = (2 * (820 + j[k][1]) for k in ('shL', 'elL', 'wrL')); L = el - sh   # SS 2
        for yaw in YAWS:
            img = B.canvas((255, 255, 255))
            V.person(img, cam, 540, 820, 1.0, sp, 0.0, yaw, j)
            img = img.convert('RGB')
            img.save(f'notes/proposals/r22/today/kit_{name}_{yaw}.png')
            a = np.asarray(img).astype(int)
            arm = np.abs(a - KRED).sum(2) < 90
            fig = np.abs(a - 255).sum(2) > 40
            res[f'today {name} {yaw}'] = measure(arm, fig, sh, el, wr, L)
    return res


if __name__ == '__main__':
    r = measured('notes/proposals/r22/measured')
    r.update(kit())
    json.dump(r, open(sys.argv[1], 'w'), indent=1)
    keys = list(next(iter(r.values())).keys())
    print('%-22s' % '', ' '.join('%8s' % k.replace('arm at ', '')[:8] for k in keys))
    for n, d in r.items():
        print('%-22s' % n, ' '.join('%8s' % d.get(k) for k in keys))
