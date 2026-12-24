#!/usr/bin/env python3
"""MAP  methods: the right way to draw each kind of thing, read before a film starts (Right first time, step 2; Sam's
list, 5 Dec: "a list of the right way to draw each kind of thing, read before a film starts (hair by style, likeness,
sitting, seen from behind, crowds)"). The 25 "wrong method" notes of the four measured films (notes/proposals/
right-first-time-step0.md, the b notes) were each a proven way not used: hair turned by flat pieces per view, a woman's
build from a man's, hand-built sitting legs, a crowd of copies, light set per shot, a nod that slid the head.

One list, kept here (METHODS), so the guide and the film's start can never disagree:
  METHODS ............ [Method]: the kind of thing; the words, people-file or places signs that bring it in; the proven
                       way (tool) in a line; the wrong way it replaced (the note); the kit test that proves it.
  GAPS ............... kinds with NO proven way yet (Statement Two): a plan that needs one says so plainly and practises
                       it (or tells Sam it can't be done yet) before any drawing.
  for_film(film) ..... the rows a film needs, from its brief checklist, its people file (each person's hair style, a
                       real person's head, a woman's build, a crowd) and its places file (seats, beds, views): [lines]
  guide() ............ guides/methods.md, written from METHODS (python3 source/methods.py guide)
  kitfilm.begin / kitfilm.lookups write for_film's lines into the film's notes under "## Methods for this film".

    python3 source/methods.py film FILM     the lines for a film (also written at its start)
    python3 source/methods.py guide         rewrite guides/methods.md
"""
import os
import re
import sys
from collections import namedtuple

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

Method = namedtuple('Method', 'key kind words way tool instead test')
LONG = ('long', 'braids', 'wavy', 'blonde', 'ponytail', 'curly')   # hair styles with no solid cut yet
HEADING = '## Methods for this film (read before planning)'

