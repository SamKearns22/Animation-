"""sheet52.py OUT.jpg : everyone of the Commons, the old head, then the new person front, side and back, true heights (four drawn at once)."""
import os, sys, json
H = os.path.dirname(os.path.abspath(__file__)); R = H + '/../../../'; sys.path.insert(0, R + 'source')
import cv2; cv2.setNumThreads(1)
import numpy as np
NAMES = dict(burnham='Andy Burnham', healey='John Healey', haigh='Louise Haigh', rayner='Angela Rayner', mahmood='Shabana Mahmood', powell='Lucy Powell', badenoch='Kemi Badenoch', burghart='Alex Burghart', trott='Laura Trott', speaker='The Speaker')
PX, HH, TOP = 330, 660, 1.93
def cell(a):
    w, v = a
    import blocks_people as PE, blocks_flat as FL, blocks_poses as PO, blocks_body as B
    from PIL import Image
    PE.cast('commons'); S = FL.Sheet((290, HH), (0, TOP - HH / PX / 2), PX, bg=(230, 226, 220))
    g = FL.track(w, [PO.turn(PO.stand(w), v)], view=v)[0]; FL.shadow(S, g); FL.person(S, g)
    return np.array(B.paper(Image.fromarray(np.asarray(S.done()))))
def old(w):
    from PIL import Image
    n = 'hoyle' if w == 'speaker' else w; d = R + f'references/faces/{n}/pick/'; f = [q for q in sorted(os.listdir(d)) if q.endswith('.png') and q.count('-') == 1][0]
    im = Image.open(d + f).convert('RGBA'); bg = Image.new('RGBA', im.size, (230, 226, 220, 255)); a = np.array(im); a[(a[..., :3] > 252).all(-1)] = (230, 226, 220, 255); bg.alpha_composite(Image.fromarray(a))
    k = 250 / im.size[0]; im = bg.convert('RGB').resize((250, int(im.size[1] * k)), Image.LANCZOS)
    c = Image.new('RGB', (270, HH), (230, 226, 220)); c.paste(im, (10, 150)); return np.array(c)
if __name__ == '__main__':
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    from PIL import Image, ImageDraw, ImageFont
    J = [(w, v) for w in NAMES for v in ('front', 'right', 'back')]
    with ProcessPoolExecutor(4, mp_context=mp.get_context('forkserver')) as ex: r = list(ex.map(cell, J))
    ft = lambda n: ImageFont.truetype(R + 'source/fonts/DejaVuSans-Bold.ttf', n); B_ = []
    for i, w in enumerate(NAMES):
        im = np.hstack([old(w)] + r[3 * i:3 * i + 3]); bar = Image.new('RGB', (im.shape[1], 56), (250, 248, 244)); d = ImageDraw.Draw(bar)
        d.text((14, 12), 'Old', font=ft(26), fill=(150, 60, 50)); d.text((290, 12), NAMES[w] + ', new', font=ft(26), fill=(50, 46, 44)); B_.append(np.vstack([im, np.array(bar)]))
    g = np.vstack([np.hstack([B_[k], np.full((B_[k].shape[0], 14, 3), 250, np.uint8), B_[k + 1]]) for k in range(0, 10, 2)])
    top = Image.new('RGB', (g.shape[1], 84), (250, 248, 244)); ImageDraw.Draw(top).text((20, 16), '52. House of Commons: old head beside the new person', font=ft(44), fill=(50, 46, 44))
    Image.fromarray(np.vstack([np.array(top), g])).save(sys.argv[1], quality=90)
