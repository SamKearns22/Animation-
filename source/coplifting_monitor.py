"""MAP  Coplifting's beats for the movement monitor (source/monitor.py; Sam's Y and Y, 7 Dec). Read only: it asks
the film's own plan what should happen and when; it changes nothing in the film.

  monitor_beats(t0, t1) .. the robber takes each product (the moment his fist closes on it), right hand, with the
                           lean his plan allows for that shelf
"""
import coplifting as C
import coplifting_grab as G


def monitor_beats(t0, t1):
    out = []
    for i, s in enumerate(G.times(C.T['grab'], C.T['crazy'])):
        g, ln = G.GRABS[i]
        out.append(dict(t=round(s + G.REACH + 0.03, 3), who='robber', does='takes', hand='R',
                        what=f"a {G.kind_of(g)}", lean=min(G.MAX_BEND, ln + G.LUNGE)))
    return out
