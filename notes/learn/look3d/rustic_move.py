"""The look Sam picked, 26 Dec (rough line and paper, scissor-cut edges, calmer eyes; ordinary heads), with everything FIXED TO ITS PIECE so it can move. Still scratch: it patches the tools while it runs.
    python3 notes/learn/look3d/rustic_move.py still OUT.png T T ...  |  run DIR [T0 T1]   (LOOK=0 in front: today's look)
The head's edges are snipped in the head's own units (_snip), the hair's pencil lines are strands of the trace, and the wobble and the uneven pen are read in the place of each part (head, body, each half limb):
a part that moves takes its own rough edge with it. The set has its own, still. The paper's grain lies still over all of it, as today."""
import os, sys, zlib, numpy as np, cv2
R_ = '/home/user/Animation-'; sys.path[:0] = [R_ + '/notes/learn/look3d', R_ + '/source']
import bench as B, blocks_face as BF, blocks_flat as FL, blocks_people as BP, blocks_body as BB, house_look as HL
from PIL import Image
from scipy import ndimage as nd
NEW = int(os.environ.get('LOOK', 1))
CALM, FLOOR = .84, .72        # lids come down to this much of how they were, but never past where they show this share of the iris: eyes already that low are left alone (the King's: "become too closed?", Sam, 26 Dec)
SNIP = .27, .036              # the head's scissor snips: how long, how far out (100 head units)
_G = [np.random.default_rng(40 + i).uniform(-1, 1, (64, 64)).astype(np.float32) for i in range(5)]


def noise(i, u, v, step):
    """The lattice read at any places, straight between its points (so an edge moved by it is cut in straight snips)."""
    u, v = np.mod(np.asarray(u, np.float32) / step, 64), np.mod(np.asarray(v, np.float32) / step, 64); a, b = u.astype(np.int32), v.astype(np.int32); p, q = u - a, v - b
    a, b = a & 63, b & 63; c, d = (a + 1) & 63, (b + 1) & 63; g = _G[i]
    return (g[b, a] * (1 - p) + g[b, c] * p) * (1 - q) + (g[d, a] * (1 - p) + g[d, c] * p) * q


def field(u, v, cut):
    """The wobble at places u, v (picture dots, in a part's own frame): straight snips, and a pen catching on the paper."""
    return (cut * noise(0, u, v, 40) + .7 * noise(1, u, v, 5.3), cut * noise(2, u, v, 40) + .7 * noise(3, u, v, 5.3)), np.clip(.5 + .5 * noise(4, u, v, 9.3), 0, 1)


# ---------------------------------------------------------------------------------------------------- the drawing
def _snip(self):
    h, w = self.N.shape; Y, X = np.mgrid[:h, :w].astype(np.float32); P0 = BF.PIVOT; r = BF.RES
    T = np.stack([X.ravel() / r + self.box[0] - P0[0], Y.ravel() / r + self.box[1] - P0[1]], 1) @ self.R[:2, :2] * [np.sign(self.R[0, 0]) or 1, 1]
    q = T / 100. / SNIP[0]; dx, dy = (noise(i, q[:, 0], q[:, 1], 1.).reshape(h, w) * SNIP[1] * 100 * r for i in (0, 2))
    self.N, self.D = (cv2.remap(v.astype(np.float32), (X + dx).astype(np.float32), (Y + dy).astype(np.float32), cv2.INTER_NEAREST).astype(v.dtype) for v in (self.N, self.D))


