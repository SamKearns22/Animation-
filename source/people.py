#!/usr/bin/env python3
"""MAP  People from a description (ranking item 4; overnight chat 4, 14 Nov). A person is a short block of plain lines
(about 10-15) in the film's people file, `story/FILM-people.txt`; this kit turns each block into the engine's person
(views.person: every view, circle hands) and hangs the tested drawing parts (people_parts.py, lifted out of the film
files) on it. A mouth, a neck, ears, brows and eye bags come by default; the cast sheet and the checks come free.
No film imports this until Sam approves the kit (overnight run, answer 2).

THE LANGUAGE (one fact per line, or several on a line split by ' | '; colours are 'R G B' or a word in COLOURS)
    # who: Their name                  starts a person (who: one word, used in the film's code)
    like: OTHER                        start from another person in the file, then change what follows
    body: 1.78 m, shoulders 156, head 66 x 96, neck 1.1, hem 500, legs 1.2   (only the height is needed)
    skin: olive                        hair: crop, 40 32 28    (crop bald side bob long curly bun pony receding none); 'streaks C': curly strands of a
                                       second colour through the first (the goth's blue in purple, Milburn note 1)
    face: jaw_wide +0.04, nose_long ++, size 0.86   (pushes on the average face; + is one step, ++ two: STEPS)
    eyes: 90 110 130 | lips: 190 122 112 | brows: 150 140 132, width 4.4, thick 0.06
    beard: stubble 0.82 | beard: boxed 46 40 38 | beard: short 30 26 26 | glasses: 40 36 34 | freckles | lashes | piercings: brow, lip, nose
    outfit: suit navy, shirt white, tie 120 30 40 (or 'no tie'), trousers 50 50 56, sleeves .., shoes .., dress ..
            (suit, jumper, dress, blouse); 'open collar': the shirt open at the neck (chat 15)
    extras: wig, robe, officer, open shirt, crucifix, scarf, zip, flowers, crest, skirt   (parts that sit on top: EXTRAS)
    (Milburn, 17 Nov: `hair: curly, C, big` | `beard: pencil C` | `glasses: C, thick` | extras flowers (a jumper's
    knitted flowers), crest (a football shirt's badge and white collar trim))
    (GTA, 20 Nov: `outfit: ..., sleeves short` | extras palms (a leaf-print shirt), biker (a leather biker jacket over a
    white vest, gold chain), unicorn (a jumper's unicorn being sick rainbows), scoop (a fitted top's scoop neck and
    gold chain), headphones (over-ear, round the neck) | chat 9: `hair: crop, C, buzz` (a buzz cut), `hair: bun, C,
    messy` (curly hair piled in a messy high bun, curls loose by the face), `bangles` (both wrists) | `soft`: a young face, no eye bags | `hair: pony, C, loose`)
    (GTA characters chat, 20 Nov: `body: ..., build man|woman, arms 36 muscle` (body.FIGS: a man's taper, a woman's
    waist and hips; thicker, muscled arms) | `outfit: ..., shorts knee|crop, camo, fray, trainers` | extras vest (wide
    straps, LEONIDA print, silver chain), tank (thin straps, gold chain): sleeveless, on a skin body, bare arms)
  One outfit in every view (face tool chat 15): each extra and the open collar is drawn turned too (TURNED below):
    its front drawing wrapped round the turned body (views.WrapPen), its own back where it shows from behind (the
    belt, the sash, the scarf round the neck, the top's collar), a bespoke view where Sam has seen one (the open
    collar at three-quarter); the wig turns with the head (people_turned's 'wig'). Kittest outfit_every_view.
    seed: 92                           (only to keep an old film's picture exactly; new people leave it out)
  A real person (chat 4c; people_famous.py: Brand's way, every colour from here):
    head: measured references/FILM/likeness/NAME-card.json, push 1.6     (the likeness card's measures)
    tune: jaw_wide 25.0, nose_long 5.0 | deep set                         (how far each measure is pushed)
    hair: curls, 80 62 48, light 112 90 72, grey 156 146 136 (or: knot)   (long loose curls; pulled into a topknot)
    beard: full, moustache C, cheeks C, chin C, grain C
    mood NAME: brow 0.03, frown -0.01, lid 0.14, squint 0.45, mouth grin  (adds to the house moods, people_famous)
    look of: OTHER                     the same person in another look (Brand's four); the film knows them by one name
    head: part walliams                a bespoke head too much its own for lines (HEAD_PARTS; test only)
  A crowd (chat 4d; Blessed's press pack, 31 people from 16 lines): its lines apply to every member, and
    crowd: press                       starts it (the film asks for member i; s is the shot's seed; job what they do)
    hair (i+2s): short; bob; pony      member i takes item (i + 2s) of the list (any fact: skin, jacket, face...)
    when hair bob; long: body: 1.64 m  facts for the members that fit (when hair ..., when job tv; boom: ...)
    taller (7i+s): 0; 0.05 | seed: 600 + i | hair seed: 500 | hair colour: C | jacket: C | brows: darker hair 0.8
    trousers: darker jacket 0.6
  Crowds varied by default (craft change 1, 16 Nov): what a crowd's lines leave unsaid comes per member from EPR's
    mix (skin, haircut, build, hair colour, face, tops, trousers, shoes, a hat on some: varied() below). Its own lines:
    mix: paris | hats: 0.3 | count: 40 | same: top because WHY   (MIXES; a hat share; the crowd's size; alike on purpose)
  The pooled crowd pack (crowd pool chat 1, Sam 26 Nov): every film's crowds draw from one pool
    of every crowd look used before (POOL_*: pool_varied below); 'mix: pool PLACE' puts an older crowd on it;
    pooled(i, place) is one passer-by with no people file. Kittest crowd_pool.
  Turned heads (chat 4d; people_turned.py): every invented face turns with its own face card, colours, haircut,
    beard and glasses (Blessed's press pack's way); before, the side and back were the engine's plain head.

    python3 source/people.py sheet FILM OUT.jpg          front, side, back of everyone in the file, true heights
    python3 source/people.py describe FILM               the film's people, as the page shows them

Map: colours 55 | steps 70 | parse 81 (a crowd's lines 129, member 166) | the engine's person 324 (a real person
     366; crowds 391) | install 401 (each look's head and torso 437; faults 454) | sheet 464 |
     lines for the page 643 | main 655
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)

# ---------------------------------------------------------------------------------------------- colours
COLOURS = {   # the house's skin tones (burnham) and plain words for clothes and hair
    'pale': (246, 208, 188), 'pink': (240, 196, 178), 'olive': (226, 184, 150), 'brown': (176, 120, 86),
    'deep': (120, 78, 56), 'navy': (34, 40, 62), 'charcoal': (46, 46, 54), 'black': (22, 20, 22),
    'white': (246, 246, 246), 'grey': (134, 136, 140), 'red': (170, 26, 34), 'blonde': (214, 184, 120),
    'ginger': (150, 70, 40), 'dark brown': (62, 42, 32), 'light brown': (150, 108, 66), 'silver': (196, 192, 186)}
HAIR_STYLES = ('crop', 'bald', 'side', 'bob', 'long', 'curly', 'bun', 'pony', 'receding', 'none', 'curls', 'knot',
               'short', 'shag', 'slick', 'taper', 'fringe')    # (note 59: the last three, men's professional cuts)
FAMOUS_HAIR = ('curls', 'knot')     # a measured head's hair (people_famous): long loose curls, or pulled into a topknot
BEHIND = {'crop': 'crop', 'bald': 'bald', 'side': 'side', 'bob': 'bob', 'long': 'long', 'curly': 'wavy', 'bun': 'crop',
          'pony': 'crop', 'receding': 'bald', 'none': 'bald', 'curls': 'wavy', 'knot': 'crop', 'short': 'crop',
          'shag': 'long', 'slick': 'crop', 'taper': 'crop', 'fringe': 'crop'}   # the engine's hair for the side and back views
OUTFITS = ('suit', 'jumper', 'dress', 'blouse')
DEFAULTS = dict(hw=66, hh=96, head_dy=10, full=True, pose='custom', shoulders=150, height=1.75, shoe=(30, 26, 24),
                trousers=(50, 50, 56), shirt=(246, 246, 246), tie=None)

# ---------------------------------------------------------------------------------------------- steps
# One '+' on a face measure: about a sixth of how far real faces differ (likeness cards); slopes and tilts in degrees.
STEPS = {'brow_slope': 3.0, 'eye_tilt': 3.0, 'eye_size': 0.01, 'eye_open': 0.02, 'lip_top': 0.01, 'lip_low': 0.01,
         'philtrum': 0.01, 'brow_high': 0.05}
STEP = 0.04


class DescriptionError(ValueError):
    pass


# ---------------------------------------------------------------------------------------------- parse
def colour(s):
    s = s.strip().lower()
    if s in COLOURS:
        return COLOURS[s]
    n = re.findall(r'-?\d+', s)
    if len(n) != 3:
        raise DescriptionError(f'not a colour: {s!r} (three numbers or one of {", ".join(COLOURS)})')
    return tuple(int(v) for v in n)


def _num(s):
    s = s.strip()
    if re.fullmatch(r'[+-]+', s):
        return None, len(s) * (1 if s[0] == '+' else -1)
    return float(s), None


def parse(text):
    """The film's people file -> {who: description dict} in the order written."""
    people, cur = {}, None
    for n, raw in enumerate(text.split('\n'), 1):
        line = raw.split('  #')[0].rstrip()
        if not line.strip():
            continue
        m = re.match(r'#\s*(\w+)\s*:\s*(.+)$', line)
        if m:
            cur = people[m.group(1)] = dict(who=m.group(1), name=m.group(2).strip(), _lines=[])
            continue
        if line.lstrip().startswith('#'):
            continue
        if cur is None:
            raise DescriptionError(f'line {n}: no person yet ("# who: Name" starts one)')
        cur['_lines'].append(line.strip())
        if cur.get('crowd') is not None and _crowd_line(cur, line.strip(), n):
            continue
        for fact in line.split(' | '):
            key, _, val = fact.partition(':')
            key = key.strip().lower()
            try:
                _fact(cur, key, val.strip(), people)
            except DescriptionError as e:
                raise DescriptionError(f'line {n} ({cur["who"]}): {e}')
            except (ValueError, IndexError) as e:
                raise DescriptionError(f'line {n} ({cur["who"]}): {fact.strip()!r}: {e}')
    return people


CYCLE = re.compile(r'^([a-z ]+?)\s*\(([0-9is+ ]+)\)\s*:\s*(.*)$')
WHEN = re.compile(r'^when\s+(\w+)\s+([^:]+):\s*(.+)$')


def _formula(f):
    """'3i+s' -> (3, 1): member i of a crowd takes item (3i + s) of a list (s: the shot's seed)."""
    a = b = 0
    for term in f.replace(' ', '').split('+'):
        m = re.fullmatch(r'(\d*)([is])', term)
        if not m:
            raise DescriptionError(f'({f}): a sum of i and s terms, like (3i+s)')
        k = int(m.group(1) or 1)
        a, b = (a + k, b) if m.group(2) == 'i' else (a, b + k)
    return a, b


def _crowd_line(cur, line, n):
    """A crowd's own lines, kept to apply per member: 'FACT (3i+s): item; item; ...' (member i takes one item) and
    'when hair bob; long: FACTS' / 'when job tv: FACTS' (applied to the members it fits). True if it was one."""
    m = WHEN.match(line)
    if m:
        facts = []
        for fact in m.group(3).split(' | '):
            c = CYCLE.match(fact.strip())
            facts.append((c.group(1).strip(), _formula(c.group(2)), [q.strip() for q in c.group(3).split(';')])
                         if c else (fact.partition(':')[0].strip() if ':' in fact else fact.split(' ')[0],
                                    None, [fact.partition(':')[2].strip() if ':' in fact
                                           else fact.strip().partition(' ')[2]]))
        cur['crowd']['when'].append((m.group(1), {q.strip() for q in m.group(2).split(';')}, facts))
        return True
    c = CYCLE.match(line)
    if c:
        cur['crowd']['cycle'].append((c.group(1).strip(), _formula(c.group(2)), [q.strip() for q in c.group(3).split(';')]))
        return True
    return False


