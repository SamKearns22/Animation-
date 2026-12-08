"""MAP  Coplifting's beats for the movement monitor (source/monitor.py; Sam's Y and Y, 7 Dec). Read only: it asks
the film's own plan what should happen and when; it changes nothing in the film.

  monitor_beats(t0, t1) .. the robber takes each product (the moment his fist closes on it), right hand, with the
                           lean his plan allows for that shelf; the employee's work (coplifting_work): each coffee's cup
                           lifted out (1.4 s in) and a fresh one put under the spout (2.5 s); the tray out of the oven
                           (fetch, 0.95 s) and set on the worktop (set, 0.45 s); either hand. All new=True: Sam,
                           8 Dec, named the robber's and the employee's moves as ones watched by themselves
"""
import coplifting as C
import coplifting_grab as G
import coplifting_work as WK

WORK = {'coffee': [(1.4, 'takes', 'a coffee cup from under the spout'), (2.5, 'puts', 'a fresh cup under the spout')],
        'fetch': [(0.95, 'takes', 'a tray out of the oven')], 'set': [(0.45, 'puts', 'the tray on the worktop')]}


def monitor_beats(t0, t1):
    out = []
    for i, s in enumerate(G.times(C.T['grab'], C.T['crazy'])):
        g, ln = G.GRABS[i]
        out.append(dict(t=round(s + G.REACH + 0.03, 3), who='robber', does='takes', hand='R',
                        what=f"a {G.kind_of(g)}", lean=min(G.MAX_BEND, ln + G.LUNGE), new=True))
    for s0, s1, k, w in WK.timeline():
        if k == 'do':
            for u, does, what in WORK.get(w[0], []):
                out.append(dict(t=round(s0 + u, 3), who='employee', does=does, hand='any', what=what, new=True))
    return out
