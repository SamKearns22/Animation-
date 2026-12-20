"""kittests_screen: the screen's acting check (screencheck.py; DWP'd, Sam's 30 Nov "ensure acting notes are nailed
first time ... you quickly forgot about them or underdid them").

MAP
  screen_acting() .. the check passes DWP'd's keyed screen rows, and catches the first drafts a viewer would not
                     read: the pleading hands hanging at the lap, the shrug's hands out of the single's picture, the
                     note held in one hand with the other hidden behind the lid, an explaining hand whose elbow folds under the house rule's 25 degrees, and a
                     row left un-keyed
  legs_gap_see_through() the gap between the screen's shins stays open (Sam, 3 Dec; solid_seat.painted_faults)
  shoulder_cap_seen() .. the coach's shoulder caps are caught (handcheck.cap_faults) and gone (Sam, 3 Dec)
  bin_in_front_of_chair() the bin nearer than her chair is drawn over it, and the cover sees it (Sam, 3 Dec)
"""
from kittests import test


@test
def screen_acting():
    """Each first draft of chat 5 passed a hands-moved-and-in-picture measure yet read wrong at phone size; the check
    must now flag every one, and pass the drawn rows."""
    import copy
    import dwp_screen as W
    import dwpd as F
    import screencheck as SC
    good = [x for x in SC.faults(F) if not x.startswith('PASS')]
    keep = dict(W.POSES), copy.deepcopy(F.SCREEN_ROWS)
    caught = {}
    try:
        W.POSES['plead'] = lambda sx: ((sx * (W.HW - 14), 250, 0), (sx * W.HW, 400, 110), (sx * (W.HW - 130), 287, 149))
        caught['plead at the lap'] = any('too low' in x for x in SC.faults(F, arms=False) if x.startswith('FAULT line 8'))
        W.POSES.update(keep[0])
        W.POSES['shrug'] = W.POSES['open']
        caught['shrug out of picture'] = any('out of the picture' in x for x in SC.faults(F, arms=False) if x.startswith('FAULT line 6'))
        W.POSES.update(keep[0])
        W.FRONT_POSES.discard('note')
        W.POSES['note'] = lambda sx: ((sx * (W.HW - 14), 250, 0), (sx * (W.HW + 60), 380, 80), (sx * (W.HW + 200), 330, 220))
        caught['note hands apart'] = any('apart' in x for x in SC.faults(F, arms=False) if x.startswith('FAULT line 10'))
        W.POSES.update(keep[0])
        W.FRONT_POSES.add('note')
        W.POSES['explain'] = lambda sx: ((sx * W.SH_X, 250, 0), (sx * (W.HW + 120), 370, 70), (sx * (W.HW + 54), 180, 60))
        caught['explain elbow folded'] = any('elbow folded' in x for x in SC.arm_rule_faults(F, fps=4))
        W.POSES.update(keep[0])
        del F.SCREEN_ROWS[1]
        F._S.pop('_keys', None)
        caught['row 2 not keyed'] = any('not keyed' in x for x in SC.faults(F, arms=False) if x.startswith('FAULT line 2'))
    finally:
        W.POSES.clear()
        W.POSES.update(keep[0])
        W.FRONT_POSES.add('note')
        F.SCREEN_ROWS[:] = keep[1]
        F._S.pop('_keys', None)
    missed = [k for k, v in caught.items() if not v]
    return not good and not missed, f'drawn rows: {good or "all pass"}; first drafts caught: ' \
        f'{len(caught) - len(missed)} of {len(caught)}' + (f' (missed: {missed})' if missed else '')


@test
def legs_gap_see_through():
    """DWP'd chat 8 (Sam, 3 Dec: "the gap between the screen character's legs has been filled in the same colour of
    his trousers. It should be see-through, as there's nothing there"). The bare legs' hole filling (for the mesh's
    pinholes) filled the closed gap between his shins. solid_seat.painted_faults must flag the old filling (every
    hole filled) on the two-shot, and pass the drawing now (the gap open)."""
    import dwpd as F
    import solid_seat as SS
    keep = SS.PINHOLE
    try:
        SS.PINHOLE = 10 ** 9
        F.frame('two', 30.0)
        SS.PINHOLE = keep
        old = SS.PAINTED[0]
        was = SS.painted_faults()
    finally:
        SS.PINHOLE = keep
    F.frame('two', 30.0)
    now = SS.painted_faults()
    return bool(was) and not now, f'old filling painted {old} dots where no body is (caught: {bool(was)}); now: {now or "clean"}'