# ------------------------------------------------------------------------------- crowds varied by default
# Craft change 1 (Sam's Y on the kit, 16 Nov; 11+ sameness notes, F15/F16 repeated, Blessed's bald heads): every crowd
# comes out varied unless its lines say otherwise. What a crowd's lines leave unsaid is filled per member from
# European Protests, Ranked's tested mix (protest_tiers_cast: SKINS, CITY_MIX, DRESS['t4'], T4_HATS, the marchers'
# faces and builds), the same member the same in every shot. Lines a crowd may add:
#     mix: paris        (or: light .5, olive .3, brown .2)   the place's skins (MIXES), else 'mixed'; the check tests it
#     hats: 0.3         the share in a beanie or cap (default .22; bald heads may go bare: Sam, 16 Nov); 'hats: 0' none
#     count: 40         how many the film draws (the check's crowd size; default 24)
#     same: hat, top because riot police wear one uniform    keys left alike on purpose (the check lets them be)
KIT_HATS_ALL = {'hardhat': [(246, 246, 240), (244, 204, 32), (240, 128, 28), (246, 246, 240), (40, 96, 170)]}
#     hats: hardhat     everyone in a site hard hat (white, yellow, orange, white, blue round the crowd: people_hats)
SKIN_TONES = {'light': [(236, 200, 176), (226, 186, 158)], 'olive': [(204, 160, 120), (190, 146, 106)],
              'tan': [(172, 124, 88)], 'brown': [(140, 96, 66)], 'dark': [(108, 72, 50), (86, 58, 42)],
              'sasian': [(160, 112, 78)]}
MIXES = {'barcelona': {'light': .72, 'olive': .16, 'tan': .07, 'brown': .03, 'dark': .02},
         'frankfurt': {'light': .46, 'olive': .24, 'tan': .12, 'brown': .06, 'dark': .07, 'sasian': .05},
         'paris': {'light': .55, 'olive': .17, 'tan': .07, 'brown': .07, 'dark': .12, 'sasian': .02},
         'tirana': {'light': .55, 'olive': .40, 'tan': .05},
         'london': {'light': .54, 'olive': .1, 'tan': .06, 'brown': .06, 'dark': .13, 'sasian': .11},
         'miami': {'light': .30, 'olive': .30, 'tan': .15, 'brown': .10, 'dark': .13, 'sasian': .02},   # GTA (Vice City), 20 Nov: Miami-Dade, mostly Hispanic
         'santaclara': {'light': .46, 'sasian': .30, 'olive': .14, 'tan': .05, 'dark': .05},   # Huang-derful, 5 Dec: NVIDIA's staff in the news photos of his return
         'mixed': {'light': .55, 'olive': .15, 'tan': .08, 'brown': .07, 'dark': .1, 'sasian': .05}}
TOPS = [((26, 26, 30), .2), ((54, 56, 60), .12), ((34, 38, 56), .08), ((88, 90, 94), .08), ((168, 168, 164), .07),
        ((66, 68, 54), .07), ((156, 34, 38), .09), ((226, 224, 216), .06), ((62, 86, 128), .07), ((150, 118, 76), .06),
        ((96, 36, 48), .05), ((40, 92, 70), .05)]
LEGS = [((30, 30, 34), .3), ((58, 74, 110), .3), ((88, 88, 92), .18), ((156, 156, 154), .12), ((96, 84, 62), .1)]
SHOES = [((236, 236, 232), .45), ((22, 22, 24), .4), ((120, 120, 124), .08), ((150, 40, 40), .07)]
HATS = ((24, 24, 26), (80, 82, 86), (34, 40, 62), (156, 34, 38), (226, 224, 216), (110, 32, 40), (66, 68, 54),
        (186, 146, 52), (40, 92, 70), (150, 118, 76))      # the 10-colour round (A17): 3 steps round it per member
FACES = ['face_wide 0.04, jaw_wide 0.05', 'face_wide -0.04, chin_long 0.02', '', 'jaw_wide 0.07', 'face_wide 0.05',
         'face_wide -0.03', 'jaw_wide 0.03', 'face_wide -0.05, jaw_wide -0.05']
MEN_HAIR = [('short', .26), ('crop', .22), ('side', .16), ('curly', .1), ('receding', .1), ('bald', .08), ('long', .08)]
WOMEN_HAIR = [('bob', .3), ('long', .3), ('pony', .2), ('bun', .1), ('curly', .1)]
WOMEN = ('bob', 'pony', 'bun')          # cuts the kit gives women (long and curly: either)
SAID = {'skin': 'skin', 'hair': 'hair', 'hair colour': 'hair_c', 'face': 'face', 'body': 'body', 'taller': 'taller',
        'outfit': 'outfit', 'jacket': 'outfit', 'trousers': 'trousers', 'shoes': 'shoes', 'hair seed': 'hair_seed',
        'brows': 'brows', 'glasses': 'glasses', 'beard': 'beard', 'lashes': 'lashes', 'lips': 'lips'}
# The old-or-new switches (BEFORE_DEFAULTS, BEFORE_SEX, BEFORE_SEATED, BEFORE_BODY, BEFORE_BOB, BEFORE_POOL) named
# the finished films that kept an older drawing. Tool audit chat 4 (3 Dec; Sam, 2 Dec: "ensure that all future films
# are not touching old ideas and old code"): every finished film is drawn again from its saved copy (freeze.py), so
# the kit has one way only: every film's people say woman or man, sit on R7's lower body and the body tool, take the
# crowd defaults and the pooled pack, and wear the solid bob. The lists, word for word, with the load and crowds they
# steered, are in source/people_before.py, for the finished films' own files only (it goes to the store with them).


def old_cast(film):
    """A finished film (source/freeze.py's list) whose people file was written before every person said woman or man:
    it is drawn again only from its saved copy, so the live kit and its checks never load it (tool audit chat 4,
    3 Dec; this replaces the BEFORE_SEX list's use by the handover and the tool health checks)."""
    import freeze
    if film not in freeze.load() or not os.path.exists(people_file(film)):
        return False
    ds = parse(open(people_file(film)).read())
    return any(not d.get('sex') for d in ds.values() if 'crowd' not in d)


def seat_r7(film):
    """Does this film draw seated people with R7's lower body? Every film does (the old side is stored)."""
    return True


# R7's seated body tool (mode 'body': the measured 3D body under the posted outfit, guides/pose-kits.md) switched on
# person by person, once proven on them in this film's poses (rule 91). Open Wounds chat 27 (Sam, 26 Nov: "These
# fixes were built specifically for Open Wounds ... Implement."): May on the office chair; then (Sam, 26 Nov: "just
# put those two characters in the scene now as quickly as possible"): Kemi standing on the site, Blair in his
# armchair. Crowds stay on the house drawing.
SEAT_BODY = {'brexit-is-done': ('may', 'kemi', 'blair'), 'patriots5': ('tommo',)}   # tommo: Sam, 29 Nov, "not a strong impression of a lap"
# Every NEW film's named people are on the body tool from the start (Disgraced, Sam 29 Nov, on the knee lumps: "The
# sitting issue shouldn't be there -- that's why we have the sitting kit"). Why it was missed: the body tool (Sam's
# default for new poses since 26 Nov) was switched on film by film in SEAT_BODY, nothing put a new film on it, and no
# check asked; Huw and the journalist sat on the older leg drawing (short round thighs, spikes at the hip). Films with
# a people file before 29 Nov kept what they had until tool audit chat 4 (3 Dec): now every film; crowds stay on the
# house drawing.
# Right first time, limit 1 (4 Dec): a new film's arms join the shoulder as one part (limbs.ONE_LINE: no faded V
# where the arm's line came in over the body); films with a people file before then keep their drawing (DWP'd is in
# Sam's review; Huang, a new film, takes it)
BEFORE_ONE_LINE = ('blessed', 'brexit-is-done', 'disgraced', 'dwpd', 'facetool', 'grand-theft-autism', 'milburn',
                   'patriots5', 'protest-tiers')
# Right first time, limit 2 (4 Dec; Patriot 5 notes 29, 37, 40: the arm through his head, given three times): a new
# film's arms are judged against the head from the 3D pose (views_d.over_head_mask, out_of_head); films before keep
# their drawing (their shots set j['on_face'] / j['arm_front'] by hand)
BEFORE_ARM_DEPTH = BEFORE_ONE_LINE
# R7 chat 17 (Sam, 5 Dec: "Y, finish the seated legs"): a new film's seated trousers span the knee's hollows
# (solid_seat._knee_cloth: no V behind the knee, no dent at the thigh's end, no notch on the shin); every film with a
# cast before then keeps its legs as drawn (no approved picture moves)
BEFORE_KNEE_CLOTH = BEFORE_ONE_LINE + ('huang', 'huangderful')
# R6 (Sam's Y, 17 Dec: "Coplifting takes the new turned heads, finished films keep their look"): the turned heads
# fixed in the shared drawing (the back collar at the chin, the hair round the head and at the nape, one glasses
# drawing with arms, the far edge's hair, pale hair inked, the side-on lips, beard and bob); every film cast before
# keeps its drawing (notes/r6-turned-heads.md)
BEFORE_TURNED_R6 = ('blessed', 'brexit-is-done', 'disgraced', 'dwpd', 'facetool', 'grand-theft-autism', 'huang',
                    'huangderful', 'milburn', 'patriots5', 'protest-tiers')
# The real tie (Vetoed note 2, Sam 17 Dec: "Phenomenal work ... add this tie into our shared kits"): a new film's men
# in a suit and tie wear a real one (body.real_tie: the collar round the neck, its points over a tapering knot, the
# blade widening and running on behind the jacket's button); every film with a people file before then keeps its ties
BEFORE_REAL_TIE = BEFORE_KNEE_CLOTH + ('coplifting',)
# R22 arms (Sam's Y, 17 Dec: "build the trial's arm into the kit for new films only"; notes/r22-arms.md): a new
# film's arm is sized from the measured body per view and shows whole from the shoulder's top (limbs.R22,
# limbs.r22_arm_w); every film with a cast before then keeps its arms as drawn.
BEFORE_ARM_R22 = BEFORE_REAL_TIE + ('vetoed',)
# R1 body shapes, step 2 (Sam's "Y", 18 Dec; notes/plans/r1-body-shapes.md): a new film's described body is drawn
# by bodyshape's own tools (arms round the body in any pose, men's legs out to the hem, turned from width and depth,
# seated legs and seat from the description, 'arms N muscle' at bodyshape.MUSCLE_R22 on the R22 arm); every film
# with a cast before then keeps its drawing.
BEFORE_BODY_R1 = BEFORE_ARM_R22
# The grown hairline (Sam's Y, 19 Dec: "apply to Dumbsday and existing hair kits too (in that order)"; House of
# Commons note 1, the hair "sort of like they are wearing a wig"): a new film's solid hair grows from the skin
# (hair3d.for_person lays hair3d.GROWN on the cut: the hairline thin in the hair's dark, a soft shadow under it, a
# longer thinning edge); every film cast before then keeps its hair as passed. Dumbsday (not yet posted) takes it.
BEFORE_GROWN_HAIR = BEFORE_BODY_R1
# The solid tipped head on every nod and lean (Sam, 19 Dec: "Why would our characters use an 'older' anything? The
# rule is that we are always using our most up to date kits"): the head-tip kit (note 32, views_d._tips) was left
# behind a per-pose switch (j['tip3d']), so a new film's nods fell back to the flat bend (views.Pitched) and the solid
# hair, laid on by three corners, left the crown bald behind it. A new film's people all carry it; films cast before
# keep their passed heads.
BEFORE_TIP3D = BEFORE_GROWN_HAIR
BEFORE_BODY = ('blessed', 'brexit-is-done', 'facetool', 'grand-theft-autism', 'milburn', 'patriots5', 'protest-tiers')
BODY_SPEC = dict(seat_solid='body', turned_curves=0.0, turned_bust=0.6)   # the spec Sam passed on the c15 sheets
STAND_BODY = {'brexit-is-done': ('kemi',)}      # standing on the body tool (the pose test's spec: stand_solid,
#                                                 legs_soft: each leg one soft mass, no crease ticks at a bent knee)


