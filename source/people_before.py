"""people_before: the old sides of the people kit's old-or-new switches, for FINISHED films' own files only.

Tool audit chat 4 (3 Dec 2026; Sam, 2 Dec: "be able to redraw the last 5 films ... ensure that all future films are not
touching old ideas and old code"). Until then people.py itself held six lists of finished films that kept an older
drawing (BEFORE_DEFAULTS, BEFORE_SEX, BEFORE_SEATED, BEFORE_BODY, BEFORE_BOB, BEFORE_POOL), so the kit had two ways
and a new film was one wrong name away from the old one. Now the kit has one way (people.load, people.crowds), and
the lists live here, word for word, with the load and crowds they steered, so the finished films' own code (Open
Wounds, Grand Theft Autism, Milburn, Patriots 5, Protest Tiers, Huwbris) still draws them as posted when a test or
the freeze check runs it. A posted film is redrawn from its saved copy (freeze.py); this file goes to the store with
the last of the finished films' code. No kit file and no film in work may load it (kittest
old_sides_only_for_finished_films).

One kit route (Dumbsday lessons point 2, Sam's Y, 20 Dec): the kit's drawing has no old sides left, so the stamps
this sets steer nothing; a finished film's live files still load with it (some of their people files say neither
woman nor man), but draw with today's kit. The film AS POSTED is drawn only from its saved copy (freeze.py recut).

    load(film), crowds(film)    as people.load / people.crowds were before chat 4 (the same results, pixel for pixel)
"""
from people import (DescriptionError, parse, people_file, person, seat_body)   # noqa: F401

SEAT_BODY = {'brexit-is-done': ('may', 'kemi', 'blair'), 'patriots5': ('tommo',)}   # who came first on the body tool
STAND_BODY = {'brexit-is-done': ('kemi',)}      # standing on the body tool (stand_solid, legs_soft)
BEFORE_SOLID_HAIR = ('blessed', 'brexit-is-done', 'disgraced', 'dwpd', 'facetool', 'grand-theft-autism', 'milburn',
                     'patriots5', 'protest-tiers')   # was hair3d's: films drawn before rule 97 (3 Dec)

BEFORE_DEFAULTS = {'blessed': 'posted before the defaults (its press pack is redrawn pixel for pixel)',
                   'protest-tiers': 'in its final rounds when they came in (16 Nov): the film dresses its own crowds'}
# Woman or man (Open Wounds chat 4, 23 Nov; Sam's note 5 "I'm not sure we have female bodies?", a repeat of GTA's
# "Lucia on a man's box body"): every person line in a new film says `woman` or `man` in its body line, load refuses
# one without it, and `woman` draws the woman's body (SEXED) unless the line sets its own build. Crowd women get it
# too. The films below were finished first: they draw exactly as before (no word, no change; their face-tool
# people keep ignoring the body line, as they always did).
BEFORE_SEX = {'blessed': 'posted', 'facetool': 'the face tool test cast', 'grand-theft-autism': 'posted (Lucia has '
              'her own build woman)', 'milburn': 'posted', 'protest-tiers': 'posted'}
# R7, the seated lower body (25 Nov; views.seated_lower): one shape from the waist to the feet for anyone seated, in
# every new film. The films below were made with the stopgap (views.seat_bottom, knee_cap) and keep it pixel for
# pixel: Open Wounds is locked by Sam ("the seated bottom and knees are reserve job R7, never worked on in this
# film"); the rest are posted.
BEFORE_SEATED = {'brexit-is-done': 'Open Wounds, locked by Sam (24 Nov)', 'blessed': 'posted', 'facetool': 'test cast',
                 'grand-theft-autism': 'posted', 'milburn': 'posted', 'protest-tiers': 'posted'}
# Every NEW film's named people on the body tool from the start (Disgraced, Sam 29 Nov); films with a people file
# before 29 Nov kept what they had.
BEFORE_BOB = ('blessed', 'brexit-is-done', 'disgraced', 'facetool', 'grand-theft-autism', 'milburn', 'patriots5',
              'protest-tiers')   # films before the solid bob (2 Dec) keep their old bobs