def pencil(P):
    """Pencil lines in the hair, as strands of the trace: they go wherever the hair goes. White hair gets a lighter pencil (it turned the King grey)."""
    c = np.array(P['col']['hair'], float); tone = tuple(int(v) for v in (c * .70 if c.sum() > 480 else c * .45 if c.sum() > 150 else np.minimum(c * 1.9 + 14, 255))); r = np.random.default_rng(5); out = []
    for n, h in enumerate(P.get('hair', [])):
        if h.get('behind'): continue
        f = BF.smooth(h['front'], 200, True).astype(np.float32); lo, hi = f.min(0), f.max(0); cx = (lo[0] + hi[0]) / 2; k = 0
        for _ in range(900):
            if k >= (55 if c.sum() > 480 else 85): break
            p = r.uniform(lo, hi); L = r.uniform(20, 50); s = (p[0] - cx) / (hi[0] - lo[0]) * 1.1 + r.normal(0, .12); d = np.array([s, np.sqrt(max(.1, 1 - min(.9, s * s)))]) * L
            if min(cv2.pointPolygonTest(f[:, None], tuple(map(float, q)), True) for q in (p, p + d / 2, p + d)) < 3: continue
            out.append(dict(p=[tuple(p), tuple(p + d / 2 + r.normal(0, .8, 2)), tuple(p + d)], n=n, w=r.uniform(.9, 1.5), c=tone, a=r.uniform(.4, .8), face=.02)); k += 1
    return {**P, 'strands': list(P.get('strands', [])) + out}


def eye(self, e, sg, clip, _was=BF.Draw.eye):
    ex, c = self.ex, self.P['col']; up, lo = BF.smooth(e['up'], 40), BF.smooth(e['lo'], 40); h = float(np.max(lo[:, 1] - up[:, 1])); op = ex.get('lids', 1.)
    to = max(op * CALM, min(op, FLOOR * 2 * e['iris'][2] / h)); k = float(np.clip((op - to) / max(1e-6, op * (1 - CALM)), 0, 1))
    self.ex = {**ex, 'lids': to}; self.P = {**self.P, 'col': {**c, 'white': (234, 229, 216)}}
    try: _was(self, {**e, 'low': 2.4, 'lash': 4.6 if k > .3 else 4.0, 'iris': (*e['iris'][:2], e['iris'][2] * (1 - .14 * k))}, sg, clip)
    finally: self.ex = ex; self.P = {**self.P, 'col': c}


