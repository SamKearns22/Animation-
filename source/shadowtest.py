#!/usr/bin/env python3
"""MAP  shadowtest: do shadows on people blink? (Sam, 25 Dec: "can we fix them permanently so it doesn't come back in our kits?") A bench, not a check: nothing runs it by itself. Run it when house_look.py changes.
Every head is drawn from the front, turned in and side on through eight tilts and nods half a degree apart; the paper look is laid on each; a shadow that is there on one drawing and nowhere near on the next
is counted, by day, in a dim light and in the dark, at a final's size and an animatic's. Nothing moves enough to change a shadow, so every dot counted is a fault. (25 Dec, all 45 heads: notes/christmas-preach.md note 17.)
  heads() ...... every traced head (references/faces) and eight invented ones
  drawn() ...... one head's eight clean drawings, kept in OUT
  blinks() ..... the count for one head, light and size
    python3 source/shadowtest.py [NAME ...] [--all] [--look FILE.py] [--out DIR] [--smooth]     no names: six heads that blinked before (about a minute); --all: everyone (six minutes); --look: another house_look.py, to compare
"""
import importlib.util
import os
import sys
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cv2                       # noqa: E402
import numpy as np               # noqa: E402
from scipy import ndimage as nd  # noqa: E402

STEPS = [(0, 0), (.5, 0), (1, .5), (1.5, 1), (2, 1), (2.5, .5), (3, 0), (3.5, -.5)]      # tilt, nod
LIGHTS = dict(day=(1, 1, 1), dim=(.80, .74, .80), dark=(.42, .50, .78))
FEW = ('charles', 'folk-m1', 'burghart', 'abbott', 'meloni', 'evans')


def heads():
    from blocks_face import REFS
    return sorted(n for n in os.listdir(REFS) if os.path.exists(f'{REFS}/{n}/trace.py')) + [f'folk-{s}{i}' for s in 'mw' for i in range(4)]


def drawn(q):
    n, out = q
    if os.path.exists(f'{out}/{n}-{len(STEPS) - 1}.png'):
        return n
    import blocks_body as B
    import blocks_flat as FL
    import blocks_folk as FO
    import blocks_people as BP
    import blocks_poses as PO
    C = BP.cast('christmas_preach')                                    # (the King's body under every head)
    B.CAST['T'] = dict(FO.someone(int(n[-1]) * 3 + 1, n[-2]) if n.startswith('folk-') else dict(C['K'], face=n), who='T')
    for i, (tilt, nod) in enumerate(STEPS):
        row = []
        for view in ('front', 'in', 'right'):
            v = 'front' if view == 'front' else 'right'
            f = PO.turn(PO.stand('T'), v)
            f['R'], h = np.array(f['R']), B.B['head']
            if view == 'in':
                f['R'][h] = B.Ry(-90.) @ f['R'][h]
                f['head_in'] = 1
            f['R'][h] = B.Rz(tilt) @ B.Rx(nod * 2) @ f['R'][h]
            G = FL.track('T', [f], view=v)[0]
            at = PO.spots(G)['crown']
            S = FL.Sheet((360, 420), (float(at[0]) + (.02 if view == 'right' else 0), at[1] - .19), 880, bg=(214, 216, 210))      # the whole head: cut off at the edge, it made shadows of its own
            S.lw = max(FL.LINE * FL.PEN * S.px, .8 * S.ss)
            FL.person(S, G)
            row.append(np.asarray(S.done())[..., :3])
        cv2.imwrite(f'{out}/{n}-{i}.png', np.concatenate(row, 1)[..., ::-1])
    return n


def blinks(q):
    n, light, size, look, out = q
    sp = importlib.util.spec_from_file_location('look_', look)
    H = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(H)
    import rustic
    if rustic.ON[0]:                                                  # the rough paper look: its own shadows and colours (--smooth: the clean line)
        H.LOOK.update(rustic.LOOK)
    seen = []
    for i in range(len(STEPS)):
        a = cv2.imread(f'{out}/{n}-{i}.png')[..., ::-1].astype(np.float32) / 255
        if size != 1:
            a = cv2.resize(a, None, fx=size, fy=size, interpolation=cv2.INTER_AREA)
        a = np.concatenate([np.full((int(24 * size), *a.shape[1:]), a[3, -3]), a]).astype(np.float32) * np.array(LIGHTS[light], np.float32)      # clear above: hair that touched the top cut the wall behind in two
        a = np.clip(rustic.colour(a), 0, 1).astype(np.float32) if rustic.ON[0] else a
        seen.append(np.clip((a - H.edges(a)).mean(2) / np.maximum(a.mean(2), .05), 0, 1))
    r = 9 if size == 1 else 5
    return n, sum(int(((x > .13) & (nd.maximum_filter(y, size=r) < .045)).sum() / size ** 2) for a, b in zip(seen, seen[1:]) for x, y in ((a, b), (b, a)))


def main(a):
    opt = lambda k, d: a.pop(a.index(k) + 1) if k in a else d           # noqa: E731
    look, out = os.path.abspath(opt('--look', os.path.join(HERE, 'house_look.py'))), opt('--out', '/tmp/shadowtest')
    if '--smooth' in a:
        import rustic
        rustic.ON[0], out = False, out + '-smooth'                     # (the helpers are forked, so they have it too)
    os.makedirs(out, exist_ok=True)
    names = [q for q in a if q[:2] != '--'] or (heads() if '--all' in a else list(FEW))
    J = [(n, li, s, look, out) for n in names for li in LIGHTS for s in (1, .5)]
    got = {}
    import multiprocessing
    with ProcessPoolExecutor(min(4, os.cpu_count() or 1), mp_context=multiprocessing.get_context('fork')) as ex:
        list(ex.map(drawn, [(n, out) for n in names]))
        for n, c in ex.map(blinks, J):
            got.setdefault(n, []).append(c)
    print('shadow dots that blinked over eight drawings        ' + '  '.join(f'{li} {"final" if s == 1 else "small"}' for li in LIGHTS for s in (1, .5)))
    for n, v in sorted(got.items(), key=lambda q: -sum(q[1])):
        print(f'  {n:46s}' + '  '.join(f'{c:9d}' for c in v))
    print(f'  {"all " + str(len(got)):46s}' + '  '.join(f'{c:9d}' for c in np.sum(list(got.values()), 0)))


if __name__ == '__main__':
    main(sys.argv[1:])
