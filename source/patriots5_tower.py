#!/usr/bin/env python3
"""MAP  The Patriot 5, shot 4 (brief rows 7-9, 23): side-on outside the wing's wall, the tower of eight on each other's
shoulders swaying, the Patriot at the top with his face at his cell window's bars, both hands on the sill.

  BEATS ............. the line's words in seconds (placeholders until Sam records it: laid on his take later)
  base_sway(t) ...... the base's lean: Dean's trembling knees drive an irregular sway (two slow swings that never
                      repeat together, plus a lurch each time his knees give)
  film_sway(i, t) ... tier i's lean: the base's, each tier a little later (uneven lags) and further
  ACTS / acts() ..... each man's own moves (Sam's Y, 28 Nov, from his trait in patriots5_cast FACES): Dean's knees
                      bend in 3 steps, red round the eyes; Gaz bounces on his seat; Darren turned to the yard, a beat
                      late; Lee glances round; Kev beams; Wayne sneers up; Nick winces and jolts on "arse" when the
                      Patriot shifts his seat; the Patriot: both hands on the sill, wince on "arse", brisk on "Anyway"
  tower(s, ground) .. the film's Tower (shoulder_tower kit) at scale s standing at ground (screen px)
  measure() ......... the geometry in metres: how far the wall stands from the base's feet (the Patriot's face at the
                      bars at the sway's nearest) and the top man's neck height (the yard's level below the cell floor)
  GEOM .............. measure()'s numbers, written here (python3 source/patriots5_tower.py measure prints them)
  frame(t) .......... shot 4's picture at time t: the set (view tower_side, story/patriots5-places.txt) drawn once,
                      the tower over it, the moonlit night over both; tw.clips: the tower's clipping and wall checks
  clip(OUT) ......... the shot as an mp4 (12 drawings a second, 4 processors); returns every check's findings
  top_at_window(t) .. the Patriot's movement as the window sees it (shots 3, 5, 6 use it through patriots5_cast)

    python3 source/patriots5_tower.py still OUT.jpg [T]
    python3 source/patriots5_tower.py clip OUT.mp4 [--secs 6]
    python3 source/patriots5_tower.py check        (joins, unison)
    python3 source/patriots5_tower.py measure
"""
import math
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import shoulder_tower as ST   # noqa: E402

SECS = 6.0
FPS = 12
BEATS = dict(start=0.3, arse=1.45, horrible=2.3, anyway=3.6, out=5.3)   # until Sam's recording sets them
LOOK_IN_TIP = -20.0    # note 42 (Sam, 29 Nov: "the Patriot should be looking into the window rather than looking down"):
#                        degrees his neck bends back against his lean, so his face points level through the bars
LOOK_IN_EYES = -0.5    # and his eyes look a little up into the cell (look_v: -1 up)
TOP_LEAN = 38.0        # the Patriot leans in to the window (his face past the bowed heads below: they stay off the wall)
NEAR_DROP = 70.0       # note 29: his near hand (the rig's left, NEAR_SIDE) grips the sill's front edge this far (his units) below the far one, so the arm passes under his chin, never across his face
PAT_SEAT = (-30.0, -180.0)   # note 45 (Sam, 29 Nov: "put Nick's head beneath the Patriot's ass"; Nick's head, not his
#                        shoulders, carries him the last inches): the Patriot sits ON Nick's head, his seat raised a head's
#                        height and a little back over it (lower man's units). Higher folds Nick's arms too tight
#                        (his grip rides up the Patriot's shins)
PAT_FOOT = (0.0, -100.0)  # note 45: raised a head's height, his feet rest this much higher on Nick (his chest, not his
#                        belly), or his legs stretch 17% past their length (the joins check, chat 27)
NICK_THIGH = 0.35      # note 45 (Sam: Nick's head carries him the last inches): Nick's hands push up under the
#                        Patriot's thighs this far from the knee towards the hip; holding the shins, which hang past his
#                        shoulders now, folded his elbows shut
NICK_TIP = -70.0       # note 45 (note 30 given twice): Nick's head tipped BACK on his neck (45 degrees past upright), so
#                        from this camera it sits under the Patriot's backside, the camera side of him, its crown under
#                        the seat and his face turned up (was -25: upright, the head on the wall side, by his stomach)
FAR_DROP = 30.0        # note 40: the far hand this much lower on the sill's edge, so it shows past his cheek, not at his eye
NEAR_SIDE = 'L'        # note 40 (Sam, 29 Nov, the third arm note): from this side the rig sees his LEFT arm as the near
#                        one (views_d's shoulder depths); chat 23 took the right as near, so the far arm was forced over
#                        his face in every frame and the near one, never lowered, swung across it twice in the sway
FACE_GAP = 0.01        # the Patriot's face this far off the bars at the sway's nearest (m)
REF_PPM = 1500 / 6.7   # the scale the geometry is measured at (px a metre)