def rough(S, G, bare, seed):
    """Everything this person painted on the sheet, its edges and lines made rough in the place of the part each belongs to."""
    ss, sc = S.ss, 1. / S.ss; lab = S.lab; H, W = lab.shape
    if not lab.any(): return
    pt = lambda p: np.asarray(S.pt(np.asarray(p, float)[:2])) * sc
    J = G['J']; up = lambda a, b: math_dir(pt(a), pt(b)); sh, hip = (pt(G['shL']) + pt(G['shR'])) / 2, (pt(G['hipL']) + pt(G['hipR'])) / 2
    Rh = J['R'][BB.B['head']]; o = 1 if G['view'] == 'front' else -1
    roll = np.arctan2(Rh[0, 1], Rh[1, 1]) * .9 if G['side'] else np.clip(-np.arctan2(o * Rh[1, 0], abs(Rh[0, 0]) + .3) * 1.3, -.45, .45)
    t_ = sh - hip; seg = {'body': [(hip, np.arctan2(t_[0], -t_[1]))], 'before': [(hip, np.arctan2(t_[0], -t_[1]))]}
    A = pt(G['A']); u = J['u'] * S.px * sc; seg['head'] = [(A + [u * float(J['F'].get('shake', 0.)), 0], roll)]
    line = lambda a, b: (pt(G[a]), np.arctan2(*(pt(G[b]) - pt(G[a]))[::-1]), pt(G[b]))
    for s in 'LR': seg['arm' + s] = [line('sh' + s, 'el' + s), line('el' + s, 'hand' + s)]
    seg['legs'] = [line('hip' + s, 'kn' + s) for s in 'LR'] + [line('kn' + s, 'an' + s) for s in 'LR']
    ix = nd.distance_transform_edt(lab == 0, return_distances=False, return_indices=True); L = lab[ix[0], ix[1]]
    yy, xx = np.mgrid[:H, :W].astype(np.float32) * 2 + 1; dx, dy, pen = (np.zeros((H, W), np.float32) for _ in range(3))
    for i, name in enumerate(S.names):
        m = L == i + 1
        if not m.any(): continue
        Q = seg.get(name) or seg['body']; x, y = xx[m], yy[m]; who = np.zeros(len(x), int)
        if len(Q) > 1:
            D = []
            for a, _, b in Q:
                d = b - a; t = np.clip(((x - a[0]) * d[0] + (y - a[1]) * d[1]) / max(1e-6, d @ d), 0, 1); D.append(np.hypot(x - a[0] - t * d[0], y - a[1] - t * d[1]))
            who = np.argmin(D, 0)
        for j, q in enumerate(Q):
            k = who == j
            if not k.any(): continue
            c, s = np.cos(q[1]), np.sin(q[1]); X, Y = x[k] - q[0][0], y[k] - q[0][1]; off = seed % 977 + 131. * (zlib.crc32(name.encode()) % 17) + 57. * j
            (a, b), p = field(c * X + s * Y + off, -s * X + c * Y + off * .7, 1.6 if name == 'head' else 3.0)
            v = np.zeros((3, len(x)), np.float32); v[:, k] = c * a - s * b, s * a + c * b, p
            for t, z in zip((dx, dy, pen), v): t[m] += z
    big = lambda a, z=1.: cv2.resize(cv2.GaussianBlur(a, (0, 0), .9), (S.W, S.H), interpolation=cv2.INTER_LINEAR) * z
    mask = np.where((S.im != bare).any(-1), 255, 0).astype(np.uint8); y, x = np.flatnonzero(mask.any(1)), np.flatnonzero(mask.any(0)); g = 6 * ss
    c_ = slice(max(0, y[0] - g), y[-1] + g), slice(max(0, x[0] - g), x[-1] + g); im, mask, bare = S.im[c_], mask[c_], bare[c_]
    Y, X = np.mgrid[:im.shape[0], :im.shape[1]].astype(np.float32); X += big(dx, ss)[c_]; Y += big(dy, ss)[c_]
    o_ = cv2.remap(im, X, Y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); on = cv2.remap(mask, X, Y, cv2.INTER_LINEAR) > 127
    o_ = np.where(on[..., None], o_, bare); el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * ss + 1,) * 2); fat = cv2.erode(o_, el); near = cv2.dilate(on.astype(np.uint8), el) > 0
    v = (big(pen)[c_] * near)[..., None]; S.im[c_] = np.round(o_ * (1 - v) + fat * v).astype(np.uint8)


def math_dir(a, b): return b - a


NOW = {}
def person(S, G, _was=FL.person):
    S.im = np.ascontiguousarray(S.im); bare = S.im.copy(); S.follow(); out = _was(S, G); rough(S, G, bare, zlib.crc32(str(G['s'].get('face')).encode())); return out


def draw_(img, *a, _was=BP.draw, **k):
    b = np.array(img.convert('RGB')); G = _was(img, *a, **k); c = np.array(img.convert('RGB')); m = (b != c).any(-1)
    if NOW.get('rec') is None or NOW['rec'].shape != c.shape: NOW.update(rec=np.zeros_like(c), on=np.zeros(m.shape, bool))
    NOW['rec'][m] = c[m]; NOW['on'] |= m; return G


if NEW:
    BF.Draw.eye = eye; BF._was_solids = BF.Draw.solids
    def solids(self): BF._was_solids(self); self.F.knit or _snip(self)
    _cross = BF.Draw.crosses                                             # pencil lines may cross; left out when they did, they came and went as she shook her head
    BF.Draw.crosses = lambda self, X, facing, *a, **k: False if facing[1] == .02 else _cross(self, X, facing, *a, **k)
    BF.Draw.solids = solids; _init = BF.Face.__init__
    BF.Face.__init__ = lambda self, P: _init(self, P if P.get('masked') else pencil(P))
    FL.person = person; BP.draw = draw_


_disk = HL._disk; HL._disk = (lambda r: _disk(r * 1.9)) if NEW else _disk      # dark and thin is an outline up to 11 dots, not 7: a glasses rim with a rough edge was half outline, half shape, and its shadow came in specks


