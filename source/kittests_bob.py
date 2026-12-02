"""kittests_bob: the solid bob (DWP'd's work coach, Sam's "1 Y", 2 Dec 2026; notes/bob-3d-job.md).

MAP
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
