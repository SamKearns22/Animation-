"""The walking boat on the prison-gate set (chat 13b; shots 8 and 10), a practice clip or one still:
    python3 notes/patriots5-sets/boat_clip.py VIEW OUT.mp4 SECS [OH AKBAR]     (OH, AKBAR: shot 10's beats, s)
    python3 notes/patriots5-sets/boat_clip.py VIEW OUT.jpg AT [OH AKBAR]       one frame at AT s
VIEW gate_road (shot 8, the whole boat crossing) or gate_patriot (shot 10, closer). The boat's path is 5.3 m from the
lens (plan depth 1.5). With OH given the boat stops so its middle lands on gate_road's centre line (plan x 0), the
place gate_patriot is framed on; without it the boat crosses from the left a third of the frame."""
import os
import subprocess
import sys
import tempfile
sys.path.insert(0, 'source')
from PIL import Image
import places as PL
import patriots5_cast as PC
import walking_boat as WB
PC.install()
B, V = PC.PP.B, PC.PP.V
D = PL.load('patriots5')
BOAT_D = 5.3
FPS = 12
PATH_SECS = 5.0                            # shot 8's length: the walk from the left to the centre line
PATH_FROM = 1.2                            # note 20: it starts this many metres further off and walks diagonally
                                           # forward, towards the gate on the lens's side, arriving at BOAT_D


def path(view, bt, t):
    """Note 20 (Sam: "walking diagonally forward a little bit, as if about to sneak in there"): shot 8's boat comes
    nearer as it crosses. The flat side-on boat is drawn at BOAT_D and moved as a whole: (scale, from, to) maps its
    drawing's anchor (its middle on the ground, world px) to the place at the depth it has reached now."""
    L = PL.LevelCam.of(D, view)
    u = max(0.0, min(1.0, t / PATH_SECS))
    d = BOAT_D + PATH_FROM * (1.0 - u)
    ref = L.ppm(BOAT_D)
    xp = (bt.X(t) - L.c) / ref                      # plan metres across, as the walk has it
    gy = L.p(0.0, BOAT_D, 0.0)[1]
    to = L.p(xp, d, 0.0)
    return L.ppm(d) / ref, (bt.X(t), gy), to


def zoom_crop(img, z, centre):
    """A push-in (note 20, shot 10's "Allahu Akbar"): img (drawn at twice the size) cut to 1/z about centre (world
    px), then brought to the frame's size, so it stays sharp."""
    if z <= 1.0:
        return img
    W2, H2 = img.size
    w, h = W2 / z, H2 / z
    cx = min(max(centre[0] * 2, w / 2), W2 - w / 2)
    cy = min(max(centre[1] * 2, h / 2), H2 - h / 2)
    return img.crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))).resize((W2, H2), Image.LANCZOS)


def setup(view, oh=None, akbar=None):
    L = PL.LevelCam.of(D, view)
    ppm = L.ppm(BOAT_D)
    gy = L.p(0.0, BOAT_D, 0.0)[1]
    v = PC.BOAT_SPEED * ppm
    if oh is not None:                     # its middle stops on plan x 0 (screen: the lens's axis)
        x0 = L.c - v * (oh + WB.FREEZE_EASE / 2.0)
    else:                                  # note 20 (Sam, 29 Nov): it ends on the centre line, before the gate (the
        x0 = L.c - v * PATH_SECS           # officers', on this side of the road), not off to the right
    bt = PC.film_boat(ppm * V.M_PER_UNIT, gy, x0, oh, akbar)
    img = Image.new('RGBA', (1080, 1920), (255, 255, 255, 255))
    B.SS = 1
    PL.paint_with(img, D, view, B.Cam(1.0, 540, 960), 0.0, [], layers=('back', 'mid', 'front'))
    return bt, img.resize((2160, 3840), Image.LANCZOS), gy


def frame(view, bt, bg, gy, t, walk_in=False, zoom=None):
    """walk_in: shot 8's diagonal path (path()); zoom: (z, centre) a push-in (zoom_crop)."""
    B.SS = 2
    cam = B.Cam(1.0, 540, 960)
    img = bg.copy()
    if walk_in:
        k, (ax, ay), (tx, ty) = path(view, bt, t)
        M = 800                                     # world px of spare sheet each side: the part of the boat
        wide = B.Cam(1.0, 540 - M, 960)             # off the frame's edge is drawn too, so moving it never shows a cut
        lay = Image.new('RGBA', (img.size[0] + 4 * M, img.size[1]), (0, 0, 0, 0))
        WB.shadow(lay, wide, bt, bt.X(t), gy)
        bt.draw(lay, wide, t)
        a, b = 2 * (ax + M), 2 * ay                 # the anchor (on the wide sheet) and its new place, doubled
        c, d = 2 * tx, 2 * ty
        lay = lay.transform(img.size, Image.AFFINE, (1 / k, 0, a - c / k, 0, 1 / k, b - d / k), Image.BICUBIC)
        img.alpha_composite(lay)
    else:
        WB.shadow(img, cam, bt, bt.X(t), gy)
        bt.draw(img, cam, t)
    over = [p for p in PL.pieces(D, view) if PL.layer_of(D['views'][view], p.it) == 'over']
    import cover
    pre = img.copy()
    for p in [p for p in over if p.it['kind'] == 'night'] + [p for p in over if p.it['kind'] != 'night']:
        p.draw(img, cam, t)                # the night, then what shines through it (lit windows, lamps; chat 13c)
    B.SS = 1
    if zoom:
        img = zoom_crop(img, *zoom)
        pre = zoom_crop(pre, *zoom)
    out = img.resize((1080, 1920), Image.LANCZOS)
    if cover.REC[0] is not None:           # the clipping check sees everything in the night's colours (chat 17)
        cover.repaint_since(0, out, pre.resize((1080, 1920), Image.LANCZOS))
    return out.convert('RGB')


def _run(a):
    view, frames, tmp, oh, akbar = a
    bt, bg, gy = setup(view, oh, akbar)
    for f in frames:
        frame(view, bt, bg, gy, f / FPS).save(os.path.join(tmp, f'{f:04d}.png'))


if __name__ == '__main__':
    view, out, secs = sys.argv[1], sys.argv[2], float(sys.argv[3])
    oh = float(sys.argv[4]) if len(sys.argv) > 4 else None
    akbar = float(sys.argv[5]) if len(sys.argv) > 5 else None
    if out.endswith('.jpg'):
        bt, bg, gy = setup(view, oh, akbar)
        frame(view, bt, bg, gy, secs).save(out, quality=90)
    else:
        tmp = tempfile.mkdtemp()
        nf = int(secs * FPS)
        w = min(4, os.cpu_count() or 1)
        from multiprocessing import Pool
        with Pool(w) as pool:
            pool.map(_run, [(view, list(range(r, nf, w)), tmp, oh, akbar) for r in range(w)])
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i',
                        os.path.join(tmp, '%04d.png'), '-vf', 'fps=24', '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
                        '-crf', '22', out], check=True)
    print(out)
