#!/usr/bin/env python3
"""MAP  before_after: what a mend changed, for a phone (1 Jan): before and after side by side, whole picture and close up, the same moments in step, the film's own sound under it.
    python3 source/before_after.py LIST.py OUT.mp4      LIST.py defines SOUND (a film with the sound) and ROWS: [dict(title, was=(file, its start), now=(file, its start), at=(from, to) on that clock, film=second of SOUND at `from`, crop=(x0,y0,x1,y1) of 1080 x 1920, slow=True: again at half speed, silent)]
    python3 source/before_after.py --grey LIST.py OUT.mp4      GREY: [(title, folder of the grey man's pictures, folder of the character's, how many of them)] (source/greyman.py), one above the other, once at speed and once at half
Both sides are brought to the SMALLER one's size first, so that the older full-size clip does not look sharper than the new small one."""
import glob
import os
import runpy
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont

FPS = 12
FONT = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
INK, PAPER, RED, GREEN = (34, 32, 30), (244, 241, 234), (178, 52, 44), (38, 122, 70)


def frames(f, a, n):
    """n pictures of f from second a, 540 x 960."""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', f'fps={FPS},trim=start_frame={round(a * FPS)}:end_frame={round(a * FPS) + n},setpts=PTS-STARTPTS,scale=540:960:flags=area', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    A = np.frombuffer(raw, np.uint8).reshape(-1, 960, 540, 3)
    if len(A) < n:
        print(f'CANNOT: {f} has only {len(A)} of the {n} pictures asked for from {a} s')
    return [Image.fromarray(q) for q in A]


def words(d, y, text, size, fill=INK, x=540):
    f = ImageFont.truetype(FONT, size)
    while f.getlength(text) > (1040 if x == 540 else 520):
        size -= 1
        f = ImageFont.truetype(FONT, size)
    d.text((x, y), text, font=f, fill=fill, anchor='mm')


def side(r, a, b, slow):
    P = Image.new('RGB', (1080, 1920), PAPER)
    d = ImageDraw.Draw(P)
    words(d, 62, r['title'], 46)
    if slow:
        words(d, 116, 'again, half speed', 28, (120, 114, 106))
    for i, (im, name, col) in enumerate(((a, 'BEFORE', RED), (b, 'AFTER', GREEN))):
        x = i * 540
        P.paste(im.resize((530, 942), Image.LANCZOS), (x + 5, 200))
        words(d, 168, name, 38, col, x + 270)
        c = tuple(v / 2 for v in r['crop'])
        h = round(530 * (c[3] - c[1]) / (c[2] - c[0]))
        P.paste(im.crop(tuple(round(v) for v in c)).resize((530, h), Image.LANCZOS).crop((0, 0, 530, min(h, 700))), (x + 5, 1160))
    return P


def cut(im, box):
    """im's part in the box; past its edge, its own edge goes on (never black)."""
    x0, y0, x1, y1 = box
    a = np.asarray(im)
    return Image.fromarray(a[np.clip(np.arange(y0, y1), 0, im.height - 1)][:, np.clip(np.arange(x0, x1), 0, im.width - 1)])


def close(files):
    """The one box (9 by 8) that holds everybody in all of these, by their ink: small in the film's own picture, they are seen close here."""
    X0, Y0, X1, Y1 = 9999, 9999, 0, 0
    for f in files:
        im = Image.open(f).convert('RGB')
        y, x = np.nonzero(np.asarray(im).min(-1) < 105)
        X0, Y0, X1, Y1 = min(X0, x.min()), min(Y0, y.min()), max(X1, x.max()), max(Y1, y.max())
    h = max(Y1 - Y0 + 50, (X1 - X0 + 50) * 8 / 9)
    cx, cy = (X0 + X1) / 2, (Y0 + Y1) / 2
    return tuple(round(v) for v in (cx - h * 9 / 16, cy - h / 2, cx + h * 9 / 16, cy + h / 2))


def write(pics, sound, out):
    """pics: [(picture, how many twelfths)]; sound: [(file or None, from, seconds)]."""
    with tempfile.TemporaryDirectory() as T:
        n = 0
        for im, k in pics:
            for _ in range(k):
                im.save(f'{T}/{n:05d}.jpg', quality=95)
                n += 1
        ins, fl = [], []
        for i, (f, a, s) in enumerate(sound):
            ins += ['-ss', f'{a:.4f}', '-t', f'{s:.4f}', '-i', f] if f else ['-f', 'lavfi', '-t', f'{s:.4f}', '-i', 'anullsrc=r=48000:cl=stereo']
            fl.append(f'[{i + 1}:a]aresample=48000,aformat=channel_layouts=stereo,' + (f'afade=t=in:d=0.05,afade=t=out:st={max(0, s - .12):.3f}:d=0.12,' if f else '') + f'apad,atrim=0:{s:.4f}[a{i}]')
        fl.append(''.join(f'[a{i}]' for i in range(len(sound))) + f'concat=n={len(sound)}:v=0:a=1[a]')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', str(FPS), '-i', f'{T}/%05d.jpg', *ins, '-filter_complex', ';'.join(fl), '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '24',
                        '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], check=True)
        print(out, f'{n / FPS:.1f} s')


def main():
    a = [q for q in sys.argv[1:] if q != '--grey']
    L = runpy.run_path(a[0])
    pics, sound = [], []
    if '--grey' in sys.argv:
        for title, g, c, many in L['GREY']:
            G, C = (sorted(glob.glob(os.path.join(q, '*.png')))[:many] for q in (g, c))
            if len(G) != len(C) or not G:
                sys.exit(f'{title}: {len(G)} grey pictures and {len(C)} of the character')
            box = close([*G, *C])
            G, C = ([cut(Image.open(f).convert('RGB'), box).resize((990, 880), Image.LANCZOS) for f in q] for q in (G, C))
            for k in (1, 2):
                for p, q in zip(G, C):
                    P = Image.new('RGB', (1080, 1920), PAPER)
                    d = ImageDraw.Draw(P)
                    words(d, 60, title, 46)
                    if k == 2:
                        words(d, 112, 'again, half speed', 28, (120, 114, 106))
                    for i, f in enumerate((p, q)):
                        P.paste(f, (45, 145 + i * 888))
                    pics.append((P, k))
                pics[-1] = (pics[-1][0], 6)
        sound = [(None, 0, sum(k for _, k in pics) / FPS)]
    else:
        for r in L['ROWS']:
            t0, t1 = r['at']
            n = round((t1 - t0) * FPS)
            A, B = (frames(f, t0 - s, n) for f, s in (r['was'], r['now']))
            for slow in (0, 1)[:2 if r.get('slow') else 1]:
                Q = [(side(r, p, q, slow), 1 + slow) for p, q in zip(A, B)]
                Q[-1] = (Q[-1][0], Q[-1][1] + 3)
                pics += Q
                s = sum(k for _, k in Q) / FPS
                sound.append((None if slow else L['SOUND'], r['film'], s))
    write(pics, sound, a[1])


if __name__ == '__main__':
    main()
