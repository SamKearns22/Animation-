"""kittests_engine: a film drawn from its words (film_plan, cost cutting step I, 24 Dec). Every test uses the short proof scene (story/engine-proof-*.txt), or it with one thing broken.

MAP
  plan_faults_name_their_line() ...... each kind of plan that cannot be drawn is refused before anything is drawn, by line number; the proof scene itself has nothing wrong
  plan_hands_land_and_feet_stay() .... a hand put on a thing comes out on it as drawn, one too far is said; in a planned walk the standing foot stays where it is (Patriot Christmas: "hands miss", "feet slide")
  plan_redraws_only_what_changed() ... a changed line of the plan changes the fingerprint of its own drawings and no others; a changed drawing tool changes them all
  flat_heads_are_reported() .......... the closer look's record holds a flat person's head where it is drawn (the face-size line said NOT MEASURED)
  outline_check_still_sees() ......... the quicker "does anybody jump or come apart" check still finds somebody who changes size for one drawing, and says nothing about a walk
  close_up_keeps_life_size() ......... the solid-room check sees people at life size when the film's camera has moved in (it called a hanging arm "18 cm into" the man beside it)
  no_cloth_without_its_line() ........ a long sleeve bent to the chin or across the body has its line all round (red on the kit of 23 Dec)

    python3 source/kittests.py --names plan_faults_name_their_line,plan_hands_land_and_feet_stay,plan_redraws_only_what_changed,flat_heads_are_reported,outline_check_still_sees,close_up_keeps_life_size,no_cloth_without_its_line
"""
import os

import numpy as np

from kittests import test  # noqa: F401  (the shared helpers stay in kittests.py)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _plan():
    return open(os.path.join(ROOT, 'story', 'engine-proof-plan.txt'), encoding='utf-8').read()


def _film(*swaps, cls=None):
    import film_plan as FP
    s = _plan()
    for a, b in swaps:
        assert s.count(a), f'the proof scene has no "{a}" any more'
        s = s.replace(a, b, 1)
    return FP.Film('engine-proof', plan=s)


BROKEN = [                                                    # (what is wrong, the line as it is, the line broken, what must be said)
    ('a feeling nobody drew', 'Priya face: bored', 'Priya face: annoyed', 'no feeling "annoyed"'),
    ('a word nobody says', 'by "Lovely"', 'by "Splendid"', 'nobody says "Splendid"'),
    ('a view that is not there', 'view: office', 'view: garage', 'no view "garage"'),
    ('someone not in the people file', 'people: Clive, Dale', 'people: Clive, Dave', 'nobody called "Dave"'),
    ('a place no arm goes', 'Priya arms: lap', 'Priya arms: sideways', 'sideways'),
    ('a mark left out', 'Clive: at -0.62 3.75, faces us\n', '', 'no mark'),
    ('two people in one place', 'Clive: at -0.62 3.75, faces us', 'Clive: at 0.50 3.75, faces us', 'stand in one place'),
    ('standing in the desk', 'Clive: at -0.62 3.75, faces us', 'Clive: at 0.30 3.30, faces us', 'stands inside'),
    ('a walk too fast for legs', 'Dale walks: from -1.5 3.35 to -0.14 3.35, by 2.2', 'Dale walks: from -1.5 3.35 to -0.14 3.35, from 1.7 by 2.2', 'times life'),
    ('a walk of a centimetre', 'by 2.2', 'by 2.2\nDale walks: from -0.14 3.35 to -0.14 3.36, from 2.6 by 2.7', 'is no walk'),
    ('a jump in the picture', 'from -1.5 3.35 to -0.14 3.35, by 2.2', 'from -0.9 3.35 to -0.14 3.35, from 1.0', 'would jump'),
    ('a hand that cannot reach', 'Clive: at -0.62 3.75, faces us', 'Clive: at -1.05 3.75, faces us', 'cm short'),
]


@test
def plan_faults_name_their_line():
    """Each kind of plan that cannot be drawn as written is refused with the number of its line, before anything is drawn. A film's faults used to be found on finished pictures, or by Sam."""
    import re
    import film_plan as FP
    missed = []
    for what, a, b, want in BROKEN:
        try:
            said = _film((a, b)).faults()
        except FP.Bad as e:
            said = [str(e)]
        hit = [q for q in said if want in q]
        if not hit or not re.search(r'line \d+', hit[0]):
            missed.append(f'{what}: {said[:2]}')
    clean = _film().faults()
    return not missed and not clean, f'{len(BROKEN) - len(missed)} of {len(BROKEN)} broken plans refused by line; the proof scene: {clean or "nothing wrong"}' + (f'; MISSED {missed}' if missed else '')


