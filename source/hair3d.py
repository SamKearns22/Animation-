#!/usr/bin/env python3
"""MAP  Solid 3D haircuts (rule 97, Sam 3 Dec, Jensen Huang: "you are clearly using the wrong tool for the hair";
"make this our standard way of building hair for the future"). The solid bob's method (bob3d.py) made general: any
haircut is built ONCE as a solid shell round the head's own 3D rings, and every view, the front included, is cut from
that one shape with one outline. No flat pieces per view, no nudging by eye.

A haircut is a few numbers (CUTS), all in face heights and degrees round the head (0 the face, +-90 the ears, 180 the
back of the head; + is our right when he faces us):
  edge   [(deg, v)]  where the hair stops on the skull: the hairline over the forehead, the temples, over the ears,
                     the nape. Hair covers the skull from its crown down to this row.
  top    [(w, t)]    how thick the hair stands off the skull over the top, by where it is front to back (w: +1 over
                     the forehead, 0 the crown, -1 the back of the head): tall at the front for a swept-up cut.
  low    [(deg, t)]  how thick it is near its edge (short sides lie close).
  ramp   v           over this distance from the edge the hair rises from nothing to its thickness (a soft hairline,
                     a steep front wall when small).
  fall   power       how fast the thickness falls from the crown to the edge.
  lean   k           the top fuller on one side (+: our right as he faces us), a sweep to one side.
  flow   'back'      which way the strands run (combed straight back: over the top front to back, the sides
                     backwards over the ears).
 (chat 3, note 14: his hair truer to the photos; every one optional, a cut without them is drawn as before)
  edge_side [(deg, dv)] the edge moved down (+) or up, read at the SIGNED angle (one side differs: a hairline higher
                     on one side of the forehead, hair coming lower over one temple)
  bumps  [(deg, v, t, sdeg, sv)]  extra thickness, soft round lumps on the skull at a signed angle and row: a wave
                     rolled over the forehead, a little fullness above the ears
  part   (x, depth, width)  a side parting: a groove in the top at x across (face heights, + our right), from the
                     forehead back to the crown; the strands run away from it on both sides
  sweep  k           the top strands drawn across the head as they go back (+: to our right), from the parting
  tufts  (amp, jag, seed)  an uneven surface (lumps of hair that turn with the head) and the edge ending in points
                     (locks at the temples, over the ears, the nape): made ON the solid, never painted per view
  loose  (n, length, seed)  loose ends: short strands springing out of the top and sides, drawn where they stand
                     off the hair against the background
  smooth n           the outline's smoothing (more: less smoothed; 90 as before)
  bare   [(deg, v)]  a bald pate (Commons chat 6): no hair above this row, so the hair is a band round the sides and
                     back from the temples (a row below the edge's: no hair at that angle at all)
A cut is the person's own: seen mirrored (the film draws a person turned to our left as the right turn flipped),
draw() mirrors the cut first, so a side parting stays on its own side.

    Solid(f, cut)                       the shell in frame f (a turnhead TurnFace): skull and outer surface grids
    draw(img, p, f, cut, hc, head_poly) the haircut in frame f, after the face (front: front_frame first)
    front_frame(f, L, prof, widths)     a TurnFace at 0 degrees laid on the front head's frame
    faults(sp)                          the check (one shape from every side; kittest solid_haircut)
    sheet(out, film, who)               close-ups at 0, 45, 90, 135, 180 and the full figures (for Sam)

Map: the cuts 50 | the solid 95 | on screen 175 | strands 230 | draw 300 | the check 330 | sheet 420
"""
import math

import numpy as np
import cv2

import turnhead as TH
from ink import INK

# ---------------------------------------------------------------------------------------------- the cuts
CUTS = {
    # Jensen Huang (3 Dec; his four photos, references/faces/huang): thick silver hair brushed up off a high forehead
    # and straight back; tallest just off the middle to his left (our right), sloping to a short back; the sides lie
    # close and back over the tops of the ears; tapered short at the nape.
    'swept_back': dict(
        edge=[(0, -0.06), (22, -0.07), (38, -0.11), (50, -0.06), (58, 0.04), (66, 0.16), (74, 0.27), (88, 0.3),
              (102, 0.31), (118, 0.42), (145, 0.58), (180, 0.64)],
        top=[(-1.0, 0.025), (-0.5, 0.055), (0.0, 0.1), (0.4, 0.15), (0.7, 0.19), (1.0, 0.18)],
        low=[(0, 0.06), (40, 0.05), (70, 0.035), (100, 0.03), (140, 0.025), (180, 0.02)],
        ramp=0.04, fall=3.0, lean=0.08, flow='back'),
    # chat 3 (note 14, Sam on cast v4: truer to the photos): a side parting on his right (our left), the top swept
    # up and over to his left with a wave rolled over the forehead, a little fullness above the ears, an uneven edge
    # (tufts, locks, loose ends) made on the solid; numbers fitted to his hair traced off the photos (hairfit.py)
    # chat 4 (note 20, Sam on cast v5: "a little old lady's haircut", no parting, no swept-back look): the outline fit
    # held but a round cap full at the sides fills the same outline. Rebuilt from his cut's four points: (a) tight
    # sides and back, combed back close ('wedge': the thickness by which way the skull faces, the sides 'low');
    # (b) the parting a real gap on his right (a groove to near the skull, the hair beyond it lying flat, a notch in
    # the hairline); (c) the top swept back and across to his left in one thick wave ('over': the mass pushed across,
    # 'comb' level: strand lines that run up and across from the parting); (d) a wedge, tall front highest on his
    # left, narrow sides, bare temples (the edge high over the temples). Checks: hairfit.cut_points (kittest
    # hair_reads_as_his_cut catches v5).
    'swept_side': dict(
        edge=[(0, -0.25), (14, -0.25), (26, -0.235), (36, -0.21), (44, -0.17), (52, -0.08), (58, 0.04), (64, 0.2),
              (70, 0.36), (76, 0.4), (81, 0.33), (86, 0.27), (96, 0.27), (102, 0.32), (109, 0.46), (118, 0.55),
              (135, 0.63), (155, 0.68), (180, 0.7)],
        edge_side=[(-72, 0.0), (-60, -0.04), (-48, -0.04), (-40, 0.0), (-31, -0.045), (-22, 0.0), (0, 0.0), (30, 0.03),
                   (42, 0.12), (54, 0.2), (64, 0.12), (74, 0.0), (180, 0.0)],
        top=[(-1.0, 0.018), (-0.5, 0.035), (0.0, 0.08), (0.4, 0.145), (0.7, 0.17), (1.0, 0.16)],
        low=[(0, 0.03), (60, 0.03), (100, 0.026), (140, 0.02), (180, 0.016)],
        wedge=dict(face=(0.25, 0.8), front=1.0, outer=0.4, over=0.12, below=-0.06),
        across=[(-1.0, 0.75), (-0.5, 1.0), (-0.2, 1.1), (0.2, 0.98), (0.6, 0.8), (1.0, 0.65)],
        bumps=[(-8, -0.2, 0.06, 26, 0.07), (52, -0.06, 0.04, 18, 0.1), (-64, -0.12, 0.06, 16, 0.15),
               (68, -0.04, 0.03, 14, 0.14)],
        part=(-0.17, 0.85, 0.03), part_w=2.2, sweep=1.2, comb='level',
        tufts=(0.1, 0.012, 7), loose=(8, 0.06, 7, -0.3), smooth=220, tones=(0.85, 1.0, 0.25, 9.0), cover_edge=0.02,
        ramp=0.04, fall=3.0, lean=0.0, flow='back'),
    'swept_side_v5': dict(
        edge=[(0, -0.25), (14, -0.25), (26, -0.24), (36, -0.21), (44, -0.15), (50, -0.08), (58, 0.04), (66, 0.16), (74, 0.27), (88, 0.3),
              (102, 0.31), (118, 0.42), (145, 0.58), (180, 0.64)],
        edge_side=[(-60, 0.0), (-30, 0.02), (0, 0.0), (30, 0.02), (55, 0.02), (80, 0.0), (180, 0.0)],
        top=[(-1.0, 0.029), (-0.5, 0.063), (0.0, 0.093), (0.4, 0.165), (0.7, 0.189), (1.0, 0.177)],
        low=[(0, 0.06), (40, 0.05), (70, 0.04), (100, 0.035), (140, 0.025), (180, 0.02)],
        bumps=[(12, -0.2, 0.117, 30, 0.07), (-80, 0.08, 0.021, 18, 0.08), (80, 0.08, 0.042, 18, 0.08),
               (-50, -0.1, 0.02, 15, 0.08), (0, -0.3, 0.02, 35, 0.1)],
        part=(-0.17, 0.035, 0.03), sweep=0.5, tufts=(0.18, 0.025, 7), loose=(14, 0.07, 7), smooth=220,
        ramp=0.04, fall=3.0, lean=-0.04, flow='back'),
}

# Coplifting (7 Dec; Sam's answers 1 and 2: the manager's hair tied back, the employee's braids up in a bun). Hair
# pulled back lies close to the skull, smooth from the hairline straight back; the ears show (the edge runs over them);
# what is gathered is a solid of its own joined to the shell: a TAIL (a tube from the tie at the nape hanging down the
# back, full just under the tie, tapering to its tip; lying against the neck and the upper back) or a BUN (a coil
# sitting on the skull). The neck and back hide the tail where they are nearer (BODY, the occluder): from the front a
# low ponytail is not seen at all. Strands run along the tail; on a braided cut the rows of braids run from the
# hairline up to the bun (zigzag plaits) and coil round it.
#   tail  dict(v, length, w, tie, back, swing, flat)   v: the tie's row at the back of the head; length: to the tip
#         (face heights); w: its widest half width; tie: the band's half width; back: how far it stands off the head
#         under the tie; swing: its tip moved sideways (the person's own side); flat: depth / width of its section
#   bun   dict(psi, v, r, h, rows, coils)   where it sits (angle round the head, row), its radius and half height
#         (along the skull's outward way); rows: braid rows from the hairline to it (0: smooth, combed back); coils
#         of braid round it
_PULLED = dict(
    edge=[(0, -0.12), (20, -0.112), (35, -0.085), (45, -0.05), (55, 0.0), (65, 0.05), (75, 0.1), (86, 0.15),
          (98, 0.22), (108, 0.3), (118, 0.42), (135, 0.56), (155, 0.63), (180, 0.66)],
    top=[(-1.0, 0.03), (-0.5, 0.032), (0.0, 0.034), (0.5, 0.032), (1.0, 0.026)],
    low=[(0, 0.018), (60, 0.014), (100, 0.012), (140, 0.016), (180, 0.02)],
    ramp=0.025, fall=2.0, lean=0.0, flow='back', smooth=160)
CUTS['pony_low'] = dict(_PULLED, tail=dict(v=0.52, length=0.95, w=0.11, tie=0.045, back=0.04, swing=0.03, flat=0.65))
CUTS['braid_bun'] = dict(_PULLED, top=[(-1.0, 0.05), (-0.5, 0.05), (0.0, 0.05), (0.5, 0.048), (1.0, 0.042)],
                         low=[(0, 0.036), (60, 0.032), (100, 0.03), (140, 0.032), (180, 0.036)],
                         bun=dict(psi=180, v=-0.22, r=0.24, h=0.16, rows=22, coils=5))
# three versions of each for Sam, pushed by different amounts (Right first time 1: practise, show three):
# the ponytail 1 neat to the shoulder blades, 2 longer and fuller, 3 longer still with loose wisps (a long shift);
# the bun 1 on the back of the crown, 2 high on the crown (seen over the top from the front), 3 a big high bun of
# thicker braids
CUTS['pony_low_2'] = dict(CUTS['pony_low'], tail=dict(CUTS['pony_low']['tail'], length=1.2, w=0.135, tie=0.05,
                                                       swing=0.05))
CUTS['pony_low_3'] = dict(CUTS['pony_low'], tail=dict(CUTS['pony_low']['tail'], length=1.35, w=0.14, tie=0.05,
                                                       swing=0.07, v=0.56), loose=(9, 0.07, 3))
CUTS['braid_bun_2'] = dict(CUTS['braid_bun'], bun=dict(CUTS['braid_bun']['bun'], v=-0.42, r=0.25, h=0.17))
CUTS['braid_bun_3'] = dict(CUTS['braid_bun'], bun=dict(CUTS['braid_bun']['bun'], v=-0.44, r=0.33, h=0.22, rows=16,
                                                       coils=5, bw=0.024))



def _pushed(name, k, over, part_w, temple, low_k):
    """(chat 4, Sam: "worth learning how other satirical animators handle it") a cartoonist pushes the traits that
    make the hair his: the same cut with the wave taller (k), rolled further to his left (over), the parting wider,
    his bare temple higher, the sides closer."""
    c = dict(CUTS['swept_side'])
    c['top'] = [(w, t * (k if w > 0 else 1.0)) for w, t in c['top']]
    c['bumps'] = [(p, v, t * (k if p > -30 and p < 30 else 1.0), sd, sv) for p, v, t, sd, sv in c['bumps']]
    c['wedge'] = dict(c['wedge'], over=over)
    c['part'] = (c['part'][0], c['part'][1], c['part'][2] * (1 + (part_w - 2.2) / 4))
    c['part_w'] = part_w
    c['edge_side'] = [(p, dv + (temple if -62 <= p <= -44 else 0.0)) for p, dv in c['edge_side']]
    c['low'] = [(p, t * low_k) for p, t in c['low']]
    CUTS[name] = c


_pushed('swept_side_b', 1.25, 0.12, 2.8, -0.03, 0.85)    # pushed: three versions for Sam to pick from (chat 4)
_pushed('swept_side_c', 1.5, 0.2, 3.4, -0.06, 0.7)       # bold

STEP_V = 0.004
STEP_PSI = 1.5


def _table(tab, psi):
    """A (deg, value) table read at angle psi (the same both sides: |psi|)."""
    return np.interp(np.abs(psi), [q[0] for q in tab], [q[1] for q in tab])


def _signed(tab, psi):
    """A (deg, value) table read at the signed angle psi (-180..180, round the back joined up)."""
    d = sorted(tab)
    xs = [q[0] for q in d]
    ys = [q[1] for q in d]
    return np.interp(psi, [xs[-1] - 360] + xs + [xs[0] + 360], [ys[-1]] + ys + [ys[0]])


def _lumps(psi, v, seed, n=90, sdeg=9.0, sv=0.035):
    """A fixed pattern of soft lumps over the skull (-1..1 about 0), a function of where a point is on the head, so
    it turns with the head: the same lumps from every side."""
    r = np.random.default_rng(seed)
    P, Vv = r.uniform(-180, 180, n), r.uniform(-0.5, 0.75, n)
    A = r.uniform(-1, 1, n)
    out = np.zeros(np.broadcast(psi, v).shape)
    for p0, v0, a in zip(P, Vv, A):
        dp = (psi - p0 + 180) % 360 - 180
        out += a * np.exp(-(dp / sdeg) ** 2 - ((v - v0) / sv) ** 2)
    return np.clip(out, -1, 1)


def _locks(psi, seed, n=34):
    """Points along the edge (0..1): locks of hair ending in tips, at fixed angles round the head."""
    r = np.random.default_rng(seed + 1)
    P, Wd, A = r.uniform(-180, 180, n), r.uniform(4, 9, n), r.uniform(0.4, 1.0, n)
    out = np.zeros_like(np.asarray(psi, float))
    for p0, w, a in zip(P, Wd, A):
        dp = np.abs((psi - p0 + 180) % 360 - 180)
        out = np.maximum(out, a * np.clip(1 - dp / w, 0, 1) ** 1.5)
    return out


def mirror_cut(cut):
    """The same haircut seen in a mirror (every signed angle, the lean, the parting and the sweep turned over)."""
    c = dict(cut)
    c['lean'] = -cut.get('lean', 0.0)
    if 'edge_side' in cut:
        c['edge_side'] = [(-d, dv) for d, dv in cut['edge_side']]
    if 'bumps' in cut:
        c['bumps'] = [(-d, v, t, sd, sv) for d, v, t, sd, sv in cut['bumps']]
    if 'part' in cut:
        x, dp, w = cut['part']
        c['part'] = (-x, dp, w)
    c['sweep'] = -cut.get('sweep', 0.0)
    c['mirrored'] = not cut.get('mirrored', False)
    return c


