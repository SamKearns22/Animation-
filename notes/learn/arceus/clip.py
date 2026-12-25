"""The grey practice clip: Arceus, three ropes and a black hole (notes/arceus-practice-job.md).
    python3 notes/learn/arceus/clip.py OUT.mp4 [height]      |  strip OUT.jpg t t t ...      |  sheet of one time: still OUT.png t"""
import math, os, sys
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('OMP_NUM_THREADS', '1')
import cv2
cv2.setNumThreads(0)                    # before anything is drawn: a pool forked after cv2's own threads have started hangs
from multiprocessing import Pool
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'source'))
import arceus as A, blocks_haul as H, blocks_flat as FL, blocks_acts as AC, cosmic as C, kit, blocks_body as B
from scipy.interpolate import PchipInterpolator

FPS, END = 24, 14.8
N = int(END * FPS)
T = np.arange(N) / FPS
sm = lambda a, b, t: float(np.clip((t - a) / (b - a), 0, 1)) ** 2 * (3 - 2 * float(np.clip((t - a) / (b - a), 0, 1)))
key = lambda *k: PchipInterpolator([q[0] for q in k], [q[1] for q in k])(np.clip(T, k[0][0], k[-1][0]))
X0 = .30
HOLE, STAR = np.array([2.0, 4.62]), np.array([-.55, 6.75])
OPEN, LIFT, FREE, SHUT = 8.55, 9.05, 10.15, 11.30

# ------------------------------------------------------------------ Arceus
ch = dict(
    x=key((0, .30), (.6, .36), (1.1, .30), (1.7, .42), (2.3, .34), (2.95, .30), (3.5, .40), (4.0, .46), (4.6, .40), (5.05, .26), (5.5, .30), (6.2, .30), (7.6, .22), (12, .22), (13.2, .30), (14.8, .30)),
    y=key((0, 0), (.45, .02), (.70, -.06), (.95, 0), (1.2, .02), (1.42, -.06), (1.7, .0), (2.0, .02), (2.2, -.06), (2.5, -.03), (2.95, -.20), (3.35, -.02), (3.7, -.06), (4.6, -.06), (4.98, -.02), (5.10, -.17), (5.5, -.02), (6.0, 0),
          (6.25, -.05), (6.9, .62), (7.6, 1.22), (8.6, 1.27), (9.6, 1.20), (10.6, 1.27), (11.7, 1.24), (12.6, .45), (13.15, .03), (13.35, -.05), (13.8, 0), (14.8, 0)),
    pitch=key((0, 0), (.45, 4), (.70, -3), (1.0, 0), (1.2, 4), (1.42, -3), (1.8, 5), (2.2, -3), (2.5, -1), (2.95, -7), (3.5, 47), (3.8, 43), (4.2, 49), (4.55, 45), (5.02, -5), (5.3, 0), (6.2, 0), (7.4, 9), (8.6, 7), (11.5, 8), (12.6, 4), (13.2, 0), (14.8, 0)),
    neck=key((0, 6), (.4, 14), (.72, -10), (1.0, 2), (1.2, 12), (1.45, -12), (1.75, 16), (2.2, -14), (2.5, -10), (2.95, -26), (3.5, -26), (3.85, -34), (4.2, -22), (4.55, -34), (5.05, -20), (5.4, 4), (6.0, -4), (7.4, 4), (8.0, 8), (8.4, 14), (11.5, 12), (12.1, 0), (13.3, -5), (14.8, 0)),
    head=key((0, -4), (.4, 6), (.72, -14), (1.2, 4), (1.45, -14), (1.75, 8), (2.2, -14), (2.95, -20), (3.5, 6), (4.0, 0), (4.55, 4), (5.05, -14), (5.4, 0), (7, -2), (8.4, -10), (11.4, -10), (12.1, -4), (14.8, -4)),
    jaw=key((0, 0), (1.6, 0), (1.8, 16), (2.15, 14), (2.4, 0), (3.2, 0), (3.5, 20), (4.4, 20), (4.8, 4), (5.2, 0), (14.8, 0)),
    turn=key((0, 1), (7.95, 1), (8.3, -1), (11.75, -1), (12.1, 1), (14.8, 1)))
