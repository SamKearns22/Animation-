"""The lap sheet for Sam: a real photo and our drawing, side by side at the same size, for each angle, seat and kind of clothes.  python3 notes/lap-kit-pics/sheet.py OUT.jpg"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rig                                                                     # noqa: E402
from PIL import Image, ImageDraw, ImageFont                                    # noqa: E402

R = os.path.join(rig.ROOT, 'references', 'sitting')
W, H = 330, 400
# label, photo, the part of it (shares: left, top, right, bottom), ours: dots a metre, middle (x, y), and who sits how
P = [
    ('Facing us, office chair', 'front-office-chair', (.22, .32, 1, 1), 400, (0, .50), dict(who='s_black', kind='chair')),
    ('Facing us, sock shows', 'front-chair-suit-sock-shows', (.03, .42, .68, 1), 400, (0, .44), dict(who='s_slim', kind='chair')),
    ("A desk's edge", 'turned-desk-edge-suit', (.22, .25, .85, 1), 330, (.02, 1.02), dict(who='s_black', kind='desk', turned=.5)),
    ('Turned in, to the left', 'turned-left-chair-suit-open', (.05, .40, .85, 1), 400, (-.08, .48), dict(who='s_black', kind='chair', turned=-1.)),
    ('Turned in, legs crossed', 'turned-right-stool-long-coat', (.05, .35, 1, 1), 300, (.06, .58), dict(who='u_coat', kind='stool', h=.48, turned=1., legs='crossed')),
    ('A low sofa', 'turned-sofa-suit', (0, .30, .62, 1), 400, (0, .42), dict(who='s_slim', kind='sofa', turned=-.5)),
    ('Side on, to the right', 'side-right-stool-suit', (0, .25, 1, 1), 290, (.16, .66), dict(who='s_black', kind='stool', h=.50, view='right')),
    ('Side on, to the left', 'side-left-chair-knees-high', (0, .25, 1, 1), 270, (-.14, .64), dict(who='j_man', kind='chair', view='left')),
    ('From behind', 'behind-bench-four-people', (.05, .36, .46, .86), 300, (0, .62), dict(who='j_man', kind='bench', view='back')),
    ('A high stool', 'front-high-stool', (.1, .25, .9, 1), 360, (0, .72), dict(who='j_man', kind='stool')),
    ('A throne', 'front-throne', (.1, .30, .9, 1), 340, (0, .52), dict(who='harry', kind='throne')),
    ('A bench, a heavy man', 'front-bench-heavy-man', (.1, .30, .9, 1), 320, (0, .52), dict(who='m_heavy', kind='bench')),
    ('A long coat', 'front-armchair-long-coat', (.1, .38, .9, 1), 380, (0, .46), dict(who='u_coat', kind='chair')),
    ('A uniform', 'front-stool-uniform', (.1, .40, .9, 1), 320, (0, .60), dict(who='u_para', kind='chair')),
    ('A skirt', 'front-armchair-skirt', (.1, .35, .9, 1), 340, (0, .48), dict(who='k_slim', kind='chair')),
    ('A dress', 'front-tub-chair-dress', (.1, .30, .9, 1), 400, (0, .46), dict(who='d_slim', kind='chair')),
    ('A woman in trousers', 'front-bench-woman-trousers', (.1, .30, .9, 1), 330, (0, .48), dict(who='s_woman', kind='bench')),
    ('A boy', 'front-bench-boy-in-suit', (0, 0, 1, 1), 640, (0, .50), dict(who='boy_8', kind='bench', h=.42)),
]


def fit(im, box):
    """The part of a photo asked for, grown (never stretched) to the cell's shape and kept inside the photo."""
    w, h = im.size
    x0, y0, x1, y1 = box[0] * w, box[1] * h, box[2] * w, box[3] * h
    cw, ch = x1 - x0, y1 - y0
    cw, ch = (cw, cw * H / W) if cw / ch > W / H else (ch * W / H, ch)
    s = min(1, w / cw, h / ch)
    cw, ch = cw * s, ch * s
    cx, cy = min(max((x0 + x1) / 2, cw / 2), w - cw / 2), min(max((y0 + y1) / 2, ch / 2), h - ch / 2)
    return im.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((W, H), Image.LANCZOS)


if __name__ == '__main__':
    from multiprocessing import Pool
    with Pool(3) as p:
        ours = p.map(rig._go, [dict(w=W * 2, tall=H * 2, px=px * 2, at=at, **k) for _, _, _, px, at, k in P], chunksize=1)
    cols, gap, top = 3, 26, 34
    S = Image.new('RGB', (cols * (2 * W + 4 + gap) + gap, -(-len(P) // cols) * (H + top + 16) + 70), (245, 242, 235))
    d = ImageDraw.Draw(S)
    f = lambda n: ImageFont.truetype(os.path.join(rig.ROOT, 'source/fonts/DejaVuSans-Bold.ttf'), n)      # noqa: E731
    d.text((gap, 16), 'The lap: each real photo, and ours beside it', font=f(30), fill=(40, 36, 34))
    for i, ((n, ph, box, *_), im) in enumerate(zip(P, ours)):
        x, y = gap + (i % cols) * (2 * W + 4 + gap), 64 + (i // cols) * (H + top + 16)
        d.text((x, y + 5), f'{i + 1}. {n}', font=f(20), fill=(40, 36, 34))
        S.paste(fit(Image.open(os.path.join(R, ph + '.jpg')).convert('RGB'), box), (x, y + top))
        S.paste(im.resize((W, H), Image.LANCZOS), (x + W + 4, y + top))
    S.save(sys.argv[1], quality=92)
    print(S.size)
