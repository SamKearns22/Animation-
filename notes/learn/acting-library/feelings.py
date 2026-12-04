"""The shared acting set's face settings, three strengths each (acting learning job; how-tos in README.md here).
Nothing here is passed yet: Sam passes or fails each on the emotion sheets; passed rows move to the shared kit.
Each row starts from a setting Sam already passed where there is one (disgraced.MOODS), named in its note.

    python3 notes/learn/acting-library/feelings.py OUT_DIR [FEELING ...]     the sheets (close and medium, phone size)
    python3 notes/learn/acting-library/feelings.py OUT_DIR 2                 sheet 2, front and turned (chat 3)
    python3 notes/learn/acting-library/feelings.py OUT_DIR 3                 sheet 3, front and turned (chat 4)
    python3 notes/learn/acting-library/feelings.py OUT_DIR patriot [F ...]   the Patriot's eyes-only rows (chat 6)
    python3 notes/learn/acting-library/feelings.py OUT_DIR pairs [turned]    the look-alike pairs, clear (chat 6; turned chat 7)

Channels (faces.py; README "The face parts our drawings have"): brow_up (a pair = each brow), frown (+ cross,
- worried), lid4 (top lids down), wide (the stare), squint (lower lids and cheeks up), look (eyes across),
gaze_dy (eyes down +, a share of the eye: -1 .. 1; chat 4), corners (both mouth corners), smirk (one corner). Never 'smile' (half a dot a unit).
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import facerange as FR      # noqa: E402
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'source'))
import actingset as AS      # noqa: E402

# The rows moved into the shared kit (source/actingset.py, chat 10: Sam passed every one, 4 Dec). Edit them there.
FEELINGS = AS.FEELINGS

SHEETS = {1: ('smug', 'proud', 'bored', 'sad', 'irritated'),
          2: ('startled', 'pleading', 'curious', 'apologetic', 'sheepish'),
          3: ('furious', 'hopeful', 'defeated', 'sincere', 'exasperated')}
STRENGTH = ('slight', 'clear', 'big')
ALL = tuple(n for k in sorted(SHEETS) for n in SHEETS[k])


def patriot():
    """The Patriot under his balaclava (job step 5: eyes only), his head as his film draws it (patriots5_cast)."""
    sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'source'))
    import patriots5_cast as P5
    P5.install()
    sp, _ = P5.patriot('rest')
    return dict(sp, name='Patriot (acting sheet)')     # his eye rule applied here (patriot_eye), not again


MASK_SMILE = AS.MASK_SMILE
patriot_eye = AS.patriot_eye      # moved into the shared kit (source/actingset.py)


PHONE = 0.44            # the 1920 frame on an iPhone screen (about 844 points tall)


def font(n):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', n)


def tile(sp, fh, d, pad=0.12, view='front', top=1.0):
    """top: the share of the head kept from its crown down (the Patriot: the knit's lower half hides nothing to act)."""
    im = FR.head_at(sp, fh, d, view)
    y0, y1, x0, x1 = FR.face_px(im)
    p = int(fh * pad)
    c = im.crop((x0 - p, y0 - p, x1 + p, y0 + int((y1 - y0) * top) + p))
    return c.resize((max(1, int(c.width * PHONE)), max(1, int(c.height * PHONE))), Image.LANCZOS)


def photo(name, h):
    f = os.path.join(HERE, 'photos', f'{name}.jpg')
    if not os.path.exists(f):
        return None
    im = Image.open(f).convert('RGB')
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)


def sheet(feelings, size, out, view='front', who_only=None):
    """One page: a row per feeling and person (a real face photo first where there is one), at rest then slight,
    clear, big, as a phone shows the shot (size 'close' or 'medium'). who_only 'patriot': his rows alone."""
    import house_look as HL
    fh = FR.SIZES[size]
    heads = [] if who_only == 'patriot' else [(w, FR.person(f, c)) for w, f, c in FR.HEADS]
    pat = patriot() if who_only else None
    import actcheck as AC                     # chat 4: the blank white stare slipped past the sheet twice
    for name in feelings:
        for k, d in enumerate(FEELINGS[name]):
            for fault in AC.face_faults([dict(t=0.0, set=d)]):
                print(f'FAULT {name} {STRENGTH[k]}: {fault[6:]}')
    rows = []
    for name in feelings:
        if who_only != 'patriot':
            for who, sp in heads:
                rows.append((name, who, [tile(sp, fh, {}, view=view)] + [tile(sp, fh, d, view=view)
                                                                         for d in FEELINGS[name]]))
        if who_only:
            rows.append((name, 'Patriot', [tile(pat, fh, patriot_eye({}), view=view, pad=0.03, top=0.62)] +
                         [tile(pat, fh, patriot_eye(d), view=view, pad=0.03, top=0.62) for d in FEELINGS[name]]))
    cw = max(t.width for _, _, r in rows for t in r) + 10
    rh = max(t.height for _, _, r in rows for t in r) + 10
    lw, top = 150, 60
    W = lw + cw * 5 + 10
    img = Image.new('RGB', (W, top + rh * len(rows) + 10), FR.BG)   # chat 4: pure white clipped the paper
    #                                   grain away (the send check refused three sheets: grain 0)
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