@test
def plan_hands_land_and_feet_stay():
    """The hand Clive puts on Dale's shoulder comes out within 3 cm of it, as drawn; on Dale's walk in, a foot that stands does not slide."""
    import film_plan as FP
    P = FP.P
    F = _film()
    s = F.shot(3.)
    k = next(q for q in F.K['Clive']['hand L'] if q['at'])
    t = k['t1'] + 1e-4
    mk = F.mark('Clive', t)
    f, v, _ = F.frame(s, 'Clive', mk, t)
    off = float(np.hypot(*(P.laid('Clive', f, v)['handL'] - F.spot(s, 'Clive', mk, 'L', k['at'], t, v)[:2])))
    w = next(q for q in F.moves['Dale'] if q['kind'] == 'walks')
    A = []
    for t in np.arange(w['t0'] - .25, w['t1'] + .3, 1 / 24):
        mk = F.mark('Dale', t)
        f, v, _ = F.frame(F.shot(t), 'Dale', mk, t)
        G = P.laid('Dale', f, v)
        A.append([[mk['x'] + G['an' + q][0], G['an' + q][1]] for q in 'LR'])
    A = np.array(A)                                               # (moments, feet, across and up), metres in the set
    low = A[:, :, 1] < .092                                     # (the ankle of a foot flat on the floor is 8 to 9 cm up)
    slip, stood = 0., 0
    for q in (0, 1):
        for i in range(len(A) - 1):
            if low[i, q] and low[i + 1, q]:
                slip = max(slip, abs(A[i + 1, q, 0] - A[i, q, 0]))
                stood += 1
    return off < .03 and stood > 8 and slip < .02, f'the hand {off * 100:.1f} cm from the shoulder; a standing foot moves {slip * 100:.1f} cm at most between two moments ({stood} looked at)'


@test
def plan_redraws_only_what_changed():
    """One line of the last shot changed: its drawings get new fingerprints and no others do. A drawing tool changed: all of them. (A film redrew everything when any of its code changed.)"""
    import film_engine as E
    a, b = _film(), _film(('Dale face: hopeful | sad from "in"', 'Dale face: hopeful | furious from "in"'))
    ts = np.arange(0, a.dur, .5)
    new = [t for t in ts if a.key(t) != b.key(t)]
    word = a.when('"in"', 0)
    ok = bool(new) and min(new) >= word - 1e-6 and all(a.key(t) == _k for t, _k in zip(ts[:4], [a.key(t) for t in ts[:4]]))
    reach = E._reached(['film_plan'])
    need = [q for q in ('blocks_flat', 'blocks_people', 'blocks_poses', 'blocks_dd_a', 'blocks_dd_d', 'places', 'film_plan') if q not in reach]
    not_ = [q for q in ('handover', 'kittests', 'commons_film') if q in reach]
    return ok and not need and not not_, f'changed from {min(new) if new else None} s on ("in" is said at {word:.2f} s), {len(new)} of {len(ts)} looked at; tools that count: {len(reach)}, left out {need or "none"}, needless {not_ or "none"}'


