#!/usr/bin/env python3
"""MAP  The House of Commons front bench: the cast sheet (build chat 5, 19 Dec; build order step 5).

Each person's row: four of their photos (the 17 Dec Parliament TV still first where there is one), then the face
tool's ONE head (its own choice; Sam, 19 Dec: never three to pick from) drawn exactly as the film will draw it
(people.py from story/commons-people.txt: the solid long cuts, hair colour, clothes of 17 Dec), then turned. Burnham and Badenoch are Sam's
finished heads from earlier films (their picks in references/faces/NAME/pick): one head, front and turned.
Before Sam passes them, the new faces come from facepick's folder notes/faces-work/commons (PICKS: this chat's pick
per person, drawn first and marked).

    python3 source/commons_cast.py sheet OUT.jpg [WHO ...]
    python3 source/commons_cast.py file WHO        copy the chosen head into references/faces/NAME/pick
"""
import glob
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
SRC = os.path.join(ROOT, 'notes', 'faces-work', 'commons')
PEOPLE = os.path.join(ROOT, 'story', 'commons-people.txt')
ORDER = ('burnham', 'healey', 'haigh', 'rayner', 'mahmood', 'powell', 'badenoch', 'burghart', 'trott', 'speaker')
FACE = {'speaker': 'hoyle'}                      # people-file name -> references/faces folder
SHOWN = {'burnham': 'Andy Burnham', 'healey': 'John Healey', 'haigh': 'Louise Haigh', 'rayner': 'Angela Rayner',
         'mahmood': 'Shabana Mahmood', 'powell': 'Lucy Powell', 'badenoch': 'Kemi Badenoch',
         'burghart': 'Alex Burghart', 'trott': 'Laura Trott', 'speaker': 'Sir Lindsay Hoyle (Speaker)'}
FINISHED = ('burnham', 'badenoch')               # Sam's heads from earlier films: drawn from their picks, unchanged
PICKS = dict(healey='B', haigh='B', rayner='A', mahmood='B', powell='A', burghart='A', trott='A', speaker='A')   # the picks (likeness score, first in every line-up; filed in pick/; Powell A not C: chat 6, C read as a man)


def face(n):
    return FACE.get(n, n)


def cast(variant, who=ORDER):
    """The people file's front bench with facepick's head `variant` (the finished two from their picks)."""
    import people
    d = people.parse(open(PEOPLE).read())
    out = {}
    for n in who:
        e = dict(d[n])
        e['name'] = n
        filed = os.path.isdir(os.path.join(ROOT, 'references', 'faces', face(n), 'pick'))
        if n not in FINISHED and not (filed and variant == PICKS.get(n)):   # the pick as filed (its measured brows);
            e['house_kw'] = dict(e.get('house_kw', {}), src=SRC, variant=variant)   # the other two from the tool's folder
        out[n] = people.person(e)
        if TURNED_HAIR.get(n) and out[n].get('kit_house'):
            out[n]['kit_house'] = dict(out[n]['kit_house'], **TURNED_HAIR[n])
    return out


TURNED_HAIR = {'burnham': dict(top_nape=0.0, top_band=0.05)}
#  Sam's note 20 (20 Dec, build chat 15), with his photos (references/commons/pm-at-box-sam): turned, the PM's dark
#  top ran down the back to the nape over the grey sides in one hard line (a helmet). His back and sides are short and
#  grey, the darker hair on top: the dark top stops at the crown (top_nape), shading into the grey through a band
#  (top_band). Only the turned drawing changes (his front is Sam's finished head); only this film's cast.


def tile(sp, yaw=0.0, T=360):
    """Head and shoulders as the film draws them, with the paper look (rule S7)."""
    from PIL import Image
    import people_parts as PP
    import house_look
    B, V = PP.B, PP.V
    B.SS = 1
    im = Image.new('RGBA', (1080, 1920), (255, 255, 255, 255))
    V.person(im, B.Cam(1.0, 540, 960), 540, 900, 1.6, dict(sp), 0.0, yaw)
    im = house_look.for_sam(im.convert('RGB'))
    return im.crop((150, 240, 930, 1020)).convert('RGB').resize((T, T))


def photos(n):
    fs = sorted(glob.glob(os.path.join(ROOT, 'references', 'faces', face(n), '*.jpg')))
    tv = [f for f in fs if 'parliamenttv' in f]
    rest = [f for f in fs if f not in tv]
    return (tv + rest)[:4]


def sheet(out, who=ORDER, T=360):
    from PIL import Image, ImageDraw, ImageFont
    import people
    from satire_style import install_circle_hands
    import people_parts as PP
    install_circle_hands(PP.B)
    font = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), 30)
    small = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans.ttf'), 24)
    casts = {v: cast(v, who) for v in set(PICKS.values()) | {'A'}}   # one head each (Sam, 19 Dec): never A/B/C to pick from
    cols = 3
    W, RH = 20 + cols * (T + 14), T + 54
    img = Image.new('RGB', (W, 80 + len(who) * RH), (236, 232, 226))
    d = ImageDraw.Draw(img)
    d.text((20, 20), 'Front bench, 17 Dec: photos, the head, turned',
           font=font, fill=(30, 30, 30))
    for i, n in enumerate(who):
        y = 80 + i * RH
        pick = 'A' if n in FINISHED else PICKS.get(n, 'A')
        d.text((20, y), SHOWN[n] + (": Sam's finished head" if n in FINISHED else ''), font=font, fill=(30, 30, 30))
        h = T // 2 - 2
        for q, rp in enumerate(photos(n)):
            ref = Image.open(rp).convert('RGB')
            m = min(ref.size)
            ref = ref.crop(((ref.width - m) // 2, 0, (ref.width - m) // 2 + m, m)).resize((h, h))
            img.paste(ref, (20 + (q % 2) * (h + 4), y + 40 + (q // 2) * (h + 4)))
        people.install(casts[pick])
        img.paste(tile(casts[pick][n], 0.0, T), (20 + (T + 14), y + 40))
        x = 20 + 2 * (T + 14)
        img.paste(tile(casts[pick][n], 45.0, T), (x, y + 40))
        d.text((x + 8, y + 44), 'turned', font=small, fill=(30, 30, 30))
    img.save(out, quality=88)
    return out


def file_pick(n, v):
    """The face tool's chosen head into references/faces/NAME/pick, 'picked' set."""
    f = face(n)
    dst = os.path.join(ROOT, 'references', 'faces', f, 'pick')
    os.makedirs(dst, exist_ok=True)
    pj = json.load(open(os.path.join(SRC, f'{f}-pick.json')))
    pj['picked'], pj['picked_by'] = v, 'the face tool; Sam passed it on the cast sheet'
    json.dump(pj, open(os.path.join(dst, f'{f}-pick.json'), 'w'), indent=1)
    shutil.copy(os.path.join(SRC, f'{f}-{v}.png'), os.path.join(dst, f'{f}-{v}.png'))
    return dst


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['sheet']:
        print(sheet(a[1], tuple(a[2:]) or ORDER))
    elif a[:1] == ['file']:
        print(file_pick(a[1], a[2]))
    else:
        print(__doc__)
