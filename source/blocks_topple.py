"""MAP  blocks_topple: somebody sat facing us goes over sideways, chair and all, by weight (The Patriots 2 built again, chat 3, 25 Dec 2026). Flat drawings only, never stretched.

  the plan's word ......... `A topples: left from TIME` (or right: the picture's own sides); he must be sat on a chair, facing us (film_plan.frame)
  PATH, at(t) ............. the fall worked out once, by weight: two joined weights, the trunk on the hips and the chair with his legs on its outer feet, so it starts slowly and
                            speeds up all the way. [(trunk, chair, body on the page)] degrees at every hundredth of a second; LAND: when his shoulder meets the floor, seconds from the start (the thud's time)
  tip(f, k, t) ............ a sitting frame with the fall in it: the trunk bends over the hips, head last and furthest; f['tipped'] says how far he and the chair have gone round
  draw(img, cam, p) ....... he and his chair, each drawn upright on a page of its own and the finished page turned about the foot or the hip it goes round: lines, clothes and head stay exactly as they were
"""
import math

import cv2
import numpy as np
from PIL import Image

G9 = 9.81
HALF, SEAT = .215, .50                          # the chair's outer foot from its middle; how high the hips are, metres
LEGS, TRUNK = 22., 48.                          # what the chair carries besides his trunk (itself, his hips, half his thighs: his feet are on the floor); trunk, head and arms: kilos
BEND = 30.                                      # how far a trunk bends sideways over the hips before the hips come too, degrees


def _run():
    """One fall, by weight: how far the chair has gone is tied to how far the trunk has (his hips stop bending little by little and take it with them), and the speed is what the height already lost pays for."""
    a = np.radians(np.linspace(1., 94., 1200))
    s, k = math.radians(7.), math.radians(BEND + 6)
    b = s * np.logaddexp(0., (a - k) / s)
    r1, d_, l2 = math.hypot(HALF, .42), math.hypot(HALF, SEAT), .33
    ph = b - math.atan2(HALF, SEAT)
    db = np.gradient(b, a)
    M = (LEGS * (.25 ** 2 + r1 ** 2) + TRUNK * d_ ** 2) * db ** 2 + 2 * TRUNK * d_ * l2 * np.cos(ph - a) * db + TRUNK * (.22 ** 2 + l2 ** 2)
    V = LEGS * G9 * r1 * np.cos(b - math.atan2(HALF, .42)) + TRUNK * G9 * (d_ * np.cos(ph) + l2 * np.cos(a))
    v = np.sqrt(2 * (V[0] - V + .05) / M)
    t = np.r_[0., np.cumsum(np.diff(a) * 2 / (v[1:] + v[:-1]))]
    T = np.arange(0., t[-1], .01)
    return np.degrees(np.c_[np.interp(np.r_[T, t[-1]], t, a), np.interp(np.r_[T, t[-1]], t, b)])


PATH = _run()
LAND = (len(PATH) - 1) / 100.


def at(t):
    """(trunk, chair) degrees t seconds into the fall."""
    i = np.arange(len(PATH)) / 100.
    return float(np.interp(t, i, PATH[:, 0])), float(np.interp(t, i, PATH[:, 1]))


def tip(f, way, t):
    """way: -1 the picture's left, 1 its right; t: seconds since it began."""
    import blocks_body as B
    a, b = at(t) if t > 0 else (0., 0.)
    bend = min(a - b, BEND)
    R = np.array(f['R'])
    s = -way
    for n, w in (('abdomen', .5), ('chest', 1.), ('neck', 1.12), ('head', 1.25), ('clavL', 1.), ('clavR', 1.), ('uarmL', 1.), ('uarmR', 1.), ('farmL', 1.), ('farmR', 1.), ('handL', 1.), ('handR', 1.)):
        if n in B.B:
            R[B.B[n]] = B.Rz(s * bend * w) @ R[B.B[n]]
    return dict(f, R=R, tipped=dict(way=way, chair=b, him=a - bend, t=max(0., t)))


