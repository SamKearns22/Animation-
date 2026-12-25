#!/usr/bin/env python3
"""MAP  methods: the right way to draw each kind of thing, read before a film starts (Right first time, step 2; Sam's
list, 5 Dec: "a list of the right way to draw each kind of thing, read before a film starts (hair by style, likeness,
sitting, seen from behind, crowds)"). The 25 "wrong method" notes of the four measured films (notes/proposals/
right-first-time-step0.md, the b notes) were each a proven way not used: hair turned by flat pieces per view, a woman's
build from a man's, hand-built sitting legs, a crowd of copies, light set per shot, a nod that slid the head.

Since 24 Dec the ways are the flat people's (Statement Three); the old solid ones are in git before that day. One list, kept here:
  METHODS ............ [Method]: the kind of thing; the words, people-file or places signs that bring it in; the proven
                       way (tool) in a line; the wrong way it replaced (the note); the kit test that proves it.
  GAPS ............... kinds with NO proven way yet (Statement Two): a plan that needs one says so plainly and practises
                       it (or tells Sam it can't be done yet) before any drawing.
  for_film(film) ..... the rows a film needs, from its brief checklist, its people file (each person's hair style, a
                       real person's head, a woman's build, a crowd) and its places file (seats, beds, views): [lines]
  guide() ............ every row, printed (python3 source/methods.py guide)
  kitfilm.begin / kitfilm.lookups write for_film's lines into the film's notes under "## Methods for this film".

    python3 source/methods.py film FILM     the lines for a film (also written at its start)
    python3 source/methods.py guide         every row
"""
import os
import re
import sys
from collections import namedtuple

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

Method = namedtuple('Method', 'key kind words way tool instead test')
HEADING = '## Methods for this film (read before planning)'

