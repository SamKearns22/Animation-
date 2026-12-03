"""The shared acting set's face settings, three strengths each (acting learning job; how-tos in README.md here).
Nothing here is passed yet: Sam passes or fails each on the emotion sheets; passed rows move to the shared kit.
Each row starts from a setting Sam already passed where there is one (disgraced.MOODS), named in its note.

    python3 notes/learn/acting-library/feelings.py OUT_DIR [FEELING ...]     the sheets (close and medium, phone size)
    python3 notes/learn/acting-library/feelings.py OUT_DIR 2                 sheet 2, front and turned (chat 3)

Channels (faces.py; README "The face parts our drawings have"): brow_up (a pair = each brow), frown (+ cross,
- worried), lid4 (top lids down), wide (the stare), squint (lower lids and cheeks up), look (eyes across),
gaze_dy (eyes down +), corners (both mouth corners), smirk (one corner). Never 'smile' (half a dot a unit).
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import facerange as FR      # noqa: E402

FEELINGS = {
    # smug: ONE corner up and tight, heavy lids, brows level or one up, eyes on the other person (README 1).
    # Clear = Huw's 'smug' that Sam passed (Huwbris N10), with the lids lower to read on a phone.
    'smug': [dict(smirk=0.5, lid4=0.3, corners=0.2),
             dict(smirk=0.9, lid4=0.45, corners=0.4, squint=0.2, brow_up=(0.0, 0.03)),
             dict(smirk=1.2, lid4=0.55, corners=0.7, squint=0.35, brow_up=(0.0, 0.05))],
    # proud: an EVEN small smile, eyes open, cheeks a little up; mostly the body (chest out, head back: S3), which
    # this face sheet cannot show. Clear = Huw's 'proud' (passed).
    'proud': [dict(corners=0.5, squint=0.2, brow_up=0.01, lid4=0.12),
              dict(corners=0.9, squint=0.35, brow_up=0.02, lid4=0.15),
              dict(corners=1.4, squint=0.5, brow_up=0.03, lid4=0.15)],
    # bored: heavy lids, flat brows, eyes drifting off, mouth flat or pushed to one side; mostly the body (S8).
    'bored': [dict(lid4=0.45, look=0.35),
              dict(lid4=0.6, look=0.6, corners=-0.4, gaze_dy=1.5),
              dict(lid4=0.64, look=0.85, corners=-0.6, smirk=-0.5)],
    # (bored big had the eyes rolled up under heavy lids: only white showed, an eerie blank stare at phone size
    # (chat 2's own look). An eye roll is a move for a clip (exasperated), never a held still.)
    # sad: inner brow ends up, lids a little down, corners down, eyes down (S1 1+4+15).
    'sad': [dict(frown=-0.03, corners=-0.5, lid4=0.25),
            dict(frown=-0.06, corners=-1.0, lid4=0.38, gaze_dy=3.0),
            dict(frown=-0.08, brow_up=0.015, corners=-1.6, lid4=0.45, gaze_dy=4.0)],
    # irritated: inner brow ends down a moderate amount, lids narrowed, lips pressed, corners a little down.
    # Clear = Huw's 'irritated' after Sam's note 9 ("more slanted irritated eyebrows", passed).
    'irritated': [dict(frown=0.06, lid4=0.25, squint=0.2, corners=-0.3),
                  dict(frown=0.11, lid4=0.25, squint=0.35, corners=-0.6),
                  dict(frown=0.13, lid4=0.3, squint=0.45, corners=-1.0, look=0.3)],
    # ---- sheet 2 (chat 3) ----
    # startled: brows up LEVEL, the stare (white above the coloured part), jaw dropped; over in under a second, so
    # big is the pop's top, never held (S1 1+2+5+26). The stare stops at 0.5 (Sam's Patriot notes: "far too big").
    'startled': [dict(brow_up=0.04, wide=0.2),
                 dict(brow_up=0.07, wide=0.4, corners=-0.3),
                 dict(brow_up=0.09, wide=0.5, mouth='v:O')],
    # (chat 3, said plainly: the mouths are lip-sync shapes and none is a dropped jaw; the round 'oh' is the
    # nearest, a gasp. 'AI' and 'E' show teeth in a smile shape: they read as a laugh or a grin.)
    # pleading: inner brow ends UP (worried), eyes open and ON the person, corners down or the mouth a little open.
    # Not sad: eyes open and level, never down (README 5).
    'pleading': [dict(frown=-0.05, brow_up=0.015, wide=0.1, corners=-0.4),
                 dict(frown=-0.08, brow_up=0.03, wide=0.2, corners=-0.8),
                 dict(frown=-0.1, brow_up=0.04, wide=0.3, corners=-1.1)],
    # curious: brows up, one higher; eyes on the thing; a small closed lift. Clear = Huw's 'curious' (passed close)
    # with one brow higher. Big: one brow right up and the eyes narrowed to study (README 7). The head leads (body).
    'curious': [dict(brow_up=0.04, corners=0.2),
                dict(brow_up=(0.05, 0.08), frown=-0.008, corners=0.3),
                dict(brow_up=(0.02, 0.09), squint=0.3, lid4=0.15, smirk=0.3)],
    # apologetic: worried brows, lids a little down, corners down, eyes ON the person. Clear = Huw's 'apologetic'
    # (passed in one round). Big: a wince (squint). Not sheepish: looks at them, no smile.
    'apologetic': [dict(frown=-0.035, brow_up=0.02, corners=-0.35, lid4=0.12),
                   dict(frown=-0.06, brow_up=0.055, corners=-0.6, lid4=0.2),
                   dict(frown=-0.08, brow_up=0.06, corners=-1.0, lid4=0.2, squint=0.35)],
    # sheepish: eyes DOWN and away first, a pressed held-back small smile (one side), the head down and away (body,
    # S2 measured). Not apologetic: looks away and half smiles.
    'sheepish': [dict(gaze_dy=3.0, look=-0.3, smirk=0.35, corners=0.2, lid4=0.25),
                 dict(gaze_dy=4.0, look=-0.55, smirk=0.6, corners=0.35, lid4=0.3, frown=-0.02),
                 dict(gaze_dy=4.0, look=-0.75, smirk=0.8, corners=0.5, lid4=0.3, frown=-0.04, brow_up=0.02,
                      squint=0.2)],
}
SHEETS = {1: ('smug', 'proud', 'bored', 'sad', 'irritated'),
          2: ('startled', 'pleading', 'curious', 'apologetic', 'sheepish')}
STRENGTH = ('slight', 'clear', 'big')
PHONE = 0.44            # the 1920 frame on an iPhone screen (about 844 points tall)


def font(n):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', n)


def tile(sp, fh, d, pad=0.12, view='front'):
    im = FR.head_at(sp, fh, d, view)
    y0, y1, x0, x1 = FR.face_px(im)
    p = int(fh * pad)
    c = im.crop((x0 - p, y0 - p, x1 + p, y1 + p))
    return c.resize((max(1, int(c.width * PHONE)), max(1, int(c.height * PHONE))), Image.LANCZOS)


def photo(name, h):
    f = os.path.join(HERE, 'photos', f'{name}.jpg')
    if not os.path.exists(f):
        return None
    im = Image.open(f).convert('RGB')
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)


def sheet(feelings, size, out, view='front'):
    """One page: a row per feeling and person (a real face photo first where there is one), at rest then slight,
    clear, big, as a phone shows the shot (size 'close' or 'medium')."""
    import house_look as HL
    fh = FR.SIZES[size]
    heads = [(w, FR.person(f, c)) for w, f, c in FR.HEADS]
    rows = []
    for name in feelings:
        for who, sp in heads:
            rows.append((name, who, [tile(sp, fh, {}, view=view)] + [tile(sp, fh, d, view=view)
                                                                     for d in FEELINGS[name]]))
    cw = max(t.width for _, _, r in rows for t in r) + 10
    rh = max(t.height for _, _, r in rows for t in r) + 10
    lw, top = 150, 60
    W = lw + cw * 5 + 10
    img = Image.new('RGB', (W, top + rh * len(rows) + 10), (255, 255, 255))
    dr = ImageDraw.Draw(img)
    dr.text((10, 12), f'{size} shot, ' + ('turned' if view == 'three' else 'front') + ', phone size'
            + ('  (face about 4 cm tall)' if size == 'close' else ''),
            fill=(0, 0, 0), font=font(26))
    for i, s in enumerate(('photo', 'at rest') + STRENGTH):
        dr.text((lw + cw * i + 6, top - 26), s, fill=(60, 60, 60), font=font(20))
    for k, (name, who, r) in enumerate(rows):
        y = top + rh * k
        dr.text((10, y + rh // 2 - 24), name, fill=(0, 0, 0), font=font(24))
        dr.text((10, y + rh // 2 + 6), who, fill=(90, 90, 90), font=font(18))
        ph = photo(f'{name}-{who}', rh - 10) or photo(name, rh - 10)
        if ph is not None:
            img.paste(ph.crop((0, 0, min(ph.width, cw - 10), ph.height)), (lw, y))
        for i, t in enumerate(r):
            img.paste(t, (lw + cw * (i + 1) + (cw - t.width) // 2, y + (rh - t.height) // 2))
    img = HL.for_sam(img).convert('RGB')        # rule S7: the paper look on the sheet as shown
    img.save(out)
    return out


if __name__ == '__main__':
    out = sys.argv[1]
    args = sys.argv[2:]
    tag = ''
    if args[:1] and args[0].isdigit():                 # a sheet number: its five feelings, front and turned
        tag, args = args[0], list(SHEETS[int(args[0])])
    names = args or list(FEELINGS)
    for view in (('front', 'three') if tag else ('front',)):
        for size in ('close', 'medium'):
            v = '' if view == 'front' else '-turned'
            print(sheet(names, size, os.path.join(out, f'feelings{tag}-{size}{v}.png'), view))
