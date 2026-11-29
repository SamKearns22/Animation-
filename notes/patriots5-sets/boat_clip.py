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


def setup(view, oh=None, akbar=None):
    L = PL.LevelCam.of(D, view)
    ppm = L.ppm(BOAT_D)
    gy = L.p(0.0, BOAT_D, 0.0)[1]
    v = PC.BOAT_SPEED * ppm
    if oh is not None:                     # its middle stops on plan x 0 (screen: the lens's axis)
        x0 = L.c - v * (oh + WB.FREEZE_EASE / 2.0)
    else:
        x0 = L.c - 1.3 * ppm
    bt = PC.film_boat(ppm * V.M_PER_UNIT, gy, x0, oh, akbar)
    img = Image.new('RGBA', (1080, 1920), (255, 255, 255, 255))
    B.SS = 1
    PL.paint_with(img, D, view, B.Cam(1.0, 540, 960), 0.0, [], layers=('back', 'mid', 'front'))
    return bt, img.resize((2160, 3840), Image.LANCZOS), gy


def frame(view, bt, bg, gy, t):
    B.SS = 2
    cam = B.Cam(1.0, 540, 960)
    img = bg.copy()
    WB.shadow(img, cam, bt, bt.X(t), gy)
    bt.draw(img, cam, t)
    over = [p for p in PL.pieces(D, view) if PL.layer_of(D['views'][view], p.it) == 'over']
    import cover
    pre = img.copy()
    for p in [p for p in over if p.it['kind'] == 'night'] + [p for p in over if p.it['kind'] != 'night']:
        p.draw(img, cam, t)                # the night, then what shines through it (lit windows, lamps; chat 13c)
    B.SS = 1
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