# ---------------------------------------------------------------------------------------------- the solid
class Solid:
    """The haircut as a solid: the skull's surface (the head's own rings) from the crown down to the cut's edge, and
    the hair's outer surface (each skull point pushed out along the skull's normal by the hair's thickness there).
    grids [row, angle, xyz] in face heights; xyz = (x across, v down, z towards the face)."""

    def __init__(self, f, cut):
        self.f, self.cut = f, cut
        self.psi = psi = np.arange(-180, 180, STEP_PSI)
        v_top = f.v0 + 0.004
        edge = _table(cut['edge'], psi)
        sg = -1.0 if cut.get('mirrored') else 1.0            # the pattern of lumps and locks is the person's own
        if 'edge_side' in cut:
            edge = edge + _signed(cut['edge_side'], psi)
        tufts = cut.get('tufts')
        if tufts:
            side = np.clip((np.abs(psi) - 40) / 30, 0, 1) * (1 - 0.6 * np.clip((np.abs(psi) - 120) / 40, 0, 1))
            #                                                  the locks' tips reach lower: over the temples, the
            edge = edge + tufts[1] * _locks(sg * psi, tufts[2]) * side   # ears, less at the nape (tidy); the forehead's
            #                                                  edge is the wave's own, rolled: never ragged
        chop = cut.get('chop')
        if chop:                                             # (Dumbsday, Yelena) a choppy cut: big uneven locks at the
            jag, n_l, seed = chop                            # ends, longer and fewer than tufts' (sides and back)
            side = np.clip((np.abs(psi) - 40) / 15, 0, 1) * (1 - 0.7 * np.clip((np.abs(psi) - 110) / 40, 0, 1))
            edge = edge + jag * (_locks(sg * psi, seed, n_l) - 0.2) * side   # (the back tidier: there they dripped)
        self.vs = vs = np.arange(v_top, float(edge.max()) + 1e-9, STEP_V)
        X, Z = np.zeros((len(vs), len(psi))), np.zeros((len(vs), len(psi)))
        for i, v in enumerate(vs):
            X[i], Z[i] = f.ring(psi, v)
        V = np.broadcast_to(vs[:, None], X.shape)
        skull = np.stack([X, V, Z], -1)
        # the skull's outward normal: out from the head's upright axis (x = 0, z = z0), tipped up where the skull
        # rounds in towards its crown (its radius growing down the rows); a cross product of the rings goes to nothing
        # at the ears, where the rings' angle stands still (a split up the side of the hair)
        _, zf = f.ring(0.0, 0.3)
        _, zb = f.ring(180.0, 0.3)
        z0 = (float(zf) + float(zb)) / 2
        R = np.hypot(X, Z - z0)
        dR = np.gradient(R, STEP_V, axis=0)
        h = np.stack([X / np.maximum(R, 1e-6), np.zeros_like(X), (Z - z0) / np.maximum(R, 1e-6)], -1)
        n = h - dR[..., None] * np.array([0.0, 1.0, 0.0])
        n /= np.linalg.norm(n, axis=-1, keepdims=True)
        # the thickness: read by where the skull point is on the head, front to back (w: +1 the forehead, -1 the back
        # of the head), never by its angle alone (at the crown every angle meets, and an angle's own height stood up
        # as a spike); fuller over the top (s: 0 the crown, 1 the edge), lying close near the edge ('low')
        w = np.clip((Z - z0) / max(float(np.max(np.abs(Z - z0))), 1e-6), -1, 1)
        u = np.clip(X / max(float(np.max(np.abs(X))), 1e-6), -1, 1)
        top = np.interp(w, [q[0] for q in cut['top']], [q[1] for q in cut['top']])
        top = top * (1 + cut.get('lean', 0.0) * u)          # a sweep to one side (+: our right as he faces us)
        if 'across' in cut:                                 # (chat 4) the top's height across the head, in the
            sga = 1.0 if cut.get('sweep', 0.0) >= 0 else -1.0   # person's own sides: low by the parting, a peak
            top = top * np.interp(u * sga, [q[0] for q in cut['across']], [q[1] for q in cut['across']])
        low = _table(cut['low'], psi)[None, :]
        s = np.clip((V - v_top) / np.maximum(edge[None, :] - v_top, 1e-6), 0, 1)
        wedge = cut.get('wedge')
        on_top = None
        if wedge:                                           # (chat 4, note 20) thick only where the skull faces up or
            up = -n[..., 1] + wedge.get('front', 1.0) * np.maximum(n[..., 2], 0)   # forward; the sides and back
            a0, a1 = wedge['face']                          # lie close (a round cap full at the sides read as "a
            q = np.clip((up - a0) / (a1 - a0), 0, 1)        # little old lady's haircut")
            on_top = q * q * (3 - 2 * q)
            q = np.clip((wedge.get('below', 9.0) - V) / 0.12, 0, 1)   # never low on the sides (where the head widens
            on_top = on_top * q * q * (3 - 2 * q)          # at the cheekbones the skull faces up: a lump over the ear)
            t = low + (top - low) * on_top
        else:
            t = low + (top - low) * (1 - s ** cut.get('fall', 2.0))
        P2 = np.broadcast_to(psi[None, :], V.shape)
        for p0, v0, tb, sd, sv in cut.get('bumps', ()):    # a wave over the forehead, fullness above the ears
            dp = (P2 - p0 + 180) % 360 - 180
            t = t + tb * np.exp(-(dp / sd) ** 2 - ((V - v0) / sv) ** 2)
        if 'part' in cut and wedge:                         # (chat 4) the parting a real gap: the hair beyond it
            xp, dpt, wd = cut['part']                       # (towards his ear) lies flat and falls away, and a
            sgp = 1.0 if xp >= 0 else -1.0                  # groove runs down to near the skull, front to crown
            q = np.clip(sgp * (X - xp) / wd * 0.5 + 0.5, 0, 1)
            q = q * q * (3 - 2 * q)
            fr = np.clip(w * 1.6, 0, 1)
            t = t * (1 - (1 - wedge.get('outer', 1.0)) * q * fr)
            t = t * (1 - dpt * np.exp(-((X - xp) / (0.6 * wd)) ** 2) * fr)
        elif 'part' in cut:                                 # the side parting: a groove over the front of the top
            xp, dpt, wd = cut['part']
            t = t - dpt * np.exp(-((X - xp) / wd) ** 2) * np.clip(w * 1.6, 0, 1) * (1 - s) ** 0.5
        t_even = np.maximum(t, 0.006)                       # (the strands lie on the even surface: on the lumps
        if tufts:                                           # they wobbled into kinks; lumps of hair, more towards the edge
            fr = np.clip((np.abs(P2) - 30) / 30, 0, 1)      # (the same: lumps kept off the forehead's edge)
            t = t * (1 + tufts[0] * _lumps(sg * P2, V, tufts[2]) * (0.35 + 0.65 * s) * (1 - (1 - fr) * s))
        t = np.maximum(t, 0.006)
        d = edge[None, :] - V
        if 'bare' in cut:                                   # (Commons chat 6, Healey) a bald pate: no hair above this
            d = np.minimum(d, V - _table(cut['bare'], psi)[None, :])   # row, a band round the sides and back
        ramp = cut['ramp']
        g = cut.get('grown')
        if g and g.get('ramp'):                             # (hairline rollout, 19 Dec) a grown hairline thins over a
            a0 = g.get('angle', 70)                         # longer ramp at the forehead and temples only (the outside
            k = np.clip((a0 + 15 - np.abs(psi)) / 15, 0, 1)  # edge and the back keep the cut's own)
            ramp = cut['ramp'] + (max(g['ramp'], cut['ramp']) - cut['ramp']) * (k * k * (3 - 2 * k))[None, :]
        r = np.clip(d / ramp, 0, 1)
        t = t * (r * r * (3 - 2 * r))
        self.inside = d >= 0                                  # the skull under hair
        self.skull = skull + n * 0.004
        self.outer = skull + n * (t[..., None] + 0.004)
        self.even = skull + n * ((t_even * (r * r * (3 - 2 * r)))[..., None] + 0.004)
        if wedge and wedge.get('over'):                     # the top's mass pushed across to the sweep's side: one
            sgs = 1.0 if cut.get('sweep', 0.0) >= 0 else -1.0   # thick wave rolled over to his left
            self.outer[..., 0] += sgs * wedge['over'] * t * on_top
            self.even[..., 0] += sgs * wedge['over'] * t * on_top
        self.on_top = on_top
        self.n = n                                          # (the skull's outward way: the flat light and dark areas)
        self.t, self.edge = t, edge
        self.V, self.v_top = V, v_top
        self.X, self.Z, self.z0, self.w = X, Z, z0, w
        self.extra, self.extra_paths, self.extra_kinds = np.zeros((0, 3)), [], []
        if cut.get('tail'):
            _tail(self, cut['tail'], sg)
        if cut.get('bun'):
            _bun(self, cut['bun'], sg)
        if cut.get('long'):
            _curtain(self, cut['long'], sg)

    def points(self, layers=7):
        """Every point of the solid between the skull and the outer surface: (x, v, z)."""
        out = []
        for k in np.linspace(0.0, 1.0, layers):
            q = self.skull + (self.outer - self.skull) * k
            out.append(q[self.inside])
        return np.concatenate(out + [self.extra])


# ---------------------------------------------------------------------------------------------- tied hair (Coplifting)
def _smooth01(q):
    q = np.clip(q, 0, 1)
    return q * q * (3 - 2 * q)


def _outer_at(S, psi, v):
    """The hair's outer surface point and the skull's outward way at angle psi, row v (the nearest grid point)."""
    i = int(np.clip(np.searchsorted(S.vs, v), 0, len(S.vs) - 1))
    j = int(np.argmin(np.abs((S.psi - psi + 180) % 360 - 180)))
    return S.outer[i, j].copy(), S.n[i, j].copy()


# The people kit's drawn neck and upper back in the head's frame (face heights; measured 7 Dec off the kit's own
# standing figure at 0, 45 and 90 degrees: the neck 0.21 across and 0.18 deep each side of z 0, the shoulders
# flaring from row 1.3 to their full width by 1.6, the back 0.46 behind)
BODY_V = [0.6, 1.25, 1.3, 1.4, 1.5, 1.6, 2.4]
BODY_W = [0.21, 0.21, 0.29, 0.41, 0.65, 0.85, 0.9]
BODY_BACK = [-0.18, -0.18, -0.2, -0.38, -0.44, -0.46, -0.47]
BODY_FRONT = [0.18, 0.18, 0.19, 0.35, 0.42, 0.43, 0.46]


def body_back(S, v):
    """The back of the neck and upper back at row v (z, face heights): the line a hanging tail lies against."""
    return np.interp(np.asarray(v, float), BODY_V, BODY_BACK)


def _tube(c, T, r, flat, n_a=40, layers=(0.35, 0.7, 1.0)):
    """Points filling a tube round the centre line c (n, 3) with tangents T, half widths r across and r * flat deep."""
    a = np.radians(np.arange(0, 360, 360 / n_a))
    N1 = np.array([1.0, 0.0, 0.0])
    N2 = np.cross(T, N1)
    N2 /= np.maximum(np.linalg.norm(N2, axis=1, keepdims=True), 1e-9)
    out = []
    for k in layers:
        q = (c[:, None, :] + k * r[:, None, None] * np.cos(a)[None, :, None] * N1
             + k * flat * r[:, None, None] * np.sin(a)[None, :, None] * N2[:, None, :])
        out.append(q.reshape(-1, 3))
    return np.concatenate(out), N1, N2


def _tail(S, t, sg):
    """The ponytail: a tie at the back of the head at row t['v'], the tail hanging from it against the neck and back."""
    B, nb = _outer_at(S, 180.0, t['v'])
    n = 260
    s = np.linspace(0.0, 1.0, n)
    L = t['length']
    v = B[1] + L * s
    out = t['back'] * np.sin(np.clip(s / 0.22, 0, 1) * np.pi / 2)       # out from the head under the tie, then down
    r = t['w'] * (0.5 + 0.5 * _smooth01(s / 0.18)) * (1 - 0.82 * _smooth01((s - 0.3) / 0.7) ** 1.3)
    r[s < 0.035] = t['tie']
    lie = body_back(S, v) - r * t['flat'] - 0.006                     # lying on the upper back (never floating off
    k = _smooth01((v - B[1]) / max(1.4 - B[1], 0.1))                  # it): from the tie it eases onto the back by
    z = np.minimum((B[2] - out) * (1 - k) + lie * k, lie)              # the shoulders, never into the neck
    x = sg * t.get('swing', 0.0) * s ** 2
    c = np.stack([x, v, z], -1)
    T = np.gradient(c, axis=0)
    T /= np.maximum(np.linalg.norm(T, axis=1, keepdims=True), 1e-9)
    pts, N1, N2 = _tube(c, T, r, t['flat'])
    S.extra = np.concatenate([S.extra, pts])
    for k, a in enumerate(np.radians(np.arange(0, 360, 360 / 14))):   # strands along it (from just under the tie)
        e = 0.92 + 0.06 * ((k * 7) % 5) / 4
        j = (s > 0.05) & (s < e)
        q = c[j] + 0.97 * r[j, None] * (np.cos(a) * N1 + t['flat'] * np.sin(a) * N2[j])
        S.extra_paths.append(q)
        S.extra_kinds.append('tail')
    for sj in (0.012, 0.024):                                          # the band round the tie
        jj = int(sj * (n - 1))
        a = np.radians(np.arange(0, 361, 6))
        q = c[jj] + (r[jj] + 0.006) * (np.cos(a)[:, None] * N1 + t['flat'] * np.sin(a)[:, None] * N2[jj])
        S.extra_paths.append(q)
        S.extra_kinds.append('tie')
    S.tail_c, S.tail_r = c, r


