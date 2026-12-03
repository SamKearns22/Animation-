"""kittests_screen: the screen's acting check (screencheck.py; DWP'd, Sam's 30 Nov "ensure acting notes are nailed
first time ... you quickly forgot about them or underdid them").

MAP
  screen_acting() .. the check passes DWP'd's keyed screen rows, and catches the first drafts a viewer would not
                     read: the pleading hands hanging at the lap, the shrug's hands out of the single's picture, the
                     note held in one hand with the other hidden behind the lid, an explaining hand whose elbow folds under the house rule's 25 degrees, and a
                     row left un-keyed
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