METHODS = [
    Method('hair_cut', 'Hair, short (swept, back, side parting): any real or invented person',
           r'\bhair\b|haircut|parting|quiff',
           'the flat kit (Statement Three; Sam, 24 Dec: 3D only for a shot he has said yes to): hair traced once off their photos, its front outline and its '
           'side outline, and drawn flat from each side; name the signature traits first; show Sam three versions pushed by different amounts',
           "references/faces/NAME/trace.py ('hair': front, outer, side; 'strands'); invented people blocks_folk.HAIR; blocks_side (side view)",
           'flat hair pieces per view nudged by eye (Jensen Huang v1: "clearly the wrong tool"; Open Wounds 2, 3, 4)',
           'rule 97'),
    Method('hair_bob', 'Hair, a chin-length bob', r'\bbob\b',
           'the flat kit (Statement Three; Sam, 24 Dec: 3D only for a shot he has said yes to): traced or blocks_folk bob, front and side outline',
           "references/faces/NAME/trace.py; blocks_folk.HAIR 'bob'; blocks_side",
           'the turned bob put together from separate flat pieces (DWP\'d: "this angle is incorrect", "terrible")',
           ''),
    Method('hair_bald', 'Bald or a fringe round the back', r'\bbald\b',
           'nothing to cut: the bare skull, a clipped band round the back where the photos show one',
           'facehouse_c._turn_hair0 (bald); people \'hair: bald\'', 'a shine that read as a balloon lying down (Sam, 10 Nov)',
           ''),
    Method('cloth_capes', 'A cape, cloak or hood (anything worn that hangs and swings)', r'\bcape|\bcloak|\bhood\b|mantle',
           'cloth by weight: worked out in numbers first (weighted points and threads pinned to the body, gravity, '
           'the wind it meets, kept out of the body and seat), then drawn through the kit\'s own view, the part behind '
           'the body before the person and the rest after; cloth checks (stretch, inside the body, jumps) before drawing',
           'cloth.py (cape, cloak, hood, locks, Frame, person, faults); worked example cloth_practice.py',
           'a cape drawn as a stiff flat shape that never moves (first try: a cone; then a tissue-light cape that blew '
           'about: the weight is in the tool now)',
           "Sam's pass, 18 Dec (notes/learn/capes/capes-practice.mp4)"),
    Method('coaster_ride', 'A ride on a rollercoaster (riders in a moving car: drops, bumps, the wind)',
           r'roller ?coaster|\bcoaster\b|\bride\b.*\b(drop|loop)',
           'the track built from the forces it should give (lift, a near-weightless crest, the drop, a 3 g pull-out), '
           'speed from height; the camera on a rig ahead of the train in the car\'s smooth frame, a little above the '
           'riders (bumps shake the train in frame); riders seated with the kit\'s seated tools, arms up in a wide V, '
           'their body, head and arms on springs driven by the felt load; capes, cloaks and hoods in the world in still '
           'air (cloth.py) so the wind and weightlessness come from the ride; mouths v:O over the crest then v:AI with '
           'sing_smile; car sides drawn before the riders, the nose and lap bars after',
           'coaster.py (track, car, camera, rider_motion); worked example coaster_practice.py; cloth.py',
           'hair locks on short hair read as spikes (none on short hair; long hair waits for its own haircut); the car '
           'drawn over the raised arms (sides now first); open/shout mouths barely opened a house head',
           "Sam's pass, 18 Dec (notes/learn/coaster/coaster-practice.mp4: \"Haha that's funny. Love it.\")"),
    Method('likeness', "A real person's face (likeness)", r'',
           'the face tool from 4+ front or three-quarter photos found myself from 6+ sources; the likeness check; then '
           "the house head ('head: house NAME, hair PIECE, look detail'); the blind name test before the cast sheet. "
           "An actor in a role (Sam, 18 Dec): the character, not the actor: the look (hair, beard, makeup, skin, "
           "headgear) from the film's own in-character pictures, a broad set (Sam, 18 Dec: 5+ per character from "
           "4+ sources: film stills, trailer frames, promo images, posters), filed as references/FILM/character-NAME-NN-WHERE.jpg; "
           "what they agree on is the look; real photos only for the face measures",
           'facepick.py (make, tune, verdict); nametest.py; people.colour_faults',
           "a head drawn by eye, or from one photo (The Patriot 5 notes 5, 12; Open Wounds 5, 7, 21); an actor's "
           "red-carpet hair and beard on a character (Dumbsday likeness sheet 1, Sam twice)",
           'kittest start_lookups (the face tool started at begin)'),
    Method('woman_build', "A woman's build", r'\bwoman\b|\bwomen\b|\bgirl\b|\blady\b',
           "people file 'body: H m, woman, build woman': the woman's figure learned from her own photos (waist and hip "
           "show between arm and body; the arm a little back when turned)",
           "people.py (build woman); views.standing (female arms); notes/learn/womans-build",
           "a man's body with a woman's head (Open Wounds 5, 7; DWP'd legs from Huw's body)", ''),
    Method('sitting', 'Sitting (chair, bench, bed, car), standing up, sitting down',
           r'\bsit|\bsat\b|\bseat|\bchair\b|\bbench\b|\bsofa\b|\bcouch\b|\bbed\b|\bcot\b|\bstool\b',
           "the sitting kit's measured seats and moves; R7's lower body (lap, knee, bum); every straight edge he sits on "
           "named in LEVEL_PIECES so it reads level both sides",
           'sitting.py (Seat, Desk, pose, stand_up, sit_down); moves.seated; levelcheck.py',
           "hand-built legs per shot (DWP'd 3, twice); the bed's edge stepping down beside him (The Patriot 5, 23)",
           'kittest straight_edges_read_level'),
    Method('behind', 'Anyone seen from behind (or three-quarter behind)',
           r'from behind|\bbehind\b|back view|over (his|her|their) shoulder|walks? away|\bback to\b',
           'the flat kit (Statement Three; Sam, 24 Dec: 3D only for a shot he has said yes to): the back drawing (no three-quarter); only poses that read from behind (rule 64)',
           "blocks_flat (view 'back'); moves.READS_FROM_BEHIND",
           'a long thin stalk of neck (The Patriot 5 shot 6, close behind Danny); a pose that reads only from the front',
           'kittest back_neck_flares'),
    Method('crowd', 'A crowd or a group on screen',
           r'\bcrowd|\bprotest|\bstaff\b|\baudience|\bworkers\b|\bguests\b|\bgroup\b|\bdancers\b|\bmembers\b|\bqueue\b',
           "the people kit's crowd lines, varied by default per member (skins from the place, haircuts, builds, hats); "
           "real members varied, never copies; offer Sam ways to vary their behaviour before building moves (rule 94)",
           'people.py (crowds, crowd_person); research/crowds-and-big-action.md for a mass crowd',
           'a crowd of near copies (The Patriot 5 notes 6, 13)', 'rule 94; kittest crowd_variety_offered'),
    Method('light', 'Light in a place seen in more than one shot', r'\blight|\blamp|\bmoon|\bwindow|\bnight\b|\bsun',
           "light from a real source in the place (window, lamp, moon); the first view of a place is its main style; "
           "PLACE_VIEWS names each view so every other one keeps its light",
           'places.py (places file); lightcheck.py (PLACE_VIEWS)',
           'light set per shot (The Patriot 5 notes 39, 44, 47, 48)', 'kittest places_keep_one_light'),
    Method('touch', 'One person touching another, or a hand on a thing',
           r'\bhand on|\bhug|\bshake hands|\bhandshake|\bpat\b|\bpush|\bholds?\b|\bgrab|\btouch|\bembrace|arm round',
           "the touching tool on the other person's own drawing (or the thing's), never pasted by a film's own code; "
           "a touch it can't do yet is said to Sam plainly",
           'touching.py (Placed, spot, reach, check); figure.HAND grip', "a hand floating on Barlow's chest (Huang-derful 27)",
           'rule 98; kittests touching_lands_on_things, touching_lands_or_refuses'),
    Method('moves', 'A new or complex move: reaching, taking, carrying, stepping, opening, moving through a set, '
           'people and things passing in front of each other',
           r'\bgrab|\breach|\btakes?\b|\bpicks? up|\bcarr(y|ies)|\bsteps?\b|\bwalks? (in|out|through|past|off)|'
           r'\bopens?\b|\bdoor\b|\bshelf|\bshelves|\bfridge|\bbehind (him|her|them)|\bin front of|\bpasses\b',
           'moves by numbers: the room as solids in metres; every target tried from every sensible standing spot by '
           'the standard tests before drawing; only what passed is planned; arms and feet solved from where hands '
           'and feet must be, feet pinned to the floor; checked every 12th of a second, finer only round a fault; '
           'after any change every body part looked at',
           'moveplan.py (sweep, judge_with, assign, timeline, arm_to, scan, record); world.py (THROUGH, SEEN, '
           'LAYER, LOOK); stepup.py (feet)',
           'moves posed by eye then fixed note by note (Coplifting robber, chats 7-13: through the fridge and door, '
           'two drinks in one hand)',
           'rule 102; kittests moves_by_numbers_plans_like_the_robber, layer_check_sees_who_is_in_front'),
    Method('lying', 'Someone lying down, or seen from a high camera',
           r'\blying\b|\blies\b|\blay\b|on the floor|on the ground|\bcollapses?\b|from above',
           'the flat kit (Statement Three; Sam, 24 Dec: 3D only for a shot he has said yes to): lying on the back or front, falling and getting up are drawn flat from the side. Seen from above, or curled '
           'up, is not in the flat kit yet: learn it first, or ask Sam about 3D for that shot',
           'blocks_acts (lie_back, lie_front, lie_down, get_up, rise)', 'squashed flat drawings and balloon heads (Sam, 10 Nov)', ''),
    Method('attack', 'A leap, pounce, tackle or animal attack, and the person knocked down',
           r'\bleap|\bpounce|\battack|\btackle|\bwolf|\bwolves|\bdog\b|\bknock(s|ed)? (him|her|them)? ?(down|over)|\bthrown\b',
           "attack.Attack: the leap's path ends on the victim's drawn chest and rides him down; the hit decides stagger, "
           "collapse or a throw back (feet swept, no squat); its own checks run on what it draws",
           'attack.py; pounce.py (plan, knock, check, check_fall); moves.thrown; lying.thrown',
           'wolves that jumped over the man yet he fell (Open Wounds 13); the old squat-and-fall for every hit',
           'kittests attack_drawn_from_the_tools, thrown_back_not_squatting, pounce_victim_falls_by_the_hit'),
    Method('blow', 'A punch, kick or slap', r'\bpunch|\bkick|\bslap|\bhits? (him|her)\b|\bjab\b|\bhaymaker',
           'pounce.blow: the blow ends on the target within reach; only a flying kick, a head blow or a man caught off '
           'balance floors him; moves.hit_react for the stagger',
           'pounce.py (blow, knock); moves.hit_react', 'a reaction before contact; a light hit felling a man',
           'kittest blows_move_the_victim_by_weight'),
    Method('nod', 'A nod, a bow of the head, looking up or down', r'\bnod|\bbows?\b|looks? (up|down)|\bhead (down|up)',
           'the flat kit (Statement Three; Sam, 24 Dec: 3D only for a shot he has said yes to): the face slides between hair and neck, most in the middle, least at the edge; the head itself stays on its neck',
           'film_plan nods; blocks_flat._head (blocks_face slide)', 'a nod that slid the whole head (Open Wounds 26); a head tipped as a 3D thing (Commons, 24 Dec)', ''),
    Method('stare', 'Eyes wide, a stare, shock', r'\bstare|\bwide.eyed|\bshock|\bgasp|\bstartled',
           "the house eye that opens wide (the lids open, the coloured part keeps its size so white shows round it)",
           "faces.eyes (wide); turnhead.eyes (st['wide']); the acting set", 'eyes that could not open (The Patriot 5, 51)', ''),
    Method('arms_head', 'An arm across or in front of the face', r'\bcovers? (his|her) face|hand to (his|her) face|\bsalute|\bwave',
           "new films judge the arm against the head from the 3D pose itself (views_d.over_head_mask): never a per-shot "
           "'arm_front' setting", 'views_d (arm_depth)', 'an arm fading into the head (The Patriot 5 notes 29, 37, 40)',
           'kittest arm_judged_against_the_head'),
    Method('hair_tied', 'Hair tied back: a low ponytail, braids up in a bun (any invented or real person)',
           r'\bponytail|\bbraid|\bbun\b|tied back',
           'the flat kit (Statement Three; Sam, 24 Dec: 3D only for a shot he has said yes to): the tail or bun is a flat piece hung behind the head (behind=1), with a front and a side outline',
           "blocks_folk.HAIR 'tied', 'bun'; a trace's hair piece with behind=1",
           'the flat ponytail piece per view (pony_edge), hair drawn over the neck from the front',
           ''),
    Method('staging', 'Staging Sam gave a reference for', r'\breference|\blike in\b|\bas in the\b',
           "stage from Sam's reference first, then fit the shot (Fix the drawing, never the shot)",
           "the plan's staging notes", "two-shot staging that ignored his reference (DWP'd)", ''),
]

