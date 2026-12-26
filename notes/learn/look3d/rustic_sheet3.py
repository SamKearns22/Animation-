"""The King's eyes for Sam: today | version 2 (too closed) | now. Needs K_2.png from rustic.py, king_new.png and king_today.png (rustic_move.py with LOOK=1 and 0, at 3.75 s)."""
from PIL import Image, ImageDraw, ImageFont
W, H, b_ = 640, 700, 76; box = (150, 260, 930, 1113)
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
C = [('Today', 'king_today.png'), ('Version 2: too closed', 'K_2.png'), ('Now', 'king_new.png')]
S = Image.new('RGB', (3 * W + 20, H + b_), (250, 243, 232)); d = ImageDraw.Draw(S)
for i, (t, f) in enumerate(C):
    d.text((i * (W + 10) + 16, 14), t, font=F, fill=(24, 20, 22)); S.paste(Image.open('/tmp/rustic/' + f).convert('RGB').crop(box).resize((W, H), Image.LANCZOS), (i * (W + 10), b_))
S.save('/tmp/rustic/rustic-king-eyes.jpg', quality=93); print(S.size)
