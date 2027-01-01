"""The video for Sam: the forehead to forehead pose he passed (from the old clip), then the eye to eye one, grey man above, characters below. python3 video.py OLD.mp4 FRAMES_DIR OUT.mp4"""
import os, subprocess, sys, tempfile      # noqa: E401
from PIL import Image, ImageDraw, ImageFont
old, src, out = sys.argv[1:]; tmp = tempfile.mkdtemp(); n = 0
font = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf', 58)
def put(im, words, times=1):      # noqa: E302
    global n
    D = ImageDraw.Draw(im); D.rectangle((0, 0, 1080, 106), fill=(236, 235, 230)); D.text((42, 26), words, fill=(25, 25, 25), font=font)
    for _ in range(times):
        im.save(f'{tmp}/{n:04d}.png'); n += 1
subprocess.run(['ffmpeg', '-v', 'error', '-i', old, '-vf', 'fps=12', f'{tmp}/o%04d.png'], check=True)
O = sorted(f for f in os.listdir(tmp) if f[0] == 'o')
for f in O[:36]:
    put(Image.open(f'{tmp}/{f}').convert('RGB'), 'Before: forehead to forehead')
N = sorted(os.listdir(f'{src}/grey'))
for i, f in enumerate(N):
    im = Image.new('RGB', (1080, 1920), (236, 235, 230))
    for w, y in (('grey', 110), ('art', 1010)):
        im.paste(Image.open(f'{src}/{w}/{f}'), (40, y))
    put(im, 'New: eye to eye', 12 if i == len(N) - 1 else 1)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '12', '-i', f'{tmp}/%04d.png', '-r', '24', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True)
print(n / 12, 's', out)
