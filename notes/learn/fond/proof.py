"""One picture of the eye to eye scene with the line drawn from iris to iris: python3 proof.py OUT.png T [--grey] [--line]. SIDE, EK, HOLD as eyes_scene."""
import sys
sys.path.insert(0, 'notes/learn/fond'); sys.path.insert(0, 'source')
import eyes_scene as M, greyman, body, cover, house_look, blocks_fond as BF_      # noqa: E401,E402
from PIL import Image, ImageDraw
F = M.FROM_PLAN; out, *T = [a for a in sys.argv[1:] if a[0] != '-']
if '--grey' in sys.argv:
    greyman.greyed(F, ['trump', 'epstein'])
body.SS = 1; pics = []
for t in map(float, T):
    st = F.state(t); ps = sorted(st['people'], key=lambda p: -p['d']); im = Image.new('RGB', (1080, 1920), greyman.PAPER)
    cam = body.Cam(1., 540, 960)
    with cover.nearest(im):
        for p in ps:
            with cover.person(im, p['who'], p['d'], touch=p['touch']):
                F.draw_one(im, cam, p, False)
    im = house_look.apply(im)
    if '--line' in sys.argv:
        d = {p['who']: p for p in ps}; q, down, gap, E = BF_.aim(d['trump'], d['epstein']); D = ImageDraw.Draw(im)
        D.line([tuple(E['a']), tuple(E['b'])], fill=(220, 0, 0), width=2); print('down', round(down, 1), 'gap', round(gap, 2), q, [v.round() for v in E.values()])
    pics.append(im)
S = Image.new('RGB', (1080 * len(pics), 1920))
for i, p in enumerate(pics): S.paste(p, (1080 * i, 0))      # noqa: E701
S.save(out)
