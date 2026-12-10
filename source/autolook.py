#!/usr/bin/env python3
"""MAP  autolook (Sam, 10 Dec, R20 chat 3; rule 43 built in): the drawing step records where each person SHOULD look,
from the shot's own camera, so no film has to do the sums by hand and the eye check never says "could not test".

Why: filmkit.eyeline / check_eyelines / seenchecks.eyelines already judged a drawn face against the way it must point to
see its target (rule 43), but each film had to work out that way (a "view yaw") and log it itself. Coplifting never did,
so its two officers looked at nothing in particular and the check said nothing.

A film gives three things it already has: where everyone stands (plan x, depth), the camera's plan-to-lens function
(cam_xd(view, x, d) -> (across, depth from the lens; across + is screen right)), and who looks at whom. This module does
the rest:
    aim(person, target)      the turn (degrees; 0 facing the lens, +90 facing screen right) the face needs to look at
                             the target as THIS camera sees it. Someone standing beside the lens is a big angle.
    log_frame(...)           after a frame is drawn, one filmkit.eyeline record per person in view that has a target.
Map: aim 27 | log_frame 45
"""
import math

import filmkit


# BUILT-IN 43 | Where each person must look is worked out from the shot's own camera by the drawing step and judged against the drawn face on every quarter second; films no longer log it by hand. | test: autolook_notices_officers_looking_the_wrong_way
def aim(person, target):
    """person, target: (across, depth) from the lens. The yaw a face must be drawn at (views' convention)."""
    px, pd = person
    fx, fd = target[0] - px, target[1] - pd
    tcx, tcd = -px, -pd                                # from the person to the lens
    n = math.hypot(tcx, tcd) or 1.0
    tcx, tcd = tcx / n, tcd / n
    rx, rd = -tcd, tcx                                 # screen right as seen by someone facing the lens
    return math.degrees(math.atan2(fx * rx + fd * rd, fx * tcx + fd * tcd))


def centre(points):
    return (sum(p[0] for p in points) / len(points), sum(p[1] for p in points) / len(points))


def log_frame(t, view, stand, looks, cam_xd, drawn, in_view=None):
    """stand {who: (x, d, facing)} for EVERYONE (those out of view are targets too); looks {who: [targets]};
    drawn {who: views.person's joints}; in_view: who is drawn in THIS frame (a film's drawn record keeps
    the last frame's figures of people not in view: they must not be judged). Logs one eyeline per person in `drawn` who has a target at t."""
    n = 0
    for who, targets in looks.items():
        d = drawn.get(who)
        if in_view is not None and who not in in_view:
            continue
        if not d or '_drawn' not in d or who not in stand or not any(x in stand for x in targets):
            continue
        me = cam_xd(view, *stand[who][:2])
        tp = centre([cam_xd(view, *stand[x][:2]) for x in targets if x in stand])
        at = targets[0] if len(targets) == 1 else None
        h = d['_drawn'].get('head_at') or (0.0, 0.0)
        filmkit.eyeline(who, t, tuple(h), (0.0, 0.0), tp, aim=aim(me, tp), drawn=d, at=at)
        n += 1
    return n
