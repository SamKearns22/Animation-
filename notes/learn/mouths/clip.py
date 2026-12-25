#!/usr/bin/env python3
"""The clip for Sam from the bench's drawings: Milburn, then the King in each way saying the same words, then shots 1 and 2 in all of them at once.   python3 notes/learn/mouths/clip.py /tmp/m OUT.mp4
Today's shots 1 and 2 are the animatic Sam saw (its drawings in DIR/film, 12 a second; its line 1 is 8.35 s earlier than the bench's)."""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')); sys.path.insert(0, os.path.join(ROOT, 'source'))
import body as OLD
D, OUT = sys.argv[1:3]; W, H = 1080, 1920
WAYS = [('slide', 'TODAY', 'stretches and slides'), ('fitted+act', '1', 'cut-outs, upgraded, with acting'), ('cut+act', '2', 'original cut-outs, with acting'), ('before', '3', 'original cut-outs, as Milburn')]
f = lambda n: ImageFont.truetype(OLD.SANS, n)
A0, A1, FILM = .75, 3.65, 19.57 - .2                                   # the words in the bench; the same second in Milburn is FILM later
os.makedirs(f'{D}/mil', exist_ok=True); os.makedirs(f'{D}/out', exist_ok=True)
for q in os.listdir(f'{D}/out'):
    os.remove(f'{D}/out/{q}')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(A0 + FILM), '-i', f'{ROOT}/animations/milburn-vertical.mp4', '-t', str(A1 - A0), '-vf', 'fps=12', f'{D}/mil/%04d.png'], check=True)


def tag(im, big, small, x=40, y=60, k=1.):
    d = ImageDraw.Draw(im); a, b = f(int(76 * k)), f(int(38 * k)); w = max(d.textlength(big, a), d.textlength(small, b)) + 48 * k
    d.rounded_rectangle([x, y, x + w, y + 158 * k], 18 * k, fill=(20, 18, 20)); d.text((x + 24 * k, y + 10 * k), big, font=a, fill=(255, 214, 70)); d.text((x + 24 * k, y + 100 * k), small, font=b, fill=(255, 255, 255))
    return im


n, N = 0, int((A1 - A0) * 12)
def put(im):
    global n
    im.save(f'{D}/out/{n:04d}.png'); n += 1


for i in range(N):
    im = Image.open(f'{D}/mil/{i + 1:04d}.png').convert('RGB').crop((186, 420, 916, 1718)).resize((W, H), Image.LANCZOS); put(tag(im, 'MILBURN', 'how it used to be'))
for way, big, small in WAYS:
    for i in range(N):
        im = Image.open(f'{D}/run-{way}/{int(A0 * 12) + i:04d}.png').crop((70, 190, 470, 901)).resize((W, H), Image.LANCZOS); put(tag(im, big, small))
said = n
for a, b, box in ((8.42, 12.6, (110, 200, 430, 768)), (12.7, 23.2, (90, 200, 450, 839))):
    for i in range(int(np.ceil(a * 12)), int(b * 12)):
        S = Image.new('RGB', (W, H), (20, 18, 20))
        for j, (way, big, small) in enumerate(WAYS):
            im = Image.open(f'{D}/film/{i - 99:04d}.png' if way == 'slide' else f'{D}/run-{way}/{i:04d}.png').crop(box); im = im.resize((536, 956), Image.LANCZOS); S.paste(tag(im, big, small, 14, 14, .56), ((j % 2) * 544, (j // 2) * 964))
        put(S)
g = A1 - A0; snd = f'{D}/say.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(A0 + FILM), '-i', f'{ROOT}/animations/milburn-vertical.mp4', '-t', str(N / 12), '-vn', '-ac', '1', '-ar', '48000', snd], check=True)
lst = f'{D}/l.txt'; open(lst, 'w').write(f"file '{snd}'\n" * 5)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '12', '-i', f'{D}/out/%04d.png', '-f', 'concat', '-safe', '0', '-i', lst, '-af', 'apad', '-t', str(n / 12), '-r', '24', '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-movflags', '+faststart', OUT], check=True)
print(n / 12, 'seconds;', said / 12, 'with the voice')