def seat_body(sp):
    """Put one person on the seated body tool, with the spec Sam passed (R7 chat 10/15: the turned torso hangs
    straight like the boxy jacket, a very small bust bump). A person's own turned_* numbers win."""
    sp['seat_r7'] = True
    for k, v in BODY_SPEC.items():
        sp.setdefault(k, v)
    return sp


SEXED = {'woman': dict(figure='female', shoulders=138, arm_w=27.0),
         'man': {}}
BODY_KEYS = ('shoulders', 'figure', 'arm_w', 'arm_bulge', 'bottom', 'leg_k', 'jacket_hem')


def _sexed(sp, d):
    """The woman's body for a person marked `woman`: what the body line leaves unsaid comes from SEXED."""
    for k, v in SEXED.get(d.get('sex'), {}).items():
        if k not in d:
            sp[k] = v
    if d.get('sex'):
        sp['sex'] = d['sex']
    return sp


def _said(d):
    """The facts a crowd's own lines give (plain, cycled or per 'when'): the defaults leave these alone."""
    out = set()
    for line in d.get('_lines', ()):
        w = WHEN.match(line)
        for fact in (w.group(3) if w else line).split(' | '):
            c = CYCLE.match(fact.strip())
            key = c.group(1).strip() if c else fact.partition(':')[0].strip().lower()
            out.add(SAID.get(key, key))
    return out | {k for keys, _ in d.get('crowd_same', ()) for k in keys}


def _pick(r, opts):
    return opts[int(r.choice(len(opts), p=[w for _, w in opts]))][0] if abs(sum(w for _, w in opts) - 1) < 1e-6 \
        else opts[int(r.choice(len(opts), p=[w / sum(q for _, q in opts) for _, w in opts]))][0]


def _cycle_sex(d, i, s=0):
    """'woman' or 'man' when the crowd's own body line names it for member i (else None)."""
    for key, form, items in d.get('crowd', {}).get('cycle', ()):
        if key == 'body':
            val = items[0] if form is None else items[(form[0] * i + form[1] * s) % len(items)]
            words = [w.strip() for w in str(val).split(',')]
            if 'woman' in words: return 'woman'
            if 'man' in words: return 'man'
    return None


def varied(d, m, i):
    """Member i's defaults for what the crowd's lines leave unsaid (EPR's mix; the same member in every shot)."""
    import zlib
    import numpy as np
    if d.get('crowd_pool'):
        return pool_varied(d, m, i)
    said = _said(d)
    r = np.random.default_rng(zlib.crc32(f"{d['crowd']['kind']}-{i}".encode()))
    mix = d.get('crowd_mix') or MIXES['mixed']
    g = list(mix)[int(r.choice(len(mix), p=np.array(list(mix.values())) / sum(mix.values())))]
    if 'skin' not in said:
        m['skin'] = SKIN_TONES[g][int(r.integers(len(SKIN_TONES[g])))]
    woman = r.random() < .45
    told = _cycle_sex(d, i)                           # Huang-derful, 5 Dec: the crowd's own `body (i): ..., woman` decides
    if told:                                          # (the mix's own pick gave a woman a beard and a bald head)
        woman = told == 'woman'
    if d.get('crowd_sex') and 'body' not in said:     # Open Wounds: a crowd woman gets the woman's body
        m['sex'] = 'woman' if woman else 'man'
    if 'hair' not in said:
        m['hair_style'] = _pick(r, WOMEN_HAIR if woman else MEN_HAIR)
    woman = m.get('hair_style') in WOMEN or (woman and m.get('hair_style') in ('long', 'curly'))
    if 'hair_c' not in said:
        darker = g != 'light' or m.get('skin', (0,))[0] < 215
        q = r.random()
        m['hair_c'] = ((22, 18, 16) if q < .6 else (40, 30, 24)) if darker else \
            (34, 28, 24) if q < .4 else (70, 50, 34) if q < .72 else (110, 80, 50) if q < .86 else \
            (196, 160, 96) if q < .94 else (150, 146, 140)
    if 'hair_seed' not in said and 'strand_seed' not in m:
        m['strand_seed'] = 500 + i % 40
    if 'brows' not in said:
        m['brows_dk'] = .8
    if 'face' not in said:
        f = FACES[(3 * i) % len(FACES)]
        if f:
            _fact(m, 'face', f, {})
        m.setdefault('face_m', {})['nose_long'] = round(float(r.uniform(-.04, .05)), 3)
    if 'body' not in said:
        if woman:
            m.update(height=round(float(r.uniform(1.56, 1.72)), 2), shoulders=int(r.integers(134, 146)), hw=62, hh=94)
        else:
            m.update(height=round(float(r.uniform(1.66, 1.88)), 2), shoulders=int(r.integers(146, 166)), hw=66, hh=94)
    if 'taller' not in said and 'body' in said:
        m['taller'] = float(r.choice([-.05, -.02, 0, .03, .06]))
    if woman and 'lashes' not in said:
        m['lashes'] = True
        if 'lips' not in said:
            m['lips'] = (178, 84, 86)
    if not woman and 'beard' not in said and r.random() < .2:
        m['stub'] = .84
    if 'glasses' not in said and r.random() < .08:
        m['glasses'] = (40, 36, 34)
    if 'outfit' not in said:
        top = _pick(r, TOPS)
        m.update(outfit='jumper', jacket=top, sleeve=top, shirt=top if r.random() < .5 else (236, 236, 232), tie=None)
    if 'trousers' not in said:
        m['trousers'] = _pick(r, LEGS)
    if 'shoes' not in said:
        m['shoe'] = _pick(r, SHOES)
    share = d.get('crowd_hats', .22)
    if d.get('crowd_hat_kind') and 'hat' not in said:           # one kind for all (a site's hard hats, Open Wounds)
        m['kit_hat'] = d['crowd_hat_kind']
        c = KIT_HATS_ALL[d['crowd_hat_kind']][i % len(KIT_HATS_ALL[d['crowd_hat_kind']])]
        m['hat_c'] = (c, tuple(int(v * .72) for v in c))
    elif 'hat' not in said and share and m.get('hair_style') not in ('bob', 'pony', 'bun', 'long') and r.random() < share:
        m['kit_hat'] = 'beanie' if r.random() < .55 else 'cap'
        c = HATS[(3 * i) % len(HATS)]
        m['hat_c'] = (c, tuple(int(v * .72) for v in c))
    return m


# ------------------------------------------------------------------------------------- the pooled crowd pack
# Sam, 26 Nov: "Open up the crowd pack to all of the combinations that we've used before across all cities. So if we
# have generic people in any of our films, you can just make them from a generic pooled crowd pack." Every crowd look
# used before, in one pool: the kit's EPR mix above, Blessed's press pack, EPR's marchers (t1-t4) and tourists, GTA's
# walkers and cops, Open Wounds' workers and guests (their story/*-people.txt crowd lines). A crowd takes it with
#     mix: pool london          (or 'mix: pool': the mixed skins) the pool's looks, the place's skins and dress
# and every crowd takes it by default (its own 'mix: PLACE' still picks the skins). What
# the crowd's lines say still wins; the sameness check still runs. pooled(i, place) gives one person with no people
# file (a test scene's passer-by: CLAUDE.md "People in tests"). Kittest crowd_pool.
POOL_SKINS = {g: list(v) for g, v in SKIN_TONES.items()}          # the kit's tones, and the named ones crowds used
for _g, _w in (('light', 'pale'), ('light', 'pink'), ('olive', 'olive'), ('tan', 'brown'), ('dark', 'deep')):
    POOL_SKINS[_g].append(COLOURS[_w])
POOL_HAIR = dict(
    men=[('short', .2), ('crop', .17), ('crop buzz', .06), ('side', .14), ('curly', .11),
         ('receding', .1), ('bald', .08), ('long', .06), ('short', .08)],
    women=[('bob', .24), ('long', .22), ('pony', .14), ('pony high', .04), ('pony loose', .04), ('bun', .08),
           ('bun messy', .05), ('curly', .13), ('short', .06)])
# Left out: Milburn's 'big' curls (drawn big from the front only; turned they shrink to a plain curly: learn first).
POOL_HAIR_C = dict(        # (colour, weight): every crowd's hair colours (dark: for darker skins; all: anyone)
    dark=[((22, 18, 16), .3), ((30, 24, 22), .2), ((28, 24, 22), .1), ((40, 30, 24), .15), ((30, 26, 24), .1),
          ((40, 32, 28), .15)],
    all=[((34, 28, 24), .14), ((58, 44, 36), .1), ((52, 40, 32), .08), ((70, 50, 34), .1), ((40, 32, 28), .06),
         ((110, 70, 46), .07), ((100, 64, 42), .06), ((110, 80, 50), .06), ((120, 80, 50), .05), ((150, 110, 70), .05),
         ((140, 100, 64), .04), ((196, 160, 96), .04), ((196, 160, 100), .03), ((180, 150, 100), .02),
         ((150, 70, 40), .03)])
POOL_GREYS = [(150, 146, 140), (170, 166, 162), (180, 170, 160), (196, 196, 192)]   # older heads (Blessed, EPR)
POOL_FACES = FACES + ['face_wide 0.05, jaw_wide 0.06', 'jaw_wide 0.08', 'face_wide 0.06', 'face_wide -0.02',
                      'jaw_wide +0.05, face_wide +0.04', 'jaw_wide +0.03, chin_long +0.02', 'jaw_wide +0.06, face_wide +0.05']
POOL_TOPS = dict(          # (colour, weight); 'bright' weighs more in a warm place (POOL_PLACES)
    plain=TOPS + [((34, 40, 62), .06), ((46, 46, 54), .06), ((110, 40, 50), .04), ((70, 90, 120), .04),
                  ((90, 96, 80), .04), ((150, 120, 90), .04), ((60, 60, 70), .04), ((40, 42, 48), .03),
                  ((52, 56, 50), .03), ((30, 34, 44), .03), ((40, 44, 56), .03), ((70, 30, 34), .03), ((50, 56, 48), .03),
                  ((186, 70, 40), .03), ((60, 90, 140), .03), ((220, 210, 190), .03), ((120, 40, 90), .02),
                  ((40, 50, 80), .03), ((150, 40, 40), .03), ((230, 226, 216), .02), ((80, 90, 70), .03),
                  ((120, 100, 70), .03), ((60, 56, 50), .03), ((44, 50, 60), .03), ((90, 80, 66), .03),
                  ((226, 220, 204), .02), ((34, 44, 78), .03), ((26, 26, 28), .02), ((26, 28, 34), .02),
                  ((30, 30, 32), .02), ((30, 30, 34), .02), ((34, 34, 40), .02), ((40, 44, 40), .02),
                  ((46, 48, 54), .02), ((80, 30, 30), .02), ((90, 84, 70), .02)],
    bright=[((236, 120, 140), 1), ((90, 190, 200), 1), ((250, 220, 120), 1), ((240, 240, 236), 1), ((120, 200, 150), 1),
            ((230, 150, 90), 1), ((60, 90, 150), 1), ((200, 120, 200), 1), ((92, 160, 210), 1), ((236, 120, 150), 1)])
POOL_LEGS = LEGS + [((40, 40, 46), .1), ((54, 58, 72), .08), ((70, 66, 58), .06), ((62, 66, 72), .05),
                    ((46, 52, 70), .05), ((92, 90, 70), .04), ((70, 72, 64), .04), ((150, 170, 200), .04),
                    ((236, 230, 214), .03), ((196, 170, 130), .04), ((196, 176, 128), .03)]
POOL_SHOES = SHOES + [((30, 28, 26), .1), ((24, 20, 18), .06), ((70, 52, 36), .06), ((96, 70, 44), .04),
                      ((40, 36, 32), .05), ((240, 240, 236), .06)]
