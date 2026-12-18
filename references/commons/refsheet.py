import sys, json
from PIL import Image, ImageDraw, ImageFont
spec = json.load(open(sys.argv[1])); out = sys.argv[2]; title = sys.argv[3]
src = "/home/user/Animation-/references/commons/stills/"
W, H, cap, cols = 640, 360, 74, 3
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 19)
T = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
rows = (len(spec) + cols - 1) // cols
sheet = Image.new("RGB", (W * cols, 70 + rows * (H + cap)), "white"); d = ImageDraw.Draw(sheet)
d.text((20, 16), title, font=T, fill="black")
for i, (fn, head, line) in enumerate(spec):
    x, y = (i % cols) * W, 70 + (i // cols) * (H + cap)
    sheet.paste(Image.open(src + fn).convert("RGB").resize((W - 8, H)), (x + 4, y))
    d.text((x + 8, y + H + 6), head, font=F, fill="black")
    d.text((x + 8, y + H + 36), line, font=f, fill=(60, 60, 60))
sheet.save(out, quality=86); print(out, sheet.size)
