"""The eye to eye practice scene. EK: the tool's own numbers as a dict. HOLD: which pose (eye_to_eye | fond)."""
import os
import sys
sys.path.insert(0, '/home/user/Animation-/source')
import film_plan                 # noqa: E402
film_plan.film(globals(), 'eye_to_eye')
import blocks_epstein as _E, blocks_trump, blocks_fond          # noqa: E402,F401
_E.AT_BACK = tuple((j, a, u, h * (.40 if j == 'shR' else 1.), w * (.7 if j == 'shR' else 1.), n) for j, a, u, h, w, n in _E.AT_BACK)      # this test only: the fire on the side he looks to burns low, so that it never stands between their eyes
_k = eval(os.environ.get('EK', "dict(own=dict(trump=dict(lids=1.15)))"))
getattr(blocks_fond, os.environ.get('HOLD', 'eye_to_eye'))(FROM_PLAN, 'trump', 'epstein', 1., **_k)      # noqa: F821
