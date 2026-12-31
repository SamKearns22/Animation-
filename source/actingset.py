#!/usr/bin/env python3
"""MAP  The shared acting set: fifteen feelings at three strengths, the Patriot's eyes-only form, and ten gestures
(acting learning job, chats 1-10; Sam passed every one, 4 Dec: "All pass"). Every film's acting list picks from here
instead of guessing a setting. The how-to for each (sources named, safe size range) is guides/acting-set.md; what each
was learnt from, and every try that failed, is notes/learn/acting-library/README.md.

    import actingset as AS
    AS.feeling('smug', 'clear')            the face settings (faces.py channels) for a feeling at a strength
    AS.feeling('sad', 0.5)                 between slight (0) and clear (1); 2 is big; past big is cut off (the safe range)
    AS.patriot_feeling('sad', 'clear')     the same on the Patriot's eyes only (under the mask)
    AS.gesture('shrug')                    a gesture's timed keys: the before, the main move, the hold, the settle
    AS.RANGE['smug']                       the safe range: each channel's slight and big values, and the most allowed
    python3 source/actingset.py list       every feeling and gesture, with its range

The tools hold the limits (rule: right first time): a strength past 'big' is cut to 'big' (the sheets showed past it
overshoots: "comically large"), and a channel is never taken under what the face-part test found readable on a phone
(10 dots on the frame) when it is given by name. Nothing here draws; faces.py, views.py and acting.py draw it.

MAP  feelings 40 | patriot 140 | range 165 | gestures 215 | pose 365 | main 420
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

# The face at rest (faces.py's channels; the same as the face-part test's rest).
REST = dict(brow_up=0.0, frown=0.0, lid4=0.08, wide=0.0, squint=0.0, corners=0.0, smirk=0.0, smile=0.0, look=0.0,
            gaze_dy=0.0, blink=False)

# =============================================== feelings ==========================================================
# Channels (faces.py; README "The face parts our drawings have"): brow_up (a pair = each brow), frown (+ cross,
# - worried), lid4 (top lids down), wide (the stare), squint (lower lids and cheeks up), look (eyes across),
# gaze_dy (eyes down +, a share of the eye: -1 .. 1), corners (both mouth corners), smirk (one corner), jaw (the
# dropped jaw: faces.Jaw), shout, blink. Never 'smile' (half a dot a unit).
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
    # joyful: plain happiness, nothing sly in it: BOTH corners well up, the cheeks up a little, brows well lifted and easy, eyes open and bright, straight on us (Auld Lang Syne, 31 Dec: a whole film of people glad to be
    # singing together). Apart from proud: lifted brows, brighter eyes. (Tried first with the lower lids pushed well up: it read as doubt, not joy.) While somebody sings, the lids and brows carry it; the smile itself comes back between the lines.
    'joyful': [dict(corners=1.0, squint=0.1, brow_up=0.06, wide=0.05),
               dict(corners=1.6, squint=0.18, brow_up=0.10, wide=0.12),
               dict(corners=2.0, squint=0.25, brow_up=0.14, wide=0.16)],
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
    # sceptical: ONE brow well up, the other held down, lids level, mouth shut and flat: "really?" (Keyboard Karen's last shot; Sam, 30 Dec: "have him raise his eyebrow").
    'sceptical': [dict(brow_up=(0.095, -0.01), frown=0.01, lid4=0.14, corners=-0.15),
                  dict(brow_up=(0.14, -0.02), frown=0.02, lid4=0.14, corners=-0.25),
                  dict(brow_up=(0.168, -0.03), frown=0.03, lid4=0.12, corners=-0.35)],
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
    # concerned: worried FOR somebody, steady and grave: the inner ends of the brows well up, eyes open and on the person, the mouth closed and a little down. Not pleading (no wide eyes, asks for nothing), not sad
    # (eyes level, not down). For a reporter telling us how bad it is (Keyboard Karen; Sam, 29 Dec: "Have his eyebrows look concerned"; pleading and apologetic lifted the whole brow and read as calm on a thick, straight one).
    'concerned': [dict(frown=-0.10, brow_up=-0.01, corners=-0.3, lid4=0.04),
                  dict(frown=-0.135, brow_up=-0.015, corners=-0.55, lid4=0.04),
                  dict(frown=-0.155, brow_up=-0.01, corners=-0.85, lid4=0.0, wide=0.1)],
}

STRENGTH = ('slight', 'clear', 'big')
ALL = tuple(FEELINGS)

# =============================================== the Patriot (eyes only) ============================================
MASK_SMILE = 0.45        # the cheek's lift per unit of mouth corners, on an eyes-only face (chat 6)
# His own eye's four numbers, the same as patriots5_cast.py's (copied 24 Dec, so a new film does not load finished films'
# files to read them). If Sam changes his eyes, change both.
EYE_REST = 0.0          # his calm eye: no lift, the lid just resting (Patriot Christmas, Sam, 23 Dec: "his default
#   eyes seem a bit too wide and shocked, keep those moments for his comical expressiveness"; the lift was 0.5, from note 51:
#   all white round the dot is what reads as shock). Any stress (sp['wide'] from 0.25) lifts the lid clear again.
EYE_MID = 1.0           # the widest he goes, on stressed words and surprise (x1.55; with the small dot it reads wide,
#                         not the old saucer: note 51, was 0.55)
EYE_LOOK = 1.6          # his sideways look reaches the eye's corners as in Patriots 3 (the house moves it 0.38 of the
#                         half width; the dot is cut to the opening)
EYE_SLY_LID = 0.3       # Sam, 30 Nov: "a conspiratorial eye narrowing on 'plan' sounds good": sp['sly'] (0..1, eased)


def patriot_eye(d):
    """A feeling's setting on the Patriot's own eye (patriots5_cast.patriot_eyes, note 49/51): his resting eye a
    touch open (EYE_REST), the stare scaled to his widest (EYE_MID), his sideways look to the corners. One change,
    chat 6: his top lids come down as the feeling asks (sad, bored, smug ...); his film let them down only for
    hatred or a sly look (Sam's question 1, 3 Dec). Where the lids come down the rest-opening goes, as his sly
    look does (else a heavy lid sits on a stare)."""
    d = {**REST, 'lid4': 0.0, **d}                 # his resting lid is up (note 49), not the house 0.08
    # Under the mask the mouth is gone, so a smile has to show in the eyes (chat 6's own look: smug read as bored,
    # proud, hopeful and sincere as his rest). A real smile lifts the cheeks, which push the lower lids up (S1: the
    # cheek raiser, 6, comes with a felt smile); a smirk lifts them less.
    smile = max(0.0, float(d.get('corners', 0.0) or 0.0)) + 0.6 * max(0.0, float(d.get('smirk', 0.0) or 0.0))
    d['cheek'] = min(0.8, MASK_SMILE * smile)          # the smiling eye (faces.eye 'cheek'): the lower lid arched up
    lid = float(d.get('lid4', 0.0) or 0.0)
    shut = min(1.0, lid / EYE_SLY_LID)
    k = max(0.0, min(1.0, float(d.get('wide', 0.0) or 0.0) / 0.5))     # the feelings' stare tops at 0.5
    d['wide'] = (EYE_REST + (EYE_MID - EYE_REST) * k) * (1 - shut) + k * EYE_MID * shut
    d['look'] = float(d.get('look', 0.0) or 0.0) * EYE_LOOK
    return d


# =============================================== range: the safe size =============================================
MIN_DOTS = 10.0     # the least a viewer sees on a phone (movesize.MIN_PX; the face-part test, README "Face-part test")
# The numbers each channel may take: the slight and big values of every feeling (RANGE), and the most any feeling
# reaches (TOP). A film asks by strength, so it cannot ask for a size nobody passed.
CHANNELS = ('brow_up', 'frown', 'lid4', 'wide', 'squint', 'look', 'gaze_dy', 'corners', 'smirk', 'jaw')


def _mid(v):
    return sum(v) / len(v) if isinstance(v, tuple) else v


def _lerp(a, b, u):
    if isinstance(a, tuple) or isinstance(b, tuple):
        a = a if isinstance(a, tuple) else (a, a)
        b = b if isinstance(b, tuple) else (b, b)
        return tuple(x + (y - x) * u for x, y in zip(a, b))
    return a + (b - a) * u


RANGE = {n: {c: (rows[0].get(c, 0.0), rows[2].get(c, 0.0)) for c in CHANNELS
             if c in rows[0] or c in rows[1] or c in rows[2]} for n, rows in FEELINGS.items()}
TOP = {c: max(abs(_mid(r.get(c, 0.0))) for rows in FEELINGS.values() for r in rows) for c in CHANNELS}


def feeling(name, strength='clear'):
    """The face setting for a feeling at 'slight' | 'clear' | 'big', or a number: 0 slight, 1 clear, 2 big, between
    them eased linearly. Past big is cut to big; under slight is cut to slight (nothing nobody passed)."""
    rows = FEELINGS[name]
    x = STRENGTH.index(strength) if isinstance(strength, str) else max(0.0, min(2.0, float(strength)))
    i = min(1, int(x))
    u = x - i
    a, b = rows[i], rows[i + 1]
    out = {}
    for c in set(a) | set(b):
        if c in ('blink', 'shout'):
            out[c] = (b if u >= 0.5 else a).get(c, False)
        else:
            out[c] = _lerp(a.get(c, 0.0), b.get(c, 0.0), u)
    out['sing_smile'] = out.get('corners', 0.0) >= 0.6     # a smiling face sings smiling (mouths.py 'E^' ...; Sam,
    return out                                              # Huang-derful 4 Dec: "He isn't looking entirely happy")


def patriot_feeling(name, strength='clear'):
    """The same feeling on the Patriot's own eyes (under the mask), his rule applied (patriot_eye)."""
    return patriot_eye(feeling(name, strength))


# =============================================== gestures ==========================================================
FPS = 24                      # the file's frames a second
F = 1 / FPS                   # one frame


def ease(u):
    return u * u * (3 - 2 * u)



# Hand places the gestures use (acting.PLACES format: sw multiple, x, y, z, elbow pole, hand shape; the right hand,
# the left mirrored). Registered in acting.PLACES under 'g NAME' (acting's own 'point' and 'shrug' stay as they were).
GPLACES = {
    # the shrug's open hands: forearms out to the sides from elbows kept by the waist, palms up, a little forward
    # (Sam: "both arms up, palms open, like 'beats me!'"; the elbows low and close: Huwbris's open palm, three rounds)
    'g shrug': (1.0, 170.0, 190.0, 80.0, 'down', 'palm'),
    # palms up: both forearms forward and a little out, hands at the waist's height, palms open, elbows LOW and close
    'g palms up': (1.0, 70.0, 235.0, 160.0, 'down', 'palm'),
    # a point out to the side at a little under shoulder height, the arm nearly straight (acting 'point side')
    'g point': (1.0, 330.0, 120.0, 190.0, 'down', 'point'),
    # the hand to the chest: the palm flat on the breastbone (acting 'heart', Blessed's arrival)
    'g chest': (0.0, 30.0, 135.0, 78.0, 'out', 'palm'),
}


def keyed(keys, t):
    """A value through timed keys [(t, v)], eased between each pair (the before, main, hold and settle are the keys)."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t < t1:
            u = ease((t - t0) / max(1e-6, t1 - t0))
            if isinstance(a, tuple) or isinstance(b, tuple):
                a = a if isinstance(a, tuple) else (a, a)
                b = b if isinstance(b, tuple) else (b, b)
                return tuple(x + (y - x) * u for x, y in zip(a, b))
            return a + (b - a) * u
    return keys[-1][1]


def face_at(keys, t):
    """The face through timed keys [(t, feelings setting)], each channel eased between the keys."""
    names = sorted({c for _, d in keys for c in d})
    out = {}
    for c in names:
        if c in ('blink', 'shout'):
            out[c] = next((d[c] for tk, d in reversed(keys) if tk <= t and c in d), False)   # the last key that
            continue                                     # SETS it (a later key without it left None: chat 6, startle)
        out[c] = keyed([(tk, d.get(c, 0.0 if c != 'lid4' else REST['lid4'])) for tk, d in keys], t)
    return out



def G():
    return {
        # NOD (Sam passed the tip): chin down AND in about the top of the neck, down quicker than up; a small lift
        # first (the before), two beats of talk, the second smaller, a settle.
        'nod': (0, 1.7, {'nod px': [(0, 0), (4 * F, -4), (11 * F, 16), (17 * F, 2), (23 * F, 11), (31 * F, -2),
                                    (38 * F, 0)]},
                [(0, {}), (0.2, dict(brow_up=0.015, corners=0.25)), (1.4, dict(brow_up=0.015, corners=0.25)),
                 (1.7, {})], {},                      # eased out, never a snap at the end (17 Dec)
                'yes, agreeing'),
        # HEAD SHAKE (Sam: "a little bit back and forth, like 'no idea'"): the head turns each way, 2-3 swings, each
        # smaller. The turn is focus.py's front-on turn (Sam's Y, C2): acting's 'head shake' (the face's slide 8.4 and
        # a roll) moved under 10 dots at this size (chat 7's look: no shake on a phone).
        # THE PUPILS RIDE WITH THE FACE (uncanny analysis, Sam's Y 17 Dec): no 'focus_eyes' keys, so apply() holds
        # the pupils where the block put them while the features swing. The old keys had the eyes lead each swing by
        # 4 frames (the rule for ONE look, copied to a shake whose swings last 8 frames): for half of every swing the
        # eyes went against the face (Coplifting animatic 1, "Huge bummer"). kittest gesture_eyes_with_the_face.
        'head shake': (0, 1.9, {'focus': [(0, 0), (4 * F, 0.15), (11 * F, -0.85), (19 * F, 0.7), (27 * F, -0.45),
                                          (35 * F, 0.15), (42 * F, 0)]},
                       [(0, {}), (0.25, dict(brow_up=0.03, frown=-0.015, corners=-0.5)),
                        (1.6, dict(brow_up=0.03, frown=-0.015, corners=-0.5)), (1.9, {})], {},   # eased out (17 Dec)
                       "no, or 'no idea'"),
        # SHRUG: shoulders up, one a frame or two before the other (S11), arms up and open, palms up; brows up,
        # corners down; hold; the drop quicker than the rise (S10). The before: a small dip.
        'shrug': (0, 2.0, {'shL': [(0, 0), (4 * F, 4), (12 * F, -14), (30 * F, -13), (36 * F, 3), (42 * F, 0)],
                           'shR': [(0, 0), (5 * F, 4), (14 * F, -14), (31 * F, -13), (37 * F, 3), (43 * F, 0)],
                           'head_roll': [(0, 0), (12 * F, 3), (30 * F, 3), (40 * F, 0)],
                           'nod': [(0, 0), (12 * F, -0.6), (30 * F, -0.6), (40 * F, 0)]},
                  [(0, {}), (10 * F, dict(brow_up=0.06, corners=-0.9)), (30 * F, dict(brow_up=0.06, corners=-0.9)),
                   (42 * F, {})],
                  {'L': [(4 * F, 'rest'), (13 * F, 'g shrug'), (30 * F, 'g shrug'), (40 * F, 'rest')],
                   'R': [(5 * F, 'rest'), (14 * F, 'g shrug'), (31 * F, 'g shrug'), (41 * F, 'rest')]},
                  "'beats me!'"),
        # POINT (Sam, GTA: the eyes and the head go to the target first), then the arm in an arc, the elbow natural,
        # hold on the target, back.
        'point': (0, 2.2, {'focus': [(0, 0), (3 * F, -0.1), (10 * F, 0.75), (40 * F, 0.75), (48 * F, 0)],
                           'focus_eyes': [(0, 0), (3 * F, -0.1), (6 * F, 0.9), (38 * F, 0.9), (44 * F, 0)]},   # the before with the face's (17 Dec)
                  [(0, {}), (8 * F, dict(brow_up=0.03, wide=0.1)), (40 * F, dict(brow_up=0.03, wide=0.1)),
                   (48 * F, {})],
                  {'R': [(6 * F, 'rest'), (16 * F, 'g point'), (40 * F, 'g point'), (50 * F, 'rest')]},
                  'look first, then point: "over there"'),
        # SIGH: the breath in first (chest and shoulders up a little), then a long breath out: shoulders and head
        # drop, the mouth opens and lets the air go, lids lower (Sam: "body compressing into itself").
        'sigh': (0, 2.6, {'shL': [(0, 0), (10 * F, -9), (16 * F, -9), (40 * F, 10), (60 * F, 8)],
                          'shR': [(0, 0), (10 * F, -9), (16 * F, -9), (40 * F, 10), (60 * F, 8)],
                          'nod': [(0, 0), (10 * F, -0.7), (16 * F, -0.7), (40 * F, 2.4), (60 * F, 2.0)],
                          'bob': [(0, 0), (10 * F, -2), (16 * F, -2), (40 * F, 5), (60 * F, 4)]},
                 [(0, {}), (10 * F, dict(brow_up=0.02, wide=0.1)), (16 * F, dict(brow_up=0.02, wide=0.1)),
                  (24 * F, dict(lid4=0.45, frown=-0.03, brow_up=0.01, jaw=0.25, corners=-0.4)),
                  (40 * F, dict(lid4=0.5, frown=-0.03, brow_up=0.01, jaw=0.1, corners=-0.6)),
                  (60 * F, dict(lid4=0.45, frown=-0.02, corners=-0.5))], {},
                 'the breath in, then the long breath out'),
        # STARTLE, re-timed (Sam 17 Dec, the talking strip: "the startle ... falls into the valley ... due to the
        # timing"). The old one popped straight into a full gasp, held it dead still a quarter second, lingered,
        # then snapped back to rest when the move ended (the face and the look round). A real startle is a reflex
        # cascade (Wikipedia "Startle response": the blink first, about 20-40 ms; the head 60-120 ms; the shoulders
        # about 100-120 ms; the arms after): no before, the FLINCH first (eyes shut, head ducks, shoulders up a
        # frame apart, a grimace), THEN the eyes open wide and the jaw drops as the head comes back up, a MOVING
        # hold (the gasp closing, the brows easing), the shoulders down, the look round to the noise and back,
        # everything at rest before the end (kittest gesture_ends_without_a_snap). Sizes as passed.
        # Sam, 17 Dec: "the mouth open for a small beat before it closed ... quarter of a second perhaps too brief":
        # the gasp stays open about half a second (12 frames, drifting a touch: a moving hold, never dead still),
        # then closes; the look round after it; the move 2.2 s so all is at rest before its end.
        'startle': (0, 2.2, {'bob': [(0, 0), (3 * F, 5), (6 * F, 1), (10 * F, -2), (18 * F, 0)],
                             'nod': [(0, 0), (3 * F, 1.0), (7 * F, -0.6), (14 * F, -0.4), (24 * F, 0)],
                             'shL': [(0, 0), (3 * F, -10), (8 * F, -9), (18 * F, -5), (28 * F, 1), (34 * F, 0)],
                             'shR': [(0, 0), (4 * F, -10), (9 * F, -9), (19 * F, -5), (29 * F, 1), (35 * F, 0)],
                             'look': [(0, 0), (28 * F, 0), (34 * F, 0.5), (41 * F, 0.5), (49 * F, 0)]},
                    [(0, {}), (0.5 * F, dict(blink=True)), (2 * F, dict(frown=0.04, corners=-0.3)),
                     (4 * F, dict(blink=False, frown=0.02, corners=-0.2)),
                     (8 * F, dict(brow_up=0.09, wide=0.5, jaw=0.8)), (20 * F, dict(brow_up=0.082, wide=0.44, jaw=0.72)),
                     (26 * F, dict(brow_up=0.07, wide=0.35, jaw=0.45)), (32 * F, dict(brow_up=0.055, wide=0.25, jaw=0.2)),
                     (40 * F, dict(brow_up=0.04, wide=0.12, jaw=0.05)), (50 * F, {})], {},
                    'a jump at a sudden noise, then a look round'),
        # SURPRISE (uncanny analysis, Sam's Y 17 Dec): news that takes him aback, said or heard. Coplifting's "Every
        # day?" was drawn with the startle above (a full gasp held two-thirds of a second over his own words, then a
        # look round at nothing) where the beat sheet asked "a small widening of the eyes, nothing bigger". This is
        # that: a blink, the brows up level and the eyes a touch wider (startled's slight row), the head back a
        # touch, held about a third of a second, gone within a second. No jaw, no look round: the mouth stays free
        # to talk.
        'surprise': (0, 1.5, {'nod': [(0, 0), (2 * F, 0.2), (6 * F, -0.6), (14 * F, -0.5), (26 * F, 0)]},
                     [(0, {}), (2 * F, dict(blink=True)), (4 * F, dict(blink=False)),
                      (6 * F, dict(brow_up=0.04, wide=0.2)), (14 * F, dict(brow_up=0.04, wide=0.2)),
                      (24 * F, dict(brow_up=0.02, wide=0.08)), (34 * F, {})], {},
                     'taken aback by news: "Every day?"'),
        # LEAN IN: the head leads, the body follows a few frames later (S12, S11); sized so it reads (Brexit's 0.8
        # degrees was invisible, then "comically large"): about acting's 'house' lean. Side on: turned three-quarter the lean barely showed (chat 7's own look).
        'lean in': (90, 2.0, {'nod': [(0, 0), (3 * F, -0.4), (10 * F, 1.6), (34 * F, 1.6), (44 * F, 0)],
                              'head_roll': [(0, 0), (10 * F, 3), (34 * F, 3), (44 * F, 0)],
                              'lean': [(0, 0), (4 * F, -1), (14 * F, 7), (34 * F, 7), (46 * F, 0)]},
                    [(0, {}), (10 * F, dict(brow_up=(0.03, 0.06), look=0.0, wide=0.1)),
                     (34 * F, dict(brow_up=(0.03, 0.06), wide=0.1)), (44 * F, {})], {},
                    'leaning in to listen'),
        # SLUMP: the breath out first, then head, shoulders, chest in that order (S11), a long slow ease out (S9).
        'slump': (0, 2.6, {'nod': [(0, 0), (6 * F, -0.4), (20 * F, 3.0), (60 * F, 3.0)],
                           'shL': [(0, 0), (6 * F, -4), (26 * F, 12), (60 * F, 12)],
                           'shR': [(0, 0), (6 * F, -4), (27 * F, 12), (60 * F, 12)],
                           'bob': [(0, 0), (8 * F, -1), (32 * F, 8), (60 * F, 8)],
                           'lean': [(0, 0), (10 * F, 0), (34 * F, 4), (60 * F, 4)]},
                  [(0, {}), (6 * F, dict(jaw=0.15)), (20 * F, FEELINGS['defeated'][1]),
                   (60 * F, FEELINGS['defeated'][1])], {},
                  'giving up'),
        # PALMS UP: the forearms rise, the hands turn open, elbows LOW and close (Huwbris's open palm, three rounds).
        'palms up': (0, 2.0, {'shL': [(0, 0), (14 * F, -6), (32 * F, -6), (42 * F, 0)],
                              'shR': [(0, 0), (14 * F, -6), (32 * F, -6), (42 * F, 0)],
                              'head_roll': [(0, 0), (14 * F, 3), (32 * F, 3), (42 * F, 0)]},
                     [(0, {}), (12 * F, dict(brow_up=0.04, frown=-0.01, corners=-0.3)),
                      (32 * F, dict(brow_up=0.04, frown=-0.01, corners=-0.3)), (42 * F, {})],
                     {'L': [(3 * F, 'rest'), (14 * F, 'g palms up'), (32 * F, 'g palms up'), (42 * F, 'rest')],
                      'R': [(4 * F, 'rest'), (15 * F, 'g palms up'), (33 * F, 'g palms up'), (43 * F, 'rest')]},
                     "'what can I do?'"),
        # HAND TO CHEST: the palm flat on the breastbone, a small bow or tilt; sincere (the face: sincere's row).
        'hand to chest': (0, 2.2, {'nod': [(0, 0), (14 * F, 0), (22 * F, 1.2), (34 * F, 1.2), (44 * F, 0)],
                                   'head_roll': [(0, 0), (16 * F, 2.5), (36 * F, 2.5), (46 * F, 0)]},
                          [(0, {}), (14 * F, FEELINGS['sincere'][1]), (40 * F, FEELINGS['sincere'][1]),
                           (50 * F, {})],
                          {'R': [(2 * F, 'rest'), (14 * F, 'g chest'), (40 * F, 'g chest'), (50 * F, 'rest')]},
                          '"I mean it"'),
    }


ORDER = ('nod', 'head shake', 'shrug', 'point', 'sigh', 'startle', 'surprise', 'lean in', 'slump', 'palms up',
         'hand to chest')

# What each gesture is FOR and NEVER for (uncanny analysis, Sam's Y 17 Dec: a gesture used for a near neighbour of
# its meaning, the startle for surprise at news, is what made Coplifting's gasp).
USE = {
    'nod': ('yes, agreeing', 'a flat line nobody reacts to'),
    'head shake': ("no, 'no idea', sorry it's so", 'a flat or bored line (the beat sheet: "nothing much")'),
    'shrug': ("'beats me!'", 'a sincere or sad line'),
    'point': ('showing where something is', 'a line with nothing to point at'),
    'sigh': ('tired, giving in, when silent or before the line', 'over a word (it opens the mouth)'),
    'startle': ('a sudden noise or sight, while silent', 'surprise at news, or on his own line: use surprise'),
    'surprise': ('taken aback by news, said or heard', 'a sudden noise (startle)'),
    'lean in': ('interested, listening closer', 'a person drawn face on (the lean does not show)'),
    'slump': ('giving up, defeat', 'mild disappointment'),
    'palms up': ("'what can I do?'", 'certainty'),
    'hand to chest': ('"I mean it", sincere', 'a joke said with a wink'),
}

# How big a gesture's face is drawn: 'NAME slight' halves it; 'clear' (or nothing) is as Sam passed it; 'big' is
# no bigger than passed (the total with the mood is capped at TOP in acting.person).
GSIZE = {'slight': 0.5, 'clear': 1.0, 'big': 1.0}


def split_size(name):
    """'surprise slight' -> ('surprise', 'slight'); 'nod' -> ('nod', None)."""
    parts = name.split()
    if len(parts) > 1 and parts[-1] in GSIZE:
        return ' '.join(parts[:-1]), parts[-1]
    return name, None


def ends_at_rest(g, tol=1e-6):
    """True when every channel and the face of gesture g are back at rest by its last key: nothing jumps when it
    ends. Sigh and slump end held (the breath out, giving up): acting.pose holds their last pose instead."""
    _, length, ch, fk, hands, _ = g
    if any(abs(keyed(k, length)) > tol for k in ch.values()):
        return False
    end = face_at(fk, length) if fk else {}
    for c, v in end.items():
        if isinstance(v, bool):
            if v:
                return False
        elif abs(_mid(v) - (REST['lid4'] if c == 'lid4' else 0.0)) > tol:
            return False
    return all(keys[-1][1] == 'rest' for keys in hands.values())


def lay(sp, gface):
    """A gesture's face laid over the mood already in sp (changed in place): channels add (lids from the resting
    0.08), True/False ones set, and the total is cut at what Sam passed (cap). acting.person and the talking strip
    (notes/learn/acting-library/talkstrip.py) both lay faces this one way."""
    for c, v in gface.items():
        if isinstance(v, bool):
            sp[c] = v
            continue
        a = sp.get(c, 0.08 if c == 'lid4' else 0.0)
        v = v - 0.08 if c == 'lid4' else v
        if isinstance(a, tuple) or isinstance(v, tuple):
            a = a if isinstance(a, tuple) else (a, a)
            v = v if isinstance(v, tuple) else (v, v)
            sp[c] = tuple(x + y for x, y in zip(a, v))
        else:
            sp[c] = a + v
    return cap(sp, gface)


def cap(sp, channels):
    """Each named face channel cut to the largest any passed feeling uses (TOP): a gesture's face laid over a mood
    never goes past what Sam passed (Coplifting's gasp: startled slight + the startle's big face = 1.4 x big)."""
    for c in channels:
        if c not in TOP or c not in sp or isinstance(sp[c], bool):
            continue
        top = TOP[c]
        v = sp[c]
        if isinstance(v, tuple):
            sp[c] = tuple(max(-top, min(top, x)) for x in v)
        else:
            sp[c] = max(-top, min(top, v))
    return sp




def gesture(name):
    """One gesture: (view yaw, length s, {channel: keys}, face keys, {'L'/'R': hand keys}, what it is, plainly).
    'NAME slight' draws its face at half size (GSIZE); the body move is the same."""
    base, size = split_size(name)
    g = G()[base]
    k = GSIZE.get(size or 'clear', 1.0)
    if k == 1.0:
        return g
    def scaled(d):
        return {c: (v if isinstance(v, bool) or c == 'look' else
                    (tuple(x * k for x in v) if isinstance(v, tuple) else v * k)) for c, v in d.items()}
    return g[:3] + ([(t, scaled(d)) for t, d in g[3]],) + g[4:]


def apply(j, sp, g, t, scale=1.15):
    """Lay gesture g at t seconds from its start onto the joints j (changed in place) of the person sp drawn at
    `scale` (views.person's scale; 1.15 is a medium shot). Returns the face part: {channel: value} for the face
    channels the gesture moves (brows, lids, mouth, and the eyes' focus, look, head_dx). The arms go through
    acting.arm_keys by the 'g ...' places."""
    import acting as A
    yaw, _, ch, fk, hands, _ = g
    at = {c: keyed(k, t) for c, k in ch.items()}
    if 'nod px' in at:                         # a nod sized by the eyes' travel on screen (the nod Sam passed)
        per = A.screen_amount('nod', 'house', sp, scale, yaw) / A.SIZE_PX['house']
        at['nod'] = at.get('nod', 0.0) + per * at.pop('nod px')
    for sd in 'LR':                            # the shoulders up (-) or down; the arms ride (acting.pose's way)
        up = at.pop('sh' + sd, 0.0)
        if up:
            for jt in ('sh', 'el', 'wr'):
                x0, y0, z0 = j[jt + sd]
                j[jt + sd] = (x0, y0 + up * (1.0 if jt == 'sh' else 0.6), z0)
    size = dict(sw=sp.get('shoulders', 150), hw=sp.get('hw', 70))
    for sd, keys in hands.items():
        spec = [(tk, None if nm == 'rest' else A.place(nm, sd, size, A.PLACES)) for tk, nm in keys]
        A.arm_keys(j, sp, sd, t, spec)
    for c in ('nod', 'head_roll', 'head_dy', 'lean', 'bob'):
        if c in at:
            j[c] = j.get(c, 0.0) + at[c]
    face = face_at(fk, t) if fk else {}
    for c in ('head_dx', 'look', 'focus', 'focus_eyes'):     # focus: the front-on turn Sam passed (focus.py, C2)
        if c in at:
            face[c] = face.get(c, 0.0) + at[c]
    if 'focus' in at and 'focus_eyes' not in at:            # the face swings, the pupils ride with it (Sam's Y,
        face['focus_eyes'] = 0.0                             # 17 Dec): acting.pose holds them where the block put them
    return face


def pose(sp, g, t, scale=1.15):
    """(joints, face extras) for gesture g at t seconds from its start: a standing person with the gesture laid on."""
    import views as V
    j = V.standing(sp)
    return j, apply(j, sp, g, t, scale)


def main(argv):
    if argv[:1] == ['list']:
        for n in ALL:
            print(f"{n:12s} " + ', '.join(f"{c} {_mid(a):+.3g}..{_mid(b):+.3g}" for c, (a, b) in RANGE[n].items()))
        for n in ORDER:
            g = gesture(n)
            print(f"{n:14s} {g[1]:.1f} s, view {g[0]}, {g[5]}")
        return 0
    print(__doc__)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