def _bun(S, b, sg):
    """The bun: a coil of hair sitting on the skull (an oblate solid along the skull's outward way), with braid rows
    from the hairline up to it when b['rows'] > 0."""
    psi_b = sg * b['psi'] if abs(b['psi']) < 180 else 180.0
    P0, n0 = _outer_at(S, psi_b, b['v'])
    n0 = n0 / np.linalg.norm(n0)
    u = np.cross(n0, [0.0, 0.0, 1.0]) if abs(n0[2]) < 0.9 else np.cross(n0, [0.0, 1.0, 0.0])
    u /= np.linalg.norm(u)
    w = np.cross(n0, u)
    R, H = b['r'], b['h']
    C = P0 + n0 * (H * 0.55)                                     # sunk a little into the shell: it sits on the head
    pts = []
    for k in (0.3, 0.6, 0.85, 1.0):
        for e in np.linspace(-1.0, 1.0, 41):
            rr = R * k * np.sqrt(max(0.0, 1 - e * e)) ** 0.8      # a fat round coil, flatter top
            a = np.radians(np.arange(0, 360, 3.0))
            q = C + e * H * k * n0 + rr * (np.cos(a)[:, None] * u + np.sin(a)[:, None] * w)
            pts.append(q)
    S.extra = np.concatenate([S.extra] + pts)
    S.bun_c, S.bun_n, S.bun_r, S.bun_h = C, n0, R, H
    bw = b.get('bw', 0.016)                                      # a braid's zigzag half width
    for c in range(b.get('coils', 0)):                           # the braids coiled round the bun, top to rim
        th = np.radians(np.arange(0, 360 * 1.05, 2.0)) + c * 1.3
        e = 0.95 - 0.95 * (c + np.linspace(0, 1, len(th))) / max(1, b['coils'])
        rr = R * 1.01 * np.sqrt(np.clip(1 - e * e, 0, 1)) ** 0.8
        zig = bw * np.where((np.arange(len(th)) // 2) % 2 == 0, 1.0, -1.0)
        q = C + (e * H + zig)[:, None] * n0 + rr[:, None] * (np.cos(th)[:, None] * u + np.sin(th)[:, None] * w)
        S.extra_paths.append(q)
        S.extra_kinds.append('braid')
    if not b.get('rows'):
        return
    O = S.outer
    P = O[S.inside]
    tree = None
    try:
        from scipy.spatial import cKDTree
        tree = cKDTree(P)
    except ImportError:
        pass
    base = C - n0 * H * 0.6                                       # the bun's foot on the head
    for k in range(b['rows']):                                    # braid rows: hairline to the bun, on the surface
        ps = -180 + 360 * (k + 0.5) / b['rows']
        j = int(np.argmin(np.abs((S.psi - ps + 180) % 360 - 180)))
        ei = int(np.clip(np.searchsorted(S.vs, S.edge[j]) - 2, 0, len(S.vs) - 1))
        A = O[ei, j]
        tt = np.linspace(0.0, 1.0, 90)
        line = A[None, :] + (base - A)[None, :] * tt[:, None]
        q = line.copy()
        if tree is not None:
            hc = np.array([0.0, 0.2, S.z0])                          # pushed out from the head's middle onto the hair
            d = q - hc
            d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
            for it in range(3):
                _, ix = tree.query(q)
                rad = np.linalg.norm(P[ix] - hc, axis=1)
                q = hc + d * rad[:, None]
        q = q + 0.004 * (q - np.array([0.0, 0.2, S.z0])) / np.maximum(np.linalg.norm(q - np.array([0.0, 0.2, S.z0]),
                                                                                        axis=1, keepdims=True), 1e-9)
        dirn = np.gradient(q, axis=0)
        side = np.cross(dirn, q - np.array([0.0, 0.2, S.z0]))
        side /= np.maximum(np.linalg.norm(side, axis=1, keepdims=True), 1e-9)
        far = np.linalg.norm(q - base, axis=1) > R * 0.85          # stop where the bun covers it
        zig = bw * 0.8 * np.where((np.arange(len(q)) // 2) % 2 == 0, 1.0, -1.0)
        q = q + zig[:, None] * side
        S.extra_paths.append(q[far])
        S.extra_kinds.append('braid')


# the body that hides a hanging tail (the neck and the upper back, face heights round the head's own frame)
# Long hair (House of Commons, 19 Dec; Sam's Q3 Y, 18 Dec: "learn long hair first, the solid long cut"). Hair past
# the shoulders is the shell on the skull PLUS a CURTAIN: each column of hair (an angle round the head, from the
# face's edge round the back) hangs from the head's widest point straight down by its weight, eases in under the
# jaw towards the neck a little (drape), and where the shoulders, chest or upper back are in its way it slides over
# them, in FRONT of the shoulder or BEHIND it (each column's own choice, `front`), never through the body. Its ends
# are uneven locks and thin out. One solid, so every view is cut from the same shape (rule 97); the neck, shoulders
# and back hide it where they are nearer (the body occluder, as the ponytail).
#   long  dict(face, back, side, thick, flare, drape, front, frame, tips)
#     face   the angle round the head where the hanging hair starts (smaller: more of the face's sides covered)
#     back, side   the row the hair ends at the back of the head and at the sides (face heights; the shoulders' top
#            is about 1.35, the shoulder blades 1.9)
#     thick  how thick the hanging hair is (face heights); flare: how much thicker it gets towards its ends
#     drape  how far the hair eases in under the jaw towards the neck (face heights, at most)
#     front  (ours, theirs)... in the person's own sides (left, right): the share of each side's hair that falls IN
#            FRONT of the shoulder (0: all behind; 0.35: the hair just behind the ear and forward)
#     frame  the locks by the face cut shorter by this much (a layered, face-framing cut)
#     tips   (jag, n, seed): the ends cut in n uneven locks, up to jag long
# The drawn body under long hair, measured 19 Dec off the people kit's own figures (a man with shoulders 150 and a
# woman with 138, front and side, in the head's frame): the shoulders rise far higher and wider than BODY_* (which
# was read for a ponytail down the middle of the back, and is kept for it); widths and depths go with the person's
# shoulders (the woman's were 0.92 of the man's, both ways). `body_k` in the cut: shoulders / 150 (for_person).
LONG_V = [0.95, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.8, 2.0, 2.4]
LONG_W = [0.17, 0.2, 0.4, 0.8, 0.89, 0.91, 0.915, 0.93, 0.947, 0.96]
LONG_BACK = [-0.14, -0.15, -0.345, -0.425, -0.448, -0.459, -0.466, -0.468, -0.466, -0.46]
LONG_FRONT = [0.16, 0.16, 0.27, 0.37, 0.416, 0.452, 0.473, 0.503, 0.51, 0.51]


def _body_at(v, k=1.0):
    """The drawn body's half width, back and front (z) at row v under long hair (neck, shoulders, chest, back)."""
    return (k * np.interp(v, LONG_V, LONG_W), k * np.interp(v, LONG_V, LONG_BACK),
            k * np.interp(v, LONG_V, LONG_FRONT))


# The grown hairline for all solid hair (Sam's Y, 19 Dec: "apply to Dumbsday and existing hair kits too (in that
# order)"; House of Commons note 1). Every person (one kit route, 20 Dec: no film keeps the older hair) has GROWN laid
# on their cut,
# with the cut's own tuning from GROWN_CUT (a fringe's cut ends over the forehead stay inked: `skip`, degrees each side
# of the middle; `angle` where the forehead-and-temples hairline ends). A cut that already sets `grown` keeps its own.
GROWN = dict(angle=100, ramp=0.06)
GROWN_CUT = {}                                          # filled below the cuts, by name


def for_person(cut, sp):
    """The person's cut as drawn on them: a long cut learns their shoulders (the body it falls over); everyone has
    the grown hairline."""
    c = CUTS[cut] if isinstance(cut, str) else cut
    if not c.get('grown'):
        name = cut if isinstance(cut, str) else c.get('name')
        c = dict(c, grown=dict(GROWN, **GROWN_CUT.get(name, {})))
        cut = c
    if not c.get('long') or c.get('body_k'):
        return cut
    return dict(c, body_k=float(sp.get('shoulders', 150)) / 150.0)


def _curtain(S, c, sg):
    f = S.f
    dv = 0.006
    psi0 = float(c.get('face', 60.0))
    cols = np.concatenate([np.arange(psi0, 180.0, STEP_PSI), np.arange(-180.0, -psi0 + 1e-9, STEP_PSI)])
    ap = np.abs(cols)
    end = np.interp(ap, [psi0, 100.0, 180.0], [c['side'], c['side'] + 0.6 * (c['back'] - c['side']), c['back']])
    end = end - c.get('frame', 0.0) * (1 - _smooth01((ap - psi0) / 35.0))
    tips = c.get('tips')
    if tips:
        end = end + tips[0] * (_locks(sg * cols, tips[2], tips[1]) - 0.35)
    fl, fr = c.get('front', (0.0, 0.0))
    own = sg * cols                                       # the person's own side: + their left as they face us
    share = np.where(own >= 0, fl, fr)
    in_front = ap < psi0 + share * (180.0 - psi0)
    split = psi0 + share * (180.0 - psi0)                 # (critique r0: hair on the chest ended in a square block)
    mid, half = (psi0 + split) / 2, np.maximum((split - psi0) / 2, 1e-6)   # the hair in front ends in a rounded
    end = end - np.where(in_front, 0.3 * ((ap - mid) / half) ** 2, 0.0)   # point: its outer locks shorter
    _, zf0 = f.ring(0.0, 0.3)
    _, zb0 = f.ring(180.0, 0.3)
    z0 = (float(zf0) + float(zb0)) / 2
    v_lo = f.v0 + 0.05
    vmax = float(end.max()) + 0.02
    rows = np.arange(v_lo, vmax, dv)
    th0, flare = c.get('thick', 0.05), c.get('flare', 0.03)
    dr = c.get('drape', (0.08, 0.14))
    dr = (dr, dr) if np.isscalar(dr) else dr
    drapes = np.interp(ap, [psi0, 100.0, 180.0], [dr[0], dr[0], dr[1]])
    HX, HZ = np.zeros((len(rows), len(cols))), np.zeros((len(rows), len(cols)))
    for i, v in enumerate(rows):                          # the head's rings under every column
        HX[i], HZ[i] = f.ring(cols, float(min(max(v, f.v0), f.v1)))
    pts, outs, S.curtain_cols = [], [], []
    spread = c.get('spread', 3.0)
    wave = c.get('wave')
    xf = [float(f.ring(np.array([q]), 0.5)[0][0]) for q in cols[in_front]] if in_front.any() else [0.4]
    xmid = float(np.mean(np.abs(xf)))
    for j, (p, e) in enumerate(zip(cols, end)):
        xs, zs = HX[:, j], HZ[:, j]
        head_in = rows <= f.v1
        d = np.array([xs[len(rows) // 3], zs[len(rows) // 3] - z0])
        d /= max(np.linalg.norm(d), 1e-9)                 # the column's own way out from the head's axis
        rh = np.where(head_in, xs * d[0] + (zs - z0) * d[1], 0.0)   # the head under it, along that way
        ji = int(np.argmin(np.abs((S.psi - p + 180) % 360 - 180)))  # the shell's thickness over the head
        sh = S.outer[:, ji]
        r_sh = np.interp(rows, S.vs, sh[:, 0] * d[0] + (sh[:, 2] - z0) * d[1], right=0.0)
        r_sh = np.where(rows <= S.edge[ji], r_sh, 0.0)
        r_need = np.maximum(rh + 0.006, r_sh - th0)          # (its outside flush with the shell's: no step)
        w = int(np.argmax(r_need))                        # it hangs from the widest point
        r = np.maximum.accumulate(r_need)
        sag = np.clip((rows - rows[w]) * 0.6, 0, drapes[j])   # under it, eased in towards the neck and back
        r = np.where(np.arange(len(rows)) > w, np.maximum(r - sag, r_need), r)
        bw, bb, bf = _body_at(rows, S.cut.get('body_k', 1.0))
        neck = rows < 1.2                                 # the neck (a round column) never inside the hair
        rn = np.where(neck, np.hypot(bw * d[0], ((bf - bb) / 2) * d[1]) - z0 * d[1] * 0, 0.0)
        r = np.maximum(r, np.where(neck & ~head_in, rn + 0.01, 0.0))
        x, z = r * d[0], z0 + r * d[1]
        zc, bz = (bf + bb) / 2, (bf - bb) / 2             # the shoulders, chest and back: slid over, front or back
        q = 1 - (x / np.maximum(bw + 0.01, 1e-6)) ** 2
        surf = np.sqrt(np.clip(q, 0, 1)) * (bz + 0.012)
        if in_front[j]:
            need = np.where(q > 0, zc + surf - z, -9.0)
            dz = np.maximum.accumulate(np.maximum(need, 0.0))
            z = z + dz                                    # over the shoulder the hair lies flat on the chest and
            xc = np.sign(x[w]) * xmid                     # spreads out across it (a band, not a ribbon)
            x = xc + (x - xc) * (1 + spread * _smooth01(dz / 0.3))
        else:
            need = np.where(q > 0, z - (zc - surf), -9.0)
            z = z - np.maximum.accumulate(np.maximum(need, 0.0))
        keep = (np.arange(len(rows)) >= max(0, w - 6)) & (rows <= e)
        if keep.sum() < 3:
            continue
        x, z, v = x[keep], z[keep], rows[keep]
        s = (v - v[0]) / max(v[-1] - v[0], 1e-6)
        if wave:                                          # loose waves, growing towards the ends, the same phase
            amp, per, seed = wave                         # across neighbouring columns (they move as locks)
            ph = 2 * np.pi * (_locks(np.array([sg * p]), seed, 12)[0] * 0.5 + sg * p / 90.0)
            o2 = np.stack([x, z - z0], -1)
            o2 /= np.maximum(np.linalg.norm(o2, axis=-1, keepdims=True), 1e-9)
            k = amp * (0.25 + 0.75 * s) * np.sin(2 * np.pi * (v - v[0]) / per + ph) * _smooth01(s / 0.15)
            x, z = x + o2[:, 0] * k, z + o2[:, 1] * k
        th = (th0 + flare * s) * (1 - (0.55 if c.get('blunt') else 0.85) * _smooth01((s - 0.75) / 0.25))   # the
        # ends thin out (a bob's are cut blunt: `blunt`, Commons chat 6, Powell)
        out = np.stack([x - z0 * 0, z - z0], -1)
        out /= np.maximum(np.linalg.norm(out, axis=-1, keepdims=True), 1e-9)
        for k in np.linspace(0.0, 1.0, 5):
            pts.append(np.stack([x + out[:, 0] * th * k, v, z + out[:, 1] * th * k], -1))
            outs.append(out)
        S.curtain_cols.append((p, np.stack([x + out[:, 0] * th, v, z + out[:, 1] * th], -1)))
    if pts:
        S.extra = np.concatenate([S.extra] + pts)
        S.curtain_pts, S.curtain_out = np.concatenate(pts), np.concatenate(outs)
    for p, P in S.curtain_cols[::5]:                      # strands down the hair, every few columns
        S.extra_paths.append(P[: max(3, int(len(P) * 0.97))])
        S.extra_kinds.append('long')
    S.curtain_low = float(end.max())


def _body_points(S):
    out = []
    a = np.radians(np.arange(0, 360, 2.0))
    # long hair reaches lower than 2.3: the body goes on below its ends, or the hair down the back showed through the
    # belly as loose scraps (House of Commons, the seated woman in purple, 21 Dec; kittest long_hair_no_scraps)
    for v in np.arange(0.55, 3.4 if S.cut.get('long') else 2.3, 0.01):
        aw = np.interp(v, BODY_V, BODY_W)
        zb, zf = np.interp(v, BODY_V, BODY_BACK), np.interp(v, BODY_V, BODY_FRONT)
        if S.cut.get('long'):                              # (long hair) the drawn body, the person's own size
            aw, zb, zf = _body_at(v, S.cut.get('body_k', 1.0))
        out.append(np.stack([aw * np.sin(a), np.full(len(a), v), (zb + zf) / 2 + (zf - zb) / 2 * np.cos(a)], -1))
    return np.concatenate(out)


# ---------------------------------------------------------------------------------------------- on screen
# (bob3d's own helpers, copied so this file stands alone and a film can keep a frozen copy of it: rule 97)
def _splat(cam, f, x, z, v, box):
    """Screen pixels (in box) and depth of points (x, z, v) in frame f: the nearest per pixel."""
    if getattr(f, 'tipped', False):                               # a tipped head (turnhead.TurnFace.screen3)
        X, v, Z = f.screen3(x, v, z)
    else:
        X, Z = f.view(x, z)
    # the frame's own across and down on screen (DWP'd chat 7: a head tipped by its head acting, Rolled, is turned
    # on screen; read as an upright scale, the hair's depth landed off the drawn face and covered it, so a 3-degree
    # tip on her turned head showed the back of the bob)
    o, a, d = (np.array(cam.P(*q), float) for q in [(f.cx, f.top), (f.cx + TH.H, f.top), (f.cx, f.top + TH.H)])
    ex, ey = a - o, d - o
    sx = ex[0]
    if hasattr(_base_cam(cam), 'P_many'):                         # a nodding head (views.Pitched): every point bent
        gx, gy = _many(cam, f.cx + X * TH.H, f.top + v * TH.H)    # with the nod as the skull is (Sam, 19 Dec: bald crown)
    else:
        gx = o[0] + X * ex[0] + v * ey[0]
        gy = o[1] + X * ex[1] + v * ey[1]
    x0, y0, w, h = box
    ix, iy = np.round(gx - x0).astype(int), np.round(gy - y0).astype(int)
    ok = (ix >= 0) & (ix < w) & (iy >= 0) & (iy < h)
    zb = np.full((h, w), -np.inf, np.float32)
    np.maximum.at(zb, (iy[ok], ix[ok]), Z[ok].astype(np.float32))
    return zb, sx


def _grow(zb, r):
    """Fill the gaps between splatted points (the nearest depth wins)."""
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    z = np.where(np.isfinite(zb), zb, -1e6).astype(np.float32)
    z = cv2.dilate(z, k)
    return np.where(z > -1e5, z, -np.inf)


def _outline_of(m, x0, y0, big_frac=0.03, smooth=90):
    cs, _ = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    big = max((cv2.contourArea(c) for c in cs), default=0)
    out = []
    for c in cs:
        if cv2.contourArea(c) < max(30, big_frac * big):
            continue
        c = c[:, 0, :].astype(float)
        k = max(2, len(c) // smooth)
        c = np.array([c[np.arange(i - k, i + k + 1) % len(c)].mean(0) for i in range(len(c))])
        out.append([(x + x0, y + y0) for x, y in c])
    return out


def front_frame(f, L, prof, widths, yaw=0.0):
    """A TurnFace at yaw degrees (0 = straight out) laid exactly on the front head's frame (same middle, same top)."""
    tf = TH.TurnFace(f.cx, f.top + 72, yaw, L, prof, widths)
    tf.cx, tf.top = f.cx, f.top
    return tf


TURN_BOX = 30.0    # degrees: a head whose drawing frame is turned (or tipped) further than this gets the wide box


def _box(img_size, cam, f, low=None, high=None):
    """The pixel box the haircut is worked out in, round the head's top c0, and sc (frame pixels a head height).
    Right first time (5 Dec: Huang thrown back by a wolf lay bald): a head turned with a leaning body (lean -80:
    the frame itself turned) was measured along the screen's x only, so sc shrank to cos(turn) of the head and the
    upright box cut the hair off square (from about 60 degrees; gone by 80). sc is now the frame's own length (the
    same number for an upright frame), and a frame turned or tipped past TURN_BOX gets a box wide every way."""
    W, Hh = img_size
    c0 = cam.P(f.cx, f.top)
    ax = cam.P(f.cx + TH.H, f.top)
    sc = math.hypot(ax[0] - c0[0], ax[1] - c0[1])
    turn = abs(math.degrees(math.atan2(ax[1] - c0[1], abs(ax[0] - c0[0]))))
    tip = abs(math.degrees(f.pt)) if getattr(f, 'tipped', False) else 0.0
    a, b, c, d = 1.2, 0.9, 1.2, 1.4                       # round an upright head (its top at c0)
    if turn > TURN_BOX or tip > TURN_BOX:                 # the crown swings out past the upright box
        a, b, c, d = 2.0, 2.0, 2.0, 2.0
    if high is not None:                                  # a high bun (Coplifting): up to its top
        b = max(b, -high + 0.25)
        if turn > TURN_BOX or tip > TURN_BOX:
            a, c, d = max(a, -high + 0.25), max(c, -high + 0.25), max(d, -high + 0.25)
    if low is not None:                                   # a hanging tail (Coplifting): down to its tip
        d = max(d, low + 0.25)
        if turn > TURN_BOX or tip > TURN_BOX:
            a, b, c = max(a, low + 0.25), max(b, low + 0.25), max(c, low + 0.25)
    x0, y0 = int(max(0, c0[0] - a * sc)), int(max(0, c0[1] - b * sc))
    x1, y1 = int(min(W, c0[0] + c * sc)), int(min(Hh, c0[1] + d * sc))
    if x1 - x0 < 2 or y1 - y0 < 2:
        return None, sc
    return (x0, y0, x1 - x0, y1 - y0), sc


def _screen(cam, f, P):
    """Points (x, v, z) to screen (sx, sy) and depth Z (larger = nearer), as bob3d._splat places them."""
    if getattr(f, 'tipped', False):                               # a tipped head (turnhead.TurnFace.screen3)
        X, Yv, Z = f.screen3(P[..., 0], P[..., 1], P[..., 2])
    else:
        X, Z = f.view(P[..., 0], P[..., 2])
        Yv = P[..., 1]
    if hasattr(_base_cam(cam), 'P_many'):                         # a nodding head: bent with the skull (as _splat)
        gx, gy = _many(cam, f.cx + X * TH.H, f.top + Yv * TH.H)
        return gx, gy, Z
    o, a, d = (np.array(cam.P(*q), float) for q in [(f.cx, f.top), (f.cx + TH.H, f.top), (f.cx, f.top + TH.H)])
    ex, ey = a - o, d - o
    return o[0] + X * ex[0] + Yv * ey[0], o[1] + X * ex[1] + Yv * ey[1], Z


def _base_cam(cam):
    """The nodding frame under any wrappers that only shift or mirror it (their own .cam / .L), or cam itself."""
    seen = 0
    while not hasattr(cam, 'P_many') and seen < 6:
        nxt = getattr(cam, 'base', None) or getattr(cam, 'inner', None)
        if nxt is None:
            break
        cam, seen = nxt, seen + 1
    return cam


def _many(cam, xs, ys):
    """cam.P for arrays: the nod's own P_many, then any straight wrappers (found from 3 points of each)."""
    if hasattr(cam, 'P_many'):
        shp = np.shape(xs)
        gx, gy = cam.P_many(np.ravel(xs), np.ravel(ys))
        return gx.reshape(shp), gy.reshape(shp)
    b = _base_cam(cam)
    gx, gy = _many(b, xs, ys)
    o, ex, ey = (np.array(cam.P(*q), float) for q in [(0.0, 0.0), (1.0, 0.0), (0.0, 1.0)])
    bo, bex, bey = (np.array(b.P(*q), float) for q in [(0.0, 0.0), (1.0, 0.0), (0.0, 1.0)])
    M = np.array([ex - o, ey - o]).T @ np.linalg.inv(np.array([bex - bo, bey - bo]).T)
    dx, dy = gx - bo[0], gy - bo[1]
    return o[0] + M[0, 0] * dx + M[0, 1] * dy, o[1] + M[1, 0] * dx + M[1, 1] * dy


def _mirrored(cam, f):
    """The person drawn flipped (views.snap: a turn to our left is the right turn drawn mirrored)."""
    return cam.P(f.cx + TH.H, f.top)[0] < cam.P(f.cx, f.top)[0]


def seen_mask(img_size, cam, f, cut, head_poly):
    """The haircut's visible shape on screen: hair wherever it is nearer than the head or off the head.
    Returns (mask, x0, y0, solid, hairZ) in pixels of a box round the head, or None off the picture."""
    if _mirrored(cam, f):                                 # drawn as the other turn flipped: the cut flipped too,
        cut = mirror_cut(cut)                             # so the flip puts its parting back on its own side
    S = Solid(f, cut)
    tail = getattr(S, 'tail_c', None)
    low = float(tail[:, 1].max()) if tail is not None else getattr(S, 'curtain_low', None)
    high = float(S.extra[:, 1].min()) if len(S.extra) and not cut.get('long') else None
    box, sc = _box(img_size, cam, f, low, high)
    if box is None:
        return None
    x0, y0 = box[:2]
    pts = S.points()
    hz, _ = _splat(cam, f, pts[:, 0], pts[:, 2], pts[:, 1], box)
    r = max(1, int(round(sc * 0.006)))
    g = 3 * r                                             # the side-on rings bunch their points in depth and leave
    hz = _grow(hz, g)                                     # thin gaps across the screen (a split up the side, chat 2):
    hair = np.isfinite(hz).astype(np.uint8) * 255         # grown over them, then the outside taken back as far
    hair = cv2.erode(hair, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * g + 1, 2 * g + 1)))
    ps = np.arange(-180, 180, 0.75)
    HX, HZ, HV = [], [], []
    for v in np.arange(f.v0, f.v1 + 1e-9, STEP_V):
        x, z = f.ring(ps, v)
        HX.append(x), HZ.append(z), HV.append(np.full(len(ps), v))
    headz, _ = _splat(cam, f, np.concatenate(HX), np.concatenate(HZ), np.concatenate(HV), box)
    near = _grow(headz, r + 1)                          # the head's depth: its gaps filled, but its own depths
    headz = np.where(np.isfinite(near), near, _grow(headz, max(3, 4 * r)))   # never spread (a wide spread stood
    #                                                     the head's nearest line up through thin side hair: a split)
    hm = np.zeros((box[3], box[2]), np.uint8)
    q = np.array([cam.P(*pt) for pt in head_poly], float) - (x0, y0)
    cv2.fillPoly(hm, [np.round(q).astype(np.int32)], 255)
    behind = (hm > 0) & ~(hz > headz)
    if tail is not None or low is not None:               # (Coplifting) the neck and back hide a hanging tail
        bp = _body_points(S)
        bz, _ = _splat(cam, f, bp[:, 0], bp[:, 2], bp[:, 1], box)
        bz = _grow(bz, r + 1)
        behind = behind | (np.isfinite(bz) & ~(hz > bz))
    m = ((hair > 0) & ~behind).astype(np.uint8) * 255
    if cut.get('cover_edge'):                             # (chat 5, Sam's note 26: "those two bald bits") the drawn
        k = max(2, int(round(sc * cut['cover_edge'])))    # head is its own shape, not the solid's skull: where a thin
        ke = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1))   # sliver of it is left between
        _, ey, _ = _screen(cam, f, np.array([[0.0, 0.22, 0.0]]))   # the hair and the background above the ears,
        sl = (hm > 0) & (cv2.dilate(m, ke) > 0) & (cv2.dilate((hm == 0).astype(np.uint8), ke) > 0)   # the hair
        sl[max(0, int(ey[0]) - y0):] = False              # covers it (the head's outline there is hair)
        m = (m > 0) | sl
        m = m.astype(np.uint8) * 255
    o = max(1, int(round(sc * 0.008)))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * o + 1, 2 * o + 1)))
    return m, x0, y0, S, hz


# ---------------------------------------------------------------------------------------------- strands
def _down_paths(S):
    """(Long hair, flow 'down') strands falling from the parting down the sides: each in an upright plane across the
    head (front to back position held), from the parting out over the side and down; at the back of the head, from
    the crown straight down (upright planes along the head). The hanging hair's own strands continue them."""
    O, ins, psi = S.even, S.inside, S.psi
    part = S.cut.get('part')
    xp = part[0] if part else 0.0
    paths, kinds = [], []
    Zf = float(np.max(O[..., 2][ins]))
    fringe = float(_table(S.cut['edge'], np.array([0.0]))[0]) > 0.05   # a fringe over the forehead
    for zs in np.linspace(S.z0 - 0.05, Zf - (0.3 if fringe else 0.06), 9):   # the sides: planes front to back
        for side in (1.0, -1.0):
            pts = []
            for i in range(len(S.vs)):
                j = np.nonzero(ins[i] & (side * psi > 0) & (np.abs(psi) < 175))[0]
                if len(j) < 2:
                    continue
                z = O[i, j, 2]
                o = np.argsort(-z)                         # front to back along the row
                z, jj = z[o], j[o]
                if not (z[-1] <= zs <= z[0]):
                    continue
                k = int(np.searchsorted(-z, -zs))
                k = min(max(k, 1), len(z) - 1)
                a, b = jj[k - 1], jj[k]
                t = (z[k - 1] - zs) / max(z[k - 1] - z[k], 1e-9)
                P = O[i, a] + (O[i, b] - O[i, a]) * t
                if side * (P[0] - xp) < 0.005:               # starts at the parting, on its own side
                    continue
                pts.append(P)
            if len(pts) > 10:
                paths.append(np.array(pts))
                kinds.append('strand')
    for xs, half in [(x, 'back') for x in np.linspace(-0.3, 0.3, 9)] + \
            ([(x, 'front') for x in np.linspace(-0.28, 0.28, 10)] if fringe else []):
        pts = []                                             # the back: from the crown straight down; a fringe:
        for i in range(len(S.vs)):                           # from the crown forward and down over the forehead
            j = np.nonzero(ins[i] & ((np.abs(psi) > 100) if half == 'back' else (np.abs(psi) < 50)))[0]
            if len(j) < 2:
                continue
            x = O[i, j, 0]
            o = np.argsort(x)
            x, jj = x[o], j[o]
            if not (x[0] <= xs <= x[-1]):
                continue
            k = min(max(int(np.searchsorted(x, xs)), 1), len(x) - 1)
            a, b = jj[k - 1], jj[k]
            t = (xs - x[k - 1]) / max(x[k] - x[k - 1], 1e-9)
            pts.append(O[i, a] + (O[i, b] - O[i, a]) * t)
        if len(pts) > 10:
            paths.append(np.array(pts))
            kinds.append('strand')
    if part:
        top = [O[i, int(np.argmin(np.abs(O[i, :, 0] - xp) + 9 * ~ins[i] + 9 * (O[i, :, 2] < S.z0)))]
               for i in range(len(S.vs)) if ins[i].any()]
        top = [q for q in top if abs(q[0] - xp) < 0.02]
        if len(top) > 5:
            paths.append(np.array(top))
            kinds.append('part')
    return paths, kinds


def _strand_paths(S):
    """Strands on the outer surface as 3D paths, combed back ('back' flow): over the top, each strand in one upright
    plane across the head (front hairline, up over the crown, down the back); on the sides, rows from the temple's
    edge back round the head to the back. With a sweep (chat 3) the planes lean across the head as they go back,
    away from the parting on both sides, and the parting itself is a path of its own (kind 'part')."""
    if S.cut.get('flow') == 'down':
        return _down_paths(S)
    O, ins, psi = S.even, S.inside, S.psi
    cut = S.cut
    k0 = cut.get('sweep', 0.0)
    part = cut.get('part')
    xp = part[0] if part else None
    zref = float(np.max(O[..., 2]))
    paths, kinds = [], []
    front = np.abs(psi) < 90
    if cut.get('comb') == 'level':
        paths, kinds = _level_paths(S)
        xs_all = []
    elif k0:
        paths, kinds = _swept_paths(S, k0, xp, zref)
        xs_all = []
    else:
        xs_all = list(np.linspace(-0.27, 0.27, 9))
    for xs in xs_all:
        if part and abs(xs - xp) < 0.02:
            continue
        away = 1.0 if (not part or (xs - xp) * (k0 or 1) >= 0) else -0.6   # the far side of the parting sweeps over,
        kk = k0 * away                                                   # the near side falls the other way
        fr, bk = [], []
        for i in range(len(S.vs)):
            for half, acc in ((front, fr), (~front, bk)):
                j = np.nonzero(half & ins[i])[0]
                if len(j) < 2:
                    continue
                x = O[i, j, 0] - kk * (zref - O[i, j, 2])
                o = np.argsort(x)
                xx, jj = x[o], j[o]
                if not (xx[0] <= xs <= xx[-1]):
                    continue
                k = int(np.searchsorted(xx, xs))
                k = min(max(k, 1), len(xx) - 1)
                a, b = O[i, jj[k - 1]], O[i, jj[k]]
                w = (xs - xx[k - 1]) / max(xx[k] - xx[k - 1], 1e-9)
                if abs(psi[jj[k]] - psi[jj[k - 1]]) > 4 * STEP_PSI:   # not neighbours round the ring
                    continue
                q = a + (b - a) * w
                if part and (q[0] - xp) * (xs - xp) < 0:          # never across the parting
                    continue
                acc.append(q)
        if fr and bk:
            paths.append(np.array(fr[::-1] + bk))
            kinds.append('top')
        elif len(fr) > 4 and k0:
            paths.append(np.array(fr[::-1]))
            kinds.append('top')
    if part and cut.get('comb') == 'level':              # (chat 4) the parting as one smooth line: the level line of
        import contourpy                                  # the skull's own x (the even surface is pushed across: its x
        from scipy.ndimage import map_coordinates         # crossings kinked), from the hairline back to the crown
        A, Ac = _arc(S)
        m = ins & front[None, :] & (A < Ac[None, :] * 0.85)
        best = []
        for L in contourpy.contour_generator(z=np.ma.array(S.X, mask=~m)).lines(xp):
            if len(L) > len(best):
                best = L
        if len(best) > 6:
            P = np.stack([map_coordinates(O[..., c], [best[:, 1], best[:, 0]], order=1) for c in range(3)], -1)
            a = map_coordinates(A, [best[:, 1], best[:, 0]], order=1)
            k = np.ones(7) / 7                            # smoothed along its length (a kink at its crown end)
            P = np.stack([np.convolve(np.pad(P[:, c], 3, mode='edge'), k, 'valid') for c in range(3)], -1)
            paths.append(P if a[0] <= a[-1] else P[::-1])
            kinds.append('part')
        part = None
    if part:                                              # the parting: from the hairline back over the front of the top
        run = []
        for i in range(len(S.vs)):
            j = np.nonzero(front & ins[i])[0]
            if len(j) < 2:
                continue
            x = O[i, j, 0]
            o = np.argsort(x)
            xx, jj = x[o], j[o]
            if not (xx[0] <= xp <= xx[-1]):
                continue
            k = min(max(int(np.searchsorted(xx, xp)), 1), len(xx) - 1)
            if abs(psi[jj[k]] - psi[jj[k - 1]]) > 4 * STEP_PSI:
                continue
            a, b = O[i, jj[k - 1]], O[i, jj[k]]
            q = a + (b - a) * (xp - xx[k - 1]) / max(xx[k] - xx[k - 1], 1e-9)
            run.append(q)
        if len(run) > 4:
            run = np.array(run[::-1])                     # from the hairline back
            zr = run[:, 2]
            keep = zr >= zr.max() - 0.32                  # over the front of the top only
            paths.append(run[keep])
            kinds.append('part')
    for vrow in np.linspace(-0.12, 0.26, 6):              # the sides: combed back over the ears, sweeping down behind
        i = int(np.argmin(np.abs(S.vs - vrow)))
        for sgn in (-1, 1):
            j0 = np.nonzero(ins[i] & (np.sign(psi) == sgn) & (np.abs(psi) > 30))[0]
            if not len(j0):
                continue
            j0 = j0[np.argsort(np.abs(psi[j0]))]
            run = []
            for j in j0:
                drop = max(0.0, (abs(psi[j]) - 100) / 75) ** 2 * 0.25   # behind the ear the rows fall to the nape
                ii = min(len(S.vs) - 1, i + int(drop / STEP_V))
                if not ins[ii, j]:
                    break
                run.append(O[ii, j])
            if len(run) > 4:
                paths.append(np.array(run))
                kinds.append('side')
    return paths, kinds


def _arc(S):
    """How far each point of the even surface lies from the front hairline, along the head front to back (face
    heights): up the front from the hairline, then over the crown and down the back (a point behind the crown: the
    front's distance on the opposite side, plus its own from the crown)."""
    O, ins, psi = S.even, S.inside, S.psi
    seg = np.r_[np.zeros((1, O.shape[1])), np.linalg.norm(np.diff(O, axis=0), axis=-1)]
    D = np.cumsum(seg, axis=0)                              # from the crown row down each column
    last = np.array([np.nonzero(ins[:, j])[0].max() if ins[:, j].any() else 0 for j in range(O.shape[1])])
    De = D[last, np.arange(O.shape[1])]                     # the crown to the edge, each column
    front = np.abs(psi) <= 90
    opp = np.array([int(np.argmin(np.abs(((psi - (p - 180 * np.sign(p) if p else 180)) + 180) % 360 - 180)))
                    for p in psi])
    A = np.where(front[None, :], De[None, :] - D, De[opp][None, :] + D)
    return A, np.where(front, De, De[opp])


def _level_paths(S):
    """The top's strands as level lines (chat 4, note 20: the lines must follow the sweep): on the swept side each
    strand keeps X - k A the same (A: how far from the front hairline), so it starts at the hairline or the parting
    and runs up, back and across to the sweep's side, flattening to straight back over the crown; beyond the parting
    the lines run the other way, falling away towards the ear. Traced on the grid (contourpy), never row by row."""
    import contourpy
    from scipy.ndimage import map_coordinates
    cut = S.cut
    O, ins = S.even, S.inside
    k0 = cut.get('sweep', 0.0)
    sg = 1.0 if k0 >= 0 else -1.0                           # in the person's own sides (mirrored: turned over)
    xp = cut['part'][0] * sg if 'part' in cut else -9.0
    A, Ac = _arc(S)
    a0 = 0.32
    As = a0 * np.tanh(A / a0)                               # the sweep across is strongest at the front
    Xp = O[..., 0] * sg
    on = S.on_top if S.on_top is not None else np.ones(A.shape)
    near = A < Ac[None, :] + 0.1                            # stop just past the crown (down the back: a seam)
    paths = []
    for G, m, step in ((Xp - abs(k0) * As, ins & (Xp > xp + 0.02) & (on > 0.3) & near, 0.042),
                       (Xp + 0.5 * abs(k0) * As, ins & (Xp < xp - 0.02) & (on > 0.15) & near, 0.05)):
        if m.sum() < 20:
            continue
        gen = contourpy.contour_generator(z=np.ma.array(G, mask=~m))
        lo, hi = float(G[m].min()), float(G[m].max())
        for lev in np.arange(lo + step * 0.5, hi, step):
            for L in gen.lines(lev):
                if len(L) < 6:
                    continue
                P = np.stack([map_coordinates(O[..., c], [L[:, 1], L[:, 0]], order=1) for c in range(3)], -1)
                a = map_coordinates(A, [L[:, 1], L[:, 0]], order=1)
                if a[0] > a[-1]:
                    P = P[::-1]                             # from the front back
                paths.append(P)
    return paths, ['top'] * len(paths)


def _swept_paths(S, k0, xp, zref):
    """The top's strands with a sweep: each in an upright plane turned across the head (X + k (Z - zref) = xs: it
    leans to the sweep's side as it goes back), from the front hairline over the crown and down the back. Each
    row's two crossings of the plane are found round the ring (never by sorting: a turned plane meets a ring's
    side twice) and told front from back along the plane, so a strand never jumps (chat 3: zig-zags)."""
    O, ins = S.even, S.inside
    zc = float(S.z0)
    paths, kinds = [], []
    for xs in np.linspace(-0.3, 0.3, 13):
        if xp is not None and abs(xs - xp) < 0.025:
            continue
        away = 1.0 if (xp is None or (xs - xp) * k0 >= 0) else -0.6   # the far side of the parting sweeps over,
        kk = k0 * away                                               # the near side falls the other way
        nrm = math.hypot(1.0, kk)
        fr, bk = [], []
        for i in range(len(S.vs)):
            R = O[i]
            g = R[:, 0] + kk * (R[:, 2] - zref) - xs
            ok = ins[i]
            j = np.arange(len(g))
            j2 = (j + 1) % len(g)
            hit = ok & ok[j2] & (np.sign(g) != np.sign(g[j2]))
            for a in np.nonzero(hit)[0]:
                b = j2[a]
                w = g[a] / (g[a] - g[b])
                q = R[a] + (R[b] - R[a]) * w
                if xp is not None and (q[0] - xp) * (xs - xp) < 0:   # never across the parting
                    continue
                along = (-kk * q[0] + (q[2] - zc)) / nrm
                if along < -0.12:                             # just past the crown: down the back they stood as a
                    continue                                  # seam (two lines from the side, chat 3); the side
                (fr if along >= 0 else bk).append(q)          # rows comb the back
        if len(fr) > 4 and len(bk) > 4:
            paths.append(np.array(fr[::-1] + bk))
        elif len(fr) > 4:
            paths.append(np.array(fr[::-1]))
        else:
            continue
        kinds.append('top')
    return paths, kinds


def _loose_paths(S):
    """Loose ends (chat 3): short strands springing out of the top and sides, as 3D curves from a root on the outer
    surface, out along the surface's way out and back with the comb; fixed on the head, so they turn with it."""
    lo = S.cut.get('loose')
    if not lo:
        return []
    n, length, seed = lo[:3]
    vmax = lo[3] if len(lo) > 3 else 0.12               # (chat 4: only on the top; low on the sides they flicked out)
    r = np.random.default_rng(seed + 2)
    I, J = np.nonzero(S.inside & (S.t > 0.03))
    if not len(I):
        return []
    sg = -1.0 if S.cut.get('mirrored') else 1.0
    out = []
    for _ in range(n):
        # the roots are the person's own: picked by angle and row, never by the grid's order (mirrored, the same)
        p0, v0 = r.uniform(-150, 150), r.uniform(-0.45, vmax)
        j = int(np.argmin(np.abs(S.psi - sg * p0)))
        col = I[J == j]
        if not len(col):
            continue
        i = int(col[np.argmin(np.abs(S.vs[col] - v0))])
        root = S.outer[i, j]
        nrm = S.outer[i, j] - S.skull[i, j]
        nrm = nrm / max(np.linalg.norm(nrm), 1e-9)
        back = np.array([0.0, -0.3, -1.0]) * (1 if abs(S.psi[j]) < 90 else -1)
        back = back - nrm * (back @ nrm)
        back = back / max(np.linalg.norm(back), 1e-9)
        L = length * r.uniform(0.6, 1.2)
        tt = np.linspace(0, 1, 9)[:, None]
        out.append((root - nrm * 0.01 + nrm * L * 0.55 * tt + back * L * tt ** 1.6, nrm))
    return out


def _strands(img, base, f, S, hz, fill, x0, y0, hc):
    from PIL import Image, ImageDraw
    cam = base.cam
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    dark = tuple(int(c * 0.74) for c in hc) + (255,)
    light = tuple(min(255, int(c + (255 - c) * 0.55)) for c in hc) + (255,)
    braid = tuple(min(255, int(c + (255 - c) * 0.3)) for c in hc) + (255,) if sum(hc) < 240 else dark
    tol = 0.03
    # Yelena (22 Dec): where the lines run together (a parting's fan at the temple, seen turned) they piled up into a
    # grey smudge. A line stops where it comes within a few dots of one already drawn.
    gap = max(3, int(round(4.5 * base.w(1.3))))
    taken = np.zeros((hz.shape[0] // gap + 2, hz.shape[1] // gap + 2), bool)
    paths, kinds = _strand_paths(S)
    if (S.cut.get('bun') or {}).get('rows'):             # (Coplifting) braided: the braid rows are the strands
        paths, kinds = [], []
    paths, kinds = list(paths) + list(S.extra_paths), list(kinds) + list(S.extra_kinds)
    for n, (P, kind) in enumerate(zip(paths, kinds)):
        sx, sy, Z = _screen(cam, f, P)
        seg, run = [], []
        for a, b, z in zip(sx, sy, Z):
            ix, iy = int(round(a - x0)), int(round(b - y0))
            ok = 0 <= iy < hz.shape[0] and 0 <= ix < hz.shape[1] and z >= hz[iy, ix] - (tol if kind != 'part' else 0.07)
            if ok:
                run.append((float(a), float(b)))
            elif len(run) > 1:
                seg.append(run)
                run = []
            else:
                run = []
        if len(run) > 1:
            seg.append(run)
        for run in seg:
            if kind in ('tie', 'braid'):                  # (Coplifting) the band round the tie: dark and thick;
                if len(run) < 3:                          # a braid: its zigzag kept (every point), a light line
                    continue
                if kind == 'tie':
                    d.line(run, fill=tuple(int(c * 0.35) for c in hc) + (255,), width=base.w(3.2))
                else:
                    d.line(run, fill=braid, width=base.w(1.3))
                continue
            if len(run) < 10:
                continue
            if kind != 'part':
                q = np.array(run)[::3]                    # a line that doubles back on itself is a scribble (the
                st = np.diff(q, axis=0)                   # smudge itself): it ends at its first turn back
                back = np.nonzero((st[1:] * st[:-1]).sum(1) < 0)[0]
                if len(back):
                    run = run[:3 * int(back[0]) + 1]
                    if len(run) < 10:
                        continue
                cells = [(int(b - y0) // gap, int(a - x0) // gap) for a, b in run]
                free = [not taken[c] for c in cells]
                best, i0 = (0, 0), None                   # its longest clear stretch
                for i, ok in enumerate(free + [False]):
                    if ok and i0 is None:
                        i0 = i
                    elif not ok and i0 is not None:
                        best, i0 = max(best, (i - i0, i0)), None
                run = run[best[1]:best[1] + best[0]]
                if len(run) < 10:
                    continue
                for c in cells[best[1]:best[1] + best[0]]:
                    taken[c] = True
            run = run[::3] + run[-1:]
            if kind == 'part' and S.cut.get('flow') == 'down':   # (long hair, 19 Dec) a parting the hair falls
                d.line(run, fill=tuple(min(255, int(c + (255 - c) * 0.4)) for c in hc) + (255,),   # away from on both
                       width=base.w(S.cut.get('part_w', 1.1)))   # sides: a thin light line, the scalp showing
                continue
            if kind == 'part':                            # (chat 4) the parting reads as a gap: a dark line,
                wide = S.cut.get('part_w', 1.6)               # wider where it opens at the hairline
                d.line(run, fill=tuple(int(c * 0.5) for c in hc) + (255,), width=base.w(wide))
                if wide > 1.6:
                    n2 = max(2, len(run) // 3)
                    d.line(run[:n2], fill=tuple(int(c * 0.42) for c in hc) + (255,), width=base.w(wide * 1.5))
                continue
            d.line(run, fill=light if n % 3 == 1 else dark, width=base.w(1.3))
    keep = cv2.erode(np.asarray(fill), np.ones((9, 9), np.uint8))
    a = np.asarray(layer)[:, :, 3].astype(np.uint16) * keep // 255
    layer.putalpha(Image.fromarray(a.astype(np.uint8)))
    img.alpha_composite(layer)


# ---------------------------------------------------------------------------------------------- draw
def draw(img, p, f, cut, hc, head_poly, lw=2.4, strands=True):
    """The solid haircut on the head (drawn after the face and ears): one filled shape inked round once, strands
    inside it. cut: a CUTS name or a cut dict."""
    from PIL import Image, ImageDraw
    cut = CUTS[cut] if isinstance(cut, str) else cut
    base = p.pen if hasattr(p, 'pen') else p
    got = seen_mask(img.size, base.cam, f, cut, head_poly)
    if got is None:
        return None
    m, x0, y0, S, hz = got
    m = _flicks(m.copy(), x0, y0, base.cam, f, S)
    loops = _outline_of(m, x0, y0, smooth=cut.get('smooth', 90))
    if not loops:
        return None
    fill = Image.new('L', img.size, 0)
    dr = ImageDraw.Draw(fill)
    for q in loops:
        dr.polygon(q, fill=255)
    img.paste(Image.new('RGBA', img.size, tuple(hc) + (255,)), (0, 0), fill)
    if cut.get('tones'):
        _tones(img, base, f, S, x0, y0, fill, tuple(hc), cut['tones'])
    if cut.get('roots'):
        _roots(img, base, f, S, fill, tuple(hc), cut['roots'])
    if cut.get('temples'):
        _temples(img, base, f, S, fill, tuple(hc), cut['temples'])
    if getattr(S, 'curtain_pts', None) is not None:
        _inner_shade(img, base, f, S, hz, x0, y0, fill, tuple(hc))
    if strands:
        _strands(img, base, f, S, hz, fill, x0, y0, tuple(hc))
    if cut.get('curls'):
        _curls(img, base, f, S, hz, x0, y0, fill, tuple(hc), cut['curls'])
    dd = ImageDraw.Draw(img)
    if cut.get('grown'):                                  # (19 Dec, Sam: "looks sort of like they are wearing a wig")
        _grown_line(img, base, f, S, hz, x0, y0, loops, fill, tuple(hc), head_poly, lw)
        return np.asarray(fill) > 0
    for q in loops:
        dd.line(q + q[:1], fill=INK, width=base.w(lw), joint='curve')
    return np.asarray(fill) > 0


# ---------------------------------------------------------------------------------------------- hair that grows
# (19 Dec; Sam: "some aspect of it makes the head and hair feel disconnected", like a wig; his Y to fix it in the
# tool, new films only). Three causes, each fixed here for a cut that sets `grown`:
#  1 the hairline (where hair grows out of the skin: the forehead and temples) was inked as heavily as the head's
#    outer edge, which says "one object ends here": now only a thin line in the hair's own dark, the heavy ink kept
#    for the outside edge and for hair lying in front of the face;
#  2 the hair stood its full thickness right to its edge (a raised rim): a grown cut thins over a longer ramp;
#  3 nothing joined them: a soft shadow of the hair falls on the skin just under the hairline.
#   grown  dict(angle, skip, ramp)  the hairline is the edge for |angle| < angle (degrees round the head), except a
#          fringe's cut ends over the forehead (|angle| < skip: inked, it ends in the air)
def _grown_points(S, cam, f, hz, x0, y0):
    """The hairline on screen: the shell's edge where it meets the skin, only where it is seen."""
    g = S.cut['grown']
    ap = np.abs(S.psi)
    cols = np.nonzero((ap < g.get('angle', 70)) & (ap >= g.get('skip', 0)))[0]
    P = []
    for j in cols:
        i = np.nonzero(S.inside[:, j])[0]
        if len(i) and S.vs[i[-1]] < g.get('below', 0.32):   # down to the temples; lower, hair lies over the cheek
            P.append(S.skull[i[-1], j])
    if not P:
        return np.zeros((0, 2))
    P = np.array(P)
    sx, sy, Z = _screen(cam, f, P)
    ix, iy = np.round(sx - x0).astype(int), np.round(sy - y0).astype(int)
    ok = (ix >= 0) & (ix < hz.shape[1]) & (iy >= 0) & (iy < hz.shape[0])
    ok[ok] = Z[ok] >= hz[iy[ok], ix[ok]] - 0.06
    return np.c_[sx[ok], sy[ok]]


def _grown_line(img, base, f, S, hz, x0, y0, loops, fill, hc, head_poly, lw):
    from PIL import Image, ImageDraw, ImageFilter
    cam = base.cam
    G = _grown_points(S, cam, f, hz, x0, y0)
    a_, b_ = _screen(cam, f, np.array([[0.0, 0.0, 0.0], [0.0, 1.0, 0.0]]))[:2]
    sc = float(np.hypot(a_[1] - a_[0], b_[1] - b_[0]))   # pixels a face height (down the head: any turn)
    near = max(3.0, sc * 0.03)
    W, Hh = img.size
    gm = np.zeros((Hh, W), np.uint8)
    for x, y in G:
        cv2.circle(gm, (int(round(x)), int(round(y))), int(near), 255, -1)
    runs = []                                             # each loop split into runs: hairline or edge
    for q in loops:
        a = np.array(q + q[:1])
        xi, yi = np.clip(np.round(a[:, 0]).astype(int), 0, W - 1), np.clip(np.round(a[:, 1]).astype(int), 0, Hh - 1)
        k = gm[yi, xi] > 0
        k = cv2.morphologyEx(k.astype(np.uint8)[:, None], cv2.MORPH_OPEN, np.ones((9, 1), np.uint8))[:, 0] > 0
        s0 = 0
        for i in range(1, len(a) + 1):
            if i == len(a) or k[i] != k[s0]:
                runs.append((bool(k[s0]), [tuple(t) for t in a[max(0, s0 - 1):i]]))
                s0 = i
    hm = Image.new('L', img.size, 0)                      # the head, for the shadow on the skin
    ImageDraw.Draw(hm).polygon([cam.P(*pt) for pt in head_poly], fill=255)
    sh = Image.new('L', img.size, 0)                      # 3 the shadow: the hairline drawn thick, a little lower
    ds = ImageDraw.Draw(sh)
    off = sc * 0.025
    for grown, r in runs:
        if grown and len(r) > 1:
            ds.line([(x, y + off) for x, y in r], fill=255, width=max(2, int(sc * 0.05)), joint='curve')
    sh = sh.filter(ImageFilter.GaussianBlur(max(1.0, sc * 0.015)))
    a = (np.asarray(sh).astype(np.float32) / 255 * 0.55 * (np.asarray(hm) > 0) * (np.asarray(fill) == 0))
    if a.max() > 0:
        rgb = np.asarray(img).astype(np.float32)
        k = 1 - 0.16 * a[..., None]
        rgb[..., :3] *= k
        img.paste(Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)))
    dd = ImageDraw.Draw(img)
    thin = tuple(int(c * 0.55) for c in hc)
    for grown, r in runs:                                 # 1 the hairline thin, in the hair's own dark
        if grown and len(r) > 1:
            dd.line(r, fill=thin, width=max(1, base.w(lw * 0.4)), joint='curve')
    for grown, r in runs:
        if not grown and len(r) > 1:
            dd.line(r, fill=INK, width=base.w(lw), joint='curve')


def _inner_shade(img, base, f, S, hz, x0, y0, fill, hc):
    """(Long hair) where we see the INSIDE of the hanging hair (behind the neck from the front, under the far side
    from three-quarter), a flat darker area: the hair's own shadow, so the neck stands in front of it."""
    from PIL import Image
    P, O = S.curtain_pts, S.curtain_out
    if getattr(f, 'tipped', False):
        facing = f.dir3(O[:, 0], np.zeros(len(O)), O[:, 1])[2]
    else:
        facing = f.view(O[:, 0], O[:, 1])[1]
    P = P[facing < -0.15]
    if not len(P):
        return
    box = (x0, y0, hz.shape[1], hz.shape[0])
    iz, sc = _splat(base.cam, f, P[:, 0], P[:, 2], P[:, 1], box)
    iz = _grow(iz, max(2, int(round(abs(sc) * 0.012))))
    m = (np.isfinite(iz) & (iz >= hz - 0.02)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    m = cv2.GaussianBlur(m, (0, 0), 1.2)
    full = np.zeros((img.size[1], img.size[0]), np.uint8)
    full[y0:y0 + m.shape[0], x0:x0 + m.shape[1]] = m
    full = (full.astype(np.uint16) * (np.asarray(fill) > 0)).astype(np.uint8)
    img.paste(Image.new("RGBA", img.size, tuple(int(c * 0.74) for c in hc) + (255,)), (0, 0), Image.fromarray(full))


def _curls(img, base, f, S, hz, x0, y0, fill, hc, curls):
    """Likeness chat 4 (Nightcrawler's curly hair, Beast's fur): `curls` (n, size): about n small open curls on the side
    we see, darker than the hair (size in face heights), each a three-quarter ring. Each has its own place on the head,
    so it turns with it (22 Dec: scattered over the picture afresh for every drawing, they flickered as soon as the
    head moved at all)."""
    from PIL import ImageDraw
    import random
    a = np.asarray(fill) > 0
    if a.sum() < 50:
        return
    n, size = curls
    ys = np.nonzero(a.any(1))[0]
    r = max(3, int(size * (ys[-1] - ys[0])))
    rng = random.Random(4127)
    dd = ImageDraw.Draw(img)
    col = tuple(int(c * 0.72) for c in hc)
    lit = tuple(min(255, int(c * 1.12 + 18)) for c in hc)
    for _ in range(int(n * 3.2)):
        p0, h, s0 = rng.uniform(-180, 180), rng.random(), rng.uniform(0, 360)
        j = int(np.argmin(np.abs(S.psi - p0)))
        rows = np.nonzero(S.inside[:, j])[0]
        if len(rows) < 3:
            continue
        P = S.outer[rows[int(h * (len(rows) - 1))], j]
        gx, gy, z = (float(q[0]) for q in _screen(base.cam, f, P[None, :]))
        ix, iy = int(round(gx - x0)), int(round(gy - y0))
        if not (0 <= iy < hz.shape[0] and 0 <= ix < hz.shape[1]) or z < hz[iy, ix] - 0.03:
            continue                                       # on the far side
        x, y = int(round(gx)), int(round(gy))
        if x < r or y < r or not a[y - r:y + r + 1, x - r:x + r + 1].all() or a[y - r:y + r + 1, x - r:x + r + 1].size < (2 * r + 1) ** 2:
            continue                                       # whole inside the hair only
        dd.arc((x - r, y - r, x + r, y + r), s0, s0 + 260, fill=col, width=max(1, base.w(1.6)))
        dd.arc((x - r + 2, y - r + 2, x + r - 2, y + r - 2), s0 + 20, s0 + 160, fill=lit, width=1)


def _tones(img, base, f, S, x0, y0, fill, hc, tones):
    """Flat light and dark areas on the hair (chat 4, what cartoonists do: hair as a few big masses shaded in flat
    areas, not many lines): each pixel takes the facing of the nearest point of the hair's outer surface; where it
    faces away from a light above and in front, a darker flat area (under the wave's roll, the sides below it);
    where it faces the light squarely, a lighter one (the top of the wave). Two hard-edged tones, smoothed."""
    from PIL import Image
    dark_k, light_k, lo, hi = tones
    L = np.array([0.25, -0.75, 0.6])                       # (x across, v down, z to the face): above, in front
    L = L / np.linalg.norm(L)
    sg = -1.0 if S.cut.get('mirrored') else 1.0
    P = S.outer[S.inside]
    # the outer surface's own facing: its slope across the grid (the skull's way, tipped by the hair's thickness)
    Ou = S.even                                            # (the smooth surface: the lumps made stains)
    du = np.gradient(Ou, axis=1)
    dv = np.gradient(Ou, axis=0)
    nm = np.cross(dv, du)
    nm /= np.maximum(np.linalg.norm(nm, axis=-1, keepdims=True), 1e-9)
    flip = (nm * S.n).sum(-1) < 0
    nm[flip] *= -1
    nm = np.where(np.isfinite(nm), nm, S.n)
    nn = nm[S.inside]
    Lw = L.copy()
    Lw[0] *= sg                                            # the light keeps its side when the cut is mirrored
    if getattr(f, 'tipped', False):                                # a tipped head: the light stays above, in the world
        Lw = np.array(_light_in_head(f, Lw))
    sh = nn @ Lw
    box = (x0, y0, img.size[0] - x0, img.size[1] - y0)
    cam = base.cam
    gx, gy, Z = _screen(cam, f, P)
    W, H = img.size
    ix, iy = np.round(gx).astype(int), np.round(gy).astype(int)
    ok = (ix >= 0) & (ix < W) & (iy >= 0) & (iy < H)
    order = np.argsort(Z[ok])                              # the nearest written last: it wins
    shade = np.full((H, W), np.nan, np.float32)
    shade[iy[ok][order], ix[ok][order]] = sh[ok][order]
    _, sc = _box(img.size, cam, f)
    r = max(2, int(round(sc * 0.012)))
    known = np.isfinite(shade)
    filled = np.where(known, shade, 0).astype(np.float32)
    wgt = cv2.GaussianBlur(known.astype(np.float32), (0, 0), 3 * r)
    filled = cv2.GaussianBlur(filled, (0, 0), 3 * r) / np.maximum(wgt, 1e-3)   # a smooth facing: big areas only
    inside = np.asarray(fill) > 0
    big = 0.04 * inside.sum()
    for mask, k in (((filled < lo) & inside, dark_k), ((filled > hi) & inside, light_k)):
        m = cv2.morphologyEx(mask.astype(np.uint8) * 255, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (4 * r + 1, 4 * r + 1)))
        n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
        m = np.isin(lab, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] >= big]).astype(np.uint8) * 255
        n, lab, st, _ = cv2.connectedComponentsWithStats(255 - m, 4)   # small holes filled (a pale blob in the
        m = np.where(np.isin(lab, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] < big]), 255, m).astype(np.uint8)
        m = (cv2.GaussianBlur(m, (0, 0), r) > 127).astype(np.uint8) * 255
        col = tuple(int(min(255, c * k)) for c in hc) + (255,)
        img.paste(Image.new('RGBA', img.size, col), (0, 0), Image.fromarray(m))