PAIRS = [('smug', 'proud'), ('bored', 'sad'), ('pleading', 'sad'), ('apologetic', 'sheepish'),
         ('irritated', 'furious'), ('exasperated', 'irritated'), ('hopeful', 'pleading'), ('curious', 'sincere'),
         ('defeated', 'sad')]
# (job step 7. README's list has startled and scared too; scared is not one of the fifteen, so that pair waits.)


def pairs_sheet(size, out, k=1, view='front'):
    """Job step 7: each look-alike pair side by side at one strength (k: 0 slight, 1 clear, 2 big), on the man, the
    woman and the Patriot, front, as a phone shows the shot. If Sam cannot tell a pair apart, both go back."""
    import house_look as HL
    fh = FR.SIZES[size]
    heads = [(w, FR.person(f, c)) for w, f, c in FR.HEADS]
    pat = patriot()
    rows = []
    for a, b in PAIRS:
        r = []
        for who, sp in heads:
            r += [(a, tile(sp, fh, FEELINGS[a][k], view=view)), (b, tile(sp, fh, FEELINGS[b][k], view=view))]
        r += [(n, tile(pat, fh, patriot_eye(FEELINGS[n][k]), pad=0.03, top=0.62, view=view)) for n in (a, b)]
        rows.append(r)
    cw = max(t.width for r in rows for _, t in r) + 8
    rh = max(t.height for r in rows for _, t in r) + 34
    gap = 30
    W = cw * 6 + gap * 2 + 20
    f = max(1.0, W / 1646)                           # the close sheet is twice as wide: its words grow with it
    rh += int(34 * (f - 1))
    top = int(70 * f)
    img = Image.new('RGB', (W, top + rh * len(rows) + 10), FR.BG)
    dr = ImageDraw.Draw(img)
    dr.text((10, 10), f'Look-alike pairs, {STRENGTH[k]} strength, {size} shot, '
            + ('turned, ' if view == 'three' else '') + 'phone size', fill=(0, 0, 0), font=font(int(26 * f)))
    for j, who in enumerate([w for w, _ in heads] + ['Patriot']):     # (the heads' own order: woman first)
        dr.text((10 + j * (2 * cw + gap) + cw - int(30 * f), int(44 * f)), who, fill=(60, 60, 60), font=font(int(22 * f)))
    for i, r in enumerate(rows):
        y = top + rh * i
        for j, (name, t) in enumerate(r):
            x = 10 + j * cw + (j // 2) * gap
            img.paste(t, (x + (cw - t.width) // 2, y + (rh - int(34 * f) - t.height) // 2))
            dr.text((x + cw // 2 - int(len(name) * 6 * f), y + rh - int(30 * f)), name, fill=(0, 0, 0),
                    font=font(int(20 * f)))
        dr.line([(10, y + rh - 2), (W - 10, y + rh - 2)], fill=(200, 200, 200), width=2)
    img = HL.for_sam(img).convert('RGB')
    img.save(out)
    return out


if __name__ == '__main__':
    out = sys.argv[1]
    args = sys.argv[2:]
    tag = ''
    if args[:1] == ['pairs']:                          # chat 6: the look-alike pairs (job step 7); 'pairs turned'
        view = 'three' if args[1:2] == ['turned'] else 'front'      # (chat 7): the three-quarter faces
        for size in ('close', 'medium'):
            v = '' if view == 'front' else '-turned'
            print(pairs_sheet(size, os.path.join(out, f'pairs-{size}{v}.png'), view=view))
        sys.exit(0)
    if args[:1] == ['patriot']:                        # chat 6: the Patriot's eyes-only rows, all fifteen
        for view in ('front', 'three'):
            for size in ('close', 'medium'):
                v = '' if view == 'front' else '-turned'
                print(sheet(list(args[1:]) or list(ALL), size, os.path.join(out, f'patriot-{size}{v}.png'), view,
                            who_only='patriot'))
        sys.exit(0)
    if args[:1] and args[0].isdigit():                 # a sheet number: its five feelings, front and turned
        tag, args = args[0], list(SHEETS[int(args[0])])
    names = args or list(FEELINGS)
    for view in (('front', 'three') if tag else ('front',)):
        for size in ('close', 'medium'):
            v = '' if view == 'front' else '-turned'
            print(sheet(names, size, os.path.join(out, f'feelings{tag}-{size}{v}.png'), view))
