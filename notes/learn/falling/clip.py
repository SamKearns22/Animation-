"""The clip for Sam: one slip made two ways, then a trip by weight on two builds. python3 clip.py OUT.mp4|OUT.jpg"""
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import falltest as FT
import try2, try3
from falltest import AC, B, FL

W, H = 1080, 1080
FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)


def parts():
    r = try2.one(try2.V[1])
    m = try2.m
    return [('1  A real recorded slip', 'm_average', list(m[:]) if not isinstance(m, list) else m, .45), ('2  The same slip, worked out by weight', r[1], r[2], .45),
            ('3  A trip by weight (nobody recorded it)', *try3.trip('m_average')[1:], .5), ('3  The same trip, a heavier man', *try3.trip('m_heavy')[1:], .5)]


def draw(a):
    label, g, cx, TALL = a
    k = H / TALL
    s = FL.Sheet((W, H), (cx, TALL / 2 - .42), k, bg=(222, 214, 200))
    s.shape(s.poly([(cx - 5, 0), (cx + 5, 0), (cx + 5, -1), (cx - 5, -1)]), (188, 178, 162))
    FL.shadow(s, g)
    FL.person(s, g)
    im = B.paper(Image.fromarray(np.asarray(s.done())))
    ImageDraw.Draw(im).text((36, 34), label, font=FONT, fill=(60, 54, 50))
    return np.asarray(im.convert('RGB'))


if __name__ == '__main__':
    out, jobs = sys.argv[1], []
    for label, who, F, t0 in parts():
        G = AC.drawn(who, AC.face(F, 'right'), 'right')
        xs = []
        for g in G[int(t0 * 24):int(3.0 * 24)]:
            hd = g['J']['at'](B.SHY)
            hd = hd + (hd - g['J']['P']) * .62                               # the top of the head, roughly
            xs += [hd[0]] + [np.asarray(p)[0] for n, p in g['J'].items() if n[:2] in ('an', 'wr', 'ba', 'P', 'he') and np.size(p) in (2, 3)]
        cx, tall = (min(xs) + max(xs)) / 2, max(3.05, max(xs) - min(xs) + .5)
        I = list(range(int(t0 * 24), min(len(G), int(3.0 * 24)), 2))
        I = [I[0]] * 4 + I + [I[-1]] * 14
        jobs += [(label, G[i], cx, tall) for i in I]
    print(len(jobs), 'drawings', flush=True)
    if out.endswith('.jpg'):
        jobs = [jobs[int(i)] for i in np.linspace(0, len(jobs) - 1, 28)]
    q = None if out.endswith('.jpg') else subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '12', '-i', '-', '-r', '24', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    P = []
    with ProcessPoolExecutor(4) as ex:
        for i, x in enumerate(ex.map(draw, jobs, chunksize=4)):
            if q:
                q.stdin.write(x.tobytes())
            else:
                P.append(np.asarray(Image.fromarray(x).resize((270, 270))))
            if i % (len(jobs) // 4) == len(jobs) // 4 - 1:
                print('PROGRESS', round(100 * (i + 1) / len(jobs)), '%', flush=True)
    if q:
        q.stdin.close()
        q.wait()
    else:
        Image.fromarray(np.vstack([np.hstack(P[r:r + 7]) for r in range(0, 28, 7)])).save(out, quality=88)
