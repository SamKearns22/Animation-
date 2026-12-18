#!/usr/bin/env python3
"""Dumbsday: the heroes' head sheet (likeness chat 2, 18 Dec; Sam: "characters, not actors").

Each hero's row: the character as seen in this scene (references/dumbsday/character-NAME-still01.jpg), then the
face tool's three heads A, B and C drawn exactly as the film will draw them (people.py from the people file's own
lines: the character's hair piece and colour, beard, skin, eyes and headgear), then a three-quarter turn of A.
Sam picks A, B or C per hero.

    python3 source/dumbsday_heads.py sheet OUT.jpg [WHO ...]     (WHO: people-file names; default all ten)
        the faces come from facepick's folder notes/faces-work/dumbsday (before Sam picks)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
SRC = os.path.join(ROOT, 'notes', 'faces-work', 'dumbsday')
REF = os.path.join(ROOT, 'references', 'dumbsday', 'character-{}-poster.jpg')
ORDER = ('steve', 'thor', 'cyclops', 'reed', 'samwilson', 'gambit', 'shangchi', 'mystique', 'nightcrawler', 'beast')
SHOWN = {'steve': 'Steve Rogers', 'thor': 'Thor', 'cyclops': 'Cyclops', 'reed': 'Reed Richards',
         'samwilson': 'Sam Wilson', 'gambit': 'Gambit', 'shangchi': 'Shang-Chi', 'mystique': 'Mystique',
         'nightcrawler': 'Nightcrawler', 'beast': 'Beast'}


NOT_YET = {'beast': 'Not drawn yet: his whole head is blue fur (big brow, mane, fangs).\n'
                   'No tool draws fur yet: it needs practising first.\n'
                   'His face measures are ready underneath.'}


def cast(variant, who=ORDER):
    """The people file's heroes with facepick's head `variant` (before Sam picks)."""
    import people
    d = people.parse(open(os.path.join(ROOT, 'story', 'dumbsday-people.txt')).read())
    out = {}
    for n in who:
        if n in NOT_YET:
            continue
        e = dict(d[n])
        e['house_kw'] = dict(e.get('house_kw', {}), src=SRC, variant=variant)
        e['outfit'], e['jacket'] = 'jumper', (40, 44, 56)
        out[n] = people.person(e)
    return out


def tile(sp, yaw=0.0, T=360):
    """Head and shoulders as the film draws them."""
    from PIL import Image
    import people_parts as PP
    B, V = PP.B, PP.V
    B.SS = 1
    im = Image.new('RGBA', (1080, 1920), (255, 255, 255, 255))
    V.person(im, B.Cam(1.0, 540, 960), 540, 900, 1.6, dict(sp), 0.0, yaw)
    import house_look                                # rule S7: the paper look on the whole frame, then the crop
    im = house_look.for_sam(im.convert('RGB'))
    return im.crop((170, 260, 910, 1000)).convert('RGB').resize((T, T))


def sheet(out, who=ORDER, T=360):
    from PIL import Image, ImageDraw, ImageFont
    import people
    from satire_style import install_circle_hands
    import people_parts as PP
    install_circle_hands(PP.B)
    font = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), 30)
    small = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans.ttf'), 22)
    casts = {v: cast(v, who) for v in 'ABC'}
    for c in casts.values():
        people.install(c)
    cols = 5
    W, RH = 20 + cols * (T + 14), T + 54
    img = Image.new('RGB', (W, 70 + len(who) * RH), (236, 232, 226))
    d = ImageDraw.Draw(img)
    d.text((20, 18), 'Dumbsday heroes: the character in the scene, then heads A, B, C, then A turned',
           font=font, fill=(30, 30, 30))
    for i, n in enumerate(who):
        y = 70 + i * RH
        d.text((20, y), SHOWN[n], font=font, fill=(30, 30, 30))
        ref = Image.open(REF.format(n)).convert('RGB')
        k = min(T / ref.width, T / ref.height)
        ref = ref.resize((int(ref.width * k), int(ref.height * k)))
        img.paste(ref, (20 + (T - ref.width) // 2, y + 40 + (T - ref.height) // 2))
        if n in NOT_YET:                              # no tool can draw this head yet: said, not faked
            d.multiline_text((20 + T + 14 + 10, y + 60), NOT_YET[n], font=font, fill=(150, 40, 20), spacing=10)
            continue
        for j, v in enumerate('ABC'):
            people.install(casts[v])
            img.paste(tile(casts[v][n], 0.0, T), (20 + (j + 1) * (T + 14), y + 40))
            d.text((20 + (j + 1) * (T + 14) + 8, y + 44), v, font=font, fill=(30, 30, 30))
        people.install(casts['A'])
        img.paste(tile(casts['A'][n], 45.0, T), (20 + 4 * (T + 14), y + 40))
        d.text((20 + 4 * (T + 14) + 8, y + 44), 'A turned', font=small, fill=(30, 30, 30))
    img.save(out, quality=88)
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['sheet']:
        print(sheet(a[1], tuple(a[2:]) or ORDER))
    else:
        print(__doc__)