BEFORE_BODY = ('blessed', 'brexit-is-done', 'facetool', 'grand-theft-autism', 'milburn', 'patriots5', 'protest-tiers')
# The pooled crowd pack (crowd pool chat 1, Sam 26 Nov): the films below kept their own crowds.
BEFORE_POOL = {'blessed': 'posted', 'facetool': 'test cast', 'grand-theft-autism': 'posted', 'milburn': 'posted',
               'protest-tiers': 'posted', 'brexit-is-done': 'Open Wounds, locked by Sam (its workers and guests drawn '
               'as approved; chat 27 is changing its code)'}


def seat_r7(film):
    """Does this film draw seated people with R7's lower body? (every film not in BEFORE_SEATED)"""
    return film not in BEFORE_SEATED


def load(film):
    """The film's people file -> {who: engine person} (crowds apart: crowds()), as people.load was before chat 4."""
    ds = {w: d for w, d in parse(open(people_file(film)).read()).items() if 'crowd' not in d}
    if film not in BEFORE_SEX:                    # Open Wounds (chat 4): a new film's every person says woman or man
        no = [w for w, d in ds.items() if not d.get('sex')]
        if no:
            raise DescriptionError(f"{film}: {', '.join(no)}: the body line must say woman or man "
                                   f"(e.g. 'body: 1.70 m, woman'; Sam's note 5, people.BEFORE_SEX)")
        for d in ds.values():
            d['_new'] = True
    for d in ds.values():
        if film not in BEFORE_POOL:              # crowd pool chat 1: a new film's turned ponytails hang from the back edge
            d['pony_edge'] = True
    out = {w: person(d) for w, d in ds.items()}
    if seat_r7(film):                             # R7: the seated lower body as one shape (BEFORE_SEATED keep the old)
        for sp in out.values():
            sp['seat_r7'] = True
    for who in SEAT_BODY.get(film, ()):          # the body tool, person by person
        seat_body(out[who])
    if film not in BEFORE_BODY and seat_r7(film):  # a new film: everyone named on the body tool (BEFORE_BODY above)
        for sp in out.values():
            seat_body(sp)
    for who in STAND_BODY.get(film, ()):
        out[who].update(stand_solid=True, legs_soft=True)
    if film not in BEFORE_SOLID_HAIR:      # Huang chat 2 (Sam on cast v2, the small figure's grin "too wide and
        for sp in out.values():                   # weird"): a new film's grin keeps its lines' share when drawn small
            if sp.get('kit_house') is not None:
                sp['kit_house']['grin_scaled'] = True
    if film not in BEFORE_BOB:                    # DWP'd (Sam's 1 Y, 2 Dec): a new film's bob is the solid 3D bob
        for sp in out.values():                   # (bob3d), the same haircut from every side; films before keep theirs
            if sp.get('kit_face', {}).get('hair') == 'bob':
                sp['kit_face']['hair_solid'] = True
    if film in BEFORE_BODY:                       # posted films keep the old flat seated legs, by name (views_b
        for sp in out.values():                   # seated_lower refuses them without this stamp; DWP'd, 2 Dec)
            if not sp.get('seat_solid'):
                sp['seat_old'] = True
    return out


def crowds(film):
    """The film's crowds -> {who: description}, as people.crowds was before chat 4: a film built before the crowd
    defaults (BEFORE_DEFAULTS) keeps its crowds exactly as drawn."""
    out = {w: d for w, d in parse(open(people_file(film)).read()).items() if 'crowd' in d}
    for d in out.values():
        d['crowd_defaults'] = film not in BEFORE_DEFAULTS
        d['crowd_sex'] = film not in BEFORE_SEX     # Open Wounds: crowd women get the woman's body
        d['seat_r7'] = seat_r7(film)                # R7: a seated crowd member's lower body as one shape
        if film not in BEFORE_POOL and d['crowd_defaults']:   # the pooled pack (POOL): every new film's crowds
            d['crowd_pool'] = True
    return out
