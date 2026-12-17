"""R6 check chat: Sam's sheet. What this chat fixed (before / after) and the one thing still open."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from heads import *
F = ImageFont.truetype(FONT, 30)
def pair(film, who, yaw):
    out = []
    for r in ('0', '1'):
        os.environ['R6'] = r
        out.append(head_crop(cast(film)[who], yaw).resize((342, 333)))
    return out
rows = [('Side on: the polo as before (a floating collar the build made, caught here)', pair('coplifting', 'manager', 90)),
        ('Mei side on: the ink hook at her temple gone', pair('huangderful', 'mei', 90)),
        ('From behind at an angle: the neck\'s line runs to the collar', pair('disgraced', 'huw', 135)),
        ('STILL OPEN: balding men from behind, the hair ring reads as a band', pair('huangderful', 'dunmore', 180) + pair('blessed', 'inmate2', 180)[1:])]
W = 342 * 3
sheet = Image.new('RGB', (W, sum(333 + 50 for _ in rows) + 40), PAPER)
d = ImageDraw.Draw(sheet); y = 0
d.text((10, 6), 'left: before    right: now', fill=(80, 80, 80), font=F); y = 40
for lab, ims in rows:
    d.text((10, y + 8), lab, fill=(0, 0, 0), font=ImageFont.truetype(FONT, 24)); y += 50
    for i, im in enumerate(ims): sheet.paste(im, (i * 342, y))
    y += 333
sheet.save(sys.argv[1], quality=88); print(sheet.size)