# ------------------------------------------------------------------------------------------------ the sway
def _step(t, steps):
    """A value held from each (time, value) step to the next."""
    v = steps[0][1]
    for tt, vv in steps:
        if t >= tt:
            v = vv
    return v


DEAN_KNEES = [(0.0, 46.0), (0.7, 54.0), (1.15, 46.0), (2.05, 54.0), (2.35, 40.0), (3.3, 54.0), (3.55, 46.0),
              (4.4, 54.0), (4.95, 40.0), (5.5, 46.0)]   # his knees bend in 3 steps (Sam's Y): give, catch, give


def base_sway(t):
    """The base's lean (radians, + towards the wall): two slow swings of unrelated periods (never in step, so the
    sway never repeats) and a small lurch forward each time Dean's knees give, dying away."""
    a = 0.0085 * math.sin(2 * math.pi * t / 2.7 + 0.4) + 0.0035 * math.sin(2 * math.pi * t / 1.37 + 2.1)
    for (tt, b), (_, b0) in zip(DEAN_KNEES[1:], DEAN_KNEES[:-1]):
        if t >= tt and b > b0:
            a += 0.004 * math.exp(-(t - tt) / 0.35) * math.sin(2 * math.pi * (t - tt) / 0.5)
    return a


LAGS = [0.0, 0.09, 0.15, 0.27, 0.33, 0.41, 0.52, 0.58]   # each tier's delay (uneven: some men stiffer than others)


def film_sway(i, t):
    return base_sway(t - LAGS[i]) * (1 + 0.2 * i)


# ------------------------------------------------------------------------------------------------ each man's moves
def _pulse(t, at, dur):
    """1 inside any (start) + dur window, else 0."""
    return 1.0 if any(a <= t < a + dur for a in at) else 0.0


RED_EYES = (236, 156, 146)


def act_dean(t):
    return dict(bend=_step(t, DEAN_KNEES), face=dict(skin=RED_EYES, lid4=0.5, frown=0.03))


def act_gaz(t):     # bounces on his seat: up (seat -12, his units) for a quarter second at a time, irregularly
    up = _pulse(t, (0.35, 0.95, 2.6, 3.05, 4.2, 5.15), 0.25)
    return dict(seat=(0.0, -12.0 * up), head_roll=4.0 * _pulse(t, (2.6, 3.05), 0.5), face=dict(brow_up=0.02))


def act_darren(t):  # turned to the yard (towards us); a beat late with everything: his lean trails the sway, and he
    #                 only turns back to the wall half a second after the Patriot's brisk "Anyway"
    late = 0.6 * (film_sway(2, t - 0.45) - film_sway(2, t))
    yaw = 40.0 if t < BEATS['anyway'] + 0.5 else 90.0
    return dict(own=late, head_yaw=yaw, face=dict(brow_up=0.03 if t < BEATS['anyway'] + 0.5 else 0.0))


def act_lee(t):     # jumpy: quick glances round at the yard (looking for officers)
    g = _pulse(t, (0.6, 2.75, 4.65), 0.4)
    return dict(head_yaw=30.0 if g else 90.0, face=dict(brow_up=0.04 * g))


def act_kev(t):     # beams; eager little nods on "horrible" and "Anyway"
    n = _pulse(t, (BEATS['horrible'], BEATS['anyway'], BEATS['anyway'] + 0.5), 0.25)
    return dict(nod=0.3 * n, face=dict(smile=1.0, brow_up=0.02, lid4=0.25))


def act_wayne(t):   # sneers up at the Patriot's backside when he complains
    up = 1.0 if BEATS['arse'] - 0.1 <= t < BEATS['anyway'] else 0.0
    return dict(nod=-0.35 * up, face=dict(frown=0.04, brow_up=-0.015, lid4=0.45))


def act_nick(t):    # winces and jolts on "arse" (the Patriot shifts his seat on him), then puts up with it
    #                 (long-suffering); winces again when the Patriot's brisk "Anyway" jolts the seat
    a, w = BEATS['arse'], BEATS['anyway']
    jolt = 1.0 if a <= t < a + 0.25 else 0.0
    wince = 1.0 if a <= t < a + 0.6 or w + 0.05 <= t < w + 0.6 else 0.0
    return dict(head_tip=NICK_TIP + 10.0 * jolt, nod=0.15 * jolt, thigh=NICK_THIGH,
                face=dict(lid4=0.6 + 0.35 * wince, frown=0.05 * wince))


