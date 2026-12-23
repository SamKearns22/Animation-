#!/usr/bin/env python3
"""MAP  patriot_christmas_cast: The Patriot Christmas Special's people (chat 2, 23 Dec): story/patriot-christmas-people.txt
through the people kit, plus what its lines cannot say (DRESS: gloves, boots, hat and hood colours), and The Patriot
from patriots5_cast (his approved design). Flat 2D house people, circle hands.

  who(name, **face) .... (sp, joints) ready for views.person: 'patriot' or anyone in the file; face: brow_up, frown, ...
  people() ............. every name, The Patriot first
  sheet OUT [NAMES] .... front, three-quarter, side, three-quarter back, back, at true heights
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import people as P            # noqa: E402
import people_parts as PP     # noqa: E402
from satire_style import install_circle_hands  # noqa: E402

B, V = PP.B, PP.V
FILM = 'patriot-christmas'
DRESS = {
    'santa': dict(glove=(250, 250, 248), shoe_style='santa boot'),
    'elf': dict(shoe_style='elf shoe', stripe=(200, 30, 40)),
    'mum3': dict(hood_fur=(214, 200, 184)),
    'mum2': dict(scarf_c=((150, 34, 52), (232, 214, 186))),
    'dad3': dict(scarf_c=((44, 62, 104), (206, 210, 220))),
    'dad1': dict(hood_fur=(150, 122, 92)),
    'kid1': dict(hat_c=((62, 92, 138), (44, 68, 106))),
    'kid3': dict(hat_c=((232, 142, 170), (190, 100, 130)), hood_fur=(230, 222, 212)),
    'kid4': dict(hat_c=((200, 60, 60), (150, 40, 44))),
    'kid5': dict(hood_fur=(120, 100, 84)),
}
_C = {}


def cast():
    if not _C:
        install_circle_hands(B)
        B.SS = 1
        B.SMOOTH[0] = True                            # lines that keep still (note 32)
        import patriots5_cast as P5                   # hangs The Patriot's own head under the balaclava
        P5.install()
        _C.update(P.install(P.load(FILM)))
        for w, d in DRESS.items():
            _C[w].update(d)
    return _C


def people():
    return ['patriot'] + list(cast())


def who(name, **face):
    cast()
    if name == 'patriot':
        import patriots5_cast as P5
        sp, j = P5.patriot()
        sp['poppy_true'] = True                       # it stays on his left breast whichever way he turns
        sp.update(P.BODY_SPEC)                        # seated legs from the kit's one solid seat (the only route for new films)
    else:
        sp, j = dict(_C[name]), None
        j = V.standing(sp)
    sp.update(face)
    return sp, j


def put(img, cam, name, x, floor, ppm, yaw=0.0, j=None, sp=None, t=0.0, head_yaw=None):
    """Someone standing with their soles at (x, floor), drawn at `ppm` pixels a metre."""
    s0, j0 = who(name)
    sp, j = sp or s0, j or j0
    k = ppm * 0.00152 * sp.get('height', 1.75) / 1.75
    return V.person(img, cam, x, floor - 928 * k, k, sp, t, yaw, j, head_yaw=head_yaw)


def sheet(out, names=None, ppm=250, yaws=(0, 45, 90, 135, 180)):
    from PIL import Image, ImageDraw
    names = names or people()
    cw, ch = int(ppm * 1.0), int(ppm * 2.45)
    S = Image.new('RGB', (cw * len(yaws), ch * len(names)), (232, 228, 220))
    for r, n in enumerate(names):
        for c, y in enumerate(yaws):
            im = B.canvas((232, 228, 220))
            cam = B.Cam(1.0, 540, 960)
            put(im, cam, n, 540, 1500, ppm, y)
            S.paste(im.convert('RGB').crop((540 - cw // 2, 1500 - ch + 40, 540 - cw // 2 + cw, 1540)), (c * cw, r * ch))
        ImageDraw.Draw(S).text((6, r * ch + 6), n, fill=(0, 0, 0))
    S.save(out, quality=92)


if __name__ == '__main__':
    if sys.argv[1:2] == ['sheet']:
        sheet(sys.argv[2], sys.argv[3].split(',') if len(sys.argv) > 3 else None)
