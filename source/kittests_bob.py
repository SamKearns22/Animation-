"""kittests_bob: the solid bob (DWP'd's work coach, Sam's "1 Y", 2 Dec 2026; notes/bob-3d-job.md).

MAP
  bob_face_tipped() her face shows on a tipped turned head (chat 7)
  solid_haircut() rule 97: Jensen's swept-back hair is one solid 3D cut (hair3d) from every side; the old flat pieces
                 are flagged for a new film (hair3d.flat_hair)
  solid_bob() .. the bob check (bob3d.faults) catches the old pieced-together bob Sam called "terrible" and passes the
                 solid one; the solid bob's front keeps the people kit's front shape (bob3d.front_match)
"""
from kittests import test


@test
def solid_bob():
    """Sam, 2 Dec, on the work coach's turned bob: "This angle is incorrect." then "No, it's terrible. Doesn't match
    at all. Looks weird." The old turned bob (pieces placed per view: hair_solid off) must be flagged (lines inside the
    hair, no hair beside the far cheek, the fringe line off the front's); the solid bob (bob3d) must pass, and its
    front must keep the kit's front bob shape (under 5% of the hair's area differs)."""
    import people as PE
    import bob3d
    sp = PE.install(dict(PE.load('dwpd')))['coach']
    assert sp['kit_face'].get('hair_solid'), 'a new film bob is solid (people.BEFORE_BOB)'
    new = bob3d.faults(sp)
    sp['kit_face']['hair_solid'] = False
    old = bob3d.faults(sp)
    sp['kit_face']['hair_solid'] = True
    d = bob3d.front_match(sp)
    caught = any('lines inside' in f for f in old) and any('far side' in f for f in old) and \
        any('fringe line' in f for f in old)
    ok = caught and not new and d < 0.05
    return ok, f'old bob: {len(old)} faults (caught: {caught}); solid bob: {new or "none"}; front differs {d:.1%}'


@test
def bob_face_tipped():
    """DWP'd chat 7: her head acting (a 3-degree tip, headlife) on her turned three-quarter head showed the back of
    the bob over her face in the wide shot (bob3d read the screen scale as upright); nothing looked at a tipped head.
    In the film's own wide shot her face must keep at least 70% of its untipped skin at tips of -4 .. +4 degrees."""
    import numpy as np
    import dwpd as F

    class Tip:
        def __init__(self, r):
            self.r = r

        def at_time(self, t):
            return (self.r, 0.0)
    real = F.coach_sp
    skin = np.array(F._setup()['P']['coach']['skin'])

    def face(r):                                 # her head in the wide two-shot (seated, mirrored three-quarter)
        F.coach_sp = lambda sp, t: dict(real(sp, t), head_life=Tip(r))
        try:
            a = np.asarray(F.frame('two', 9.0).crop((640, 560, 840, 760)), int)
        finally:
            F.coach_sp = real
        return int((np.abs(a - skin).sum(-1) < 30).sum())
    bad = []
    base = face(0)
    for r in (-4, -2, 2, 4):
        n = face(r)
        if n < 0.7 * base:
            bad.append(f'tip {r}: face {n} px of {base} untipped')
    return not bad, '; '.join(bad) or 'her face shows at every tip'


@test
def solid_haircut():
    """Rule 97 (Sam, 3 Dec, Jensen Huang's cast v1: "you are clearly using the wrong tool for the hair"). The old hair
    was flat pieces per view; nothing flagged the tool itself, and the drawn pixels of both read alike to a measurer
    (one piece, no ink inside: checked, chat 2). So the guard reads how the hair is BUILT: a new film's person whose
    hair has no solid cut must be flagged, Jensen's solid cut must not be, and the solid cut's views must each be one
    shape with one outline, its top the same height from every side (hair3d.faults)."""
    import people as PE
    import hair3d
    ppl = PE.install(dict(PE.load('huang')))
    sp = ppl['huang']
    new = hair3d.flat_hair('huang', ppl) + hair3d.faults(sp)
    cut = sp['kit_house'].pop('cut')
    old = hair3d.flat_hair('huang', ppl)
    sp['kit_house']['cut'] = cut
    ok = bool(old) and not new
    return ok, f'old flat pieces flagged: {bool(old)}; solid cut: {new or "fine"}'