@test
def flat_heads_are_reported():
    """The record of a picture holds every flat head in it, where it is drawn: against what the head alone changes in the picture."""
    import blocks_look
    import film_plan as FP
    F = _film()
    was, FP.B.SS = FP.B.SS, 1
    try:
        R = blocks_look.Recorder()
        with R:
            im = F.paint(F.state(9.), 9.)
        heads = {p['who']: p['head'] for p in R.people}
        a = np.array(im.convert('RGB')).astype(int)
    finally:
        FP.B.SS = was
    x0, y0, x1, y1 = heads['Dale']
    skin = np.abs(a[:, 540 - 240:540 + 240] - (120, 78, 56)).sum(2) < 12
    hair = np.abs(a[:, 540 - 240:540 + 240] - (30, 24, 24)).sum(2) < 12
    top = np.nonzero((hair.sum(1) > 20))[0][0]
    rows = np.nonzero(skin[(y0 + y1) // 2])[0] + 300
    ok = abs(top - y0) < 14 and x0 - 6 <= rows[0] and rows[-1] <= x1 + 6 and rows[-1] - rows[0] > .8 * (x1 - x0)
    return bool(ok), f'Dale\'s head reported {heads["Dale"]}; his hair starts at {top}, his face runs {rows[0]} to {rows[-1]}; people in the record: {", ".join(heads)}'


@test
def outline_check_still_sees():
    """Each person's outline is judged at a sixteenth of the dots, with the walk taken out, and kept between runs. Dale made twice as small for one drawing is still found; as planned, nobody is."""
    import film_plan as FP
    was, FP.B.SS = FP.B.SS, 1
    try:
        said = {}
        for bad in (False, True):
            g = {'__name__': 'kittest_engine_proof'}
            F = FP.film(g, 'engine-proof')
            real = F.state

            def state(t, real=real):
                st = real(t)
                for p in st['people'] if bad and abs(t - 31 / 12) < .01 else ():
                    p['m'] *= 2 if p['who'] == 'Dale' else 1
                return st
            F.state = state
            F.D['shots'][:] = F.D['shots'][:1] + [dict(q, people=[]) for q in F.D['shots'][1:]]      # the first shot is enough
            said[bad] = g['audits']()
    finally:
        FP.B.SS = was
    return not said[False] and any('Dale' in q and ('pops' in q or 'stretches' in q) for q in said[True]), f'as planned: {said[False] or "nothing"}; one drawing half size: {said[True][:2]}'


@test
def close_up_keeps_life_size():
    """The proof scene's last shot is a chest shot: the camera has moved in 2.5 times. The solid room places both men at life size, finds nobody in anybody, and has really looked."""
    import tempfile
    import engine_proof as g
    import film_plan as FP
    import world
    seen, was = {}, world._flat_world

    def tell(r, who, d, G, X, Y, ppm):
        was(r, who, d, G, X, Y, ppm)
        seen[who] = r.people[who]['unit']
    old, FP.B.SS, world._flat_world = FP.B.SS, 1, tell
    try:
        faults, untested, ran = world.stamp_lines(g, [9.], tempfile.mkdtemp())
    finally:
        FP.B.SS, world._flat_world = old, was
    ok = set(seen) == {'Clive', 'Dale'} and all(abs(u - 1) < .02 for u in seen.values()) and not faults and not untested and any(q.startswith('THROUGH: RAN') for q in ran)
    return ok, f'drawn at {({w: round(float(u), 2) for w, u in seen.items()})} times life; {faults or "nobody in anybody"}; {ran[0]}'


def _bare(im, cloth, page):
    """Dots where a flat colour touches another with no ink between: cloth beside the page or another cloth."""
    from scipy.ndimage import binary_dilation
    is_ = lambda c: np.abs(im.astype(int) - c).sum(2) < 4                      # noqa: E731
    return int((binary_dilation(is_(np.array(cloth)), iterations=2) & is_(np.array(page))).sum())


@test
def no_cloth_without_its_line():
    """A long sleeve bent up to the chin lies on a white shirt with its line all round, and so has the gap inside a bent elbow. Red on the kit of 23 Dec (60, 66 and 9 dots of cloth with no line; now 0)."""
    import blocks_body as B
    import blocks_flat as FL
    import blocks_poses as PO
    import blocks_shapes  # noqa: F401
    page, said, worst = (214, 210, 200), [], 0
    for who, wear, arms in (('w_slim', 'two_piece', dict(R='chin', L='support')), ('m_slim', 'two_piece', dict(R='chin', L='support')), ('m_slim', 'plain_jumper', dict(L='hold'))):
        s = dict(B.CAST[who], wear=wear, shirt=(240, 240, 240), tie=None)
        s.pop('short', None), s.pop('seam', None)
        f = PO.stand(who)
        f['arms'] = arms
        S = FL.Sheet((330, 420), (0, 1.25), 430, bg=page)
        G = FL.track(s, [f], view='front')[0]
        FL.person(S, G)
        im = np.array(S.done())
        n = max(_bare(im, s['top'], page), _bare(im, s['top'], (240, 240, 240)))
        worst = max(worst, n)
        said.append(f'{who} {wear} {n}')
    return worst < 5, 'dots of cloth with no line: ' + ', '.join(said)
