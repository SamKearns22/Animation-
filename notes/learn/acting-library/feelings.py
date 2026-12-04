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

FEELINGS = {
    # smug: ONE corner up and tight, heavy lids, brows level or one up, eyes on the other person (README 1).
    # Clear = Huw's 'smug' that Sam passed (Huwbris N10), with the lids lower to read on a phone.
    'smug': [dict(smirk=0.6, lid4=0.35, corners=0.1, look=0.2),
             dict(smirk=1.1, lid4=0.5, corners=0.2, squint=0.15, brow_up=(0.0, 0.04), look=0.3),
             dict(smirk=1.3, lid4=0.55, corners=0.5, squint=0.3, brow_up=(0.0, 0.05), look=0.35)],
    # (chat 7: pushed apart from proud by smug's own marks: ONE corner well up over a nearly level other, lids half
    # down, eyes slid aside at someone. At the middle distance chat 6 could not tell the two on any face.)
    # proud: an EVEN small smile, eyes open, cheeks a little up; mostly the body (chest out, head back: S3), which
    # this face sheet cannot show. Clear = Huw's 'proud' (passed).
    'proud': [dict(corners=0.6, squint=0.2, brow_up=0.015, lid4=0.0),
              dict(corners=1.1, squint=0.3, brow_up=0.025, lid4=0.0),
              dict(corners=1.5, squint=0.45, brow_up=0.03, lid4=0.0)],
    # (chat 7: proud's own marks against smug: EVEN corners, eyes OPEN and straight out (lids up, not heavy).)
    # bored: heavy lids, flat brows, eyes drifting off, mouth flat or pushed to one side; mostly the body (S8).
    'bored': [dict(lid4=0.45, look=0.45, smirk=-0.2),
              dict(lid4=0.6, look=0.7, corners=-0.1, smirk=-0.45),
              dict(lid4=0.64, look=0.85, corners=-0.3, smirk=-0.6)],
    # (chat 7: apart from sad by bored's own marks: eyes drift SIDEWAYS and level (sad's go down), the mouth flat and
    # pushed to one side (sad's corners both down), brows flat. Chat 6 could not tell them on the woman.)
    # (bored big had the eyes rolled up under heavy lids: only white showed, an eerie blank stare at phone size
    # (chat 2's own look). An eye roll is a move for a clip (exasperated), never a held still.)
    # sad: inner brow ends up, lids a little down, corners down, eyes down (S1 1+4+15).
    'sad': [dict(frown=-0.04, corners=-0.6, lid4=0.2, gaze_dy=0.4),
            dict(frown=-0.075, brow_up=0.01, corners=-1.1, lid4=0.28, gaze_dy=0.75),
            dict(frown=-0.09, brow_up=0.02, corners=-1.6, lid4=0.35, gaze_dy=0.85)],
    # (chat 7: sad's own marks: the inner brow ends well UP, eyes DOWN, both corners down; lids only a little down,
    # so defeated (heavy lids, brows given up) and bored (eyes aside) stay apart.)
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
                 dict(brow_up=0.09, wide=0.5, jaw=0.8)],
    # (chat 3: the mouths were lip-sync shapes and none a dropped jaw; big had the round 'oh'. Chat 5: the shared
    # face's dropped jaw (faces.Jaw, jaw=), a gasp: the chin drops, an upright oval, the top teeth's edge.)
    # pleading: inner brow ends UP (worried), eyes open and ON the person, corners down or the mouth a little open.
    # Not sad: eyes open and level, never down (README 5).
    'pleading': [dict(frown=-0.05, brow_up=0.02, wide=0.2, corners=-0.35, lid4=0.0),
                 dict(frown=-0.08, brow_up=0.035, wide=0.35, corners=-0.6, lid4=0.0),
                 dict(frown=-0.1, brow_up=0.045, wide=0.45, corners=-0.9, lid4=0.0)],
    # (chat 7: apart from sad by pleading's own marks: eyes WIDE open and level ON the person (sad's look down under
    # lowered lids), the mouth less down. Chat 6 could not tell them on any face.)
    # curious: brows up, one higher; eyes on the thing; a small closed lift. Clear = Huw's 'curious' (passed close)
    # with one brow higher. Big: one brow right up and the eyes narrowed to study (README 7). The head leads (body).
    'curious': [dict(brow_up=(0.03, 0.05), look=0.45, smirk=0.3),
                dict(brow_up=(0.04, 0.08), frown=-0.008, look=0.65, smirk=0.5, wide=0.15),
                dict(brow_up=(0.02, 0.09), squint=0.3, lid4=0.15, smirk=0.6, look=0.7)],
    # (chat 7: apart from sincere by curious's own marks: one brow higher, the eyes OFF to the thing (sincere's
    # straight on), a lopsided lift (sincere's even). The woman's brows are under her fringe, so her eyes and mouth
    # carry it.)
    # apologetic: worried brows, lids a little down, corners down, eyes ON the person. Clear = Huw's 'apologetic'
    # (passed in one round). Big: a wince (squint). Not sheepish: looks at them, no smile.
    'apologetic': [dict(frown=-0.035, brow_up=0.02, corners=-0.35, lid4=0.12),
                   dict(frown=-0.06, brow_up=0.055, corners=-0.6, lid4=0.2),
                   dict(frown=-0.08, brow_up=0.06, corners=-1.0, lid4=0.2, squint=0.35)],
    # sheepish: eyes DOWN and away first, a pressed held-back small smile (one side), the head down and away (body,
    # S2 measured). Not apologetic: looks away and half smiles.
    'sheepish': [dict(gaze_dy=0.6, look=-0.3, smirk=0.35, corners=0.2, lid4=0.25),
                 dict(gaze_dy=0.8, look=-0.55, smirk=0.6, corners=0.35, lid4=0.3, frown=-0.02),
                 dict(gaze_dy=0.8, look=-0.75, smirk=0.8, corners=0.5, lid4=0.3, frown=-0.04, brow_up=0.02,
                      squint=0.2)],
    # ---- sheet 3 (chat 4) ----
    # furious: inner brow ends HARD down (0.14 is Sam's top: Milburn note 1), the GLARE (top lid up, lower lid tight:
    # S1 4+5+7+23), lips pressed hard, then open with teeth (S6). Not irritated: it breaks out. Clear = Milburn's
    # 'furious' (passed: Andy "clearly incensed") with the stare added for the glare.
    # (chat 4, said plainly: big was to open the mouth on bared teeth; the lip-sync 'E' read as a grin at full size.
    # A shouting mouth (corners dragged down, both rows of teeth) is a thing to learn, with startled's dropped jaw.)
    'furious': [dict(frown=0.12, wide=0.15, squint=0.3, corners=-0.6),
                dict(frown=0.14, wide=0.25, squint=0.4, corners=-1.1),
                dict(frown=0.14, wide=0.3, squint=0.5, jaw=0.9, shout=1.0)],
    # (chat 5: big is the shout at last: the jaw dropped, the top lip drawn up off the top teeth, the lower lip
    # pulled down off the bottom row, the corners dragged down: faces.Jaw with shout=1.)
    # hopeful: brows up a little, inner ends slightly up, eyes open and on the person, a small closed smile starting.
    # Not pleading: the corners go UP. Clear = Huw's 'coaxing' ("each word, hopeful": passed) with corners to read.
    'hopeful': [dict(brow_up=0.03, frown=-0.008, corners=0.25, wide=0.05),
                dict(brow_up=0.045, frown=-0.015, corners=0.55, lid4=0.05, wide=0.1),
                dict(brow_up=0.06, frown=-0.025, corners=1.0, squint=0.2, wide=0.15)],
    # defeated: lids HEAVY, inner brow ends a little up, corners well down, eyes down; mostly the body (the slump,
    # S4). Not sad: heavier lids, weaker brows: the face has given up rather than hurting. Clear = Huw's 'defeated'.
    'defeated': [dict(lid4=0.42, frown=-0.01, corners=-0.5, gaze_dy=0.5),
                 dict(lid4=0.55, frown=-0.015, corners=-0.8, gaze_dy=0.75),
                 dict(lid4=0.62, frown=-0.02, corners=-1.1, gaze_dy=0.9)],
    # (chat 7: apart from sad by defeated's own marks: lids HEAVY, brows given up (nearly flat, not lifted), the face
    # slack rather than hurting; sad keeps its strong worried brows and lighter lids.)
    # sincere: steady eyes straight on, brows a touch up with the inner ends slightly up (earnest), a soft closed
    # mouth; the head square on and a hand to the chest (body). Not curious: both brows level, no lift to one side.
    # Clear = Blessed's 'sincere' (passed) in today's channels; the inner ends only a touch up (chat 4's look: more
    # read as worried on the man, whose brows already slope).
    'sincere': [dict(brow_up=0.02, frown=-0.01, corners=0.15, lid4=0.1),
                dict(brow_up=0.03, frown=-0.015, corners=0.3, lid4=0.12, squint=0.1),
                dict(brow_up=0.04, frown=-0.02, corners=0.45, lid4=0.12, squint=0.2)],
    # exasperated: lets go: the eyes close or roll up, brows up with the inner ends up, a breath out, corners down;
    # the head tips back (body). Clear = Huw's 'exasperated' (passed). As a still the roll is the eyes up and aside
    # under lids that still show the coloured part (chat 2: rolled under heavy lids = a blank white stare).
    'exasperated': [dict(brow_up=0.03, frown=-0.015, corners=-0.4, blink=True),
                    dict(lid4=0.2, brow_up=0.035, frown=-0.02, corners=-0.6, gaze_dy=-0.5, look=0.45),
                    dict(lid4=0.15, brow_up=0.06, frown=-0.035, corners=-1.1, gaze_dy=-0.7, look=0.55)],
}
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


