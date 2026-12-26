"""Scratch mock-up only: nothing in the project is changed. 0 today's people; 1 their drawing untouched, a rougher surface; 2 the same, calmer eyes and scissor-cut edges."""
import os; os.makedirs('/tmp/rustic', exist_ok=True)
import sys, numpy as np, cv2, time
sys.path[:0] = ['/home/user/Animation-/notes/learn/look3d', '/home/user/Animation-/source']
import bench as B
from PIL import Image
import blocks_face as BF, house_look as HL, blocks_flat as FL
rng = np.random.default_rng(3)
def lattice(h, w, step, seed):
    r = np.random.default_rng(seed); g = r.uniform(-1, 1, (h // step + 3, w // step + 3)).astype(np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32) / step
    return cv2.remap(g, xx, yy, cv2.INTER_LINEAR)
def on():
    if hasattr(BF, '_deep'): return                                      # once a worker, or its second person gets everything twice
    BF._deep = False
    # scissors: straight snips instead of splines
    f0 = BF.Draw.field
    def field(self, m, sig=1.2):
        f = f0(self, m, sig)
        if not BF._deep: return f
        h = (f > .5).astype(np.uint8)
        if h.sum() < 400: return f
        cs, hi = cv2.findContours(h, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
        out = np.zeros_like(h)
        cv2.drawContours(out, [cv2.approxPolyDP(c, CUT * self.S, True) for c in cs if len(c) > 12], -1, 1, -1)
        for c, q in zip(cs, hi[0]):
            if q[3] >= 0 and len(c) > 12: cv2.fillPoly(out, [cv2.approxPolyDP(c, CUT * self.S, True)], 0)
        return cv2.GaussianBlur(out.astype(np.float32), (0, 0), 1.3)
    BF.Draw.field = field
    e0 = BF.Draw.eye
    def eye(self, e, sg, clip):
        if not BF._deep: return e0(self, e, sg, clip)
        ex = self.ex; self.ex = {**ex, 'lids': ex.get('lids', 1.) * LID}
        e = {**e, 'low': 2.4, 'lash': 4.6, 'iris': (e['iris'][0], e['iris'][1], e['iris'][2] * .86), 'lashes': []}
        w = self.P['col'].get('white'); self.P['col']['white'] = (234, 229, 216)
        try: e0(self, e, sg, clip)
        finally:
            self.ex = ex
            if w is None: self.P['col'].pop('white')
            else: self.P['col']['white'] = w
    BF.Draw.eye = eye
CUT, LID = 2.6, .84
def rough(im, hair, light):
    a = np.asarray(im.resize((1080, 1920)).convert('RGB')); h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    # pencil in the hair, before the paper goes on
    m = (np.abs(a.astype(int) - np.array(hair)).max(2) < 16).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    lay = np.zeros((h, w), np.uint8); r = np.random.default_rng(5)
    if n > 1:
        i = 1 + np.argmax(st[1:, 4]); x, y, ww, hh, ar = st[i]; cx = x + ww / 2
        for _ in range(int(min(170, ar / 260))):
            px, py = r.uniform(x, x + ww), r.uniform(y, y + hh); L = r.uniform(26, 70); s = (px - cx) / ww * 1.1 + r.normal(0, .12)
            t = np.linspace(0, 1, 6); q = np.c_[px + s * L * t + r.normal(0, .7, 6), py + L * t * np.sqrt(max(.1, 1 - min(.9, s * s)))]
            cv2.polylines(lay, [np.round(q * 8).astype(np.int32)], False, int(r.uniform(90, 190)), 1, cv2.LINE_AA, 3)
        k = (lay / 255. * (lab == i))[..., None]; tone = np.array(hair) * .45 if sum(hair) > 150 else np.array(hair) * 1.9 + 14
        a = (a * (1 - k) + tone * k).astype(np.uint8)
    # nothing ruler straight, an ink line that catches on the paper
    dx = 2.2 * lattice(h, w, 46, 1) + .7 * lattice(h, w, 5, 2); dy = 2.2 * lattice(h, w, 46, 3) + .7 * lattice(h, w, 5, 4)
    a = cv2.remap(a, xx + dx, yy + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    fat = cv2.erode(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
    v = np.clip(.5 + .5 * lattice(h, w, 9, 6), 0, 1)[..., None]
    a = a * (1 - v) + fat * v
    g = a.mean(2, keepdims=True); a = g + (a - g) * .88; a = a * np.array([1., .99, .955])      # a little less bright, a little warmer: poster paint, not a screen
    keep = dict(HL.LOOK); HL.LOOK.update(shadow_soft=1.0, shadow=.30, shadow_dx=5., shadow_dy=7., paper_depth=.72, light=.12); HL._PAPER.clear()
    try: return HL.apply(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
    finally: HL.LOOK.update(keep); HL._PAPER.clear()
def job(a):
    i, new = a
    t = 3.6 + 3.6 * i + .1
    on(); BF._deep = new == 2
    if not new: return B.draw((t, 0, 1))
    im = B.draw((t, 0, 0)); w = B.WHO[i]
    return rough(im, HAIR[w], 0)

# ---- question 2: odder heads. Each trace's own points are moved, before its head is built (ODD=1 in front of the command)
ODD = {   # tall: crown up from the chin; w: width at crown, cheek, jaw, chin; f: size of eyes, nose and mouth together; then each part on its own; hair: how much further its outside stands off
    'burnham': dict(tall=1.09, w=(1.0, .98, 1.07, 1.08), f=.88, brows=1.0, thick=1.4, ears=1.1),
    'rayner': dict(tall=1.05, w=(1.06, 1.02, .93, .88), f=.90, hair=.14),
    'charles': dict(tall=1.08, w=(.92, .95, 1.03, 1.08), f=.90, eyes=.92, nose=1.14, mouth_y=9., ears=1.30, flare=1.4),
    'made-': dict(tall=1.13, w=(.93, .95, 1.06, 1.10), f=.76, nose=1.15, ears=1.2, flare=1.2),
}
def odd(P, o):
    P = dict(P); hd = np.asarray(P['head'], float); y0, y1 = hd[0, 0], hd[-1, 0]; T = o['tall']; f = o['f']
    hw = lambda y: np.maximum(np.interp(y, hd[:, 0], hd[:, 1]), 30.)
    Y = lambda y: np.where(np.asarray(y, float) < y1, y1 + (np.asarray(y, float) - y1) * T, y)
    W = lambda y: np.interp((np.asarray(y, float) - y0) / (y1 - y0), [0, .5, .8, 1., 1.5], (*o['w'], 1.))
    def out(p):                                                              # the outline, the hair, the skin under it
        p = np.array(p, float); x, y = p[..., 0].copy(), p[..., 1].copy()
        p[..., 0] = x * W(y) * (1 + o.get('hair', 0) * np.clip((np.abs(x) / hw(y) - 1.02) / .3, 0, 1) if o.get('hair') else 1); p[..., 1] = Y(y); return p
    cy = 45.; cY = float(Y(cy))
    inn = lambda p: (lambda q: np.concatenate([q[..., :1] * f, cY + (q[..., 1:2] - cy) * f, q[..., 2:]], -1))(np.array(p, float))
    def about(p, c, s): q = np.array(p, float); q[..., :2] = c + (q[..., :2] - c) * s; return q
    tup = lambda a: [tuple(v) for v in np.asarray(a).tolist()]
    P['head'] = [(float(Y(y)), float(w * W(y))) for y, w in hd]
    for k in ('profile', 'back'): P[k] = [(float(Y(a[0])), *a[1:]) for a in P[k]]
    P['points'] = out(P['points'])
    H = []
    for h in P.get('hair', []):
        h = dict(h)
        for k in ('front', 'outer'):
            if k in h: h[k] = tup(out(h[k]))
        h['side'] = [(z, float(Y(y))) for z, y in h['side']]; H.append(h)
    P['hair'] = H
    P['strands'] = [{**s, 'p': tup(out(s['p']))} if not s.get('side') and not s.get('back') else s for s in P.get('strands', [])]
    if 'skull_to' in P: P['skull_to'] = float(Y(P['skull_to']))
    P['mouth_y'] = float(cY + (P['mouth_y'] - cy) * f)
    for k in ('push', 'hair_push'): P[k] = [{**p, 'at': tuple(inn(p['at']))} for p in P.get(k, [])]
    # features: together, then each on its own
    E = {}
    for k, e in P['eyes'].items():
        c = inn(np.mean(np.vstack([e['up'], e['lo']]), 0)); s = o.get('eyes', 1.); g = lambda a: tup(about(inn(a), c, s)); ix, iy = about(inn(e['iris'][:2]), c, s)
        E[k] = {**e, 'up': g(e['up']), 'lo': g(e['lo']), 'iris': (float(ix), float(iy), e['iris'][2] * f * s), 'crease': [{**l, 'p': g(l['p'])} for l in e.get('crease', [])]}
        if 'shadow' in e: E[k]['shadow'] = g(e['shadow'])
    P['eyes'] = E; B_ = {}
    for k, b in P['brows'].items():
        q = inn(b['p']); c = q.mean(0); q[:, 1] = c[1] + (q[:, 1] - c[1]) * o.get('thick', 1.); B_[k] = {**b, 'p': tup(q)}
    P['brows'] = B_
    n = P['nose']; al = np.vstack([np.asarray(l['p'], float) for l in n['lines']]); c = inn([0., al[:, 1].min() * .5 + al[:, 1].max() * .5]); s = o.get('nose', 1.)
    P['nose'] = {**n, 'lines': [{**l, 'p': tup(about(inn(l['p']), c, s))} for l in n['lines']], 'fill': [tup(about(inn(a), c, s)) for a in n.get('fill', [])]}
    drop = lambda y: 0.
    P['lines'] = [{**l, 'p': tup(inn(l['p']))} for l in P.get('lines', [])]
    m = dict(P['mouth'])
    low = lambda a: tup(np.asarray(inn(a)) + [0, o.get('mouth_y', 0.)])          # (the mouth lower, clear of a bigger nose)
    for k in ('ot', 'it', 'ib', 'ob'): m[k] = low(m[k])
    if m.get('corner'): m['corner'] = [{**l, 'p': low(l['p'])} if isinstance(l, dict) else low(l) for l in m['corner']]
    P['mouth_y'] += o.get('mouth_y', 0.)
    P['mouth'] = m
    if 'glasses' in P:
        g = dict(P['glasses']); g['rim'] = tup(inn(g['rim'])); g['bridge'] = tup(inn(g['bridge'])); a = inn(np.array(g['arm'][:2], float)); g['arm'] = (float(a[0]), float(a[1]), *g['arm'][2:]); P['glasses'] = g
    if 'ear' in P:
        e = dict(P['ear']); s = o.get('ears', 1.); e['y'] = float(Y(e['y'])); e['flare'] *= o.get('flare', 1.); e['shape'] = tup(np.array(e['shape'], float) * s); e['lines'] = [tup(np.array(l, float) * s) for l in e['lines']]; P['ear'] = e
    return P
if os.environ.get('ODD'):
    _load = BF.load
    def load(name, *a, **k):
        P = _load(name, *a, **k); o = next((v for q, v in ODD.items() if str(name).startswith(q)), None)
        return odd(P, o) if o else P
    BF.load = load
HAIR = {}
if __name__ == '__main__':
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    f = B.film(); I = [int(v) for v in sys.argv[2].split(',')]
    for w in B.WHO:
        try:
            import blocks_people as BP
            HAIR[w] = tuple(BF.load({'Burnham': 'burnham', 'Rayner': 'rayner', 'Ted': 'mamdani', 'K': 'charles', 'Sid': 'sid'}[w], True)['col']['hair'])
        except Exception as e:
            HAIR[w] = {'Burnham': (52, 44, 44), 'Rayner': (190, 82, 40), 'Ted': (30, 25, 26), 'K': (222, 220, 214), 'Sid': (70, 56, 44)}[w]; print(w, repr(e)[:80])
    print(HAIR)
    J = [(i, n) for n in ((2,) if os.environ.get('ODD') else (0, 2)) for i in I]
    with ProcessPoolExecutor(4, mp_context=mp.get_context('fork')) as ex: R = list(ex.map(job, J, chunksize=1))
    for (i, n), im in zip(J, R): im.convert('RGB').save(f'/tmp/rustic/{B.WHO[i]}_{3 if os.environ.get("ODD") else n}.png')
    k = len(I); B.grid([[im.convert('RGB').crop((150, 200, 930, 1300)) for im in R[j:j + k]] for j in range(0, len(R), k)], sys.argv[1], 620)