GAPS = [
    ('loose braids, an afro or dreadlocks: not in the flat kit yet (long, tied, a bun, a bob, curls and Badenoch\'s braids are)',
     r'\bloose braids|\bafro|\bdreadlock',
     "trace that hair flat, front and side, off the film's own person first; show Sam three versions"),
    ('somebody seen from above, or curled up on the floor: the flat people cannot do it yet', r'from above|\bcurled up|\bcurls up',
     "learn to draw it flat first; only if that fails ask Sam about 3D for that one shot (his yes goes in notes/solid-allowed.tsv)"),
    ('a leap by any animal but a wolf (dog, big cat, bird): the path tool knows them, the drawing has only the wolf',
     r'\bdog\b|\blion|\btiger|\bleopard|\bbear\b|\bbird\b|\bhawk|\beagle',
     'draw that animal side on in leap, ride and land poses first (attack.py raises NeedsLearning)'),
    ('a hand wrapped round a bar seen end on (the grip shows as a closed fist)', r'grips? (the|a) (bar|rail|pole)',
     'draw the wrapped hand seen end on before the shot'),
    ('a horse, a car crash, swimming, climbing: no proven way', r'\bhorse|\bcrash|\bswim|\bclimb',
     'say so to Sam plainly; practise it or name what would first be needed'),
]