def lag(a, w, z, gain):                       # the crest and the tail trail behind the body, a soft spring
    s = v = 0.; out = []
    d = np.gradient(a) * FPS
    for q in d:
        v += (-w * w * s - 2 * z * w * v - gain * w * w * q) / FPS; s += v / FPS; out.append(s)
    return np.clip(out, -34, 34)
crest = lag(ch['pitch'] + ch['neck'] + ch['head'] + ch['y'] * 40, 9., .45, .11) + 3 * np.sin(T * 2.1) + key((0, 0), (6.4, 0), (7.6, 9), (12, 9), (13, 0), (14.8, 0))
tail = lag(ch['pitch'] + ch['y'] * 50 + ch['x'] * 60, 8., .4, .10) + 4 * np.sin(T * 1.7 + 1) + key((0, 0), (6.4, 0), (7.6, 10), (12, 10), (13, 0), (14.8, 0)) + key((0, 0), (2.95, 0), (3.5, -26), (4.5, -26), (5.05, 0), (14.8, 0))
stand = A.stand_at(X0)
STAMP = dict(nf=((.42, .72, .42), (1.80, 2.18, .52)), ff=((1.12, 1.43, .40),))
AIR = dict(nf=lambda t: (92 + 16 * math.sin(t * 8.5), 14 + 24 * math.sin(t * 8.5 - .7)), ff=lambda t: (74 - 18 * math.sin(t * 8.5), -14 - 26 * math.sin(t * 8.5 - .7)),
           nh=lambda t: (-4, 22), fh=lambda t: (14, 34))
FLOAT = dict(nf=lambda t: (66 + 4 * math.sin(t * 1.6), -4), ff=lambda t: (44 + 4 * math.sin(t * 1.6 + 1), -30), nh=lambda t: (-10 + 3 * math.sin(t * 1.6), 22), fh=lambda t: (8, 34 + 3 * math.sin(t * 1.5)))


def pose(i):
    t = T[i]
    p = {n: float(v[i]) for n, v in ch.items()}
    p.update(crest=float(crest[i]), tail=float(tail[i]), face='left')
    fl = sm(6.25, 7.0, t) * (1 - sm(12.4, 13.12, t))
    up = sm(2.98, 3.4, t) * (1 - sm(4.62, 4.98, t))
    hoof = {}
    for n in ('nf', 'ff', 'nh', 'fh'):
        at = np.array(stand[n][1:3])
        for a, b, h in STAMP.get(n, ()):
            if a <= t < b:
                u = (t - a) / (b - a)
                at = at + np.array([-.10 * math.sin(math.pi * u), h * math.sin(math.pi * u ** .8) if u < .8 else h * math.sin(math.pi * .8 ** .8) * (1 - (u - .8) / .2)])
        hoof[n] = at
    free = {}
    for s, tab in ((up, AIR), (fl, FLOAT)):
        if s > 0:
            q = A.pose(**p, **{n: ('air', *tab[n](t)) for n in hoof})
            R = A.Rig(q)
            for n in hoof:
                if tab is AIR and n in ('nh', 'fh'):
                    continue
                hoof[n] = hoof[n] * (1 - s) + np.array(R.world(R.leg[n][2])) * s
    del A.LATE[:]
    return A.pose(**p, **{n: ('on', float(v[0]), float(max(0., v[1]))) for n, v in hoof.items()})


POSE = [pose(i) for i in range(N)]
SPOT = [A.spots(p) for p in POSE]
SLIP = {n: max(np.linalg.norm(np.array(SPOT[i][n]) - stand[n][1:3]) for i in range(N) if T[i] < 2.9 and SPOT[i][n][1] < .003) for n in stand}
knot = lambda n: np.array([s[n] for s in SPOT])

# ------------------------------------------------------------------ the three on the ropes
suck = lambda who: lambda t: who * sm(OPEN, OPEN + .5, t) * (1 - sm(SHUT - .1, SHUT + .05, t))
up_look = lambda a: lambda t: -a * sm(6.4, 7.4, t) * (1 - .55 * sm(12.2, 13.4, t))
hal, ben, sue = H.team()
MEN = dict(A=H.haul(hal, knot('neck'), -1.92, heave=(1.35, .2), calm=6.1, spare=2.6, look=up_look(9), push=suck(1.3)),
           C=H.haul(ben, knot('wheel_low'), 1.36, floor=-1.30, size=1.16, heave=(1.6, .7), calm=6.1, spare=2.6, look=up_look(12), push=suck(.9)))