def _roots(img, base, f, S, fill, hc, roots):
    """Darker roots (Dumbsday, Yelena's bleached hair): `roots` (colour, depth, part_w): one flat darker area where the
    hair leaves the skull, over the crown down to `depth` (face heights from the top) and along the side parting
    (its half width part_w), its lower edge uneven (it grows out); read off the solid, so it turns with the head."""
    col, depth, pw = roots
    sg = -1.0 if S.cut.get('mirrored') else 1.0
    q = 1 - np.clip((S.V - S.v_top) / max(depth, 1e-6), 0, 1) if depth else np.zeros_like(S.V)   # depth 0: the parting only
    q = q * (1 + 0.6 * _lumps(sg * np.broadcast_to(S.psi[None, :], S.V.shape), S.V, 5, sdeg=14.0, sv=0.05))
    if 'part' in S.cut and pw:
        xp = S.cut['part'][0]
        q = np.maximum(q, np.exp(-((S.X - xp) / pw) ** 2) * np.clip(S.w * 3.0, 0, 1))
    _patch(img, base, f, S, fill, col, q)


def _temples(img, base, f, S, fill, hc, temples):
    """The sides over and in front of the ears in their own tone (`temples`: colour or a share toward grey, the height
    it starts at): Reed's grey temples, Thor's clipped sides. Its top edge uneven; read off the solid, so it turns."""
    col, v0 = temples
    if not isinstance(col, (tuple, list)):
        col = [c + (168 - c) * col for c in hc]
    ap = np.abs(np.broadcast_to(S.psi[None, :], S.V.shape))
    v0 = v0 + 0.03 * _lumps(np.broadcast_to(S.psi[None, :], S.V.shape), S.V, 9, sdeg=5.0, sv=0.08)
    q = np.clip(0.5 + (S.V - v0) / 0.04, 0, 1) * np.clip(0.5 + (ap - 54) / 6, 0, 1) * np.clip(0.5 + (122 - ap) / 10, 0, 1)
    _patch(img, base, f, S, fill, [int(c) for c in col], q)