def act_patriot(t):  # shifts his seat on "arse" (back, then wriggles forward), winces; brisk on "Anyway"
    a, w = BEATS['arse'], BEATS['anyway']
    seat = (-14.0, 0.0) if a - 0.1 <= t < a + 0.2 else (8.0, -4.0) if a + 0.2 <= t < a + 0.45 else (0.0, 0.0)
    talking = any(s <= t < e for s, e in ((BEATS['start'], BEATS['horrible'] + 0.8), (w, BEATS['out'])))
    face = (dict(frown=0.04, lid4=0.5) if a <= t < a + 0.7 else          # the wince: short (Nick's lasts)
            dict(brow_up=0.03, smile=-0.6) if a + 0.7 <= t < w else        # "It's blood horrible": disgusted
            dict(brow_up=0.02) if t >= w else {})                          # "Anyway": brisk
    face['look_v'] = LOOK_IN_EYES                                     # note 42: eyes into the cell
    if talking:
        face['mouth'] = 'v:AI'
    seat = (seat[0] + PAT_SEAT[0], seat[1] + PAT_SEAT[1])
    return dict(seat=seat, foot=PAT_FOOT, nod=-0.2 if w <= t < w + 0.2 else 0.0, face=face)


ACTS = [act_dean, act_gaz, act_darren, act_lee, act_kev, act_wayne, act_nick, act_patriot]   # PC.tower_men() order


# ------------------------------------------------------------------------------------------------ the tower
_MEN = []


def men():
    if not _MEN:
        import people as PK
        import patriots5_cast as PC
        PK.install(__import__('people_before').load('patriots5'))
        PC.install()
        _MEN.extend(PC.tower_men())
    return _MEN


def tower(s, ground, wall_x=None, sill_y=None):
    """The film's tower at scale s (views.person's, for a 1.78 m man) with the base's feet at ground (screen px).
    wall_x, sill_y: the window's outer sill edge on screen, where the Patriot's hands rest (None: held low, for
    measuring)."""
    tw = ST.Tower(men(), ground, s, sway_fn=film_sway, acts=ACTS)
    V = ST.V

    def top_hands(j, fr, t):
        j['lean'] = TOP_LEAN
        j['head_lean'], j['bent_neck'] = LOOK_IN_TIP, True   # note 42: looking in, not down
        for sd, sg in (('L', -1), ('R', 1)):
            if wall_x is None:
                V.arm_to(j, sd, (sg * 60.0, 300.0, 120.0), 'out', 'fist')
            else:
                lip = fr.L((wall_x - 10.0 * s * 3, sill_y - 4.0 + (NEAR_DROP * s if sd == NEAR_SIDE else FAR_DROP * s)))
                V.arm_to(j, sd, ST.unlean((sg * 70.0, lip[1], lip[0]), TOP_LEAN), 'out', 'palm')
        if wall_x is not None:      # note 29 (Sam, 29 Nov: "Fix P arm clipping"): his near arm reaches past
            j['arm_front'] = (NEAR_SIDE,)   # his chin to the sill: drawn over the head in every frame, a pale edge on it
    tw.top_hands = top_hands
    tw.on_head = (6,)           # note 45: Nick carries the Patriot on his head (the check: the seat over it)
    big = tw._canvas            # the Patriot leans far in: his canvas wider so his head is never cut

    def canvas(k):
        cam, (w, h), (nx, ny) = big(k)
        return ST.CropCam(w + int(300 * k), h), (w + int(300 * k), h), (nx, ny)
    tw._canvas = canvas
    return tw