def _text(film):
    import kitfilm
    return ' '.join(kitfilm.brief_lines(film)).lower()


def _people(film):
    try:
        import people
        return people.parse(open(people.people_file(film.replace('_', '-')), encoding='utf-8').read())
    except Exception:
        return {}


def _places(film):
    try:
        import places as PL
        return PL.load(film.replace('_', '-'))
    except Exception:
        return {}


def signs(film, brief=None, ppl=None, plc=None):
    """{method key: [why]} the film needs it: brief words, its people (hair styles, real faces, women, crowds) and its
    places (seats and beds, a place seen in more than one view)."""
    brief = _text(film) if brief is None else brief.lower()
    ppl = _people(film) if ppl is None else ppl
    plc = _places(film) if plc is None else plc
    got = {}
    add = lambda k, why: got.setdefault(k, []).append(why)   # noqa: E731
    for m in METHODS:
        if m.words:
            hit = re.search(m.words, brief)
            if hit:
                add(m.key, f'brief: "{hit.group(0)}"')
    for who, d in ppl.items():
        if 'crowd' in d:
            add('crowd', f'people: {who} (a crowd)')
            continue
        house = d.get('house') or {}
        style = house.get('hair') or d.get('hair_style')
        if house:
            add('likeness', f'people: {who} (a real head: house {house.get("name")})')
        if d.get('sex') == 'woman':
            add('woman_build', f'people: {who}')
        if style in ('bob',):
            add('hair_bob', f'people: {who} (bob)')
        elif style in ('bald', 'wisps'):
            add('hair_bald', f'people: {who} ({style})')
        elif style and style not in LONG:              # long styles have no solid cut yet: GAPS says so
            add('hair_cut', f'people: {who} ({style})')
    views = plc.get('views', {})
    for v in views.values():
        for it in v.get('items', []):
            if re.search(r'bed|cot|bench|seat|chair|sofa|stool', it.get('kind', '')):
                add('sitting', f'places: {it.get("name") or it["kind"]}')
                break
    for p, d in plc.get('places', {}).items():
        if len(d.get('views', [])) >= 2:
            add('light', f'places: {p} in {len(d["views"])} views')
    return got


