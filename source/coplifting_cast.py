#!/usr/bin/env python3
"""MAP  Coplifting's cast picture (chat 3, 7 Dec; rule 89): the five people in costume from the people file
(story/coplifting-people.txt; clothes in source/people_work.py), the robber carrying his bag for life.

  pose(sp, bag) ..... the standing pose; bag: 0..1 (the robber's bag for life in his near hand), None: no bag
  draw(img, cam, x, y, s, sp, yaw, bag) .. one figure
  lineup(OUT) ....... the cast picture for Sam: row 1 all five front on at their true heights (the bag full);
                      row 2 the same turned three-quarter; row 3 side-on as camera B sees them (the officers
                      side by side, the robber side-on with the bag); row 4 their heads, front on, larger.
                      The house paper look on the whole picture (rule S7). Also writes the clean picture (OUT
                      with -clean) for the checks and the critique.

    python3 source/coplifting_cast.py lineup OUT.jpg
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from PIL import Image, ImageDraw, ImageFont   # noqa: E402
import people as P                            # noqa: E402
import people_parts as PP                     # noqa: E402
import people_work as PW                      # noqa: E402

B, V = PP.B, PP.V
ORDER = ('manager', 'employee', 'officer1', 'officer2', 'robber')
LABEL = {'manager': 'Manager', 'employee': 'Employee', 'officer1': 'Officer 1', 'officer2': 'Officer 2',
         'robber': 'Robber'}
PAPER = (232, 228, 222)
# The robber's face in every view (Sam's brief row 9: "constantly scowling and mean looking"; the acting list gives
# him irritated, clear, in every shot): actingset.feeling('irritated', 'clear') on the kit face's keys.
FACE = {'robber': dict(frown=0.11, lid4=0.25, squint=0.35, smile=-1.0)}


def cast():
    from satire_style import install_circle_hands
    install_circle_hands(B)
    c = P.install(dict(P.load('coplifting')))
    B.SS = 1
    return c


def pose(sp, bag=None, side='R', yaw=0):
    j = V.standing(sp)
    if bag is not None:
        j['props'] = list(j.get('props', [])) + [PW.bag_prop(bag, side, face=abs(math.sin(math.radians(yaw))))]
        j['grip'] = set(j.get('grip', set())) | {side}      # the fist over the handles
        j.setdefault('hand', {})[side] = 'fist'
    return j


def draw(img, cam, x, y, s, sp, yaw, bag=None):
    side = 'L' if yaw in (45, 90) else 'R'          # the bag in the hand nearest us (facing right: the left hand)
    V.person(img, cam, x, y, s, dict(sp, **FACE.get(sp['who'], {})), 0.0, yaw, pose(sp, bag, side, yaw))


def lineup(out):
    c = cast()
    font = lambda n: ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), n)   # noqa: E731
    col_w, row_h, head_h = 380, 860, 700
    W = 40 + col_w * len(ORDER)
    img = Image.new('RGB', (W, 3 * row_h + head_h + 120), PAPER)
    d = ImageDraw.Draw(img)
    cam = B.Cam(1.0, 540, 960)
    for r, yaw in enumerate((0, 45, 90)):           # V.person's y is the neck; the soles 928 units below it
        for i, w in enumerate(ORDER):
            sp = c[w]
            s = 0.62 * sp['height'] / 1.75
            tile = Image.new('RGBA', (1080, 1920), PAPER + (255,))
            draw(tile, cam, 540, 1540 - 928 * s, s, sp, yaw, 1.0 if w == 'robber' else None)
            tile = tile.crop((350, 1540 - row_h + 20, 370 + col_w, 1560))
            img.paste(tile.convert('RGB'), (20 + i * col_w, 60 + r * row_h))
    for i, w in enumerate(ORDER):                    # the heads and chests, front on, larger
        sp = c[w]
        tile = Image.new('RGBA', (1080, 1920), PAPER + (255,))
        V.person(tile, cam, 540, 900, 1.4, dict(sp, **FACE.get(w, {})), 0.0, 0, pose(sp))
        tile = tile.crop((350, 900 - 500, 350 + col_w, 900 - 500 + head_h))
        img.paste(tile.convert('RGB'), (20 + i * col_w, 60 + 3 * row_h))
    for i, w in enumerate(ORDER):
        d.text((30 + i * col_w, 18), f"{LABEL[w]} ({c[w]['height']:.2f} m)", font=font(28), fill=(30, 30, 30))
    clean = out.replace('.jpg', '-clean.jpg')
    img.save(clean, quality=90)
    import house_look
    house_look.for_sam(img).convert('RGB').save(out, quality=90)
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['lineup']:
        print(lineup(a[1]))
    else:
        print(__doc__)