@test
def shoulder_cap_seen():
    """DWP'd chat 8 (Sam, 3 Dec: the coach three-quarter, "a clear barrier between the shoulder and the torso"). Two
    causes: the desk's 80-odd perforation holes pushed her jumper out of the arm's 80-long memory (limbs.BIG_ONLY), so
    the near arm joined nothing (the memory is gone: one kit route, 20 Dec); and the far arm, drawn behind her, had
    the jumper's outline run over its shoulder top (dwpd: forward arms drawn over, j['over']; the kit still puts a
    three-quarter far arm behind unless the film says it is forward). The two-shot has since been reframed (the coach
    small, so the replay at 30 s no longer lands), so the check is proven on the coach alone, large, three-quarter
    both ways, her forearms forward as at 30 s: handcheck.cap_faults must catch the far arm drawn behind (the old
    replay, j['over'] emptied) and pass her as drawn."""
    import body as B
    import dwpd as F
    import handcheck as H
    import views as V
    H.install()

    def run(yaw, fault):
        sp, j = F.coach_j(30.0, None)
        j = dict(j)
        if fault:
            j['over'] = set()
        img = B.canvas((235, 232, 226))
        H.begin()
        V.person(img, B.Cam(1.0, 540, 960), 540, 700, 1.0, dict(sp), 0.0, yaw, j)
        return sorted({(g['side'], g['kind']) for g in H.end(30.0)})
    got = {(yaw, f): run(yaw, f) for yaw in (45, -45) for f in (True, False)}
    caught = all(any(k == 'cap' for _, k in got[y, True]) for y in (45, -45))
    clean = all(not got[y, False] for y in (45, -45))
    return caught and clean, '; '.join(f'{y}: far arm behind {got[y, True] or "NOT caught"}, as drawn '
                                      f'{got[y, False] or "clean"}' for y in (45, -45))


@test
def bin_in_front_of_chair():
    """DWP'd (Sam, 3 Dec: "This bin is clipping through the bottom of the chair -- why not noticed?"). The bin stands
    nearer the camera than the coach's chair but was painted first, so the chair's feet were painted over it; the
    cover never saw the bin (a film's own set piece, drawn by sets.draw_parts, was not recorded). The cover must now
    flag the old order (bin first) on the two-shot, and pass the drawing now (bin after her)."""
    import cover
    import dwpd as F
    keep = set(F.BIN_LAST)
    try:
        F.BIN_LAST.clear()
        was = [f for f in cover.cover_faults(F, [52.0], pool=False)[0] if 'bin' in f]
    finally:
        F.BIN_LAST.update(keep)
    now = [f for f in cover.cover_faults(F, [52.0], pool=False)[0] if 'bin' in f]
    return bool(was) and not now, f'old order caught: {was[:1] or "no"}; now: {now or "clean"}'


@test
def unnamed_piece_could_not_test():
    """Right first time (Sam, 4 Dec: a check missing what it needs should stop and say "there's an object I can't
    see"). DWP'd's bin was drawn by the film's own code with no name, so the clipping check never knew it was there.
    Now any film's piece drawn by sets.draw_parts with no cover_name is a COULD NOT TEST (a stop). Saved fault: DWP'd
    with the bin's name taken away: the stop names it; DWP'd as made: the bin is not named (its own desks and walls,
    drawn unnamed before the rule, are: DWP'd is posted and kept by its saved copy). One kit route (20 Dec): no film
    is excused, DWP'd included; the old way (it was excused, people.BEFORE_ONE_LINE; run on the old code by
    kittests_dumbsday_lessons.old_way) said nothing, which this test must see as red."""
    import cover, sets as S, dwpd as F
    import kittests_dumbsday_lessons as KD
    orig = S.draw_parts

    def bin_unnamed(img, cam, parts, p=None, cover_name=None, cover_flat=False):
        return orig(img, cam, parts, p, None if cover_name == 'bin' else cover_name, cover_flat)
    made = [x for x in cover.cover_faults(F, [52.0], pool=False)[1] if 'bin_unnamed' in x]
    try:
        S.draw_parts = bin_unnamed
        new = [x for x in cover.cover_faults(F, [52.0], pool=False)[1] if 'cannot see' in x]
    finally:
        S.draw_parts = orig
    was = KD.old_way('unnamed_piece_could_not_test', """import cover, sets as S, dwpd as F
orig = S.draw_parts
def bin_unnamed(img, cam, parts, p=None, cover_name=None, cover_flat=False):
    return orig(img, cam, parts, p, None if cover_name == 'bin' else cover_name, cover_flat)
S.draw_parts = bin_unnamed
OUT([x for x in cover.cover_faults(F, [52.0], pool=False)[1] if 'cannot see' in x])
""")
    bad = []
    if not any('bin_unnamed' in x for x in new) or made:
        bad.append(f'bin unnamed: {new[:1] or "no stop"}; as made: {made}')
    if was is None:
        bad.append(f'COULD NOT TEST the old way: {KD.ONE_ROUTE_BEFORE} is not in this copy')
    elif was:
        bad.append(f'the old way stopped too (the red proof proves nothing): {was[:1]}')
    return not bad, '; '.join(bad) or f'bin unnamed: {new[:1]}; as made: none; the old way: silent'