def measure():
    """The geometry in metres (base's feet at 0): the wall's offset (the Patriot's face front at the sway's nearest,
    plus FACE_GAP) and the top man's neck height then. His face front is measured once from a drawing (his own
    units), then followed through every frame."""
    import body as B
    s = REF_PPM * 1.78 * 0.84 / 928.0
    g = (400.0, 1834.0)
    tw = tower(s, g)
    B.SS = 1
    img = B.canvas((255, 255, 255))
    cam = B.Cam(1.0, 540, 960)
    fr, js, info = tw.draw(img, cam, 0.0)
    a = np.asarray(img.convert('L')) < 250
    nk = fr[-1].W((0.0, 0.0))
    top = max(0, int(nk[1] - 0.55 * REF_PPM))       # (note 45's taller tower reaches the canvas's top)
    rows = a[top:int(nk[1] + 0.02 * REF_PPM)]
    ys, xs = np.nonzero(rows)
    k = xs.argmax()
    face_w = (float(xs[k]), float(ys[k] + top))
    face_l = fr[-1].L(face_w)
    lower = []                    # every lower man's furthest point towards the wall (heads, knees), for clearance
    for i in range(len(fr) - 1):
        n_ = fr[i].W((0.0, 0.0))
        sub = a[int(n_[1] - 0.5 * REF_PPM):int(n_[1] + 0.05 * REF_PPM)]
        lower.append((np.nonzero(sub.any(0))[0].max() - g[0]) / REF_PPM)
    best, tn, near = -9.0, 0.0, None
    for f in range(int(SECS * 50)):
        t = f / 50.0
        frs = tw.frames(t)
        x = (frs[-1].W(face_l)[0] - g[0]) / REF_PPM
        if x > best:
            best, tn, near = x, t, frs
    neck = (g[1] - near[-1].W((0.0, 0.0))[1]) / REF_PPM
    return dict(wall=round(best + FACE_GAP, 3), neck=round(neck, 3), t_near=tn, face_local=face_l,
                lower_front=[round(v, 2) for v in lower], clips=tw.clips)


# measure()'s numbers (python3 source/patriots5_tower.py measure): the wall's outer face this far (m) from the base's
# feet towards the wall; the Patriot's neck this high (m) above the yard at the sway's nearest
GEOM = dict(wall=0.859, neck=7.712)    # note 45: re-measured with the Patriot sat on Nick's head (was 0.809, 7.409)
FACE_LOCAL = (438.02, -68.37)   # the Patriot's face front in his own units (measure()'s face_local)


# ------------------------------------------------------------------------------------------------ the shot
VIEW = 'tower_side'
YARD = -5.35                              # the yard's level on the plan (m; the cell floor 0): the set's tarmac.
#                                           Was 2.06 - GEOM['neck']; note 45's seat on Nick's head adds a head's height,
#                                           so the tower's scale (placed: ppm) takes it, feet on the yard, chin on the sill
_SET = {}


def placed():
    """Where the tower stands on the screen, from the set (contact by screen: the feet on the yard at their depth,
    the Patriot's neck at the chin-on-sill height and his face at the bars where the set draws them).
    Returns dict(set=the set's picture, s, ground, wall_x, sill_y, night)."""
    if _SET:
        return _SET
    import body as B
    import places as PL
    men()
    D = PL.load('patriots5')
    L = PL.LevelCam.of(D, VIEW)
    pcs = PL.pieces(D, VIEW)
    win = [p for p in pcs if p.it['kind'] == 'grated window' and abs(p.x0 + 0.3) < 1e-6 and abs(p.z0 - 2.05) < 1e-6][0]
    night = [p for p in pcs if p.it['kind'] == 'night'][0]
    lights = [p for p in pcs if p.it['raw'].get('layer') == 'over' and p.it['kind'] != 'night']   # after the night
    feet = win.cam_xd(0.0, 4.5 + GEOM['wall'])        # note 28: the outer face at 4.5 (a 0.3 m wall)
    face = win.cam_xd(0.0, 4.5)
    gx_, gy = L.p(feet[0], feet[1], YARD)
    wall_x, sill_y = L.p(face[0], face[1], 2.11)       # the outer opening's bottom edge (the set's sill)
    neck_y = L.p(face[0], face[1], 2.06)[1]
    ppm = (gy - neck_y) / GEOM['neck']                # the tower's own scale: feet and chin both land
    ss, B.SS = B.SS, 1
    img = Image.new('RGBA', (1080, 1920), (0, 0, 0, 255))
    cam = B.Cam(1.0, 540, 960)
    PL.paint_with(img, D, VIEW, cam, 0.0, [], layers=('back', 'mid', 'front'))
    B.SS = ss
    _SET.update(set=img, s=ppm * 1.78 * 0.84 / 928.0, ground=(wall_x - GEOM['wall'] * ppm, gy), wall_x=wall_x,
                sill_y=sill_y, night=night, lights=lights, ppm=ppm)
    return _SET