def gaps(film, brief=None, ppl=None):
    brief = _text(film) if brief is None else brief.lower()
    ppl = _people(film) if ppl is None else ppl
    long_hair = [w for w, d in ppl.items() if (d.get('hair_style') or (d.get('house') or {}).get('hair')) in LONG]
    out = []
    for what, words, then in GAPS:
        hit = re.search(words, brief)
        if hit or (what.startswith('hair, long') and long_hair):
            why = f'brief: "{hit.group(0)}"' if hit else 'people: ' + ', '.join(long_hair[:6])
            out.append(f'- NO PROVEN WAY YET: {what} ({why}). First: {then}.')
    return out


def for_film(film, brief=None, ppl=None, plc=None):
    """The lines a film's notes get at its start: each method it needs (why, the way, the tool, the wrong way it
    replaced), then each kind it needs that has no proven way yet."""
    got = signs(film, brief, ppl, plc)
    out = ['', HEADING, '(methods.py at the film\'s start: the proven way for each kind of thing this film has; plan every '
           'person, place and move with these; a NO PROVEN WAY line is practised first or said to Sam plainly)']
    for m in METHODS:
        if m.key in got:
            why = '; '.join(got[m.key][:3]) + (' ...' if len(got[m.key]) > 3 else '')
            out.append(f'- {m.kind} ({why}): {m.way}. Tool: {m.tool}. Not: {m.instead}.' +
                       (f' Proof: {m.test}.' if m.test else ''))
    out += gaps(film, brief, ppl)
    if len(out) == 3:
        out.append('- nothing in the brief, people or places matched a known kind: plan each from the catalogue')
    return out


def write(film, notes_dir=None):
    """Write for_film's lines into the film's notes (once; a second run replaces the section)."""
    import kitfilm
    p = os.path.join(notes_dir or os.path.join(ROOT, 'notes'), f'{kitfilm._norm(film)}.md')
    lines = for_film(film)
    try:
        text = open(p, encoding='utf-8').read()
    except OSError:
        text = ''
    if HEADING in text:
        head, rest = text.split(HEADING, 1)
        nxt = rest.find('\n## ')
        text = head.rstrip('\n') + ('' if nxt < 0 else rest[nxt:])
    with open(p, 'w', encoding='utf-8') as f:
        f.write(text.rstrip('\n') + '\n' + '\n'.join(lines) + '\n')
    return lines


def guide():
    out = ['# The right way to draw each kind of thing (methods.py; read before a film starts)', '',
           '**House style first: every row is flat 2D. 3D only for a shot Sam has said yes to, written in `notes/solid-allowed.tsv` (Sam, 24 Dec).**\n\nWritten from `source/methods.py` (`python3 source/methods.py guide`): edit the list there, never here. At a '
           "film's start `kitfilm.py begin` writes the rows it needs into its notes (\"" + HEADING[3:] + '").', '',
           '| kind | the proven way | tool | not this (the note it came from) | proof |', '|---|---|---|---|---|']
    for m in METHODS:
        out.append(f'| {m.kind} | {m.way} | {m.tool} | {m.instead} | {m.test or "looked at"} |')
    out += ['', '## No proven way yet (Statement Two: say so, practise first)', '']
    out += [f'- {what}: {then}.' for what, _w, then in GAPS]
    p = os.path.join(ROOT, 'guides', 'methods.md')
    with open(p, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    return p


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['film'] and len(a) > 1:
        print('\n'.join(for_film(a[1])))
    elif a[:1] == ['guide']:
        print(guide())
    else:
        print(__doc__)
