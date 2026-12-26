#!/usr/bin/env python3
"""The four ways side by side, labelled, from bench.py run's drawings:  python3 notes/learn/look3d/join.py DIR OUT.mp4"""
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont
d, out = sys.argv[1:3]; N = 216
font = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)      # noqa: E731
NAMES = ('Now', 'the head bends as it turns'), ('1', 'head moves as one stiff piece'), ('2', '1, and a flatter face'), ('3', '2, and edges cut by hand')
base = Image.new('RGB', (1080, 1920), (250, 246, 236)); g = ImageDraw.Draw(base); at = []
for k, (a, b) in enumerate(NAMES):
    x, y = 540 * (k % 2), 30 + 940 * (k // 2); g.text((x + 18, y + 4), a, (30, 26, 28), font(64)); w = g.textlength(a, font(64)); g.text((x + 34 + w, y + 34), b, (30, 26, 28), font(22 if k else 21)); at.append((x, y + 88))
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '12', '-i', '-', '-r', '24', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
for i in range(N):
    S = base.copy()
    for k, (x, y) in enumerate(at):
        S.paste(Image.open(f'{d}/w{k}/{i:04d}.png').convert('RGB').resize((540, 960), Image.NEAREST).crop((3, 50, 537, 890)), (x + 3, y))
    p.stdin.write(S.tobytes())
p.stdin.close(); p.wait()
