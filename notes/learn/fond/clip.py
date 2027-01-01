"""Frames of the practice scene, for one half of the video: python3 clip.py OUT_DIR FROM TO T0 [--grey] (drawings FROM to TO at 12 a second from T0). HOLD, EK as eyes_scene."""
import sys
sys.path.insert(0, 'notes/learn/fond'); sys.path.insert(0, 'source')
import os, eyes_scene as M, greyman, body, cover, house_look      # noqa: E401,E402
from PIL import Image
F = M.FROM_PLAN; out, a, b, t0 = [q for q in sys.argv[1:] if q[:2] != '--']; os.makedirs(out, exist_ok=True)
if '--grey' in sys.argv:
    greyman.greyed(F, ['trump', 'epstein'])
body.SS = 1; n = range(int(a), int(b))
for i in n:
    st = F.state(float(t0) + i / 12 + 1e-4); im = Image.new('RGB', (1080, 1920), greyman.PAPER); cam = body.Cam(1., 540, 960)
    with cover.nearest(im):
        for p in sorted(st['people'], key=lambda p: -p['d']):
            with cover.person(im, p['who'], p['d'], touch=p['touch']):
                F.draw_one(im, cam, p, False)
    house_look.apply(im).crop((40, 500, 1040, 1355)).save(f'{out}/{i:04d}.png')
    print(f'PROGRESS {100 * (i - n[0] + 1) // len(n)}%', flush=True)
