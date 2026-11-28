"""Close-up sheet of the eight men's heads, front and turned (chat 11, Sam 28 Nov: vary their eyes and brows by person and age):
    python3 notes/patriots5-sets/crew_eyes.py OUT.jpg"""
import sys
sys.path.insert(0, 'source')
from PIL import Image, ImageDraw, ImageFont
import people as PK
import patriots5_cast as PC
PK.install(PK.load('patriots5'))
PC.install()
B, V = PC.PP.B, PC.PP.V
B.SS = 1
OUT = sys.argv[1]
men = [('Patriot',) + PC.patriot('rest')] + [(PC.CREW[i]['name'],) + PC.crew(i) for i in range(7)]
W, H = 330, 300
BAND = 40
sheet = Image.new('RGB', (W * 4, (H + BAND) * 4), (236, 232, 226))
dr = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22)
except Exception:
    font = None
for k, (name, sp, j) in enumerate(men):
    for r, yaw in enumerate((0, 30)):
        im = Image.new('RGBA', (1080, 1920), (236, 232, 226, 255))
        cam = B.Cam(1.0, 540, 960)
        s = 1.7
        V.person(im, cam, 540, 900, s, dict(sp, full=True, pose='custom'), 0.0, yaw, j)
        tile = im.convert('RGB').crop((540 - 230, 900 - 470, 540 + 230, 900 - 50)).resize((W, H - 10))
        col, row = k % 4, (k // 4) * 2 + r
        sheet.paste(tile, (col * W, row * (H + BAND) + BAND))
        if r in (0, 1):
            age = PC.FACES.get(name, {}).get('age', '') if k else 'approved'
            dr.text((col * W + 10, row * (H + BAND) + 8), (f'{name}, {age}' if k else 'Patriot') + ('' if r == 0 else ', turned'), fill=(20, 20, 20), font=font)
sheet.save(OUT, quality=90)
print(OUT)