def _patch(img, base, f, S, fill, col, q):
    """One flat area of the hair in its own colour where q (over the shell's grid) is above a half."""
    from PIL import Image
    P = S.outer[S.inside]
    val = q[S.inside]
    gx, gy, Z = _screen(base.cam, f, P)
    W, H = img.size
    ix, iy = np.round(gx).astype(int), np.round(gy).astype(int)
    ok = (ix >= 0) & (ix < W) & (iy >= 0) & (iy < H)
    c = max(4, int(_box(img.size, base.cam, f)[1] * 0.06))   # only the side we see: the back of the head showed through
    near = np.full((H // c + 1, W // c + 1), -1e9)            # between the front's points and tore the patch
    np.maximum.at(near, (iy[ok] // c, ix[ok] // c), Z[ok])
    ok[ok] = Z[ok] > near[iy[ok] // c, ix[ok] // c] - 0.2
    order = np.argsort(Z[ok])
    vmap = np.full((H, W), np.nan, np.float32)
    vmap[iy[ok][order], ix[ok][order]] = val[ok][order]
    _, sc = _box(img.size, base.cam, f)
    r = max(2, int(round(sc * 0.008)))
    known = np.isfinite(vmap)
    wgt = cv2.GaussianBlur(known.astype(np.float32), (0, 0), 3 * r)
    sm = cv2.GaussianBlur(np.where(known, vmap, 0).astype(np.float32), (0, 0), 3 * r) / np.maximum(wgt, 1e-3)
    inside = np.asarray(fill) > 0
    m = ((sm > 0.5) & inside & (wgt > 0.05)).astype(np.uint8) * 255
    m = (cv2.GaussianBlur(m, (0, 0), r) > 127).astype(np.uint8) * 255
    img.paste(Image.new('RGBA', img.size, tuple(col) + (255,)), (0, 0), Image.fromarray(m))


def _light_in_head(f, Lw):
    """The light (given in the untipped head's frame) as the tipped head's own frame sees it."""
    X, Y, Z = f.view(Lw[0], Lw[2])[0], Lw[1], f.view(Lw[0], Lw[2])[1]
    return f.to_head(X, Y, Z)


def _flicks(m, x0, y0, cam, f, S):
    """The loose ends added to the hair's seen shape before its one outline is found (chat 3: drawn as ink strokes
    they read as thorns): each a thin pointed flick of hair along its 3D curve, for a strand whose root faces us or
    stands on the rim (a root on the far side of the head is hidden). In box pixels, in place."""
    paths = _loose_paths(S)
    if not paths:
        return m
    _, sc = _box((10 ** 6, 10 ** 6), cam, f)
    w0 = max(1.5, sc * 0.016)
    for P, nrm in paths:
        if (f.dir3(nrm[0], nrm[1], nrm[2])[2] if getattr(f, 'tipped', False) else f.view(nrm[0], nrm[2])[1]) < -0.2:
            continue
        sx, sy, _ = _screen(cam, f, P)
        q = np.c_[sx - x0, sy - y0]
        d = np.gradient(q, axis=0)
        d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
        nn = np.c_[-d[:, 1], d[:, 0]]
        t = np.linspace(0, 1, len(q))[:, None]
        half = w0 * (1 - t) ** 1.3
        poly = np.concatenate([q + nn * half, (q - nn * half)[::-1]])
        cv2.fillPoly(m, [np.round(poly).astype(np.int32)], 255)
    return m


# ---------------------------------------------------------------------------------------------- the check
CHECK_YAWS = (0, 45, 90, 135, 180)
DEBUG = False


def _hair_px(a, hc, tones=(0.85, 0.63)):
    out = (np.abs(a - hc).sum(2) < 24) | (np.abs(a - (hc * 0.74).astype(int)).sum(2) < 24)   # (the light strands
    for k in tones:                                       # are left out: near white, they read as the paper; closed
        out |= np.abs(a - (np.asarray(hc) * k).astype(int)).sum(2) < 24   # over) and the flat dark areas (chat 4)
    return out                                            # with their strands (0.74 of the dark area: 0.63)


def measure(sp, yaws=CHECK_YAWS):
    """Each view's hair read off the drawn pixels: {yaw: dict(top, low, ink, bits)} in face heights from the hair's
    top: its top over the eyes (the glasses' line), its lowest row, ink inside it, separate pieces of hair."""
    import bob3d
    if np.abs(np.array(sp['hair_c']) - np.array(INK)).sum() < 200:   # (Commons chat 6) dark hair's own shading read
        sp = dict(sp, hair_c=(170, 130, 90))              # as ink (Mahmood: 600,000 px): the shape is what is checked,
    hc = np.array(sp['hair_c'])                           # so dark hair is drawn here in a light stand-in colour
    out = {}
    bare = {}
    if sp.get('kit_house', {}).get('glasses'):            # the same views drawn without the glasses
        sq = dict(sp)
        sq['kit_house'] = {k: v for k, v in sp['kit_house'].items() if k != 'glasses'}
        bare = {y: b.astype(int) for y, b in bob3d._tiles(sq, yaws)}
    for yaw, a in bob3d._tiles(sp, yaws):   # (the drawing harness only: the person at each turn, big)
        hair = _hair_px(a, hc)
        ink = np.abs(a - np.array(INK)).sum(2) < 60
        hc_ = cv2.morphologyEx(hair.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
        n, lab, st, _ = cv2.connectedComponentsWithStats(hc_, 8)
        if n < 2:
            out[yaw] = None
            continue
        areas = st[1:, cv2.CC_STAT_AREA]
        big = 1 + int(np.argmax(areas))
        bits = int((areas > 0.04 * areas.max()).sum())
        hm = (lab == big).astype(np.uint8) * 255
        cs, _ = cv2.findContours(hm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        solid = np.zeros_like(hm)
        cv2.drawContours(solid, cs, -1, 255, -1)
        ys, xs = np.nonzero(solid)
        sk = np.abs(a - np.array(sp['skin'])).sum(2) < 24
        holes = ((solid > 0) & ~(hm > 0)).astype(np.uint8)  # (long hair, 19 Dec) hair all round the face: the face
        nh, lh, sth, _ = cv2.connectedComponentsWithStats(holes, 8)   # is a hole in it, not hair: its eyes and mouth
        for q in range(1, nh):                              # were counted as lines inside the hair. A seam (a
            if sth[q, cv2.CC_STAT_AREA] > 300 or sk[lh == q].mean() > 0.3:   # thin line) is closed over above; a
                solid[lh == q] = 0                          # wide gap left is not hair (the face, a pocket of skin)
        sy = np.nonzero(sk.any(1))[0]
        unit = (sy.max() - ys.min()) / 1.5                # crown of hair to the chin's bottom ~ 1.5 face heights
        inner = cv2.erode(solid, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0
        if yaw in bare:                                     # (chat 5) glasses lie OVER the hair: their arms run
            g = (np.abs(a - bare[yaw]).sum(2) > 30).astype(np.uint8)   # back into it at the temples (his photos);
            inner &= ~(cv2.dilate(g, np.ones((5, 5), np.uint8)) > 0)   # a line only there with them is no seam
        out[yaw] = dict(top=float(ys.min()), low=(ys.max() - ys.min()) / unit, ink=int((inner & ink).sum()),
                        bits=bits, width=(xs.max() - xs.min()) / unit, unit=unit)
        if DEBUG:
            print(yaw, out[yaw])
    return out


def faults(sp, yaws=CHECK_YAWS):
    """Rule 97's check: one haircut seen from every side. Faults: ink lines inside the hair (pieces meeting); the hair
    in more than one piece; the hair's top higher or lower than the front's (the same crown from every side, the
    head's own top: read against the chin); the hair as wide as a shelf (wider than 1.25 face heights from any side).
    [] = fine."""
    got = measure(sp, yaws)
    out = []
    f0 = got.get(0)
    for yaw, g in got.items():
        if g is None:
            out.append(f'{yaw} degrees: no hair found')
            continue
        if g['ink'] > 30:
            out.append(f"{yaw} degrees: lines inside the hair ({g['ink']} px of ink): one shape has one outline")
        bald = 'bare' in (_cut_of(sp) or {})              # a bald pate's band: its two sides from the front
        if g['bits'] > (2 if bald else 1):
            out.append(f"{yaw} degrees: the hair in {g['bits']} pieces")
        if g['width'] > 1.25:
            out.append(f"{yaw} degrees: the hair {g['width']:.2f} face heights wide (a shelf)")
        if f0 and yaw != 0 and abs(g['top'] - f0['top']) > 0.04 * f0['unit']:
            out.append(f"{yaw} degrees: the hair's top {(f0['top'] - g['top']) / f0['unit']:+.2f} face heights from "
                       f"the front's")
    return out


def _cut_of(sp):
    """The person's solid cut (a dict), or None."""
    c = (sp.get('kit_house') or {}).get('cut') or sp.get('hair_cut')
    return CUTS.get(c) if isinstance(c, str) else c


def covers_ears(cut, below=0.5):
    """(Dumbsday likeness chat 6, Yelena's turned heads drew her ears on top of her hair) True when the solid cut
    comes down over the ears on both sides (its edge at the ears lower than `below`, face heights): the turned head
    then draws no ears, as for long hair."""
    c = CUTS.get(cut) if isinstance(cut, str) else cut
    if not c:
        return False
    return all(float(_table(c['edge'], np.array([p], float))[0]) +
               (float(_signed(c['edge_side'], np.array([p], float))[0]) if 'edge_side' in c else 0.0) >= below
               for p in (-90.0, 90.0))


def flat_hair(film, people_=None):
    """Rule 97's guard (Sam, 3 Dec, on Jensen's cast v1: "you are clearly using the wrong tool for the hair"): the
    people in a film after rule 97 whose hair is still drawn with flat pieces per view (no solid cut). Bald heads
    have nothing to cut; a people-kit bob drawn solid (bob3d) counts. [] = every haircut is one solid shape."""
    import people as PE
    out = []
    for who, sp in (people_ or PE.install(dict(PE.load(film)))).items():
        kh, fc = sp.get('kit_house'), sp.get('kit_face') or {}
        if kh:
            if kh.get('hair') != 'bald' and not kh.get('cut'):
                out.append(f"{who}: hair '{kh.get('hair')}' drawn as flat pieces per view (give it a solid cut)")
        elif fc.get('hair') not in (None, 'bald', 'none') and not (fc.get('hair') == 'bob' and not fc.get('hair_flat')) \
                and not fc.get('cut'):
            out.append(f"{who}: hair '{fc.get('hair')}' drawn as flat pieces per view (give it a solid cut)")
    return out


# ---------------------------------------------------------------------------------------------- sheet
def sheet(out, film='huang', who='huang', yaws=CHECK_YAWS):
    """For Sam: the head close up at each turn and the full figure at the same turns (bob3d's sheet). The close-ups'
    tiles get paper added above them first: a tall haircut's crop ran past the tile's top (black bars, chat 2)."""
    import bob3d
    tiles = bob3d._tiles

    def padded(sp, yaws=CHECK_YAWS, k=2.2):
        return [(y, np.concatenate([np.full((400,) + a.shape[1:], (232, 228, 222), a.dtype), a])) for y, a in
                tiles(sp, yaws, k)]
    bob3d._tiles = padded
    try:
        return bob3d.sheet(out, film, who, yaws)
    finally:
        bob3d._tiles = tiles


# ---------------------------------------------------------------------------------------------- Dumbsday's cuts
# (likeness chat 2, 18 Dec; Sam: "characters, not actors": each hero's hair as seen in the scene's own stills,
# references/dumbsday/character-*.jpg; rule 97: one solid cut per head). Made from Huang's proven cuts.
def _cut(base, top_k=1.0, low_k=1.0, **kw):
    c = dict(CUTS[base])
    c['top'] = [(w, t * top_k) for w, t in c['top']]
    c['low'] = [(d, t * low_k) for d, t in c['low']]
    c.update(kw)
    return c


# combed straight back off the forehead (Thor, Reed, Beast): Huang's swept-back, lower and level
CUTS['back_slick'] = _cut('swept_back', 0.5, 0.7, lean=0.0,
                          edge=[(0, -0.08), (22, -0.09), (38, -0.12), (50, -0.07), (58, 0.02), (66, 0.1), (74, 0.16),
                                (88, 0.18), (102, 0.22), (118, 0.36), (145, 0.55), (180, 0.62)])
# slicked flat back to the skull (Mystique's red hair)
CUTS['back_flat'] = _cut('swept_back', 0.4, 0.6, lean=0.0)
# cropped close all over (Sam Wilson)
CUTS['crop'] = _cut('swept_back', 0.22, 0.45, lean=0.0, edge=[(0, -0.1), (22, -0.1), (38, -0.12), (50, -0.07),
                                                                  (58, 0.03), (66, 0.14), (74, 0.24), (88, 0.27),
                                                                  (102, 0.29), (118, 0.4), (145, 0.55), (180, 0.6)])
# short with a side parting (Cyclops, Shang-Chi, Gambit, Nightcrawler): Huang's v5 parting, the lean evened
CUTS['side_part'] = _cut('swept_side_v5', 0.85, 1.0, lean=0.0, loose=(3, 0.04, 7), tufts=(0.1, 0.015, 7))
# Steve: swept back from the forehead, wavy, down over the ears to the collar (the edge lowered at the sides and
# back; the waves as lumps on the solid)
CUTS['back_long'] = _cut('swept_back', 0.9, 1.6, lean=0.0,
                         edge=[(0, -0.08), (22, -0.09), (38, -0.12), (50, -0.06), (58, 0.06), (66, 0.3), (74, 0.55),
                               (88, 0.6), (102, 0.64), (118, 0.7), (145, 0.76), (180, 0.8)],
                         tufts=(0.16, 0.02, 11), loose=(10, 0.07, 11), smooth=200)


# Likeness chat 4 (18 Dec): each hero's cut from what his 5+ in-film pictures AGREE on
# (references/dumbsday/character-looks.txt), three versions a, b, c differing in what they DISAGREE on ("differs:").
# Read with hairfit through source/dumbsday_hairfit.py (the drawn skull sits a little above the pictures' hair top
# on these heads: tops kept thin where the hair lies flat).
def _flat(t):
    return [(-1.0, t * 0.8), (-0.5, t), (0.0, t), (0.5, t), (1.0, t * 0.9)]


def _lift(t0, t1):
    """A top rising from t0 at the crown's back to t1 over the forehead (swept up and back)."""
    return [(-1.0, t0 * 0.6), (-0.5, t0), (0.0, (t0 + t1) / 2), (0.5, t1 * 0.92), (0.8, t1), (1.0, t1 * 0.94)]


_E_LONG = [(0, -0.07), (22, -0.06), (34, 0.0), (44, 0.06), (52, 0.12), (60, 0.28), (68, 0.48), (76, 0.56), (88, 0.6),
           (102, 0.6), (118, 0.62), (145, 0.64), (180, 0.66)]
# Steve, redone from scratch (Sam, 18 Dec: "still has massive hair"; the second note on it, rule 30: the first
# fix thinned the top but kept Huang's thick sides and a curtain behind the neck, so the outline stayed wide and
# tall). Now: the hair LIES FLAT on the skull (top thin everywhere), the sides close to the face, wavy (lumps), down
# to the jaw, parted just left of centre, pushed back off the forehead; differs: how much falls over the temples
for k, lock in {'a': 0.0, 'b': 0.05, 'c': -0.04}.items():
    CUTS['dd_steve_' + k] = _cut('swept_back', lean=0.0, top=_flat(0.016),
                                 low=[(0, 0.018), (40, 0.034), (70, 0.064), (100, 0.066), (140, 0.045), (180, 0.03)],
                                 edge=[(d, v + (lock if 26 <= d <= 56 else 0.0)) for d, v in _E_LONG],
                                 part=(-0.05, 0.012, 0.03), sweep=0.0, tufts=(0.45, 0.03, 11), loose=(8, 0.05, 11),
                                 smooth=170, ramp=0.03, fall=1.5)
# Thor: sides cut very short (faded above the ears), top 5-8 cm swept up and back with a little height at the
# front; differs: top height
# (Sam, 22 Dec, "double check all faces against references": all three short cuts ended in a bald band above the ear,
# with the beard climbing to meet them; every photo has the clipped sides running down to the ear and a small sideburn
# in front of it, then round behind the ear to the nape)
_E_FADE = [(0, -0.09), (22, -0.1), (38, -0.13), (50, -0.13), (57, -0.08), (63, 0.02), (67, 0.12), (71, 0.24), (74, 0.34),
           (79, 0.37), (90, 0.35), (97, 0.32), (104, 0.32), (112, 0.42), (125, 0.53), (145, 0.6), (180, 0.64)]
# Likeness chat 5 (Sam, 18 Dec: "Reattempt Thor ... from scratch"): the top was 0.15 high at the front, a tall block
# over a wide face; his film pictures show a short top swept back, only a little lift. Now 0.09.
for k, h in {'a': 1.0, 'b': 0.75, 'c': 1.3}.items():
    CUTS['dd_thor_' + k] = _cut('swept_back', lean=0.0, top=_lift(0.03 * h, 0.09 * h),
                                low=[(0, 0.04), (40, 0.02), (70, 0.005), (100, 0.004), (140, 0.006), (180, 0.008)],
                                edge=_E_FADE, tufts=(0.12, 0.012, 5), smooth=200,
                                wedge=dict(face=(0.3, 0.85), front=1.3, below=0.02))
# Thor 'd' (Sam, 19 Dec, animatic 5: "Thor's hair is too big in comparison to the provided references"; the
# references/faces/hemsworth photos: the sides clipped to the skull, the top short with only a little lift): half the
# top's height of 'b' and the sides thinner, so the outline hugs the head above the temples
CUTS['dd_thor_d'] = _cut('swept_back', lean=0.0, top=_lift(0.012, 0.04),
                         low=[(0, 0.026), (40, 0.012), (70, 0.003), (100, 0.003), (140, 0.004), (180, 0.006)],
                         edge=_E_FADE, temples=(0.16, 0.13), tufts=(0.1, 0.01, 5), smooth=200,
                         wedge=dict(face=(0.3, 0.85), front=1.3, below=0.02))
# Reed: side part on his right, combed back, a lifted front wave; differs: front height
# Likeness chat 5 (Sam, 18 Dec: "re-attempt Pedro ... from scratch"; the THIRD note on Reed, rule 30): his cut was
# the one short cut with no `wedge`, so the top's thickness ran far down the sides (the dark helmet chat 4 learned
# about). Now: short tidy sides (wedge), a side parting on his right, combed back, a low neat front (the film's
# pictures: Fantastic Four stills, trailer 15); differs: front height
for k, h in {'a': 1.0, 'b': 0.7, 'c': 1.35}.items():
    CUTS['dd_reed_' + k] = _cut('swept_side_v5', lean=0.0, top=_lift(0.03, 0.085 * h),
                                low=[(0, 0.03), (40, 0.022), (70, 0.012), (100, 0.01), (140, 0.012), (180, 0.012)],
                                edge=_E_FADE, temples=((86, 79, 77), 0.1), tufts=(0.04, 0.006, 7), loose=(0, 0.0, 7), bumps=[], smooth=220,
                                wedge=dict(face=(0.25, 0.8), front=1.2, outer=0.7, below=0.04))
# Gambit: thick, longer on top, standing over the headband; differs: how much stands above it
for k, h in {'a': 1.0, 'b': 0.75, 'c': 1.3}.items():
    CUTS['dd_gambit_' + k] = _cut('swept_side_v5', lean=0.04, top=_lift(0.08 * h, 0.15 * h), part=(-0.17, 0.0, 0.03),
                                  edge=[(0, 0.1), (22, 0.1), (38, 0.1), (50, 0.12), (58, 0.16), (66, 0.22), (74, 0.3),
                                        (88, 0.34), (102, 0.36), (118, 0.44), (145, 0.58), (180, 0.64)],
                                  low=[(0, 0.06), (40, 0.06), (70, 0.055), (100, 0.05), (140, 0.04), (180, 0.03)],
                                  loose=(10, 0.06, 7), tufts=(0.2, 0.025, 7),
                                  wedge=dict(face=(0.1, 0.7), front=1.0, outer=0.8, below=0.25))
# Shang-Chi: short sides, top longer swept up and a little to one side with volume over the forehead;
# differs: top volume
for k, h in {'a': 1.0, 'b': 0.75, 'c': 1.3}.items():
    CUTS['dd_shangchi_' + k] = _cut('swept_side_v5', lean=0.06, top=_lift(0.07 * h, 0.17 * h),
                                    low=[(0, 0.05), (40, 0.04), (70, 0.02), (100, 0.018), (140, 0.018), (180, 0.016)],
                                    edge=_E_FADE, loose=(6, 0.05, 7), tufts=(0.14, 0.018, 7),
                                    wedge=dict(face=(0.25, 0.8), front=1.3, outer=0.7, below=0.05))
# Mystique: short at the nape, a big quiff swept up and back off the forehead, a lock at one side;
# differs: quiff height
for k, h in {'a': 1.0, 'b': 0.75, 'c': 1.3}.items():
    CUTS['dd_mystique_' + k] = _cut('swept_back', lean=0.06, top=_lift(0.05 * h, 0.3 * h),
                                    low=[(0, 0.06), (40, 0.05), (70, 0.03), (100, 0.025), (140, 0.02), (180, 0.02)],
                                    edge=[(0, -0.08), (22, -0.08), (38, -0.1), (50, -0.1), (58, -0.04), (66, 0.08), (74, 0.24),
                                          (80, 0.33), (90, 0.34), (102, 0.36), (118, 0.46), (145, 0.6), (180, 0.66)],
                                    edge_side=[(-180, 0.0), (-84, 0.0), (-74, 0.3), (-66, 0.3), (-58, 0.12), (-48, 0.02), (-30, 0.0), (180, 0.0)],
                                    tufts=(0.2, 0.03, 4), loose=(6, 0.08, 4), smooth=200,
                                    bumps=[(8, -0.3, 0.09 * h, 45, 0.12), (-40, -0.1, 0.03, 20, 0.12)],
                                    across=[(-1.0, 0.45), (-0.5, 0.8), (0.0, 1.0), (0.5, 0.85), (1.0, 0.5)],
                                    wedge=dict(face=(0.2, 0.8), front=1.4, below=0.1))
# Yelena Belova (Sam, 18 Dec: "Florence Pugh's character should be here over, say, Beast"): platinum, darker at the
# roots, a choppy cut just above the shoulders, parted well to one side, a fringe swept across the forehead from the
# parting (Thunderbolts* stills, references/dumbsday/character-yelena-*); from Steve's flat cut, longer and choppier.
# Likeness chat 6 (the first cut read as a smooth helmet ending at the jaw): the hair now lies close on the crown and
# flares out to its ends (thickest low at the sides), the ends cut choppy in big uneven locks ('chop'), the roots a
# darker honey ('roots'), the parting well to her right and the fringe a diagonal sweep from it across the forehead
# to the far temple. differs (the stills disagree): A the fringe down to the far brow, B the fringe lifted off the
# brow (more forehead), C messier (bigger uneven locks, more loose ends)
_Y_EDGE = [(0, -0.09), (22, -0.08), (34, -0.02), (44, 0.06), (52, 0.16), (60, 0.34), (68, 0.56), (76, 0.66), (88, 0.7),
           (102, 0.72), (118, 0.74), (145, 0.76), (180, 0.78)]
for k, (fr, ln, jag) in {'a': (0.25, 0.0, 0.26), 'b': (0.16, 0.0, 0.26), 'c': (0.23, 0.05, 0.36)}.items():
    CUTS['dd_yelena_' + k] = _cut('swept_back', lean=-0.06, top=_flat(0.035),
                                  low=[(0, 0.04), (40, 0.07), (70, 0.12), (100, 0.13), (140, 0.11), (180, 0.09)],
                                  edge=[(d, v + (ln if d >= 60 else 0.0)) for d, v in _Y_EDGE],
                                  edge_side=[(-70, 0.0), (-40, -0.03), (-24, -0.04), (-12, fr * 0.15), (0, fr * 0.5),
                                             (12, fr * 0.8), (26, fr), (40, fr * 0.85), (55, fr * 0.35), (70, 0.0),
                                             (180, 0.0)],
                                  part=(-0.13, 0.03, 0.025), sweep=0.6, tufts=(0.45, 0.07, 9), loose=(22, 0.07, 9),
                                  chop=(jag, 44, 4), roots=((158, 132, 96), 0.06, 0.05),
                                  bumps=[(18, -0.02, 0.3 * fr, 26, 0.09), (-40, 0.0, 0.03, 20, 0.1)],
                                  smooth=420, ramp=0.03, fall=1.2)
CUTS['dd_yelena_c'].update(tufts=(0.8, 0.1, 9), loose=(40, 0.1, 9))   # C: messier, more loose ends
# D (Sam, 19 Dec: "not recognisable as Florence Pugh"): pulled back off the face, as in her photos (references/faces/
# pugh 14, 20) and Black Widow: no fringe, lying close over the crown from a side parting, gathered behind the ears
# (a low knot at the nape), so her round face and strong brows show
CUTS['dd_yelena_d'] = _cut('swept_back', lean=-0.04, top=_flat(0.022),
                           low=[(0, 0.02), (40, 0.025), (70, 0.03), (100, 0.05), (140, 0.07), (180, 0.08)],
                           edge=[(0, -0.17), (22, -0.15), (38, -0.11), (50, -0.07), (58, -0.02), (66, 0.08), (74, 0.2), (80, 0.27),
                                 (90, 0.27), (102, 0.3), (118, 0.42), (145, 0.55), (180, 0.62)],
                           part=(-0.13, 0.03, 0.02), sweep=0.6, tufts=(0.3, 0.04, 9), loose=(8, 0.06, 9),
                           roots=((190, 164, 122), 0.0, 0.03), smooth=300, ramp=0.03)
# Nightcrawler: silver-white curly hair, fluffy, swept back with volume (3 pictures only)
for k, h in {'a': 1.0, 'b': 0.8, 'c': 1.25}.items():
    CUTS['dd_nightcrawler_' + k] = _cut('swept_back', lean=0.0, top=_lift(0.09 * h, 0.15 * h),
                                        low=[(d, t * h) for d, t in [(0, 0.08), (40, 0.08), (70, 0.08), (100, 0.07),
                                                                     (140, 0.06), (180, 0.05)]],
                                        edge=[(0, -0.06), (22, -0.07), (38, -0.1), (50, -0.08), (58, 0.0), (66, 0.13), (74, 0.28),
                                              (88, 0.32), (102, 0.32), (118, 0.44), (145, 0.6), (180, 0.64)],
                                        tufts=(0.45, 0.045, 3), loose=(16, 0.06, 3), smooth=400, curls=(70, 0.035))
# Beast's mane: long blue-grey hair swept up and back from the brow in one big wave; differs: mane height
for k, h in {'a': 1.0, 'b': 0.8, 'c': 1.25}.items():
    CUTS['dd_beast_' + k] = _cut('swept_back', lean=0.0, top=_lift(0.06 * h, 0.2 * h), curls=(40, 0.05),
                                 wedge=dict(face=(0.1, 0.7), front=1.6, below=0.2),
                                 low=[(0, 0.05), (40, 0.04), (70, 0.03), (100, 0.04), (140, 0.06), (180, 0.07)],
                                 edge=[(0, -0.1), (22, -0.1), (38, -0.1), (50, -0.06), (58, 0.0), (66, 0.06),
                                       (74, 0.12), (88, 0.2), (102, 0.4), (118, 0.6), (145, 0.78), (180, 0.82)],
                                 tufts=(0.3, 0.04, 8), loose=(12, 0.09, 8), smooth=160)

# The grown hairline's tuning per cut (hairline rollout, 19 Dec): where every edge seen is a cut end or hair hanging
# over the face, it stays inked. Yelena: the fringe across the forehead and the hair over her cheeks (no hairline
# shows). Gambit: the front hangs over his headband (cut ends), the sides grow.
for k in 'abc':
    GROWN_CUT['dd_yelena_' + k] = dict(angle=0, ramp=0)
    GROWN_CUT['dd_gambit_' + k] = dict(skip=40)

# ---------------------------------------------------------------------------------------------- long hair (House of Commons)
# (19 Dec; Sam's Q3 Y: the solid long cut, learned before any film uses it). The shell lies close on the top, parted,
# down over the ears; the curtain (`long`, _curtain) hangs from it past the shoulders. Three versions for Sam:
#   long_a  straight, just past the shoulders, all of it behind them, parted near the middle (Reeves, Mahmood)
#   long_b  longer, falling in front of both shoulders, layered round the face, a side parting
#   long_c  long and wavy with a straight fringe to the brows, one side forward over the shoulder (Rayner)
_E_HANG = [(0, -0.06), (12, -0.03), (22, 0.01), (32, 0.06), (42, 0.12), (50, 0.22), (58, 0.38), (66, 0.55), (74, 0.65),
           (88, 0.7), (102, 0.7), (118, 0.7), (145, 0.7), (180, 0.7)]
CUTS['long_a'] = _cut('swept_back', lean=0.0, top=_flat(0.018), flow='down',
                      low=[(0, 0.02), (40, 0.03), (70, 0.04), (100, 0.045), (140, 0.04), (180, 0.04)],
                      edge=_E_HANG, part=(0.04, 0.02, 0.03), sweep=0.0, tufts=(0.06, 0.01, 5), loose=(4, 0.05, 5),
                      smooth=200, ramp=0.07, fall=1.5, bumps=[], grown=dict(angle=64),
                      long=dict(face=72, side=1.5, back=1.7, thick=0.045, flare=0.02, drape=(0.03, 0.17), front=(0.0, 0.0),
                                frame=0.0, tips=(0.05, 40, 5)))
CUTS['long_b'] = dict(CUTS['long_a'], part=(0.16, 0.03, 0.03), part_w=2.2, lean=0.1, edge_side=[(-60, 0.0), (-30, -0.02), (0, 0.01),
                                                                       (22, 0.03), (40, 0.0), (180, 0.0)],
                      long=dict(CUTS['long_a']['long'], side=2.15, back=2.25, thick=0.05, flare=0.04,
                                front=(0.32, 0.32), frame=0.22, tips=(0.08, 30, 6)))
CUTS['long_c'] = dict({k: v for k, v in CUTS['long_a'].items() if k != 'part'}, tufts=(0.25, 0.02, 8), loose=(10, 0.06, 8),
                      grown=dict(angle=64, skip=34),
                      edge=[(0, 0.1), (14, 0.1), (24, 0.095), (32, 0.09), (40, 0.09), (48, 0.2), (56, 0.36),
                            (64, 0.53), (74, 0.65), (88, 0.7), (180, 0.7)],
                      bumps=[(0, 0.08, 0.025, 30, 0.08)],
                      long=dict(CUTS['long_a']['long'], side=1.8, back=1.95, thick=0.06, flare=0.06,
                                front=(0.4, 0.0), frame=0.1, tips=(0.12, 22, 8), wave=(0.075, 0.42, 8)))

# ---------------------------------------------------------------------------------------------- the Commons front bench
# (build chat 5, 19 Dec; Sam's pick 1 "2": the front-bench women with long hair get long_b, longer and in front of
# the shoulders, "coloured and parted as each one's photos show": references/faces/NAME, the 17 Dec stills first).
# Each is long_b with only the parting, the length and the wave changed to her photos; colour comes from her lines.
#   cm_haigh    Louise Haigh: auburn, to the collarbone, a soft wave, parted to her right (our left as she faces us)
#   cm_rayner   Angela Rayner: long, red, a straight fringe to the glasses' top (long_c's fringe), no parting
#   cm_mahmood  Shabana Mahmood: long, black, straight, parted near the middle
#   cm_trott    Laura Trott: long, light brown, loose waves at the ends, a centre parting
CUTS['cm_haigh'] = dict(CUTS['long_b'], part=(-0.12, 0.03, 0.03), lean=-0.08,
                        long=dict(CUTS['long_b']['long'], side=1.4, back=1.5, front=(0.3, 0.3), frame=0.18, wave=(0.04, 0.6, 5)))
CUTS['cm_rayner'] = dict({k: v for k, v in CUTS['long_b'].items() if k not in ('part', 'part_w', 'edge_side')},
                         lean=0.0, edge=CUTS['long_c']['edge'], bumps=CUTS['long_c']['bumps'],
                         grown=CUTS['long_c']['grown'], tufts=(0.1, 0.012, 6),
                         long=dict(CUTS['long_b']['long'], side=2.2, back=2.3, front=(0.34, 0.34), frame=0.16))
CUTS['cm_mahmood'] = dict(CUTS['long_b'], part=(0.03, 0.03, 0.03), lean=0.0, edge_side=[(0, 0.0), (180, 0.0)],
                          long=dict(CUTS['long_b']['long'], side=2.2, back=2.3, front=(0.3, 0.3), frame=0.12))
CUTS['cm_trott'] = dict(CUTS['long_b'], part=(0.0, 0.03, 0.03), lean=0.0, edge_side=[(0, 0.0), (180, 0.0)],
                        long=dict(CUTS['long_b']['long'], side=2.35, back=2.4, front=(0.34, 0.34), frame=0.2,
                                  wave=(0.1, 0.42, 8), tips=(0.1, 26, 7)))   # (chat 6: the wave fuller, read as straight)
#   cm_powell   Lucy Powell (build chat 6): dark brown, a full bob to the jaw, parted to her right with a fringe swept
#               across to her left; full at the crown and sides, the ends blunt (a cut line, not thinned tips), all of
#               it behind the shoulders (a bob, not long hair: the flat `bob` piece broke when turned, chat 5 fault 2)
CUTS['cm_powell'] = dict(CUTS['long_b'], part=(-0.13, 0.03, 0.03), lean=0.12, sweep=0.6,
                         edge_side=[(-60, 0.0), (-30, 0.02), (-14, 0.07), (0, 0.13), (14, 0.17), (28, 0.15), (42, 0.08),
                                    (56, 0.02), (70, 0.0), (180, 0.0)],
                         bumps=[(20, 0.05, 0.02, 30, 0.08), (65, 0.3, 0.02, 30, 0.25), (-65, 0.3, 0.02, 30, 0.25)],
                         tufts=(0.12, 0.012, 4), loose=(4, 0.04, 4),
                         long=dict(CUTS['long_b']['long'], side=0.97, back=1.0, thick=0.065, flare=0.0, drape=(0.05, 0.08),
                                   front=(0.0, 0.0), frame=0.12, tips=(0.03, 30, 4), blunt=True))
#   cm_healey   John Healey (build chat 6): bald on top, short grey hair cut close in a band from the temples round
#               over the ears to the back of the head (the flat bald piece's side patch broke when turned, fault 5)
CUTS['cm_healey'] = _cut('crop', 0.35, 0.45, bare=[(0, 9.0), (52, 9.0), (60, 0.1), (72, 0.04), (90, 0.03), (120, 0.04),
                                                   (150, 0.02), (180, 0.0)],
                         edge=[(0, 0.5), (52, 0.5), (60, 0.2), (72, 0.26), (88, 0.27), (102, 0.29), (118, 0.4),
                               (145, 0.55), (180, 0.6)], ramp=0.05, tufts=(0.1, 0.01, 3), loose=(0, 0.0, 3),
                         grown=dict(angle=64))
