"""The second sheet for Sam (question 2 shown): a row a person, today | version 2 | version 2 and an odder head. Run rustic.py with and without ODD=1 first."""
from PIL import Image, ImageDraw, ImageFont
W, H, g, b_ = 640, 640, 10, 76
P = {'Burnham': (150, 230), 'Rayner': (150, 250), 'K': (150, 250), 'Sid': (150, 230)}; C = [('Today', 0), ('Version 2', 2), ('2 + odder heads', 3)]
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 46)
S = Image.new('RGB', (3 * W + 2 * g, b_ + len(P) * (H + g) - g), (250, 243, 232)); d = ImageDraw.Draw(S)
for i, (t, k) in enumerate(C):
    d.text((i * (W + g) + 18, 12), t, font=F, fill=(24, 20, 22))
    for j, (n, (x, y)) in enumerate(P.items()):
        S.paste(Image.open(f'/tmp/rustic/{n}_{k}.png').convert('RGB').crop((x, y, x + 780, y + 780)).resize((W, H), Image.LANCZOS), (i * (W + g), b_ + j * (H + g)))
S.save('/tmp/rustic/rustic-look-combined.jpg', quality=92); print(S.size)
