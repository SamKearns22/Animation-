"""kittests_ready: the checks fill themselves in from the drawing and the beat sheet (Sam, 17 Dec, after Vetoed's
vanishing bottle: "None of these tools should be opt-in ... It is madness that the clipping checks and the solid rooms
and items check were not filled in for this movie"; notes/checks-from-the-start-plan.md). Each test fails on the kit
as it was before.

MAP
  sets_cam_placed() ........... the solid room places people a 3D set's tool (sets.Cam, put) drew: Vetoed had none
  true_distance_from_set() .... the clipping check reads a 3D set's person at their true distance, not drawn size
  bottle_vanish_caught() ...... the bottle cut off 2 s after the fire is a fault with no LEAVES listed
  hook_reads_drawn_faces() .... the Hook Text check reads faces from the drawing when the film lists no KEEP_CLEAR
  camera_of_frame() ........... a frame drawn through another camera than its shot's is named
"""
import contextlib
import os
import sys
import types

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from kittests import test   # noqa: E402


@contextlib.contextmanager
def _as_new():
    keep = os.environ.get('PLACED_ALL')
    os.environ['PLACED_ALL'] = '1'                  # read as a new film would be, whatever its stage
    try:
        yield
    finally:
        if keep is None:
            os.environ.pop('PLACED_ALL', None)
        else:
            os.environ['PLACED_ALL'] = keep


@test
def sets_cam_placed():
    import vetoed
    import world
    with _as_new():
        r, _, _ = world.measure(vetoed, 12.0)
    return set(r.people) == {'aide', 'trump'} and not r.blind, f'placed {sorted(r.people)}, blind {r.blind}'


@test
def true_distance_from_set():
    import cover
    import vetoed
    keep_p, keep_a = cover.person, cover.at

    @contextlib.contextmanager
    def person(img, who, depth, flat_person=True):     # the film's hand-given distances taken away
        yield
    cover.person, cover.at = person, (lambda who, d: None)
    try:
        with _as_new():
            r = cover.begin('cover')
            r.film = 'vetoed'
            try:
                vetoed.picture(12.0)
            finally:
                cover.end()
    finally:
        cover.person, cover.at = keep_p, keep_a
    tr = [d for d in r.drawn if d['who'] == 'trump']
    ok = bool(tr) and all(not d['est'] and 6.2 < d['d'] < 6.7 for d in tr)
    return ok, f"trump at {[round(d['d'], 2) for d in tr]} m (true 6.4), guessed {[d['est'] for d in tr]}"


@test
def bottle_vanish_caught():
    import permanence
    import vetoed
    orig = vetoed.people_at
    keep = vetoed.LEAVES

    def cut(t):
        out = orig(t)
        if t >= vetoed.T['fire'] + 2.0:
            out = [it for it in out if 'bottle' not in permanence._kind(it).lower()]
        return out
    vetoed.people_at = cut
    del vetoed.LEAVES
    try:
        f = permanence.faults(vetoed)
    finally:
        vetoed.people_at, vetoed.LEAVES = orig, keep
    return any('bottle' in x for x in f) and len(f) == 1, f'{f}'


@test
def hook_reads_drawn_faces():
    import hookcheck
    import vetoed
    keep, said = hookcheck.drawn_keep_clear(vetoed, 1.0)
    names = [n for n, _ in keep or []]
    return 'aide head' in names, said


@test
def camera_of_frame():
    import placed
    import vetoed
    placed.start()
    placed.USED.clear()
    try:
        vetoed.picture(17.2)
        same = placed.frame_camera_fault(vetoed, 17.2)
        other = placed.frame_camera_fault(types.SimpleNamespace(cam_for=lambda t: vetoed.MS.cam('high')), 17.2)
    finally:
        placed.stop()
    return same is None and bool(other), f'own camera: {same}; another: {other}'