def _turned(img, x, y, ppm, box, deg, about, to, fn):
    """fn(sheet) drawn upright in metres, then the finished page turned deg (+ to the picture's left) about `about` (metres), which comes to `to`; laid on img, metres (0, 0) at its dot (x, y)."""
    import blocks_flat as FL
    SS = img.size[0] / 1080.
    ss = 3 if SS <= 1 else 2
    w, h = int((box[1] - box[0]) * ppm), int((box[3] - box[2]) * ppm)
    S = FL.Sheet((w, h), ((box[0] + box[1]) / 2, (box[2] + box[3]) / 2), ppm, ss=ss)
    bg = np.array((36, 30, 34), np.uint8) if not hasattr(FL, 'INK') else np.array(np.array(FL.INK) + 2, np.uint8)
    S.im[:] = bg
    S.lw = max(FL.LINE * FL.PEN * S.px, .8 * ss * SS)
    fn(S)
    a = (S.im != bg).any(-1)
    im = S.im.copy()
    im[~a] = 0
    c, sn = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    P = np.array([(box[0], box[2]), (box[1], box[2]), (box[0], box[3]), (box[1], box[3])])
    q = (P - about) @ np.array([[c, sn], [-sn, c]]) + to                      # metres after the turn
    D = np.c_[x + q[:, 0] * ppm, y - q[:, 1] * ppm]
    x0, y0 = max(0, int(D[:, 0].min()) - 2), max(0, int(D[:, 1].min()) - 2)
    x1, y1 = min(img.size[0], int(D[:, 0].max()) + 3), min(img.size[1], int(D[:, 1].max()) + 3)
    if x1 - x0 < 2 or y1 - y0 < 2:
        return
    src = np.array([S.pt(np.array(p)) for p in P[:3]], np.float32)
    M = cv2.getAffineTransform(src, ((D[:3] - (x0, y0)) * ss).astype(np.float32))
    size = ((x1 - x0) * ss, (y1 - y0) * ss)
    col = cv2.warpAffine(im, M, size, flags=cv2.INTER_LINEAR)
    al = cv2.warpAffine(a.astype(np.uint8) * 255, M, size, flags=cv2.INTER_LINEAR)
    col, al = (cv2.resize(v, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA).astype(np.float32) for v in (col, al))
    under = np.array(img.crop((x0, y0, x1, y1)).convert('RGB')).astype(np.float32)
    out = under * (1 - al[..., None] / 255) + col
    img.paste(Image.fromarray(np.clip(np.round(out), 0, 255).astype(np.uint8)).convert(img.mode), (x0, y0))


def draw(img, cam, p):
    """p: a person of film_plan.state whose frame has 'tipped'; p['behind']: ('chair', chair()'s words)."""
    import blocks_flat as FL
    import blocks_people as P
    k = p['f']['tipped']
    X, Y = cam.P(p['X'], p['Y'])
    ppm = cam.S(1.) / p['m']
    q = p['behind'][1] if p['behind'] and p['behind'][0] == 'chair' else dict(x=0., h=.46, face=1, front=True)
    way = k['way']
    foot, hip = np.array([q['x'] + way * HALF, 0.]), np.array([q['x'], q['h'] + .04])
    c, s = math.cos(math.radians(-way * k['chair'])), math.sin(math.radians(-way * k['chair']))
    to = foot + np.array([[c, -s], [s, c]]) @ (hip - foot)                    # where the seat's middle has gone with the chair
    _turned(img, X, Y, ppm, (q['x'] - .32, q['x'] + .32, -.15, q['h'] + .56), -way * k['chair'], foot, foot, lambda S: FL.chair(S, **q))
    g = P.laid(p['who'], {n: v for n, v in p['f'].items() if n != 'tipped'}, 'front')
    _turned(img, X, Y, ppm, (q['x'] - .95, q['x'] + .95, -.3, 1.75), -way * k['him'], hip, to, lambda S: FL.person(S, g))
    return g
