#!/usr/bin/env python3
"""MAP  The robber's grabbing at the fridge (Coplifting, chat 7, 7 Dec; Sam's brief row 14: "the robber grabs
sandwiches, drink bottles, baguettes, salad boxes out of the product fridge and dumps them into a bag for life").

He stands side-on to camera B (STAND['robber'], facing the fridge), the bag for life in his near (left) hand, held
up in front of his belly so its mouth is open; his far (right) hand reaches into the fridge, closes on one product,
carries it to the bag and lets it go. The product leaves its shelf the moment his hand closes on it (the chiller's
`gone`; a baguette leaves its basket one loaf at a time), rides in his fist, and the bag fills a step at each drop.
The low shelf (salads) is past his arm standing: he bends forward from the hips for it (the touching tool refuses a
stretched arm, so the bend is real, not a long arm).

  GRABS ............. what he takes, in order (chiller index; a baguette: BAG_LOAF + basket * 10 + loaf)
  CYCLE, PHASES ..... one grab's timing: reach, close, carry, drop
  at(t) ............. what is happening at t: gone (taken so far), held product, phase, the bag's fill, the lean
  chiller_gone(t) ... the chiller's `gone` words at t (every view sees the same emptying shelves)
  pose(sp, t, placed, item_pt, item_depth) .. his joints at t: bag hand up, reaching hand on its way or on the product
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from places_shop import LOAF_GONE as BAG_LOAF   # a single loaf: BAG_LOAF + its basket's index * 10 + loaf (3, 4 on top)
# (chiller index, lean forward in degrees): sandwiches and drinks at his chest and above, the baguettes' top loaves
# a little lower, the salads on the low shelf with a bend from the hips; the products nearest his reaching side first
GRABS = [(32, 0), (45, 0), (31, 0), (BAG_LOAF + 254, 8), (44, 0), (19, 38), (33, 0), (BAG_LOAF + 253, 8), (43, 0),
         (18, 38)]
CYCLE = 1.7                # seconds a grab takes, reach to the next reach
PHASES = (0.5, 0.68, 1.2, 1.38)   # the hand on the product, leaving it with it, at the bag, back on its way
FILL0, FILL_STEP = 0.2, 0.08      # the bag's fill when he comes in (a few things already), and per product
BAG_HAND = (-80.0, 330.0, 95.0)   # his left fist, torso frame (x across, y down, z forward): the bag up in front
DROP = (-45.0, 370.0, 135.0)      # his right fist over the bag's open mouth: the product shows going in over the rim
BAG_SIDE = (-95.0, 400.0, 0.0)    # the bag hand when he bends: down at his side, clear of the low shelf
                                  # (critique r1: the bag hid the salad and his hand on it)


def _ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def times(t0, t1):
    """The start of each grab between t0 (he starts) and t1 (he stops: no new reach after t1 - CYCLE)."""
    n = min(len(GRABS), int((t1 - t0) // CYCLE))
    return [t0 + i * CYCLE for i in range(n)]


def at(t, t0, t1):
    """What is happening at t: dict(gone=[...], held=grab or None, i=the grab under way (or None), u=seconds into
    it, fill=the bag, lean=degrees)."""
    starts = times(t0, t1)
    gone, held, cur, u, fill, lean = [], None, None, 0.0, FILL0, 0.0
    for i, s in enumerate(starts):
        g, ln = GRABS[i]
        if t < s:
            break
        u = t - s
        if u >= PHASES[0] + 0.09:              # his hand closes on it: off the shelf
            gone.append(g)
        if u >= PHASES[2] + 0.09:              # let go over the bag
            fill += FILL_STEP
        if u < CYCLE or i == len(starts) - 1:
            cur = i
            if PHASES[0] + 0.09 <= u < PHASES[2] + 0.09:
                held = g
            # the lean comes with the reach and goes as he straightens to the bag
            lean = ln * (_ease(u / PHASES[0]) if u < PHASES[1] else 1 - _ease((u - PHASES[1]) / (PHASES[2] - PHASES[1])))
    return dict(gone=gone, held=held, i=cur, u=u, fill=min(1.0, fill), lean=lean)


def chiller_gone(state):
    return ' '.join(str(g) for g in state['gone'])


def hand_target(state):
    """Where the reaching hand is going: 'item' (amount 0..1 from the bag to the product), 'bag', or 'rest'."""
    if state['i'] is None:
        return 'rest', 0.0
    u = state['u']
    a, b, c, d = PHASES
    if u < a:
        return 'item', _ease(u / a)
    if u < b:
        return 'item', 1.0
    if u < c:
        return 'item', 1.0 - _ease((u - b) / (c - b))
    if u < d or state['i'] == len(GRABS) - 1 or u >= CYCLE:
        return 'bag', 1.0
    return 'item', 0.0


def bag_hand(state):
    """His left fist: up in front (the bag open) standing; down at his side as he bends for the low shelf."""
    i = state['i']
    full = GRABS[i][1] if i is not None else 0
    w = state['lean'] / full if full else 0.0
    return tuple(a + (b - a) * w for a, b in zip(BAG_HAND, BAG_SIDE))


def card_prop(kind_, idx, side='R'):
    """The product he carries, in his fist (its middle in the hand): the chiller's own front-on picture of it."""
    import places_shop as S
    import views as V
    k = 1.0 / V.M_PER_UNIT
    h = S.CARD_H[kind_]

    def draw(p, j2):
        wx, wy = j2['wr' + side]
        ex, ey = j2['el' + side]
        n = math.hypot(wx - ex, wy - ey) or 1.0
        hx, hy = wx + (wx - ex) / n * 22, wy + (wy - ey) / n * 22
        S._card(p, kind_, hx, hy + h * k * 0.5, k, idx)
    draw.side = side
    return draw


def rehearse(out, t0=47.3, t1=50.8, frames=None):
    """Rule 8's rehearsal clip: two grabs (a drink, then a salad from the low shelf with the bend) in shot 17, the
    film's own set and people, cropped round him at twice size (12 drawings a second, played at 24 fps, held two
    each). Each frame with his hand on a product is logged for the full-size touch sheet (rule 98)."""
    import subprocess
    import coplifting as C
    import house_look
    import humancheck as HC
    import touching as TC
    hc = HC.Writer(os.path.basename(out))           # the body check, every person, every drawing
    frames = frames or os.path.splitext(out)[0] + '-frames'
    os.makedirs(frames, exist_ok=True)
    box = (830 - 203, 960 - 360, 830 + 202, 960 + 360)            # 405 x 720 round him: 9 x 16
    n0, n1 = int(round(t0 * 12)), int(round(t1 * 12))
    for n in range(n0, n1):
        t = n / 12
        C.GRAB_TOUCH.clear()
        HC.frame_begin()
        im = C.picture(t)
        hc.frame(t, HC.frame_end(t))
        im.save(os.path.join(frames, f'f{n:05d}.png'))
        if t in C.GRAB_TOUCH:
            TC.log(frames, t, C.GRAB_TOUCH[t][0], 'the robber on a product')
        look = house_look.for_sam(im).convert('RGB').crop(box).resize((1080, 1920), 3)
        look.save(os.path.join(frames, f'c{n - n0:05d}.jpg'), quality=92)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '12', '-i', os.path.join(frames, 'c%05d.jpg'),
                    '-r', '24', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', out], check=True)
    notes = os.path.join(HERE, '..', 'notes', 'coplifting.md')
    hc.finish(out, notes=open(notes).read())
    return out


if __name__ == '__main__':
    if sys.argv[1:2] == ['rehearse']:
        print(rehearse(sys.argv[2]))
    else:
        print(__doc__)