V = H.haul(sue, knot('wheel_back'), 2.30, heave=(1.45, .55), calm=6.1, spare=2.6, look=up_look(12), until=LIFT, push=suck(-1.0))


def victim():
    """Off her feet: she streams out from the rope towards the hole, holds on, comes free with it, and goes round and in."""
    q, way, i0 = V['q'], V['way'], len(V['G'])
    a, h0 = C.level(q, V['keys'][-1])
    P0 = np.array([V['x'] + way * h0[0], h0[1]])
    R, tl = V['ends']
    kn = knot('wheel_back')
    n1, n2 = int(FREE * FPS), int(SHUT * FPS)
    F, at = [], []
    ang = lambda v: math.degrees(math.atan2(-v[0], v[1]))
    reach = q.sh + q.arm * .85
    for i in range(i0, n1):
        t, u = T[i] - LIFT, (i - i0) / (n1 - i0)
        w = sm(0, .42, t)
        d = HOLE - kn[i]; d = d / np.linalg.norm(d)
        d = np.array([d[0] * 1.0, d[1] - .28 * (1 - sm(.3, 1.0, t))]); d /= np.linalg.norm(d)      # at the end of the rope, blown towards the hole
        far = kn[i] + d * (.66 + .26 * sm(.2, 1.1, t) + reach) + np.array([-d[1], d[0]]) * .07 * math.sin(t * 13) * w
        s = sm(0, .62, t)
        p = P0 * (1 - s) + far * s + np.array([.10, .22]) * math.sin(math.pi * s)
        g = (ang(kn[i] - p) - C.held_at(q, way)) * sm(.05, .55, t)
        F.append(q.frame(C.between(a, C.hanging(q, t), w))); at.append((*p, g, 1.))
    g0 = at[-1][2]
    for j, z in enumerate(C.drawn_in(at[-1][:2], HOLE, n2 - n1 + 1, turns=1.2, deg=g0, spins=1.6, way=-1, keep=1.25)[1:]):
        F.append(q.frame(C.hanging(q, T[n1 + j] - LIFT, 1.3))); at.append(z)
    G = FL.track(sue, AC.face([AC.mirrored(f) for f in F], V['view']), view=V['view'])
    hands, lines, tails = [], [], []
    for g, z in zip(G, at):
        far = 'L' if g['near'] == 'R' else 'R'
        c, s = math.cos(math.radians(z[2])), math.sin(math.radians(z[2]))
        for sd in (far, g['near']):
            v = (np.array(g['hand' + sd]) - (0, 2.)) * z[3]
            hands.append(np.array(z[:2]) + (v[0] * c - v[1] * s, v[0] * s + v[1] * c))
    hands = np.array(hands).reshape(-1, 2, 2)
    wind = lambda P: 16. * (HOLE - P) / (np.linalg.norm(HOLE - P, axis=1, keepdims=True) + .3)
    L = R.L
    for j, (f, b) in enumerate(hands):
        i = i0 + j
        d = float(np.linalg.norm(f - kn[i]))
        L = max(L, d) if i >= n1 else d + (R.L - d) * .6 if d < R.L else d
        L = L if i < n1 else max(L, min(2.9, L + .10))
        lines.append(R.step(kn[i], f, L, wind=wind))
        tails.append(tl.step(b, None, max(.5 * at[j][3] ** 2, tl.L * (.93 if i >= n1 else .992)), wind=lambda P: 2.2 * wind(P)))
    for j, P in enumerate(tails):                                      # it streams like a ribbon, never a stick
        s = np.linspace(0, 1, len(P))[:, None]
        d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
        P += np.stack([-d[:, 1], d[:, 0]], 1) * .085 * s * np.sin(s * 9 - j * .75) * min(1, j / 8) * at[j][3]
    cut = []
    R.cut(27)
    for i in range(i0 + len(G), N):
        cut.append(R.step(kn[i], None))
    return dict(i0=i0, G=G, at=at, rope=lines, tail=tails, cut=cut, hands=hands)


