"""Story post from Dumbsday (Sam, 20 Dec): Doom's shot 9, "The script is f***ing terrible", cut from the finished film
(rule 103: a scene from a finished film; no sign-off, no new checks). Captions are the film's own, on the film's clock
shifted to the cut's start; the cranberry title is stamped on after (add_title.py)."""
import dumbsday as F

START = 60.05                       # "The script is ..." starts at 60.04 s on the film's clock
DUR = 2.9
FPS = getattr(F, 'FPS', 12)
HOOK = None
SUBS_IN_PICTURE = False


def caption_at(t):
    return F.caption_at(t + START) if 0.0 <= t < DUR else None