POOL_LIPS = [(178, 84, 86), (200, 96, 110), (190, 122, 112), (170, 90, 90)]
POOL_PLACES = {'miami': dict(bright=.55, short=.7), 'barcelona': dict(bright=.15, short=.15),
               'tirana': dict(bright=.08, short=.1)}                 # else: bright .08, no short sleeves
# Kit limit (crowd pool chat 1): the short sleeve turned to three-quarter keeps a square corner on the far shoulder (GTA's
# walkers show it too, posted): short sleeves stay to warm places until the sleeve's turned drawing is learned.
POOL_DRESS = dict(suit=.12, glasses=.1, stubble=.22, grey=.08, hats=.22)   # shares: a jacket over a shirt (Blessed's
#                                                                          press), glasses, stubble, grey hair, a hat


def pool_varied(d, m, i):
    """Member i's look from the pooled pack (what the crowd's lines leave unsaid), the same member in every shot."""
    import zlib
    import numpy as np
    said = _said(d)
    m['pony_edge'] = True                            # a turned ponytail hangs from the head's back edge (people_turned)
    r = np.random.default_rng(zlib.crc32(f"pool-{d['crowd']['kind']}-{i}".encode()))
    mix = d.get('crowd_mix') or MIXES['mixed']
    place = POOL_PLACES.get(d.get('crowd_place'), dict(bright=.08, short=0))
    g = list(mix)[int(r.choice(len(mix), p=np.array(list(mix.values())) / sum(mix.values())))]
    if 'skin' not in said:
        m['skin'] = POOL_SKINS[g][int(r.integers(len(POOL_SKINS[g])))]
    woman = r.random() < .47
    told = _cycle_sex(d, i)                          # the crowd's own `body (i): ..., woman` decides (Huang-derful, 5 Dec)
    if told:
        woman = told == 'woman'
    if d.get('crowd_sex') and 'body' not in said:
        m['sex'] = 'woman' if woman else 'man'
    if 'hair' not in said:
        cut = _pick(r, POOL_HAIR['women' if woman else 'men']).split(' ')
        m['hair_style'] = cut[0]
        for q in cut[1:]:                            # the GTA and Milburn cuts: buzz, big curls, high or loose pony, messy bun
            if q == 'big':
                m['hair_big'] = 1.5
            elif q == 'high':
                m['pony_high'] = True
            else:
                m['hair_' + q] = True
    older = r.random() < POOL_DRESS['grey']
    if 'hair_c' not in said:
        darker = g not in ('light',) or m.get('skin', (0,))[0] < 215
        m['hair_c'] = POOL_GREYS[int(r.integers(len(POOL_GREYS)))] if older else \
            _pick(r, POOL_HAIR_C['dark' if darker else 'all'])
    if m.get('hair_style') == 'bald' and 'hair_c' not in said:
        m['hair_c'] = (128, 120, 114)                # Blessed's bald press: the stubble ring's colour
    if 'hair_seed' not in said and 'strand_seed' not in m:
        m['strand_seed'] = 500 + i % 40
    if 'brows' not in said:
        m['brows_dk'] = .8
    if 'face' not in said:
        f = POOL_FACES[(3 * i + int(r.integers(2))) % len(POOL_FACES)]
        if f:
            _fact(m, 'face', f, {})
        m.setdefault('face_m', {})['nose_long'] = round(float(r.uniform(-.04, .05)), 3)
    if 'body' not in said:
        if woman:
            m.update(height=round(float(r.uniform(1.55, 1.74)), 2), shoulders=int(r.integers(134, 146)), hw=62, hh=94)
        else:
            m.update(height=round(float(r.uniform(1.64, 1.90)), 2), shoulders=int(r.integers(146, 168)), hw=66, hh=94)
    if 'taller' not in said and 'body' in said:
        m['taller'] = float(r.choice([-.05, -.02, 0, .03, .06, .08]))
    if woman and 'lashes' not in said:
        m['lashes'] = True
        if 'lips' not in said:
            m['lips'] = POOL_LIPS[int(r.integers(len(POOL_LIPS)))]
    if not woman and 'beard' not in said and r.random() < POOL_DRESS['stubble']:
        m['stub'] = .84
    if 'glasses' not in said and r.random() < POOL_DRESS['glasses']:
        m['glasses'] = (40, 36, 34)
    if 'outfit' not in said:
        top = _pick(r, POOL_TOPS['bright'] if r.random() < place['bright'] else POOL_TOPS['plain'])
        if r.random() < POOL_DRESS['suit']:          # a jacket over a shirt, open neck (Blessed's press pack)
            m.update(outfit='suit', jacket=top, sleeve=top, shirt=(236, 236, 232), tie=None)
        else:
            m.update(outfit='jumper', jacket=top, sleeve=top, shirt=top if r.random() < .5 else (236, 236, 232),
                     tie=None)
        if m['outfit'] == 'jumper' and r.random() < place['short']:   # GTA's walkers: short sleeves in the warm
            _fact(m, 'outfit', m['outfit'] + ', sleeves short', {})
            m['jacket'] = m['sleeve'] = top
    if 'trousers' not in said:
        m['trousers'] = _pick(r, POOL_LEGS)
    if 'shoes' not in said:
        m['shoe'] = _pick(r, POOL_SHOES)
    share = d.get('crowd_hats', POOL_DRESS['hats'])
    if d.get('crowd_hat_kind') and 'hat' not in said:
        m['kit_hat'] = d['crowd_hat_kind']
        c = KIT_HATS_ALL[d['crowd_hat_kind']][i % len(KIT_HATS_ALL[d['crowd_hat_kind']])]
        m['hat_c'] = (c, tuple(int(v * .72) for v in c))
    elif 'hat' not in said and share and m.get('hair_style') not in ('bob', 'pony', 'bun', 'long') and \
            not m.get('hair_big') and r.random() < min(1.0, share * 1.8):   # the share of the whole crowd: only
        #                                                              short cuts wear one, so their own share is higher
        m['kit_hat'] = 'beanie' if r.random() < .55 else 'cap'
        c = HATS[(i + i // 10) % len(HATS)]          # one step round per member, a jump each ten (no two alike nearby)
        m['hat_c'] = (c, tuple(int(v * .72) for v in c))
    return m


def pooled(i, place='mixed', kind='pool', film=None):
    """One person from the pooled pack with no people file: member i of a bare pooled crowd at this place (a test
    scene's passer-by). The same i and place give the same person. Call install() before drawing (head_faults)."""
    d = parse(f'# {kind}: Passer-by\ncrowd: {kind}\nmix: pool {place}\n')[kind]
    d.update(crowd_defaults=True, crowd_sex=True, seat_r7=seat_r7(film or 'pool'))
    return crowd_person(d, i)


def member(d, i, s=0, job=None):
    """Crowd member i (s: the shot's seed; job: what the film has them doing) -> their own description."""
    cr = d['crowd']
    m = {k: (dict(v) if isinstance(v, dict) else v) for k, v in d.items() if k != 'crowd'}
    m["name"] = f"{d['name'].split('(')[0].strip()} {i + 1}"
    if d.get('crowd_defaults', True):
        varied(d, m, i)

    def apply(key, form, items):
        val = items[0] if form is None else items[(form[0] * i + form[1] * s) % len(items)]
        if val:
            _fact(m, key, val, {})
    for key, form, items in cr['cycle']:
        apply(key, form, items)
    for what, among, facts in cr['when']:
        if (m.get('hair_style') if what == 'hair' else job if what == 'job' else None) in among:
            for f in facts:
                apply(*f)
    m['height'] = m.get('height', DEFAULTS['height']) + m.pop('taller', 0.0)
    if 'seed_base' in m:
        m['seed'] = m.pop('seed_base') + i
    return m


def _fact(d, key, val, people):
    parts = [p.strip() for p in val.split(',') if p.strip()]
    if key == 'crowd':
        d['crowd'] = dict(kind=val, cycle=[], when=[])
    elif key in ('mix', 'hats', 'count', 'same') and d.get('crowd') is None:
        raise DescriptionError(f'{key}: a crowd\'s line (after "crowd: ...")')
    elif key == 'mix' and val.strip().lower().split(' ')[0] == 'pool':     # the pooled pack (POOL), a place's skins
        place = val.strip().lower()[4:].strip() or 'mixed'
        if place not in MIXES:
            raise DescriptionError(f'mix: pool PLACE ({", ".join(MIXES)})')
        d['crowd_pool'], d['crowd_place'], d['crowd_mix'] = True, place, dict(MIXES[place])
    elif key == 'mix':
        if val.strip().lower() in MIXES:
            d['crowd_place'] = val.strip().lower()
            d['crowd_mix'] = dict(MIXES[val.strip().lower()])
        else:
            mx = {w: float(v) for w, v in (q.rsplit(' ', 1) for q in parts)}
            if set(mx) - set(SKIN_TONES):
                raise DescriptionError(f'mix: a place ({", ".join(MIXES)}) or shares of {", ".join(SKIN_TONES)}')
            d['crowd_mix'] = mx
    elif key == 'hats':                         # a share in beanies or caps, or a kit hat for everyone ('hats: hardhat')
        if val.strip() in KIT_HATS_ALL:
            d['crowd_hat_kind'], d['crowd_hats'] = val.strip(), 1.0
        else:
            d['crowd_hats'] = float(val)
    elif key == 'count':
        d['crowd_n'] = int(val)
    elif key == 'same':
        keys, _, why = val.partition(' because ')
        keys = [k.strip() for k in keys.split(',') if k.strip()]
        if not why.strip() or set(keys) - {'hat', 'hair', 'top', 'skin', 'look', 'step', 'outfit'}:
            raise DescriptionError('same: hat, top because WHY (keys: hat hair top skin look step outfit)')
        d.setdefault('crowd_same', []).append(({'outfit' if k == 'top' else k for k in keys} | set(keys), why.strip()))
    elif key == 'hair colour':
        d['hair_c'] = colour(val)
    elif key == 'hair seed':
        d['strand_seed'] = int(val)
    elif key == 'taller':
        d['taller'] = float(val)
    elif key in ('jacket', 'trousers', 'shirt', 'shoes', 'sleeves'):
        _fact(d, 'outfit', d.get('outfit', 'suit') + ', ' + key + ' ' + val, people)
    elif key in ('like', 'look of'):
        if val not in people:
            raise DescriptionError(f'{key} {val}: no such person above')
        for k, v in people[val].items():
            if k not in ('who', 'name', '_lines'):
                d[k] = dict(v) if isinstance(v, dict) else v
        if key == 'look of':                       # the same person in another look: the film knows them by one name
            d['person'] = people[val].get('person', val)
    elif key == 'head':
        kind, _, rest = parts[0].partition(' ')
        if kind == 'measured':
            d['measured'] = dict(card=rest.strip(), push=1.0)
            for q in parts[1:]:
                w, v = q.split(' ')
                d['measured'][w] = float(v)
        elif kind == 'house':                      # a face tool pick on the house head (facehouse; face chat 11)
            d['house'] = dict(name=rest.strip())
            for q in parts[1:]:
                w, _, v = q.partition(' ')
                if w not in ('hair', 'look'):
                    raise DescriptionError(f'head: house NAME, hair PIECE, look LOOK (not {w!r})')
                d['house'][w] = v.strip()
        elif kind == 'part':
            if rest.strip() not in HEAD_PARTS:
                raise DescriptionError(f'head part {rest.strip()!r}: one of {", ".join(HEAD_PARTS)}')
            d['head_part'] = rest.strip()
        else:
            raise DescriptionError(f'head {kind!r}: measured CARD, house NAME or part NAME')
    elif key == 'house':                           # the house head's own lines (facehouse: brow_thick 0.05, lid 0.24,
        h = d.setdefault('house_kw', {})          # iris_c 56 36 26, shape, ears)
        for q in parts:
            w, _, v = q.partition(' ')
            n = re.findall(r'-?\d*\.?\d+', v)
            h[w] = True if not v.strip() else (float(n[0]) if len(n) == 1 else tuple(int(float(x)) for x in n)) \
                if n or not v.strip() else v.strip()  # a name (Dumbsday: `house: cut back_slick`, a hair3d.CUTS cut)
    elif key == 'tune':
        d.setdefault('tune', {}).update({w: float(v) for w, v in (q.rsplit(' ', 1) for q in parts)})
    elif key.startswith('mood '):
        m = {}
        for q in parts:
            w, _, v = q.partition(' ')
            m[w] = True if not v else (v if w == 'mouth' else float(v))
        d.setdefault('moods', {})[key[5:].strip()] = m
    elif key == 'rest smile':                      # GTA (20 Nov): the mouth at rest (house -0.4, a little down)
        d['smile'] = float(val)
    elif key == 'stud':                            # GTA: the nose stud's size (1 = the kit's)
        d['stud_k'] = float(val)
    elif key == 'hoops':                           # GTA (20 Nov): small gold hoop earrings
        d['hoops'] = True
    elif key == 'bangles':                         # GTA (chat 9): bangles and bracelets on both wrists
        d['bangles'] = True
    elif key == 'nose':                            # Huang-derful (Sam, 4 Dec): the kit's nose shapes (faces.NOSES)
        import faces as _FA
        if val.strip() not in _FA.NOSES:
            raise DescriptionError(f'nose {val.strip()!r}: one of {", ".join(_FA.NOSES)}')
        d['nose'] = val.strip()
    elif key == 'soft':                            # GTA (20 Nov): a young, pretty face (no eye bags, faint folds)
        d['soft'] = True
    elif key == 'creased':                         # Coplifting (7 Dec, the robber): a weathered face at rest
        d['creased'] = float(val) if val.strip() else 1.0   # (people_parts.creased: forehead, frown, crow's feet ...)
    elif key == 'deep set':
        d['deep_set'] = True
    elif key == 'body':
        for p in parts:
            if p.endswith(' m'):
                d['height'] = float(p[:-2])
            elif p in ('woman', 'man'):            # Open Wounds (23 Nov, Sam's note 5): every person is a woman or a
                d['sex'] = p                       # man; `woman` draws the woman's body (body.FIGS 'female', SEXED)
            else:
                w, _, v = p.partition(' ')
                if w == 'head':
                    a, b = re.findall(r'\d+', v)
                    d['hw'], d['hh'] = int(a), int(b)
                elif w == 'build':                 # GTA (20 Nov): 'build man' (a broad chest's taper) or 'build woman'
                    import bodyshape as BS         # (a waist and hips); Wounds chat 6: 'straight', a woman's
                    if v not in BS.OLD and v not in BS.WORDS:   # straighter build measured from Kemi's photos;
                        raise DescriptionError(f'build {v!r}: one of {", ".join(list(BS.OLD) + BS.WORDS)}')
                    d['build_word'] = v            # R1 step 2: the fifteen shapes by word (bodyshape.SHAPES)
                elif w == 'jacket':                # Open Wounds chat 7: 'jacket 440' ends the jacket there (her photos:
                    d['jacket_hem'] = int(v)       # above the hip); below it, the trousers' seat (body.trouser_seat)
                elif w == 'arms':                  # 'arms 35' (the house arm is 30); 'arms 35 muscle' swells them
                    a = v.split()
                    d['arm_w'] = float(a[0])
                    if a[1:] == ['muscle']:
                        d['arm_bulge'] = 0.28
                else:
                    d[{'shoulders': 'shoulders', 'neck': 'neck_w', 'hem': 'bottom', 'legs': 'leg_k'}[w]] = \
                        float(v) if '.' in v else int(v)
        if d.get('build_word'):                    # R1 step 2: the shape for this sex, and what its description
            import bodyshape as BS                 # gives that the line leaves unsaid (shoulders, arms, legs)
            try:
                d['figure'] = BS.resolve(d.pop('build_word'), d.get('sex'))
            except KeyError as e:
                raise DescriptionError(f"build {e.args[0]!r}: no such shape for a {d.get('sex') or 'man'}")
            for k, v in BS.line_defaults(d['figure']).items():
                d.setdefault(k, v)
    elif key == 'skin':
        d['skin'] = colour(val)
    elif key == 'hair':
        if parts[0] not in HAIR_STYLES:
            raise DescriptionError(f'hair {parts[0]!r}: one of {", ".join(HAIR_STYLES)}')
        d['hair_style'] = parts[0]
        for q in parts[1:]:
            w, _, c = q.partition(' ')
            if q.strip() == 'big':                     # Milburn (17 Nov): a big mass of curls, half as big again
                d['hair_big'] = 1.5
                continue
            if q.strip() == 'high':                    # GTA (20 Nov): a high ponytail, its top seen over the crown
                d['pony_high'] = True
                continue
            if q.strip() in ('buzz', 'messy'):         # GTA (chat 9): a buzz cut (crop); a messy curly bun (bun)
                d['hair_' + q.strip()] = True
                continue
            if q.strip() == 'loose':                   # GTA (20 Nov): a middle parting and loose strands by the face
                d['hair_loose'] = True
                continue
            if w == 'cut':                             # Coplifting (7 Dec, rule 97): an invented person's one solid
                d['hair_cut'] = c.strip()              # 3D haircut, a hair3d.CUTS name (ponytail, braided bun)
                continue
            if w == 'streaks':                         # Milburn note (Sam, 17 Nov): strands of a second colour
                d['hair_streak'] = colour(c)
                continue
            if w in ('light', 'grey') and q.strip().lower() not in COLOURS:     # 'light 112 90 72'; 'light brown' is a colour
                d['hair_' + w] = colour(c)
            else:
                d['hair_c'] = colour(q)
    elif key == 'face':
        m = d.setdefault('face_m', {})
        for p in parts:
            w, v = p.rsplit(' ', 1)
            if w == 'size':
                d['face_k'] = float(v)
                continue
            num, steps = _num(v)
            m[w] = num if steps is None else steps * STEPS.get(w, STEP)
    elif key in ('eyes', 'lips'):
        d[key] = colour(val)
    elif key == 'brows':
        if parts[0].startswith('darker hair'):         # the hair's colour, darker (settled when the person is built)
            d['brows_dk'] = float(parts[0].split()[-1])
            return
        d['brows'] = colour(parts[0])
        for p in parts[1:]:
            w, v = p.split(' ')
            d['brow_' + {'width': 'w', 'thick': 'thick'}[w]] = float(v)
    elif key == 'beard':
        kind, _, rest = parts[0].partition(' ')
        if kind == 'stubble' and len(rest.split()) == 3:   # Patriots 5: a house head's stubble in its own colour
            d['beard'] = colour(rest)                          # (Danny's ginger-brown, not the photo's grey read)
        elif kind == 'stubble':
            d['stub'] = float(rest or 0.84)
            for q in parts[1:]:                    # Coplifting (7 Dec): 'colour C', stubble in its own colour (grey)
                w, _, c = q.partition(' ')
                if w != 'colour':
                    raise DescriptionError('beard: stubble K, colour C')
                d['stub_c'] = colour(c)
        elif kind == 'boxed':
            d['beard'] = colour(rest)
        elif kind == 'short':                      # B1 (27 Nov): a house head's solid short full beard, colour C
            d['beard'] = colour(rest or 'black')
            d['beard_style'] = 'short'
        elif kind in ('goatee', 'moustache'):      # Dumbsday (18 Dec): a house head's solid moustache (and goatee)
            d['beard'] = colour(rest or 'black')
            d['beard_style'] = kind
        elif kind == 'pencil':                     # Milburn (17 Nov): a thin pencil moustache, nothing else
            d['pencil'] = colour(rest or 'black')
        elif kind == 'full':                       # people_famous: moustache, cheeks, chin, grain colours
            d['full_beard'] = {w: colour(c) for w, _, c in (q.partition(' ') for q in parts[1:])}
            if set(d['full_beard']) != {'moustache', 'cheeks', 'chin', 'grain'}:
                raise DescriptionError('beard full: moustache C, cheeks C, chin C, grain C')
        else:
            raise DescriptionError(f'beard {kind!r}: stubble, boxed, short, goatee, moustache, pencil or full')
    elif key == 'glasses':
        d['glasses'] = colour(parts[0] if parts and parts[0] else 'black')
        if 'thick' in parts[1:]:                   # Milburn (17 Nov): thick rectangular frames, the first thing seen
            d['glasses_thick'] = True
    elif key in ('freckles', 'lashes'):
        d[key] = 'lid' if key == 'lashes' and parts and parts[0] == 'lid' else True   # 'lashes: lid' (DWP'd chat 7)
    elif key == 'piercings':                       # Milburn note 2 (17 Nov): silver, front head
        got = [w for w in parts if w] or ['brow', 'lip', 'nose']
        bad = [w for w in got if w not in ('brow', 'lip', 'nose')]
        if bad:
            raise DescriptionError(f'piercings {bad[0]!r}: brow, lip or nose')
        d['piercings'] = tuple(got)
    elif key == 'outfit':
        kind, _, c = parts[0].partition(' ')
        if kind not in OUTFITS:
            raise DescriptionError(f'outfit {kind!r}: one of {", ".join(OUTFITS)}')
        d['outfit'] = kind
        if c:
            d['jacket'] = d['sleeve'] = colour(c)
            if kind == 'dress':                        # Commons chat 6: 'dress 92 34 62' set only the jacket, and
                d['dress'] = d['jacket']               # the body drew the dress its default red (Trott's purple)
        for p in parts[1:]:
            if p == 'no tie':
                d['tie'] = None
                continue
            if p == 'open collar':                     # the shirt open at the neck (chat 15: an outfit choice)
                d['collar'] = 'open'
                continue
            if p.startswith('shorts'):                 # GTA (20 Nov): 'shorts knee', 'shorts crop' (to mid calf)
                w_ = p.split()[1] if len(p.split()) > 1 else 'knee'
                d['leg_cover'] = {'knee': 0.56, 'crop': 0.8}.get(w_) or float(w_)
                continue
            if p in ('camo', 'cargo', 'fray'):          # the shorts' print and pocket; a frayed hem
                if p == 'fray':
                    d['fray'] = True
                else:
                    d['shorts_print'] = p
                continue
            if p.startswith('trainers'):               # 'trainers' or 'trainers SOLE COLOUR': round-toed, a pale sole
                d['shoe_style'] = 'trainer'
                if p[8:].strip():
                    d['sole_c'] = colour(p[8:].strip())
                continue
            if p == 'sleeves short':                   # a short-sleeved shirt (GTA, 20 Nov: midterminal's sleeve)
                d['short_sleeve'] = True                # views_b.short_sleeve: the arm's own shape (no box, ever)
                continue
            w, _, c = p.partition(' ')
            if c.startswith('darker '):                # 'trousers darker jacket 0.6': the jacket's colour, darker
                src, k = c.split()[1:]
                d['trousers' if w == 'trousers' else w] = tuple(int(v * float(k)) for v in d[src])
                continue
            d[{'shirt': 'shirt', 'tie': 'tie', 'trousers': 'trousers', 'sleeves': 'sleeve', 'shoes': 'shoe',
               'dress': 'dress', 'jacket': 'jacket'}[w]] = colour(c)
            if w == 'jacket':
                d['sleeve'] = d['jacket']
        # NOT a suit's trousers in the jacket's colour (chat 38 tried it; Sam, 26 Nov: "The leg gap you previously
        # fixed is back, why": the seated legs' drawing reads the crotch and lap by the trousers' different tone)
    elif key == 'extras':
        for p in parts:
            if p not in EXTRAS:
                raise DescriptionError(f'extra {p!r}: one of {", ".join(EXTRAS)}')
        d['extras'] = parts
    elif key == 'tailoring':                       # Open Wounds chat 35 (Sam's fault 7, May): the jacket's front:
        t = {}                                     # 'v_collar 1.0' (the V's half width at the collar, dm), 'v_close',
        for part in val.split(','):                # 'v_button', 'lapel_x' (broad lapels: their seam at the collar),
            w = part.split()                       # 'stripe_w' (the blouse's stripes), 'plaid' (bands across them)
            if not w:
                continue
            if w[0] not in TAILORING:
                raise DescriptionError(f'tailoring {w[0]!r}: one of {", ".join(TAILORING)}')
            t[w[0]] = True if len(w) == 1 else float(w[1])
        d['tailoring'] = t
    elif key == 'seed':
        if val.replace(' ', '').endswith('+i'):          # a crowd: member i's seed
            d['seed_base'] = int(val.split('+')[0])
        else:
            d['seed'] = int(val)
    else:
        raise DescriptionError(f'unknown line {key!r}')


TAILORING = ('v_collar', 'v_close', 'v_button', 'lapel_x', 'stripe_w', 'plaid', 'v_wide', 'v_deep', 'lapel_w', 'shell',
             'tie_w')
# 'tie_w' (Vetoed, 17 Dec): the tie's width, x (knot and blade); with 'v_wide' on a man's suit, a real-sized tie and V
# 'shell' (Huang-derful, 5 Dec): a plain round-necked top under the open jacket, no shirt collar, a fine chain


# ---------------------------------------------------------------------------------------------- the engine's person
def person(d):
    """One description -> the engine's person dict (views.person), with its face card in 'kit_face'."""
    if d.get('house'):
        sp = _house(d)
        sp.update(d.get('tailoring') or {})
        return sp
    sp = dict(DEFAULTS)
    style = d.get('hair_style', 'crop')
    for k in ('who', 'name', 'skin', 'hw', 'hh', 'height', 'shoulders', 'neck_w', 'bottom', 'leg_k', 'hair_c',
              'outfit', 'jacket', 'sleeve', 'trousers', 'shirt', 'tie', 'shoe', 'dress', 'seed', 'collar', 'kit_hat',
              'hat_c', 'short_sleeve', 'sleeve_up', 'sleeve_w', 'sleeve_taper', 'smile', 'figure', 'arm_w',
              'arm_bulge', 'leg_cover', 'shorts_print', 'fray', 'shoe_style', 'sole_c', 'bangles', 'jacket_hem',
              'pony_edge'):
        if k in d:
            sp[k] = d[k]
    _sexed(sp, d)
    if 'skin' not in sp:
        raise DescriptionError(f"{d['who']}: no skin line")
    sp.setdefault('hair_c', (40, 32, 28))
    if d.get('hair_buzz'):                         # a buzz cut: the skin shows through, so the hair reads lighter
        sp['hair_c'] = tuple(int(h * 0.8 + k * 0.2) for h, k in zip(sp['hair_c'], sp['skin']))
    sp['hair'] = BEHIND[style]
    if 'brows_dk' in d:
        d = dict(d, brows=tuple(int(v * d['brows_dk']) for v in sp['hair_c']))
    sp['brow_c'] = d.get('brows', (40, 32, 28))
    if 'brow_w' in d:
        sp['brow_w'] = d['brow_w']
    if d.get('glasses'):
        sp['glasses'] = True
    if d.get('lashes'):
        sp['lashes'] = True
        if d['lashes'] == 'lid':
            sp['lash_lid'] = True
    fc = dict(m=dict(d.get('face_m', {})), iris=d.get('eyes', (70, 60, 50)), lip=d.get('lips', (190, 120, 110)),
              brow=sp['brow_c'], hair='crop' if style == 'short' else style, turned=style)
    for k, fk in (('face_k', 'k'), ('stub', 'stub'), ('stub_c', 'stub_c'), ('beard', 'beard'), ('freckles', 'freckles'),
                  ('glasses', 'glasses'), ('brow_thick', 'brow_thick'), ('lashes', 'lashes'), ('pencil', 'pencil'),
                  ('glasses_thick', 'glasses_thick'), ('hair_big', 'hair_big'), ('hair_streak', 'hair_streak'), ('hair_loose', 'hair_loose'), ('soft', 'soft'), ('creased', 'creased'), ('hoops', 'hoops'), ('pony_high', 'pony_high'), ('stud_k', 'stud_k'),
                  ('hair_buzz', 'hair_buzz'), ('hair_messy', 'hair_messy'), ('hair_cut', 'cut'),
                  ('piercings', 'piercings'), ('nose', 'nose')):
        if k in d:
            fc[fk] = d[k]
    sp['kit_face'] = fc
    sp['kit_extras'] = list(d.get('extras', ()))
    if {'vest', 'tank'} & set(sp['kit_extras']):   # a sleeveless top (GTA, 20 Nov): bare shoulders and arms; the body
        sp['vest_c'] = sp.get('jacket', (236, 232, 220))   # is skin, the top drawn on it (people_parts.vest_torso)
        sp['jacket'] = sp['sleeve'] = sp['skin']
        sp.pop('short_sleeve', None)
    if 'strand_seed' in d:
        sp['strand_seed'] = d['strand_seed']
    if d.get('crowd_member'):                       # a crowd member: the head draws all their hair (the film's press)
        sp.update(hair='bald', kit_crowd=True)
    sp['who'] = d.get('person', d['who'])
    if d.get('head_part'):
        sp.update(kit_head=d['head_part'], neck_shade=True)
    elif d.get('measured'):
        _famous(d, sp)
    sp.update(d.get("tailoring") or {})
    return sp


def _house(d):
    """A face tool pick on the house head (facehouse.person): the pick's face, colours and age lines; the hair piece,
    look and the house lines from the people file, else facehouse.CAST's for that face; the body and clothes here."""
    import facehouse as FH
    h = d['house']
    kw = dict(FH.CAST.get(h['name'], {}))
    kw.update(d.get('house_kw', {}))
    hair = h.get('hair') or kw.pop('hair', None)
    kw.pop('hair', None)
    if hair not in FH.HAIR:
        raise DescriptionError(f"{d['who']}: head: house {h['name']} needs 'hair' one of {', '.join(FH.HAIR)}")
    out = kw.pop('outfit', ('suit', (31, 34, 58)))
    out = (d.get('outfit', out[0]), d.get('jacket', out[1]))
    for k in ('shirt', 'tie', 'height', 'collar'):
        if k in d:
            kw[k] = d[k]
    if 'neck_w' in d:
        kw['neck_w'] = d['neck_w']
    if 'hair_c' in d:                             # Dumbsday (18 Dec): the file's hair colour was dropped for a face tool
        kw['hair_c'] = tuple(d['hair_c'])         # person (Mystique's red, a character's colour, not the actor's)
    sp = FH.person(h['name'], h.get('look', 'detail'), hair, outfit=out, **kw)
    sp.update(who=d.get('person', d['who']), name=d['name'], kit_extras=list(d.get('extras', ())))
    if d.get('sex') or d.get('_new'):             # Open Wounds (chat 4): a new film's face-tool person keeps the body
        for k in BODY_KEYS:                       # line (shoulders, build, arms, hem were silently dropped, so
            if k in d:                            # `shoulders 138` and `build woman` never reached May or Kemi)
                sp[k] = d[k]
        _sexed(sp, d)
    if d.get('sleeve') and d.get('jacket') and tuple(d['sleeve']) != tuple(d['jacket']):   # Open Wounds: sleeves
        sp['sleeve'] = tuple(d['sleeve'])                                                    # of their own colour
    if 'trousers' in d:                           # the line's trousers (a suit with a tie: the jacket's cloth, chat 38)
        sp['trousers'] = tuple(d['trousers'])
    for k in ('short_sleeve', 'sleeve_up', 'sleeve_w', 'sleeve_taper', 'bangles'):   # Dumbsday costumes (18 Dec):
        if k in d:                                # Steve's T-shirt came out long-sleeved (`sleeves short` dropped)
            sp[k] = d[k]
    if d.get('dress'):                            # Commons chat 6: a face tool person's dress colour was dropped
        sp['dress'] = tuple(d['dress'])           # (Trott's purple drawn the body's default red)
    if 'shoe' in d:                               # Patriots 5 (Danny): the line's shoes were dropped for a face tool
        sp['shoe'] = tuple(d['shoe'])             # person (his white trainers came out black)
    if 'skin' in d:                               # replay test 2 (Sam's Y, 27 Nov): the file's skin, lips and beard
        sp['skin'] = tuple(d['skin'])             # lines were dropped for a face tool person, so a pale-measured
    if 'lips' in d:                               # El-Sayed could not be put right; they now win over the pick's
        sp['lips'] = tuple(d['lips'])
        if sp.get('kit_house'):                   # Dumbsday (18 Dec): the house head draws kit_house's lip, so the
            sp['kit_house'] = dict(sp['kit_house'], lip=tuple(d['lips']))   # line never reached it (Mystique's pink)
    kh = sp.get('kit_house') or {}
    if d.get('beard') and (kh.get('beard') or d.get('beard_style')):
        bd = dict(kh.get('beard') or {}, colour=list(d['beard']), moustache=list(d['beard']))
        if d.get('beard_style'):                  # B1: `beard: short C` (the solid short beard on a house head)
            bd['style'] = d['beard_style']
        bd.update({k: kh[k] for k in ('tash_droop', 'tash_thick') if k in kh})   # Dumbsday: `house: tash_droop D`
        sp['kit_house'] = dict(kh, beard=bd)
    return sp


def colour_faults(film):
    """Replay test 2 (Sam's Y, 27 Nov): El-Sayed came out pale-skinned with a grey beard (the face tool read a lit
    cheek and a grey beard) and nothing said so. Each face tool person's drawn skin, hair and beard against the likeness
    card's whole-face colours (NAME-pick.json 'shapes_card', saved by facepick since 27 Nov): one line each when far
    off. A pick made before then has no card colours and is passed over. Kittest colour_against_photo."""
    import facehouse as FH
    out = []
    for w, d in load(film).items():
        sp = d if d.get('kit_house') or 'house' not in d else _house(d)
        kh = sp.get('kit_house')
        if not kh:
            continue
        try:
            card = json.load(open(FH.pick_file(kh['name'], kh.get('src')))).get('shapes_card') or {}
        except (OSError, ValueError):
            continue
        out += _colour_lines(sp.get('name', w), sp.get('skin'), sp.get('hair_c'),
                             (kh.get('beard') or {}).get('colour'), card)
    return out


def _colour_lines(name, skin, hair, beard, card, far=55):
    def dist(a, b):
        return sum(abs(int(x) - int(y)) for x, y in zip(a, b)) / 3
    out = []
    ref = card.get('skin_face') or card.get('skin_rgb')   # B4: the whole face's skin where the pick saved it
    if skin and ref and dist(skin, ref) > far * 0.6:
        out.append(f"{name}: skin {tuple(skin)} is far from the photo's {tuple(ref)}: set 'skin:' in the people file")
    if hair and card.get('hair_rgb') and dist(hair, card['hair_rgb']) > far:
        out.append(f"{name}: hair {tuple(hair)} is far from the photo's {tuple(card['hair_rgb'])}")
    if beard and card.get('hair_rgb') and (card.get('beard', 0) > 0.2 or card.get('moustache', 0) > 0.3) \
            and dist(beard, card['hair_rgb']) > far:
        out.append(f"{name}: beard {tuple(beard)} is far from the photo's dark hair {tuple(card['hair_rgb'])}: "
                   f"set 'beard: boxed C' in the people file, or say it is grey")
    return out


def _famous(d, sp):
    """A measured head (people_famous): the likeness card, the beard, the curls, the moods, from the lines."""
    ms = d['measured']
    hc = sp['hair_c']
    fm = dict(key='kit:' + sp['who'], card=ms['card'], push=ms.get('push', 1.0), tune=d.get('tune', {}),
              hair='knot' if d.get('hair_style') == 'knot' else 'curls', iris=d.get('eyes', (70, 60, 50)),
              lip=d.get('lips', (190, 120, 110)), brow_thick=d.get('brow_thick', 0.05),
              deep_set=d.get('deep_set', False), moods=d.get('moods', {}),
              c=dict(hair=hc, light=d.get('hair_light', hc), grey=d.get('hair_grey', hc)))
    if d.get('full_beard'):
        b = d['full_beard']
        fm['beard'] = dict(moust=b['moustache'], mid=b['cheeks'], low=b['chin'], grain=b['grain'])
        sp.update(beard='full', beard_c=b['cheeks'])
    sp.update(kit_head='famous', kit_famous=fm, neck_shade=True, hair='kit_' + fm['hair'])


def people_file(film):
    return os.path.join(ROOT, 'story', f'{film}-people.txt')


def _phone_look(film, ds):
    """phonelook.made for each person whose description is new or changed (drawn in another process; never a stop)."""
    try:
        import phonelook
        for w, d in ds.items():
            phonelook.made(film, 'person', w, phonelook.person_text(d))
    except Exception as e:                        # the picture is a help, never in the film's way
        print(f'phonelook: no picture ({e})', file=sys.stderr)


# BUILT-IN S12 | Every person is marked woman or man (loading the people file refuses an unmarked one); the cast sheet build then checks each reads as that sex in every view. | test: womens_builds, people_must_say_woman_or_man
def load(film):
    """The film's people file -> {who: engine person} (crowds apart: crowds())."""
    ds = {w: d for w, d in parse(open(people_file(film)).read()).items() if 'crowd' not in d}
    no = [w for w, d in ds.items() if not d.get('sex')]   # Open Wounds (chat 4): every person says woman or man
    if no:
        raise DescriptionError(f"{film}: {', '.join(no)}: the body line must say woman or man "
                               f"(e.g. 'body: 1.70 m, woman'; Sam's note 5)")
    _phone_look(film, ds)                         # Right first time 3: a phone-size picture of a new or changed person
    for d in ds.values():
        d['_new'] = True
        d['pony_edge'] = True                     # crowd pool chat 1: turned ponytails hang from the back edge
    out = {w: person(d) for w, d in ds.items()}
    for sp in out.values():
        sp['seat_r7'] = True                      # R7: the seated lower body as one shape
    for sp in out.values():                       # everyone named on the body tool (SEAT_BODY: who came first)
        seat_body(sp)
    for who in STAND_BODY.get(film, ()):
        out[who].update(stand_solid=True, legs_soft=True)
    import hair3d
    if film not in hair3d.BEFORE_SOLID_HAIR:      # Huang chat 2 (Sam on cast v2, the small figure's grin "too wide and
        for sp in out.values():                   # weird"): a new film's grin keeps its lines' share when drawn small
            if sp.get('kit_house') is not None:
                sp['kit_house']['grin_scaled'] = True
    for sp in out.values():                       # DWP'd (Sam's 1 Y, 2 Dec): the bob is the solid 3D bob (bob3d),
        if sp.get('kit_face', {}).get('hair') == 'bob':   # the same haircut from every side
            sp['kit_face']['hair_solid'] = True
    nf = new_film_flags(film)                     # note 62: ONE list of the new-film switches, shared with crowds()
    for w, sp in out.items():                     # limbs.ONE_LINE: the shoulder join as one part; views_d: arms
        for k in NEW_FILM_KEYS:                   # against the head by depth; solid_seat: the trousers one shape
            if nf.get(k):                         # over the knee (each: new films only)
                sp[k] = True
        if sp.get('body_r1'):                     # R1 step 2: the older builds mapped to their shape (May's
            import bodyshape as BS                # 'female' is the Hourglass, Kemi's 'straight' the Straight)
            BS.upgrade(sp, ds[w])
        if sp.get('arm_r22'):                     # R22: the arm's width from the shoulders and clothes
            import limbs
            sp['arm_w'] = limbs.r22_arm_w(sp)
        if sp.get('body_r1') and sp.get('arm_r22') and sp.get('arm_bulge') == 0.28:   # R1: the muscle swell
            import bodyshape as BS                # set on the old arm doubled up on the R22 arm (step 1)
            sp['arm_bulge'] = BS.MUSCLE_R22
    if film in BEFORE_BODY:                       # posted films keep the old flat seated legs, by name (views_b
        for sp in out.values():                   # seated_lower refuses them without this stamp; DWP'd, 2 Dec)
            if not sp.get('seat_solid'):
                sp['seat_old'] = True
    return out


def crowds(film):
    """The film's crowds -> {who: description}; crowd_person(d, i, s, job) draws member i: the crowd defaults, the
    woman's body for crowd women, R7's seated lower body and the pooled pack."""
    out = {w: d for w, d in parse(open(people_file(film)).read()).items() if 'crowd' in d}
    for d in out.values():
        d.update(crowd_defaults=True, crowd_sex=True, seat_r7=True, crowd_pool=True)   # the kit's one way (chat 4)
        d['new_film'] = new_film_flags(film)
    return out


NEW_FILM_KEYS = ('one_line', 'arm_depth', 'knee_cloth', 'real_tie', 'turned_r6', 'arm_r22', 'body_r1', 'hair_grown',
                 'tip3d')   # the person switches a new film's people all carry; the
#                 films drawn before each (BEFORE_ONE_LINE, BEFORE_ARM_DEPTH, BEFORE_KNEE_CLOTH) are named there, by
#                 film, and nowhere else: a film not named gets the new drawing on every route (kittest
#                 new_film_people_all_new)


def new_film_flags(film):
    """Huang-derful note 62 (Sam, 6 Dec: "some members of the crowd and all of the Chinese dancers use an old body
    kit with necks and arms that aren't one flowing body ... I think this is from the earlier error where the film
    wasn't initially loaded with all the correct kits"). The new-film drawing switches load() stamps on a film's
    named people, as {key: True}; crowds() hands the same to every crowd member (crowd_person), which never had them:
    a crowd member's arm met the shoulder as a separate part while the named cast's flowed."""
    import hair3d
    out = {}
    if film not in BEFORE_ONE_LINE:
        out['one_line'] = True
    if film not in BEFORE_ARM_DEPTH:
        out['arm_depth'] = True
    if film not in BEFORE_KNEE_CLOTH:
        out['knee_cloth'] = True
    if film not in BEFORE_TURNED_R6:
        out['turned_r6'] = True
    if film not in BEFORE_REAL_TIE:
        out['real_tie'] = True
    if film not in BEFORE_ARM_R22:
        out['arm_r22'] = True
    if film not in BEFORE_BODY_R1:
        out['body_r1'] = True
    if film not in hair3d.BEFORE_SOLID_HAIR:
        out['grin_scaled'] = True
    if film not in BEFORE_GROWN_HAIR:
        out['hair_grown'] = True
    if film not in BEFORE_TIP3D:
        out['tip3d'] = True
    out['hair_solid'] = True
    return out


def crowd_person(d, i, s=0, job=None):
    """Crowd member i as the engine's person (their own look; the film adds what they are doing)."""
    m = dict(member(d, i, s, job), crowd_member=True)
    if m.get('beard') and m.get('hair_style') not in ('bald', 'none'):     # note 58 (Sam, 5 Dec: "make sure crowd
        m['beard'] = tuple(m.get('hair_c', (40, 32, 28)))                  # characters have the same colour facial hair
    sp = person(m)                                                         # to their head hair"): a crowd member's
    if d.get('seat_r7'):                                                   # beard is cut from their hair's colour
        sp['seat_r7'] = True
    nf = d.get('new_film') or {}                   # note 62: the new-film switches the named cast have (crowds())
    for k in NEW_FILM_KEYS:
        if nf.get(k):
            sp[k] = True
    if sp.get('arm_r22'):                          # R22: the arm's width from the shoulders and clothes
        import limbs
        sp['arm_w'] = limbs.r22_arm_w(sp)
    if sp.get('body_r1') and sp.get('arm_r22') and sp.get('arm_bulge') == 0.28:   # R1: as load()
        import bodyshape as BS
        sp['arm_bulge'] = BS.MUSCLE_R22
    if nf.get('grin_scaled') and sp.get('kit_house') is not None:
        sp['kit_house']['grin_scaled'] = True
    if nf.get('hair_solid') and sp.get('kit_face', {}).get('hair') == 'bob':
        sp['kit_face']['hair_solid'] = True
    if d.get('crowd_defaults', True):               # GTA shot 4 (Sam's notes 5, 10, 14, 20 Nov): a member made on the fly
        import people_parts as PP                   # was never hung on the engine, so its body's 'bald' stand-in drew
        if sp['who'] not in PP.B.HEADS:            # (every walker and cop a bald man); hang its own head and torso.
            PP.B.HEADS[sp['who']] = kit_head        # Open Wounds chat 12: ALWAYS, not only once the kit is installed
            PP.B.TORSOS[sp['who']] = kit_torso      # (a film's action file made its guests at import, before the
            #                                         install: every guest seen front-on was the same bald pale man)
    return sp


# ---------------------------------------------------------------------------------------------- install
def _extras():
    import people_parts as PP
    import people_famous as PF
    import people_work as PW
    return {'wig': ('head', PP.wig_head), 'robe': ('torso', PP.robe_torso), 'officer': ('torso', PP.officer_torso),
            'open shirt': ('torso', PF.open_shirt), 'crucifix': ('torso', PF.crucifix), 'lanyard': ('torso', PF.lanyard), 'scarf': ('torso', PF.scarf),
            'zip': ('torso', PF.zip_top), 'tracksuit': ('torso', PF.tracksuit_top), 'open collar': ('torso', PP.collar_torso),
            'flowers': ('torso', PP.flowers_torso), 'crest': ('torso', PP.crest_torso),
            'skirt': ('torso', PP.skirt_torso), 'palms': ('torso', PP.palms_torso),
            'biker': ('torso', PP.biker_torso), 'unicorn': ('torso', PP.unicorn_torso),
            'scoop': ('torso', PP.scoop_torso), 'headphones': ('torso', PP.headphones_torso),
            'vest': ('torso', PP.vest_torso), 'tank': ('torso', PP.vest_torso),
            'workwear': ('torso', PP.workwear_torso), 'pattern': ('torso', PP.pattern_torso),
            'leather': ('torso', PF.leather_top),
            'polo': ('torso', PW.polo_torso), 'badge': ('torso', PW.badge_torso),       # Coplifting (7 Dec):
            'police': ('torso', PW.police_torso), 'hoodie': ('torso', PW.hoodie_torso),  # people_work.py
            **_hero_extras()}


def _hero_extras():
    """Dumbsday's superhero costumes (people_heroes.py, 18 Dec): torso pieces, and arm pieces ('arm': drawn over the
    sleeve, under the hand, by views_b.sleeved_arm through arm_pieces below)."""
    import people_heroes as PH
    return {**{k: ('torso', f) for k, (f, _) in PH.TORSO.items()}, **{k: ('arm', f) for k, f in PH.ARM.items()}}


def arm_pieces(p, sh, el, wr, w, side, sp):
    """The look's arm pieces (people_heroes.ARM: bracers, stripes, rings), in the order the people file names them."""
    ex = _extras()
    for e in sp.get('kit_extras', ()):
        if ex.get(e, ('',))[0] == 'arm':
            ex[e][1](p, sh, el, wr, w, side, sp)


def turned():
    """Each torso piece in the turned views (chat 15: one outfit in every view): 'back', its drawing seen from behind
    (None: nothing of it shows from behind); 'own', a bespoke drawing for a view, in place of the front's wrapped."""
    import people_parts as PP
    import people_famous as PF
    import people_work as PW
    return {'robe': dict(back=PP.robe_back), 'officer': dict(back=PP.officer_back), 'open shirt': dict(back=None),
            'crucifix': dict(back=None), 'lanyard': dict(back=None), 'scarf': dict(back=PF.scarf_back), 'zip': dict(back=PF.zip_back), 'tracksuit': dict(back=PF.tracksuit_back),
            'open collar': dict(back=None, own={'three': PP.collar_three, 'side': PP.collar_side}), 'flowers': dict(back=PP.flowers_torso),
            'crest': dict(back=None), 'skirt': dict(back=PP.skirt_torso), 'palms': dict(back=PP.palms_torso),
            'biker': dict(back=PP.biker_back), 'unicorn': dict(back=None),
            'scoop': dict(back=None), 'headphones': dict(back=PP.headphones_back, own={v: PP.headphones_view(v) for v in PP.PHONES_YAW}),
            'vest': dict(back=PP.vest_back, own={'side': PP.vest_side}),
            'tank': dict(back=PP.vest_back, own={'side': PP.vest_side}),
            'workwear': dict(back=PP.workwear_torso), 'pattern': dict(back=None), 'leather': dict(back=PF.leather_back),
            'polo': dict(back=PW.polo_back), 'badge': dict(back=None), 'police': dict(back=PW.police_back, own={'side': PW.police_side}),
            'hoodie': dict(back=PW.hoodie_back),
            **{k: dict(back=b) for k, (_, b) in __import__('people_heroes').TORSO.items()}}


def pieces(sp):
    """The torso pieces this look wears, in the order drawn: the open collar (the outfit's), then the extras."""
    ex = _extras()
    got = [e for e in sp.get('kit_extras', ()) if ex[e][0] == 'torso']
    got.sort(key=lambda e: e in WORN_OVER)       # a prop worn on top always after the clothes' prints (GTA chat 10)
    return (['open collar'] if sp.get('collar') == 'open' else []) + got


WORN_OVER = ('headphones',)   # props that sit on the clothes (her unicorn print was drawn over her headphones)


def NEW_ONLY():
    """Turned drawings for new films only (people.load stamps 'one_line'; BEFORE_ONE_LINE keep the old ones)."""
    import people_parts as PP
    return (PP.collar_side,)


TURNED_ON = True     # the stored replicate (store/source/kit_replicate.py) turned the new turned pieces off to score a frame against the film (as PT.ON)
FILM_TURNED = set()  # pieces the film being replicated draws turned itself (its own body props): left to it
DREW = []            # the turned pieces drawn (replicate: a frame with any is scored again without them)


def kit_torso_view(img, p, sp, view, seated=False):
    """views.TORSO_EXTRAS: this look's torso pieces in a turned view."""
    import views as V
    tv = turned()
    for e in pieces(sp):
        if e in FILM_TURNED or not TURNED_ON:
            continue
        DREW.append(e)
        own = tv[e].get('own', {}).get(view)
        if own in NEW_ONLY() and not sp.get('one_line'):   # a film made before it keeps its old drawing
            own = None
        if own:
            _draw_piece(e, own, img, p, sp, 0.0)
            continue
        if view in ('three', 'side'):
            _draw_piece(e, _extras()[e][1], img, V.WrapPen(img, p, sp, view, seated), sp, 0.0)
        if tv[e]['back'] and view in ('three_back', 'back', 'side'):
            bsp = dict(sp, turned_r6=False) if view == 'side' else sp   # R6 check chat: side on, a back piece's
            # risen collar (views.back_collar_risen) wraps past the neck's back edge and floats in the air (the polo's
            # band behind the manager's neck): side on every back piece keeps its collar at the neck's foot
            _draw_piece(e, tv[e]['back'], img, V.WrapPen(img, p, sp, view, seated, face='back'), bsp, 0.0)


def _head_parts():
    import people_famous as PF
    import people_walliams as PW
    import facehouse as FH
    return {'famous': PF.famous_head, 'walliams': PW.walliams_head, 'house': FH.house_head}





EXTRAS = ('wig', 'robe', 'officer', 'open shirt', 'crucifix', 'scarf', 'zip', 'tracksuit', 'flowers', 'crest', 'skirt', 'palms',
          'biker', 'unicorn', 'scoop', 'headphones', 'vest', 'tank', 'workwear', 'pattern', 'lanyard', 'leather',
          'polo', 'badge', 'police', 'hoodie') + ('tee_belt', 'thor', 'cyclops', 'reed', 'cap', 'gambit', 'shangchi',
          'mystique', 'tactical', 'guards', 'bracers', 'stripes', 'rings')   # Dumbsday costumes (people_heroes.py, 18 Dec)
HEAD_PARTS = ('walliams',)        # a bespoke head too much its own for lines (TEST ONLY: never in a film)


def head_faults(sp):
    """Sam, 26 Nov (pose-test: "these low-resolution, early film, bald practice heads ... I don't want to see them"): a
    crowd-pack person drawn while the pack is not installed falls back to the old default head (bald, no hard hat).
    One line when so; [] when the pack's own head will draw. Kittest crowd_head_installed."""
    import people_parts as PP
    if not (sp.get('kit_crowd') or sp.get('kit_face')):
        return []
    import people_hats as PH                     # install() hangs the turned heads, the hats and the vests: without it
    if kit_torso_view in PP.V.TORSO_EXTRAS and PH.draw in PP.V.HEAD_WEAR:   # the old side head, no hat, no hi-vis
        return []
    return [f"{sp.get('name') or sp.get('who')}: old default head (bald, no hat): people.install(people.load(FILM)) not run"]


def install(cast):
    """Hang each person's head and torso parts on the engine (traitors_cast's hooks, read by views.person)."""
    import people_parts as PP
    TC = PP.B                                    # the engine holds each look's head and torso (HEADS, TORSOS)
    import people_famous as PF
    import people_turned as PT
    import facehouse as FH
    import turnhead as TH
    TH.install(PP.V)                             # turned heads, first in line (people_turned, famous, house: before it)
    PF.install()
    PT.install()
    FH.install_turned()
    V = PP.V
    if kit_torso_view not in V.TORSO_EXTRAS:
        V.TORSO_EXTRAS.append(kit_torso_view)
    import people_hats as PH                     # craft change 1: a crowd member's beanie or cap, every view
    if PH.draw not in V.HEAD_WEAR:
        V.HEAD_WEAR.append(PH.draw)
    import people_work as PW
    if PW.police_strap_over not in V.HEAD_WEAR:        # Coplifting: the vest's strap over the arm, side-on
        V.HEAD_WEAR.append(PW.police_strap_over)
    if PP.headphones_over_neck not in V.HEAD_WEAR:   # GTA chat 10: from behind the neck is drawn after the torso's
        V.HEAD_WEAR.append(PP.headphones_over_neck)  # props, so the band round its back is drawn again over it
    for sp in cast.values():                     # one person may have several looks (Brand's four): the head and
        TC.HEADS[sp['who']] = kit_head           # torso are chosen from the look being drawn, not from the name
        TC.TORSOS[sp['who']] = kit_torso
        if sp.get('kit_famous'):                 # a famous look's curls behind the head
            TC.HAIR_BEHIND[sp['who']] = PF.hair_back
    return cast


def kit_head(img, p, sp, t, hx, hy):
    """The look's own head: a head extra (the wig), a measured or named part, or the invented front face."""
    import people_parts as PP
    ex = _extras()
    fn = next((ex[e][1] for e in sp.get('kit_extras', ()) if ex[e][0] == 'head'), None)
    fn = fn or (_head_parts()[sp['kit_head']] if sp.get('kit_head') else PP.front_head)
    return fn(img, p, sp, t, hx, hy)


def kit_torso(img, p, sp, t):
    """The look's torso pieces, in the order written (open collar, open shirt, crucifix, scarf...); none: the plain
    torso. A head that repaints the neck (braids) lays the collar again itself (neck_redrawn)."""
    ex = _extras()
    for e in pieces(sp):
        if e == 'open collar' and sp.get('neck_redrawn'):
            continue
        _draw_piece(e, ex[e][1], img, p, sp, t)


PRINTS = ('workwear', 'flowers', 'palms', 'unicorn')   # prints ON the clothes: never over the shirt, collar or skin


def _draw_piece(e, fn, img, p, sp, t):
    """One torso piece. New films (people.load stamps 'one_line'): a print (PRINTS) goes on its own layer and is kept
    off whatever the clothes drew on the body's cloth: shirt, collar, lapels (body.Pen.cover, people_parts.on_layer), so no print can cross a collar, whatever its
    coordinates (Sam on Open Wounds cast v2, n6: "Kemi's orange detailing travels over her white collar"; its first
    fix was in her drawing's coordinates only). Films before keep drawing it straight on. Kittest print_never_on_collar."""
    base = getattr(p, 'base', p)                # a WrapPen: the torso's own pen, which keeps the record
    cov = getattr(base, 'covered', None) if sp.get('one_line') else None
    if cov is None:
        return fn(img, p, sp, t)
    if e not in PRINTS:                         # a piece laid on the cloth (the open collar): it joins the record
        rec = getattr(p, 'pen', p)
        with rec.cover(started=True):
            fn(img, p, sp, t)
        base.covered = cov | rec.covered
        return
    import people_parts as PP
    PP.on_layer(img, p, lambda d: fn(img, d, sp, t), lambda a: ~cov)


def faults(cast):
    """Blessed's notes 5, 13, 15, 45 (a repeated note): a face on the house head draws no mouth at rest. Everyone the
    kit builds must be drawn by the kit's own face (or a part over it)."""
    import people_parts as PP
    TC = PP.B                                    # the engine holds each look's head and torso (HEADS, TORSOS)
    ok = {kit_head}
    return [f"{sp['name']}: not on the kit's face (no mouth at rest; Blessed notes 5, 13, 15, 45)"
            for w, sp in cast.items() if TC.HEADS.get(sp['who']) not in ok]


# ---------------------------------------------------------------------------------------------- sheet
YAWS = (0, 45, 90, 135, 180)      # the sheet's turns (chat 4d: every view, the rule that a person turns as drawn)


def sheet(film, out, cast=None, yaws=YAWS, crowd=8):
    """Every person in the people file at five turns (front, three-quarter, side, three-quarter behind, behind) at
    true heights, a 1.75 m person's scale; each crowd's first `crowd` members after them."""
    import people_parts as PP
    from PIL import Image, ImageDraw, ImageFont
    B, V = PP.B, PP.V
    from satire_style import install_circle_hands
    install_circle_hands(B)
    cast = dict(cast or load(film))
    for w, cd in crowds(film).items():
        for i in range(crowd):
            cast[f'{w}{i}'] = crowd_person(cd, i)
    cast = install(cast)
    B.SS = 1
    font = lambda n: ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), n)   # noqa: E731
    tw, th, per = 200, 360, len(yaws)
    cols = 2
    rows = (len(cast) + cols - 1) // cols
    img = Image.new('RGB', (40 + cols * per * tw, 80 + rows * th), (232, 228, 222))
    d = ImageDraw.Draw(img)
    d.text((20, 20), f'{film}: people from the description (turned {", ".join(map(str, yaws))})', font=font(34),
           fill=(30, 30, 30))
    cam = B.Cam(1.0, 540, 960)
    for i, (w, sp) in enumerate(cast.items()):
        s = 0.5 * sp['height'] / 1.75
        x0, y0 = 20 + (i % cols) * per * tw, 70 + (i // cols) * th
        d.text((x0 + 4, y0), f"{sp['name']} ({sp['height']:.2f} m)", font=font(20), fill=(30, 30, 30))
        for k, yaw in enumerate(yaws):
            tile = Image.new('RGBA', (1080, 1920), (232, 228, 222, 255))
            V.person(tile, cam, 540, 840 - 928 * s, s, dict(sp), 0.0, yaw)
            tile = tile.crop((290, 60, 790, 880))
            tile.thumbnail((tw, th - 34))
            img.paste(tile.convert('RGB'), (x0 + k * tw, y0 + 28))
    img.save(out, quality=88)
    for line in colour_faults(film):             # replay test 2: far from the photo, said at once
        print('COLOUR:', line)
    return out


def cast_sheet(out):
    """The catalogue's tile: the kit's test cast (Blessed's invented people)."""
    return sheet('blessed', out)


# ---------------------------------------------------------------------------------------------- lines for the page
def lines(film):
    """Each person's description, one page line each, for page.py (a note on a person changes these lines, not
    code): [(line number of the person's block, 'who (Name): their facts')]."""
    path = people_file(film)
    if not os.path.exists(path):
        return []
    text = open(path).read()
    starts = {m.group(1): text[:m.start()].count('\n') + 1 for m in re.finditer(r'^#\s*(\w+)\s*:', text, re.M)}
    return [(starts[w], f"{w} ({d['name']}): " + '; '.join(d['_lines'])) for w, d in parse(text).items()]


# ---------------------------------------------------------------------------------------------- main
if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'sheet':
        print(sheet(sys.argv[2], sys.argv[3]))
    elif cmd == 'describe':
        for w, d in parse(open(people_file(sys.argv[2])).read()).items():
            print(f"# {w}: {d['name']}\n" + '\n'.join('    ' + ln for ln in d['_lines']), flush=True)