def finish(im):
    """The set gets its own rough line (people have theirs already), then duller colours, harder shadows, more grain."""
    a = np.asarray(im.convert('RGB')); h, w = a.shape[:2]; on = NOW['on'] & (a == NOW['rec']).all(-1) if NOW.get('rec') is not None else np.zeros((h, w), bool)
    yy, xx = np.mgrid[:h, :w].astype(np.float32); (dx, dy), pen = field(xx, yy, 2.2)
    s = cv2.remap(a, (xx + dx).astype(np.float32), (yy + dy).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); hit = cv2.remap(on.astype(np.uint8) * 255, (xx + dx).astype(np.float32), (yy + dy).astype(np.float32), cv2.INTER_LINEAR) > 0
    s = np.where((hit | on)[..., None], a, s); fat = cv2.erode(s, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))); v = (pen * ~cv2.dilate(on.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool))[..., None]
    a = s * (1 - v) + fat * v; g = a.mean(2, keepdims=True); a = (g + (a - g) * .88) * np.array([1., .99, .955])
    keep = dict(HL.LOOK); pk = dict(HL._PAPER); HL._PAPER.clear(); HL._PAPER.update(NOW.get('paper', {})); HL.LOOK.update(shadow_soft=1., shadow=.30, shadow_dx=5., shadow_dy=7., paper_depth=.72, light=.12)
    try: return HL.apply(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
    finally: NOW['paper'] = dict(HL._PAPER); HL.LOOK.update(keep); HL._PAPER.clear(); HL._PAPER.update(pk)


# ---------------------------------------------------------------------------------------------------- the clip
B.PLAN = '''## shot one: to 3.6
view: office
people: Burnham, Rayner, Sid
camera: knees Burnham Rayner Sid
Burnham: at -0.62 3.75, faces us
Rayner: at 0 3.75, faces us
Sid: at 0.62 3.75, faces us
Burnham looks: at us
Rayner looks: at us
Sid looks: at us
Burnham shakes: at 0.5
Rayner nods: at 1.0
Sid shakes: slight at 1.6
Burnham nods: at 2.6

## shot king: to 7.2
view: office
people: K
camera: chest K
K: at 0 3.75, faces us
K looks: at us
line 1 K: This is only a test of how everybody looks. | at 3.9, takes 2.6

## shot walk: to 10.4
view: office
people: Sid, Rayner
camera: knees Sid Rayner
Sid: at -1.5 3.6, faces right
Rayner: at 0.75 3.9, faces us
Rayner looks: at Sid
Sid walks: from -1.5 3.6 to 0.1 3.6, by 9.4

## shot red: to 13.4
view: office
people: Rayner
camera: chest Rayner
Rayner: at 0 3.75, faces us
Rayner looks: at us
Rayner shakes: at 10.7
Rayner nods: at 12.4
'''


def one(t):
    NOW.pop('rec', None); f = B.film(); im = f.paint(f.state(t), t).convert('RGB').resize((1080, 1920))
    return finish(im) if NEW else HL.apply(im)


if __name__ == '__main__':
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    cv2.setNumThreads(1); f = B.film(); print('seconds', f.dur, flush=True); cx = mp.get_context('fork')
    if sys.argv[1] == 'still':
        with ProcessPoolExecutor(4, mp_context=cx) as ex: R = list(ex.map(one, [float(v) for v in sys.argv[3:]]))
        B.grid([R], sys.argv[2], 540)
    else:
        d = sys.argv[2]; os.makedirs(d, exist_ok=True); a, b = (float(v) for v in sys.argv[3:5]) if len(sys.argv) > 3 else (0, f.dur); N = list(range(int(a * 12), int(b * 12)))
        with ProcessPoolExecutor(4, mp_context=cx) as ex:
            for i, im in enumerate(ex.map(one, [n / 12 + 1e-4 for n in N])):
                im.save(f'{d}/{N[i]:04d}.png')
                if (i + 1) * 4 // len(N) != i * 4 // len(N): print(f'PROGRESS {(i + 1) * 100 // len(N)}%', flush=True)