def frame(t, tw=None, cache=None):
    """Shot 4 at time t (1080 x 1920 RGB). tw.clips afterwards: the tower's checks (heads in bodies, a shoe on a head,
    anything through the wall)."""
    import body as B
    st = placed()
    tw = tw or tower(st['s'], st['ground'], st['wall_x'], st['sill_y'])
    B.SS = 2
    lay = Image.new('RGBA', (1080 * 2, 1920 * 2), (0, 0, 0, 0))
    cam = B.Cam(1.0, 540, 960)
    import cover
    n_men = cover.mark()
    tw.draw(lay, cam, t, cache)
    x0 = int(cam.P(st['wall_x'] + 4, 0)[0])            # nothing past the wall's face (the palms rest on its lip)
    inside = int(tw.alpha[:, x0:].sum())
    if inside > 30 * B.SS * B.SS:
        tw.clips.append(f'{t:.2f}s the tower goes {inside // (B.SS * B.SS)} px into the wall')
    img = st['set'].copy()
    small = lay.resize((1080, 1920), Image.LANCZOS)
    shade(img, small, st)
    img.alpha_composite(small)
    B.SS = 1
    c1 = B.Cam(1.0, 540, 960)
    pre = img.copy()
    st['night'].draw(img, c1, 0.0)
    for p in st['lights']:                             # the flood lights' glow, over the night (they read as light)
        p.draw(img, c1, 0.0)
    cover.repaint_since(n_men, img, pre)                    # the check sees the men in the night's colours (chat 17)
    return img.convert('RGB'), tw


SHADOW = (30, 6, 0.32)    # the tower's shadow: px right and down (the moon behind the lens, up to the left), strength


def shade(img, tower_lay, st):
    """Sam, 28 Nov (rule 5: things have weight): the tower's soft shadow cast on the wall and yard behind it, and a
    dark contact patch under Dean's feet, so the stack stands ON the yard instead of floating over it."""
    from PIL import ImageDraw, ImageFilter
    a = tower_lay.getchannel('A')
    sh = Image.new('L', img.size, 0)
    sh.paste(a, (SHADOW[0], SHADOW[1]))
    sh = sh.filter(ImageFilter.GaussianBlur(5))
    gx, gy = st['ground']
    w, h = 0.55 * st['ppm'], 0.09 * st['ppm']
    foot = Image.new('L', img.size, 0)
    ImageDraw.Draw(foot).ellipse([gx - w * 0.75, gy - h, gx + w * 1.25, gy + h], fill=255)
    foot = foot.filter(ImageFilter.GaussianBlur(4))
    k = np.maximum(np.asarray(sh, np.float32) * SHADOW[2], np.asarray(foot, np.float32) * 0.5) / 255.0
    arr = np.asarray(img).astype(np.float32)
    arr[..., :3] *= (1 - k)[..., None]
    img.paste(Image.fromarray(arr.astype(np.uint8), 'RGBA'))


def _run(a):
    frames, tmp = a
    st = placed()
    tw = tower(st['s'], st['ground'], st['wall_x'], st['sill_y'])
    cache, clips = {}, []
    for f in frames:
        im, _ = frame(f / FPS, tw, cache)
        im.save(os.path.join(tmp, f'{f:04d}.png'))
        clips += tw.clips
    return clips


def clip(out, secs=SECS):
    """The shot as an mp4 (12 drawings a second shown at 24; each man's drawings reused while only the sway turns
    them; the frames split across 4 processors). Returns every check's findings."""
    tmp = tempfile.mkdtemp()
    nf = int(secs * FPS)
    probs = joins(secs) + unison(secs)
    from multiprocessing import Pool
    w = min(4, os.cpu_count() or 1)
    with Pool(w) as pool:
        for c in pool.map(_run, [(list(range(r, nf, w)), tmp) for r in range(w)]):
            probs += c
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(tmp, '%04d.png'),
                    '-vf', 'fps=24', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', out], check=True)
    return probs


def unison(secs=SECS):
    tw = tower(REF_PPM * 1.78 * 0.84 / 928.0, (400.0, 1834.0))
    return ST.unison_faults(tw, secs=secs)


def joins(secs=SECS):
    tw = tower(REF_PPM * 1.78 * 0.84 / 928.0, (400.0, 1834.0))
    return [p for f in range(int(secs * FPS)) for p in ST.faults(tw, f / FPS)]


def main(argv):
    cmd = argv[1] if len(argv) > 1 else 'check'
    if cmd == 'measure':
        print(measure())
    elif cmd == 'still':
        im, tw = frame(float(argv[3]) if len(argv) > 3 else 0.0)
        im.save(argv[2], quality=90)
        print('\n'.join(tw.clips) or 'tower checks: none')
    elif cmd == 'clip':
        print('\n'.join(clip(argv[2], float(argv[4]) if '--secs' in argv else SECS)) or 'checks: no faults')
    elif cmd == 'check':
        print('\n'.join(joins() + unison()) or 'joins and unison: no faults')


if __name__ == '__main__':
    main(sys.argv)