MASK_SMILE = 0.45        # the cheek's lift per unit of mouth corners, on an eyes-only face (chat 6)


def patriot_eye(d):
    """A feeling's setting on the Patriot's own eye (patriots5_cast.patriot_eyes, note 49/51): his resting eye a
    touch open (EYE_REST), the stare scaled to his widest (EYE_MID), his sideways look to the corners. One change,
    chat 6: his top lids come down as the feeling asks (sad, bored, smug ...); his film let them down only for
    hatred or a sly look (Sam's question 1, 3 Dec). Where the lids come down the rest-opening goes, as his sly
    look does (else a heavy lid sits on a stare)."""
    import patriots5_cast as P5
    d = {**FR.REST, 'lid4': 0.0, **d}                 # his resting lid is up (note 49), not the house 0.08
    # Under the mask the mouth is gone, so a smile has to show in the eyes (chat 6's own look: smug read as bored,
    # proud, hopeful and sincere as his rest). A real smile lifts the cheeks, which push the lower lids up (S1: the
    # cheek raiser, 6, comes with a felt smile); a smirk lifts them less.
    smile = max(0.0, float(d.get('corners', 0.0) or 0.0)) + 0.6 * max(0.0, float(d.get('smirk', 0.0) or 0.0))
    d['cheek'] = min(0.8, MASK_SMILE * smile)          # the smiling eye (faces.eye 'cheek'): the lower lid arched up
    lid = float(d.get('lid4', 0.0) or 0.0)
    shut = min(1.0, lid / P5.EYE_SLY_LID)
    k = max(0.0, min(1.0, float(d.get('wide', 0.0) or 0.0) / 0.5))     # the feelings' stare tops at 0.5
    d['wide'] = (P5.EYE_REST + (P5.EYE_MID - P5.EYE_REST) * k) * (1 - shut) + k * P5.EYE_MID * shut
    d['look'] = float(d.get('look', 0.0) or 0.0) * P5.EYE_LOOK
    return d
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
