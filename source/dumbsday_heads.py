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
ORDER = ('steve', 'thor', 'cyclops', 'reed', 'samwilson', 'gambit', 'shangchi', 'mystique', 'nightcrawler', 'yelena')
SHOWN = {'steve': 'Steve Rogers', 'thor': 'Thor', 'cyclops': 'Cyclops', 'reed': 'Reed Richards',
         'samwilson': 'Sam Wilson', 'gambit': 'Gambit', 'shangchi': 'Shang-Chi', 'mystique': 'Mystique',
         'nightcrawler': 'Nightcrawler', 'beast': 'Beast', 'yelena': 'Yelena Belova'}


NOT_YET = {}
# Likeness chat 4 (18 Dec): A, B and C differ in what the in-film pictures disagree on (character-looks.txt
# "differs:"): each version its own fitted cut (hair3d dd_WHO_a/b/c) on the face tool's matching face.
REDO = ('steve', 'thor', 'reed', 'gambit', 'shangchi', 'mystique', 'nightcrawler', 'beast', 'yelena')
REFS = {'steve': ('steve-07-sam-trailer', 'steve-06-sam-trailer', 'steve-05-wdwnt-conceptart', 'steve-02-comicbookmovie-EWstill'),
        'thor': ('thor-07-sam-trailer', 'thor-08-sam-trailer', 'thor-05-wdwnt-conceptart', 'thor-03-fictionhorizon-promo'),
        'reed': ('reed-05-wdwnt-conceptart', 'reed-03-fictionhorizon-promo', 'reed-04-thedirect-poster', 'reed-02-bleedingcool-trailerstill'),
        'gambit': ('gambit-03-wdwnt-conceptart', 'gambit-04-kotaku-trailerstill', 'gambit-05-thedirect-hexposter', 'gambit-poster'),
        'shangchi': ('shangchi-05-wdwnt-conceptart', 'shangchi-poster', 'shangchi-07-thedirect-trailerframe', 'shangchi-02-bleedingcool-trailerstill'),
        'mystique': ('mystique-02-thedirect-trailerframe', 'mystique-05-wdwnt-conceptart', 'mystique-poster', 'mystique-03-thedirect-trailerframe'),
        'nightcrawler': ('nightcrawler-04-ironstudios-figure-sam', 'nightcrawler-poster', 'nightcrawler-03-wdwnt-conceptart', 'nightcrawler-x2-sam-features-only'),
        'yelena': ('yelena-03-tmdb-thunderbolts', 'yelena-02-tmdb-thunderbolts', 'yelena-05-tmdb-thunderbolts', 'yelena-06-tmdb-thunderbolts'),
        'beast': ('beast-03-thedirect-figure', 'beast-04-thedirect-figure', 'beast-05-wdwnt-conceptart', 'beast-07-kotaku-trailerstill')}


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
        if n in REDO:
            e['house_kw']['cut'] = 'dd_{}_{}'.format(n, variant.lower())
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
    d.text((20, 18), 'Dumbsday heroes: heads A, B, C (A, B, C differ where the pictures differ)',
           font=font, fill=(30, 30, 30))
    for i, n in enumerate(who):
        y = 70 + i * RH
        d.text((20, y), SHOWN[n] + ': the film\'s pictures, then A, B, C, then A turned', font=font, fill=(30, 30, 30))
        refs = [os.path.join(ROOT, 'references', 'dumbsday', 'character-%s.jpg' % r) for r in REFS.get(n, ())]
        if not refs:
            refs = [REF.format(n)]
        h = T // 2 - 2                                # up to four of the film's own pictures, 2 x 2, square crops
        for q, rp in enumerate(refs[:4]):
            ref = Image.open(rp).convert('RGB')
            m = min(ref.size)
            ref = ref.crop(((ref.width - m) // 2, 0, (ref.width - m) // 2 + m, m)).resize((h, h))
            img.paste(ref, (20 + (q % 2) * (h + 4), y + 40 + (q // 2) * (h + 4)))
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