METHODS = [
    Method('hair_cut', 'Hair', r'\bhair\b|haircut|parting|quiff|\bbob\b|\bbald\b|\bponytail|\bbraid|\bbun\b|tied back',
           "a real person's is traced with their head from their own photos, one shape every view is taken from: name the signature traits first, no skin where the photos show hair; "
           "an invented person's is one of the kit's cuts. One version to Sam, never three",
           'blocks_face.py (references/faces/NAME/trace.py); blocks_folk.HAIR', 'pieces nudged per view by eye (Jensen Huang v1: "clearly the wrong tool")', 'rule 97'),
    Method('likeness', "A real person's face", r'',
           '4 or more front or three-quarter photos from 6 or more sources, each checked to be them; write the four things a stranger knows them by; trace every shape; look beside two photos, one turned, at phone size. '
           "An actor in a role is drawn as the character: hair, beard, makeup and headgear from the film's own in-character pictures",
           'blocks_face.py; notes/blocks-faces.md "How to draw a new face"; whophotos.py; nametest.py',
           "a head drawn by eye, or from one photo (Open Wounds 5, 7, 21); an actor's red-carpet hair on a character (Dumbsday, twice)", "Sam, 23 Dec: \"That is very very good\""),
    Method('woman_build', "A woman's or a child's build", r'\bwoman\b|\bwomen\b|\bgirl\b|\blady\b|\bboy\b|\bchild|\bkids?\b',
           "the people file says woman, man or an age, and a build word; the figure is that build's own, never a man's with another head", 'blocks_shapes.py', "a man's body with a woman's head (Open Wounds 5, 7)", ''),
    Method('cloth_capes', 'A cape, cloak, robe or gown', r'\bcape|\bcloak|\bhood\b|mantle|\brobe|\bgown',
           "the kit's robe or cape hangs from the shoulders, front, side and back, and trails by itself as they move", 'blocks_flat.py (robe, cape); blocks_chamber.py (gown)', 'a stiff flat shape that never moves', "Sam, 23 Dec"),
    Method('sitting', 'Sitting, standing up, sitting down', r'\bsit|\bsat\b|\bseat|\bchair\b|\bbench\b|\bsofa\b|\bcouch\b|\bbed\b|\bcot\b|\bstool\b',
           "the plan's `sits:` with the seat's real height; lap and knees show front on, the feet never move as they rise", 'blocks_poses.py (sit, rise); blocks_seats.py', "hand-built legs per shot (DWP'd 3, twice)", ''),
    Method('behind', 'Anyone seen from behind', r'from behind|back view|over (his|her|their) shoulder|walks? away|\bback to\b',
           "the person's own back drawing; hands held in front are hidden, so choose a pose that reads from there", 'blocks_flat.py (back)', 'a pose that reads only from the front', ''),
    Method('crowd', 'A crowd or a group on screen', r'\bcrowd|\bprotest|\bstaff\b|\baudience|\bworkers\b|\bguests\b|\bgroup\b|\bdancers\b|\bmembers\b|\bqueue\b',
           'invented people who all differ, each on their own rhythm; offer Sam ways to vary their behaviour before their moves are built (rule 94)', 'blocks_crowd.py; blocks_folk.py; research/crowds-and-big-action.md for a mass crowd',
           'a crowd of near copies (The Patriot 5 notes 6, 13)', 'rule 94'),
    Method('light', 'Light in a place seen in more than one shot', r'\blight|\blamp|\bmoon|\bwindow|\bnight\b|\bsun',
           "light from a real source in the place (window, lamp, moon), written once in the place's plan; compare every view of it on one sheet", 'places.py', 'light set per shot (The Patriot 5 notes 39, 44, 47, 48)', 'by eye'),
    Method('touch', 'One person touching another, or a hand on a thing', r'\bhand on|\bhug|\bshake hands|\bhandshake|\bpat\b|\bpush|\bholds?\b|\bgrab|\btouch|\bembrace|arm round',
           "the plan's `hand R: on NAME` or `holds:`; it lands on the other person's own drawing, and says so when it cannot reach", 'film_plan.py; physical.py', "a hand floating on Barlow's chest (Huang-derful 27)", ''),
    Method('moves', 'A new or complex move among people and things', r'\bgrab|\breach|\btakes?\b|\bpicks? up|\bcarr(y|ies)|\bsteps?\b|\bwalks? (in|out|through|past|off)|'
           r'\bopens?\b|\bdoor\b|\bshelf|\bshelves|\bfridge|\bbehind (him|her|them)|\bin front of|\bpasses\b',
           "the plan's words first (walks, holds, does); what they cannot say is worked out in metres before drawing, and only what passed is drawn", 'film_plan.py; moveplan.py (its MAP)',
           'moves posed by eye then fixed note by note (Coplifting robber, chats 7-13)', 'rule 102'),
    Method('lying', 'Someone lying down', r'\blying\b|\blies\b|\blay\b|on the floor|on the ground|\bcollapses?\b|from above',
           "seen from the side: `does: lie_down`, `lie_back`, `lie_front`, `get_up`; falling over: `does: slip, trip, faint, shoved, off_chair, down_steps ...` (blocks_falls). From above or curled up there is only the old solid body: ask Sam", 'blocks_acts.py; lying.py', 'a standing drawing laid on its side; balloon heads (Sam, 10 Nov)', ''),
    Method('blow', 'A punch, kick or shove', r'\bpunch|\bkick|\bslap|\bhits? (him|her)\b|\bjab\b|\bhaymaker|\bfight',
           "a bout: each blow lands on the other person's own drawing, and they move on the picture after", 'blocks_bouts.py', 'a reaction before contact; a light hit felling a man', "Sam, 23 Dec"),
    Method('attack', 'A leap, pounce or animal attack', r'\bleap|\bpounce|\battack|\btackle|\bwolf|\bwolves|\bknock(s|ed)? (him|her|them)? ?(down|over)|\bthrown\b',
           "the leap's path ends on the victim's chest and rides him down; the victim's own fall is still an old solid drawing: learn it flat first", 'attack.py; pounce.py; wolf.py; blocks_lap.py (onto a lap)', 'wolves that jumped over the man yet he fell (Open Wounds 13)', ''),
    Method('nod', 'A nod, a bow, looking up or down', r'\bnod|\bbows?\b|looks? (up|down)|\bhead (down|up)', "the plan's `nods:` and `looks:`, sized to the shot by themselves", 'film_plan.py', 'a nod that slid the head (Open Wounds 26)', ''),
    Method('stare', 'Shock, a stare, any feeling', r'\bstare|\bwide.eyed|\bshock|\bgasp|\bstartled', 'a feeling by name and strength, never a guessed setting', 'actingset.py; guides/acting-set.md', 'eyes that could not open (The Patriot 5, 51)', ''),
    Method('coaster_ride', 'A ride on a rollercoaster', r'roller ?coaster|\bcoaster\b|\bride\b.*\b(drop|loop)',
           "the track built from the forces it should give; the camera on a rig ahead of the train; riders' bodies on springs; learned with the old solid riders", 'coaster.py; coaster_practice.py', 'the car drawn over the raised arms', "Sam, 18 Dec: \"Haha that's funny. Love it.\""),
    Method('staging', 'Staging Sam gave a reference for', r'\breference|\blike in\b|\bas in the\b', "stage from Sam's reference first, then fit the shot", "the plan's staging", "two-shot staging that ignored his reference (DWP'd)", ''),
]

GAPS = [
    ('an afro, dreadlocks or loose braids on an invented person', r'\bloose braids|\bafro|\bdreadlock', 'draw that cut in blocks_folk, every view'),
    ('a leap by any animal but a wolf (dog, big cat, bird)', r'\bdog\b|\blion|\btiger|\bleopard|\bbear\b|\bbird\b|\bhawk|\beagle', 'draw that animal side on in leap, ride and land poses'),
    ('somebody falling flat', r'\bfalls?\b|\bfell\b|\bcollapses?\b|knocked out', 'its own learning chat; Sam asked for the research and a price first (R24, notes/next-jobs.md)'),
    ('a horse, a car crash, swimming', r'\bhorse|\bcrash|\bswim', 'say so to Sam plainly; practise it (guides/pose-kits.md)'),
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
        if style:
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
    out = []
    for what, words, then in GAPS:
        hit = re.search(words, brief)
        if hit:
            out.append(f'- NO PROVEN WAY YET: {what} (brief: "{hit.group(0)}"). First: {then}.')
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
    """Every row in plain lines (there is no page of its own: a film's start writes the rows it needs into its notes)."""
    return '\n'.join([f'- {m.kind}: {m.way}. Tool: {m.tool}. Not: {m.instead}.' for m in METHODS] + [f'- NO PROVEN WAY YET: {what}. First: {then}.' for what, _w, then in GAPS])


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['film'] and len(a) > 1:
        print('\n'.join(for_film(a[1])))
    elif a[:1] == ['guide']:
        print(guide())
    else:
        print(__doc__)