W = victim()

# ------------------------------------------------------------------ the picture
WIDE = key((0, 5.7), (5.6, 5.7), (7.4, 6.1), (14.8, 6.1))
MID = key((0, .12), (14.8, .12))
SHAKE = {}
for t0, a in ((.72, .02), (1.43, .02), (2.18, .025), (4.98, .06), (SHUT, .05)):
    for k in range(5):
        SHAKE[int(t0 * FPS) // 2 + k] = a * (1 - k / 5) * (1 if k % 2 else -1)


def dust(S, x, a, big=1., y=0.):
    """A slam in gravel: irregular flat puffs that spread, thin out and are gone."""
    if not 0 <= a < .6:
        return
    u = a / .6
    m = S.mask()
    for j in range(15):
        rs = np.random.default_rng(j * 3 + int(x * 50) + 90)
        d, z = rs.uniform(-1, 1), rs.uniform(.35, 1.25)
        c = (x + d * (.10 + .75 * u ** .5) * big, y + .03 + rs.uniform(0, .42) * (1 - abs(d) * .6) * big * u ** .6)
        S.poly(C._lump((0, 0), .115 * big * z * (1 - u) ** .9 + .004, a=.05, seed=j) * (1.2, .9) + c, m)
    S.shape(m, (206, 204, 200), .7, soft=.7 * S.ss)


def picture(i, h=960):
    t, w = T[i], h * 9 // 16
    ss = 3 if h < 1500 else 2
    sh = SHAKE.get(i // 2, 0.)
    S = FL.Sheet((w, h), (MID[i], WIDE[i] * 16 / 18 - 2.75 + sh), w / WIDE[i], bg=(200, 200, 198), ss=ss)
    G0 = .55
    S.fill(S.poly([(-9, -9), (-9, G0), (9, G0), (9, -9)]), (178, 178, 175))
    S.line([(-9, G0), (9, G0)], .8)
    rs = np.random.default_rng(2)
    for _ in range(150):                                             # gravel
        x, y, r = rs.uniform(-3.4, 3.6), rs.uniform(-2.9, .45), rs.uniform(.012, .03)
        S.fill(S.poly(C._lump((x, y), r, n=4, a=.12, seed=x) * (1, 1)), (160, 160, 157) if rs.uniform() < .6 else (192, 192, 189))
    nt = sm(6.35, 7.5, t) * (1 - sm(11.75, 12.55, t))
    C.night(S, STAR, 12.5 * nt, G0)
    C.star(S, STAR, sm(6.6, 7.6, t) * (1 - sm(11.6, 12.2, t)), t, .82)
    C.circle(S, (.05, -.35), 2.55, sm(6.2, 7.2, t) * (1 - sm(11.8, 12.5, t)), t)
    for m in (*MEN.values(), V):
        H.marks(S, m, i, (150, 150, 147) if nt < .3 else (36, 46, 72))
    p = POSE[i]
    # his shadow: one flat shape, smaller as he rises
    up = max(0., p['y'])
    xs = [SPOT[i][n][0] for n in ('nf', 'ff', 'nh', 'fh') if SPOT[i][n][1] < .25 + up * 9]
    if nt < .6:
        c, r = (min(xs) + max(xs)) / 2, (max(xs) - min(xs)) / 2 + .16
        S.fill(S.poly(np.stack([c + r * (1 - .3 * min(1, up)) * np.cos(np.linspace(0, 6.28, 40)), -.01 + .055 * np.sin(np.linspace(0, 6.28, 40))], 1)), (156, 156, 153))
    r = .62 * (sm(OPEN, OPEN + .30, t) * (1 + .22 * math.sin(math.pi * sm(OPEN + .05, OPEN + .5, t))) if t < SHUT - .12 else max(0., (SHUT - t) / .12) ** .7) if OPEN < t < SHUT else 0.
    r *= 1 + .03 * math.sin(t * 17)
    C.hole(S, HOLE, r, t)
    C.snap(S, HOLE, t - SHUT, .62)
    q = H.window(S, -2.4, 3.3, -.3, 7.2)
    A.draw(q, p, dict(neck=A.noose, wheel=lambda s, R: (A.hitch(s, R, 'wheel_low'), A.hitch(s, R, 'wheel_back'))))
    for t0, n, b in ((.72, 'nf', .7), (1.43, 'ff', .7), (2.18, 'nf', .8), (4.98, 'nf', 1.35), (5.0, 'ff', 1.35), (13.12, 'nf', .45), (13.12, 'nh', .45)):
        dust(S, stand[n][1], t - t0, b)
    C.loose(S, HOLE, t, OPEN + .1, SHUT - .75, ground=0.)
    H.draw(S, MEN['A'], i, plain=True)
    H.spray(S, MEN['A'], i)
    j = i - W['i0']
    if j < 0:
        H.draw(S, V, i, plain=True)
        H.spray(S, V, i)
    elif j < len(W['G']):
        x, y, g, z = W['at'][j]
        H.rope(S, W['tail'][j], r=H.RR * max(.4, z))
        H.rope(S, W['rope'][j])
        if z > .06:
            def her(Q):
                was = Q.im.copy()
                FL.person(Q, dict(W['G'][j]))
                H.grey(Q, was)
            C.spin(S, her, (0., 2.), (x, y), g, z)
    else:
        H.rope(S, W['cut'][min(j - len(W['G']), len(W['cut']) - 1)])
    H.draw(S, MEN['C'], i, plain=True)
    H.spray(S, MEN['C'], i)
    im = Image.fromarray(S.done())
    su = sm(6.6, 7.6, t) * (1 - sm(11.6, 12.2, t))
    if su > .05:
        c = S.pt(STAR) / S.ss
        kit.glow(im, [(tuple(c), tuple(c + .01))], 1.5 * S.px / S.ss * su, colour=C.PALE, level=.8 * su)
    return np.array(B.paper(im).convert('RGB'))


def job(a):
    import cv2
    cv2.setNumThreads(1)
    return picture(*a)


if __name__ == '__main__':
    print('planted hooves move at most (m):', {n: round(v, 4) for n, v in SLIP.items()})
    if sys.argv[1] == 'strip':
        ts = [float(v) for v in sys.argv[3:]]
        with Pool(4) as P:
            ims = P.map(job, [(min(N - 1, int(t * FPS)), 720) for t in ts])
        k = min(6, len(ims))
        ims += [np.zeros_like(ims[0])] * (-len(ims) % k)
        Image.fromarray(np.vstack([np.hstack(ims[a:a + k]) for a in range(0, len(ims), k)])).save(sys.argv[2], quality=92)
    elif sys.argv[1] == 'crops':                                       # OUT t,x,y t,x,y ...: 640-dot squares of the full-size picture
        q = [[float(v) for v in a.split(',')] for a in sys.argv[3:]]
        with Pool(4) as P:
            ims = P.map(job, [(int(a[0] * FPS), 1920) for a in q])
        ims = [im[int(a[2]):int(a[2]) + 760, int(a[1]):int(a[1]) + 760] for im, a in zip(ims, q)]
        Image.fromarray(np.vstack([np.hstack(ims[a:a + 2]) for a in range(0, len(ims), 2)])).save(sys.argv[2], quality=92)
    elif sys.argv[1] == 'still':
        Image.fromarray(picture(int(float(sys.argv[3]) * FPS), 1920)).save(sys.argv[2])
    else:
        import subprocess
        h = int(sys.argv[2]) if len(sys.argv) > 2 else 1920
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{h * 9 // 16}x{h}', '-r', '12', '-i', '-', '-r', '24', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', sys.argv[1]], stdin=subprocess.PIPE)
        with Pool(4) as P:
            for n, im in enumerate(P.imap(job, [(i, h) for i in range(0, N, 2)], chunksize=2)):
                ff.stdin.write(im.tobytes())
                if n % 10 == 0:
                    print(f'PROGRESS {200 * n // N}%', flush=True)
        ff.stdin.close(); ff.wait(); print('PROGRESS 100% DONE', flush=True)
