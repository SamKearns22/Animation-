"""Dumbsday costume sheet (costumes chat 1): each hero front and turned, true heights. usage: PAPER=1 python3 source/dumbsday_v2_costume_sheet.py OUT [who,who|all] [tile px]. Yelena is drawn body-only until her head pick lands."""
import os, sys
sys.path.insert(0, '/home/user/Animation-/source')
import people as P
import people_parts as PP
from PIL import Image, ImageDraw, ImageFont
B, V = PP.B, PP.V
from satire_style import install_circle_hands
install_circle_hands(B)
out = sys.argv[1]
only = sys.argv[2].split(',') if len(sys.argv) > 2 and sys.argv[2] != 'all' else None
tw = int(sys.argv[3]) if len(sys.argv) > 3 else 260
yaws = tuple(int(y) for y in (sys.argv[4].split(',') if len(sys.argv) > 4 else (0, 45)))
import os as _o
if not _o.path.exists('/home/user/Animation-/references/faces/pugh/pick/pugh-pick.json'):   # Yelena's head not landed
    txt = open(P.people_file('dumbsday')).read()
    i = txt.find('head: house pugh')
    j = txt.find('\n', txt.find('house:', i))
    txt = txt[:i] + 'head: house romijn, hair back, look detail\nhouse: cut dd_mystique_b' + txt[j:]   # a body only:
    tmp = os.path.join(__import__('tempfile').gettempdir(), 'dd-people.txt')                                 # head blanked
    open(tmp, 'w').write(txt)
    HEADLESS = {'yelena'}
    P.people_file = lambda f: tmp
HEADLESS = globals().get('HEADLESS', set())
cast = P.load('dumbsday')
if only:
    cast = {k: v for k, v in cast.items() if k in only}
cast = P.install(cast)
B.SS = 1
th = int(tw * 1.75)
font = ImageFont.truetype('/home/user/Animation-/source/fonts/DejaVuSans-Bold.ttf', 18)
n = len(cast) * len(yaws)
per = int(os.environ.get('PER', '10'))
rows = (n + per - 1) // per
img = Image.new('RGB', (min(n, per) * tw, rows * (th + 30)), (226, 222, 214))
d = ImageDraw.Draw(img)
cam = B.Cam(1.0, 540, 960)
x = 0
k = 0
for w, sp in cast.items():
    s = 0.5 * sp['height'] / 1.75
    for yaw in yaws:
        tile = Image.new('RGBA', (1080, 1920), (226, 222, 214, 255))
        if 'thor' in sp.get('kit_extras', ()):
            import cloth as CL, people_heroes as PH
            CAPE = globals().get('CAPE') or PH.thor_cape(sp)
            globals()['CAPE'] = CAPE
            CL.person(tile, cam, 540, 840 - 928 * s, s, dict(sp), 0.0, yaw, V.standing(sp), CAPE)
        else:
            V.person(tile, cam, 540, 840 - 928 * s, s, dict(sp), 0.0, yaw)
        if w in HEADLESS:
            ImageDraw.Draw(tile).rectangle([0, 0, 1080, int(840 - 928 * s - 4)], fill=(226, 222, 214, 255))
            ImageDraw.Draw(tile).text((330, int(840 - 928 * s - 120)), '(head: being built)', font=ImageFont.truetype('/home/user/Animation-/source/fonts/DejaVuSans-Bold.ttf', 40), fill=(90, 90, 90))
        if os.environ.get('PAPER'):
            import house_look as HL
            tile = HL.for_sam(tile.convert('RGB')).convert('RGBA')
        tile = tile.crop((240, 40, 840, 1090)).convert('RGB')
        tile = tile.resize((tw, int(tile.height * tw / tile.width)))
        x, y = (k % per) * tw, (k // per) * (th + 30)
        img.paste(tile, (x, y + 30))
        d.text((x + 4, y + 4), f"{sp['name'].split(' (')[0]}" + (" front" if yaw == 0 else " turned"), font=font, fill=(30, 30, 30))
        k += 1
img.save(out, quality=88)
print(out, img.size)
