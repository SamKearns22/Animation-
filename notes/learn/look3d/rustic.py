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
            HAIR[w] = {'Burnham': (52, 44, 44), 'Rayner': (190, 82, 40), 'Ted': (30, 25, 26), 'K': (222, 220, 214), 'Sid': (60, 44, 34)}[w]; print(w, repr(e)[:80])
    print(HAIR)
    J = [(i, n) for n in (0, 1, 2) for i in I]
    with ProcessPoolExecutor(4, mp_context=mp.get_context('fork')) as ex: R = list(ex.map(job, J, chunksize=1))
    for (i, n), im in zip(J, R): im.convert('RGB').save(f'/tmp/rustic/{B.WHO[i]}_{n}.png')
    k = len(I); B.grid([[im.convert('RGB').crop((150, 200, 930, 1300)) for im in R[j:j + k]] for j in range(0, len(R), k)], sys.argv[1], 620)
