"""Sam's numbered sheet (places and props job): python3 notes/learn/places-props/sheet.py OUT.jpg   (pictures from rooms.py, street_people.py and the template, in /tmp/pp)"""
import sys
from PIL import Image, ImageDraw, ImageFont
B = '/home/user/Animation-/source/fonts/'
import glob
f = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
R = lambda v: f'/tmp/pp/room_{v}.png'
ROWS = [
    [('1', 'BEFORE: how a film began', '/tmp/pp/tb/t1.6.jpg'), ('1', 'NOW: the office', '/tmp/pp/ta/t1.6.jpg'), ('2', 'BEFORE: made for one film', '/tmp/pp/gta3.png'), ('2', 'NOW: the street', '/tmp/pp/sp_0.png')],
    [('3', 'NEW: the high street', R('high-street')), ('3', 'the same, looking across', '/tmp/pp/sp_2.png'), ('4', 'NEW: the grand office', R('grand-office')), ('4', 'the same, from the desk', R('grand-office-side'))],
    [('5', 'NEW: the living room', R('living-room')), ('5', 'the same, turned', R('living-room-corner')), ('6', 'NEW: the meeting room', R('meeting-room')), ('7', 'NEW: the waiting room', R('waiting-room'))]]
W, H, G, T = 560, 996, 18, 66
S = Image.new('RGB', (4 * W + 5 * G, len(ROWS) * (H + T + G) + G), (250, 248, 242))
d = ImageDraw.Draw(S)
for j, row in enumerate(ROWS):
    for i, (n, word, p) in enumerate(row):
        x, y = G + i * (W + G), G + j * (H + T + G)
        d.ellipse((x, y + 4, x + 54, y + 58), fill=(176, 52, 46))
        d.text((x + 27, y + 31), n, font=f(34), fill='white', anchor='mm')
        d.text((x + 66, y + 31), word, font=f(28), fill=(30, 28, 32), anchor='lm')
        S.paste(Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS), (x, y + T))
S.save(sys.argv[1], quality=92)
print(S.size)
