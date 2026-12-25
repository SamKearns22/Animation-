"""The clip of every fall for Sam: python3 clip2.py OUT.mp4 | OUT.jpg (a sheet of it)."""
import os, subprocess, sys, wave
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import zoom                                               # noqa: F401 (the cast, and the invented man in glasses)
from zoom import BF, B
AC, FL = BF.AC, BF.FL
W = H = 1080
FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
SHOW = [('m_average', 'slip', 'Slip'), ('w_pear', 'rug_pull', 'Rug pulled away'), ('m_heavy', 'face_plant', 'Flat on the face'), ('m_older', 'fall_back', 'Flat on the back'), ('boy_5', 'trip', 'Trip'),
        ('m_slim', 'shoved', 'Shoved from in front'), ('k_slim', 'shoved_on', 'Shoved from behind'), ('d_hourglass', 'faint', 'Faint'), ('m_heavy', 'off_chair', 'Off a chair'), ('m_average', 'down_steps', 'Down steps'),
        ('specs', 'trip, drops mug, loses glasses and gets up', 'Drops mug, loses glasses, gets up'), ('m_average', 'slip, bounce', 'Slip, with a small bounce')]


def one(n):
    who, text, label = SHOW[n]
    d = BF.fall(text, who)
    G = AC.drawn(who, AC.face(d['F'], 'right'), 'right')
    a = max(0, d['fell'] - 13)
    b = len(G) - 1 if d['up'] else min(len(G) - 1, int((d['down'] + 1.5) * 24))
    X = []
    for g in G[a:b + 1]:
        h = np.asarray(g['J']['at'](B.SHY))[:2]
        h = h + (h - np.asarray(g['J']['P'])[:2]) * .62
        X += [h, g['anL'], g['anR'], g['handL'], g['handR'], g['heelL'], g['ballL'], g['heelR'], g['ballR']]
    X = np.array([np.asarray(x)[:2] for x in X])
    x0, x1, y1 = X[:, 0].min() - .25, X[:, 0].max() + .25, X[:, 1].max() + .45
    tall = max(2.6, x1 - x0, y1 + .5)
    I = [a] * 4 + list(range(a, b + 1, 2)) + ([b] * 6)
    return n, d['hits'], a, I, (x0 + x1) / 2, tall, BF.faults(d, who)


def draw(j):
    n, i, cx, tall = j
    who, text, label = SHOW[n]
    if n not in KEEP:
        d = BF.fall(text, who)
        KEEP.clear()
        KEEP[n] = d, AC.drawn(who, AC.face(d['F'], 'right'), 'right')
    d, G = KEEP[n]
    k = H / tall
    S = FL.Sheet((W, H), (cx, tall / 2 - .42), k, bg=(222, 214, 200))
    S.shape(S.poly([(cx - 6, 0), (cx + 6, 0), (cx + 6, -2), (cx - 6, -2)]), (188, 178, 162))
    if d['behind']:
        d['behind'](S, G[i], i)
    FL.shadow(S, G[i])
    FL.person(S, G[i])
    if d['front']:
        d['front'](S, G[i], i)
    im = B.paper(Image.fromarray(np.asarray(S.done())))
    ImageDraw.Draw(im).text((36, 34), f'{n + 1}  {label}', font=FONT, fill=(60, 54, 50))
    return np.asarray(im.convert('RGB'))


KEEP = {}
if __name__ == '__main__':
    out, sr = sys.argv[1], 48000
    pick = [int(x) - 1 for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(len(SHOW))
    with ProcessPoolExecutor(4) as ex:
        R = list(ex.map(one, pick))
        J, snd, t = [], [], 0.
        for n, hits, a, I, cx, tall, bad in R:
            print(SHOW[n][1], SHOW[n][0], 'FAULT ' + '; '.join(bad) if bad else 'ok', flush=True)
            snd += [(t + 4 / 12 + h - a / 24, g) for h, g in hits]
            J += [(n, i, cx, tall) for i in I]
            t += len(I) / 12
        still = out.endswith('.jpg')
        if still:
            J = [j for n in pick for q in [[x for x in J if x[0] == n]] for j in (q[int(v)] for v in np.linspace(5, len(q) - 1, 9))]
        else:
            x = np.zeros(int((t + .5) * sr))
            for at, g in snd:
                q = BF.thud(g, sr)
                i = int(at * sr)
                x[i:i + len(q)] += q[:len(x) - i]
            x = np.tanh(x * 1.1) * .85
            with wave.open('/tmp/falls.wav', 'w') as w:
                w.setnchannels(1), w.setsampwidth(2), w.setframerate(sr)
                w.writeframes((x * 32000).astype(np.int16).tobytes())
        print(len(J), 'drawings', round(t, 1), 's', flush=True)
        q = None if still else subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '12', '-i', '-', '-i', '/tmp/falls.wav', '-r', '24', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        P, last = [], 0
        for i, im in enumerate(ex.map(draw, J, chunksize=18)):
            if q:
                q.stdin.write(im.tobytes())
            else:
                P.append(np.asarray(Image.fromarray(im).resize((230, 230))))
            if 4 * (i + 1) // len(J) > last:
                last = 4 * (i + 1) // len(J)
                print(f'PROGRESS {25 * last}%', flush=True)
    if q:
        q.stdin.close()
        q.wait()
    else:
        Image.fromarray(np.vstack([np.hstack(P[r:r + 9]) for r in range(0, len(P), 9)])).save(out, quality=88)
