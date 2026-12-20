"""kittests_turned: R6, the turned heads (Sam's "Y to all", 17 Dec; notes/r6-turned-heads.md; measured from photos,
notes/learn/back-head). Each test draws the same people with the new turned heads (sp 'turned_r6', on for new films
and Coplifting) and with the old (finished films keep it): the new must pass, the old must fail (the fault seen).

MAP
  back_head_ends_at_nape() from behind the neck is the photos' length (back collar at the chin): crop, bald, bob
  glasses_arms_turned() .. glasses turned three-quarter and side on reach from the lens to the ear
  far_edge_keeps_hair() .. three-quarter behind, the far edge above the brow is hair, not a strip of face
  pale_hair_inked() ...... white hair keeps its ink line on pale paper, from the side and behind
  turned_hair_has_strands() side on and behind the hair shows strands, and its foot behind is no level cut
  side_collar_on_body() .. side on, no piece of the clothes floats behind the neck (the polo's risen band; check chat)
  long_hair_no_temple_hook() turned, no ink line inside long hair at the temple (Mei's hook; check chat)
  bald_ring_close_cut() .. from behind a bald man's ring is close-cut hair: thin, a shade toward the skin (fix chat 3)
  grown_hairline_new_films_only() finished films' solid hair drawn pixel for pixel as before the grown hairline;
                           a new film's (Dumbsday) changes (hairline rollout, 19 Dec)
  new_drawing_redraws_whole_film() a kit switch changed since the cached frames: a --redo of one shot still draws
                           every frame (no shot left on the old hair); switches the same: only the named shot
"""
import numpy as np

from kittests import test

PAPER = (232, 228, 222)
S = 1.8                                  # the head close up (notes/r6/heads.py's scale)
C = 1.42 * 172 * S                       # crown to chin, pixels


def _cast(film):
    import people as P
    import people_parts as PP
    c = P.install(dict(P.load(film)))
    PP.B.SS = 1
    return c


def _draw(sp, yaw, new):
    """sp drawn standing at yaw, the neck at y 1100 -> (RGB array, sp). new False: the old drawing before R6's turned
    heads, which one kit route (20 Dec) can no longer make: drawn once by the old code and kept
    (kittests_dumbsday_lessons.old_picture), the red proof of these tests."""
    from PIL import Image
    import people_parts as PP
    B, V = PP.B, PP.V
    if not new:
        import kittests_dumbsday_lessons as KD
        got = KD.old_picture('kittests_turned', '_draw', (dict(sp), yaw, False),
                             'import people, people_parts\npeople.install({"x": args[0]})\npeople_parts.B.SS = 1\n')
        if got is None:
            raise RuntimeError(f'COULD NOT TEST the old drawing: {KD.ONE_ROUTE_BEFORE} is not in this copy')
        return got, dict(sp)
    from satire_style import install_circle_hands
    install_circle_hands(B)
    sp = dict(sp)
    im = Image.new('RGBA', (1080, 1920), PAPER + (255,))
    V.person(im, B.Cam(1.0, 540, 960), 540, 1100, S, sp, 0.0, yaw, V.standing(sp))
    return np.asarray(im.convert('RGB')).astype(int), sp


def _near(a, col, tol):
    return np.all(np.abs(a - np.array(col[:3])) <= tol, axis=2)


def _skin_runs(a, sp, x=540):
    col = a[:, x]
    skin = np.all(np.abs(col - np.array(sp['skin'][:3])) <= 30, axis=1)
    runs, y = [], 700
    while y < 1300:
        if skin[y]:
            y0 = y
            while y < 1300 and skin[y]:
                y += 1
            if y - y0 >= 5:
                runs.append((y0, y))
        y += 1
    return runs


def _collar_below_chin(sp, new):
    """(back collar, front collar) below the chin, shares of crown to chin: the chin is where the front's neck
    begins (its last skin run down the middle), each collar where the last skin run ends, front and behind."""
    a, sp2 = _draw(sp, 0, new)
    front = _skin_runs(a, sp2)[-1]
    b, _ = _draw(sp, 180, new)
    back = _skin_runs(b, sp2)[-1]
    chin = front[0]
    return (back[1] - chin) / C, (front[1] - chin) / C


COLLAR_NEAR = 0.06   # photos (notes/learn/back-head): the back collar 0.94-1.04 of crown to chin: within 0.06 of the chin


@test
def back_head_ends_at_nape():
    """R6 faults 3 and 4 (the long neck from behind, given twice: 19 Nov and The Patriot 5 chat 9; the bald band like
    a blindfold over a bare band of neck): from behind the clothes' back collar sits at the chin's height, within
    COLLAR_NEAR of the head (the photos: 0.94-1.04 of crown to chin), so the neck seen from behind is the photos'
    length, for a crop (Coplifting's officer 1), a bald man (Blessed's inmate 2) and a bob (Blessed's juror 2); the
    old drawing's back collar sat as low as the front's (over 0.08 below the chin)."""
    out, ok = [], True
    for film, who in (('coplifting', 'officer1'), ('blessed', 'inmate2'), ('blessed', 'juror2')):
        sp = _cast(film)[who]
        new, front = _collar_below_chin(sp, True)
        old, _ = _collar_below_chin(sp, False)
        ok &= abs(new) <= COLLAR_NEAR < 0.08 < old
        out.append(f'{who} {new:+.2f} (old {old:+.2f}, front {front:+.2f})')
    return ok, 'back collar below the chin / head: ' + ', '.join(out)


@test
def glasses_arms_turned():
    """R6 fault 1: turned three-quarter and side on, an invented person's glasses reach from the lens back to the ear
    (the famous heads' drawing): the frame's pixels span at least 0.2 of the head's height across; the old drawing
    (two ovals and a bridge, side on a dot in front of the eye) spans under that side on."""
    sp = _cast('blessed')['juror8']
    mark = (255, 0, 255)
    sp = dict(sp, kit_face=dict(sp['kit_face'], glasses=mark))
    out, ok = [], True
    for yaw in (45, 90):
        span = {}
        for new in (True, False):
            a, _ = _draw(sp, yaw, new)
            xs = np.nonzero(_near(a, mark, 40))[1]
            span[new] = (xs.max() - xs.min()) / C if len(xs) else 0.0
        ok &= span[True] >= 0.2 and (yaw != 90 or span[False] < 0.2)
        out.append(f'{yaw} deg {span[True]:.2f} (old {span[False]:.2f})')
    return ok, 'glasses across / head: ' + ', '.join(out)


FAR_BAND = 0.28     # the rows from the crown down this share of the head: above the temple's hairline


def _far_skin(sp, new):
    """Three-quarter behind: of the rows from the crown down FAR_BAND of the head, the share whose far (right) edge
    has skin just inside its ink."""
    a, sp = _draw(sp, 135, new)
    paper = np.all(np.abs(a - np.array(PAPER)) <= 3, axis=2)
    rows = np.nonzero(~paper[:, 300:780].all(axis=1))[0]
    crown = int(rows.min())
    bad = n = 0
    for y in range(crown + 6, int(crown + FAR_BAND * C)):
        xs = np.nonzero(~paper[y, 300:780])[0]
        if not len(xs):
            continue
        x = 300 + int(xs.max())
        n += 1
        bad += int(np.any(np.all(np.abs(a[y, x - 9:x - 3] - np.array(sp['skin'][:3])) <= 24, axis=1)))
    return bad / max(1, n)


@test
def far_edge_keeps_hair():
    """R6 fault 2: three-quarter behind, the far edge from the crown down (FAR_BAND of the head) is hair: skin just
    inside the ink in under 10% of its rows (the old drawing's sliver clean-up opened the hair away there: a strip
    of face up to the crown) for Coplifting's officer 1 and Blessed's juror 8."""
    out, ok = [], True
    for film, who in (('coplifting', 'officer1'), ('blessed', 'juror8')):
        sp = _cast(film)[who]
        new, old = _far_skin(sp, True), _far_skin(sp, False)
        ok &= new < 0.1 <= old
        out.append(f'{who} {new:.2f} (old {old:.2f})')
    return ok, 'far edge rows with skin: ' + ', '.join(out)


def _bare_edge(sp, yaw, new):
    """The share of the hair's edge pixels that touch the paper directly (no ink between)."""
    import cv2
    a, sp = _draw(sp, yaw, new)
    hair = _near(a, sp['hair_c'], 2).astype(np.uint8)
    paper = _near(a, PAPER, 1).astype(np.uint8)
    edge = hair - cv2.erode(hair, np.ones((3, 3), np.uint8))
    touch = edge & cv2.dilate(paper, np.ones((3, 3), np.uint8))
    return touch.sum() / max(1, edge.sum())


@test
def pale_hair_inked():
    """R6 fault 6: white hair (Huang-derful's Barlow) keeps its ink line against pale paper side on and from behind:
    under 5% of the hair's edge touches the paper bare (the old 'same hair' test took paper within 14 of the hair's
    colour for more hair and left the line off)."""
    sp = _cast('huangderful')['barlow']
    out, ok = [], True
    for yaw in (90, 180):
        new, old = _bare_edge(sp, yaw, True), _bare_edge(sp, yaw, False)
        ok &= new < 0.05 <= old
        out.append(f'{yaw} deg {new:.2f} (old {old:.2f})')
    return ok, 'white hair edge bare on paper: ' + ', '.join(out)


def _hair_marks(sp, yaw, new):
    """(strand pixels per 1000 of the hair, the foot's spread over the middle 60% of the hair's width as a share of
    the head, the share of those columns whose foot is within 3 pixels of the lowest: 1 a level cut)."""
    import turnhead as TH
    a, sp = _draw(sp, yaw, new)
    hc = sp['hair_c']
    hair = _near(a, hc, 4)
    strand = _near(a, TH.strand_colour(hc), 30) & ~hair
    box = np.nonzero(hair)
    y0, y1, x0, x1 = box[0].min(), box[0].max(), box[1].min(), box[1].max()
    per = 1000.0 * strand[y0:y1, x0:x1].sum() / max(1, hair.sum())
    feet = np.array([np.nonzero(hair[:, x])[0].max() for x in range(int(x0 + 0.2 * (x1 - x0)), int(x1 - 0.2 * (x1 - x0)))
                     if hair[:, x].any()])
    return per, (feet.max() - feet.min()) / C, float(np.mean(feet >= feet.max() - 3))


@test
def turned_hair_has_strands():
    """R6 fault 5: from the side and behind the hair shows strands (at least 4 strand pixels per 1000 of the hair, in
    the strand shade: lighter on dark hair, Coplifting's officer 2's black hair; darker on fair) and from behind its
    foot is no level cut: across the middle 60% it rises at least 0.025 of the head and under 0.7 of it lies at the
    lowest row (the photos' tuck to the nape). The old drawing's foot: level (0.9 or more at the lowest row)."""
    out, ok = [], True
    cast = _cast('coplifting')
    for who in ('officer1', 'officer2', 'robber'):
        sp = cast[who]
        s90, _, _ = _hair_marks(sp, 90, True)
        s180, rise, flat = _hair_marks(sp, 180, True)
        _, orise, oflat = _hair_marks(sp, 180, False)
        ok &= s90 >= 4 and s180 >= 4 and rise >= 0.025 and flat < 0.7 and oflat >= 0.9
        out.append(f'{who}: strands {s90:.0f}/{s180:.0f} per 1000, foot rise {rise:.3f} level {flat:.2f} (old {orise:.3f}, {oflat:.2f})')
    return ok, '; '.join(out)


def _cloth_gained(sp):
    """Side on: pixels of the clothes' colours (the jacket, its lighter collar shade) in the new drawing that the old
    drawing (the same clothes, collar at the neck's foot) has no cloth at."""
    col = np.array(sp.get('jacket', (34, 40, 62))[:3])
    cloth = lambda a: np.all(np.abs(a - col) <= 14, axis=2) | np.all(np.abs(a - np.minimum(col + 10, 255)) <= 6, axis=2)  # noqa: E731
    a, _ = _draw(sp, 90, True)
    b, _ = _draw(sp, 90, False)
    return int((cloth(a) & ~cloth(b)).sum())


@test
def side_collar_on_body():
    """R6 check chat: side on, the back collar's rise (views.back_collar_risen) drawn through the side's wrap put the
    polo's band beyond the neck's back edge, a navy block in the air behind the neck (Coplifting's manager and
    employee). Side on every back piece keeps its collar at the neck's foot (people.kit_torso_view): the new drawing
    puts cloth nowhere the old has none (under 40 pixels)."""
    out, ok = [], True
    cast = _cast('coplifting')
    for who in ('manager', 'employee', 'robber'):   # the polo twice, the hoodie (the officers' black vest is ink's colour)
        n = _cloth_gained(cast[who])
        ok &= n < 40
        out.append(f'{who}: {n} new cloth pixels')
    return ok, '; '.join(out)


def _ink_in_hair(sp, yaw, new):
    """Ink dots lying inside the hair: every dot within 6 of them is hair or ink (none is skin or paper)."""
    import cv2
    a, _ = _draw(sp, yaw, new)
    ink = np.all(np.abs(a - np.array((24, 20, 22))) <= 6, axis=2)
    hair = np.all(np.abs(a - np.array(sp['hair_c'][:3])) <= 6, axis=2)
    other = (~hair & ~ink).astype(np.uint8)
    near_other = cv2.dilate(other, np.ones((13, 13), np.uint8)) > 0
    return int((ink & ~near_other).sum())


@test
def long_hair_no_temple_hook():
    """R6 check chat: turned, the long hair's front cap (people_parts._hair_front) inked its near edge down the temple
    where it lies over the fall, a hook of ink inside the hair (Huang-derful's Mei, side on; noted in the R6 analysis,
    fault 7). New films ink the hairline only where it meets the face (turnhead.line_off_hair): side on and
    three-quarter, under a third of the old drawing's ink inside the hair, and the old has some."""
    out, ok = [], True
    cast = _cast('huangderful')
    for who in ('mei',):   # (Lin's hair is ink's own colour: not measurable this way; seen fixed on the check sheet)
        for yaw in (45, 90):
            n, o = _ink_in_hair(cast[who], yaw, True), _ink_in_hair(cast[who], yaw, False)
            ok &= o >= 60 and n * 3 <= o
            out.append(f'{who} {yaw}: {n} (old {o})')
    return ok, '; '.join(out)


def _bald_ring(sp, new):
    """From behind, down the middle of the back of the head: (the hair ring's depth as a share of crown to chin, how
    far its colour lies from the hair's toward the skin's, 0 the hair's own, 1 the skin's; the front's side patch
    pixels in that same colour, within 6)."""
    a, sp2 = _draw(sp, 180, new)
    runs = _skin_runs(a, sp2)
    y0, y1 = runs[0][1], runs[1][0]                       # under the bare pate, above the neck
    band = a[y0 + 3:y1 - 3, 530:551].reshape(-1, 3)
    med = np.median(band, axis=0)
    hc, sk = np.array(sp2['hair_c'][:3], float), np.array(sp2['skin'][:3], float)
    t = float(np.dot(med - hc, sk - hc) / max(1.0, np.dot(sk - hc, sk - hc)))
    f, _ = _draw(sp, 0, new)
    return (y1 - y0) / C, t, int(_near(f, med, 6).sum())


@test
def bald_ring_close_cut():
    """R6 fix chat 3 (Sam's Y, 17 Dec: the ring round a bald man's head from behind "still reads as a band or
    blindfold": too thick, too solid, darker than a fringe): from behind the ring is close-cut hair, at most 0.26 of
    crown to chin deep down the middle, outline included (the old ring 0.35 and more), a shade toward the skin (0.2 to
    0.45 of the way from the hair's colour), and the same colour as the side patches seen from the front (at least
    200 of their pixels), for Huang-derful's Dunmore (grey) and Blessed's inmate 2 (black)."""
    out, ok = [], True
    for film, who in (('huangderful', 'dunmore'), ('blessed', 'inmate2')):
        sp = _cast(film)[who]
        d, t, n = _bald_ring(sp, True)
        od, ot, _ = _bald_ring(sp, False)
        ok &= d <= 0.26 and 0.2 <= t <= 0.45 and n >= 200 and not (od <= 0.26 or ot >= 0.2)
        out.append(f'{who}: depth {d:.2f} shade {t:.2f} front patch px {n} (old depth {od:.2f} shade {ot:.2f})')
    return ok, '; '.join(out)


@test
def grown_hairline_new_films_only():
    """The hairline rollout (Sam's Y, 19 Dec: "apply to Dumbsday and existing hair kits too (in that order)"; House of
    Commons note 1, hair "sort of like they are wearing a wig"): every film's solid hair has the grown hairline
    (hair3d.GROWN through for_person). One kit route (20 Dec): finished films too (their posted frames are kept by
    their saved copies, freeze.py), and no person carries a 'hair_grown' switch. Each long solid-cut head in
    Coplifting and Huang-derful, front and turned, and Dumbsday's Steve, must differ from the same head drawn with the
    rollout's code taken out (for_person as it was, the red proof: the old way kept finished films' heads so)."""
    import hair3d
    real = hair3d.for_person

    def old(cut, sp):                                   # for_person before the rollout
        c = hair3d.CUTS[cut] if isinstance(cut, str) else cut
        if not c.get('long') or c.get('body_k'):
            return cut
        return dict(c, body_k=float(sp.get('shoulders', 150)) / 150.0)

    def cut_of(sp):
        return (sp.get('kit_face') or {}).get('cut') or (sp.get('kit_house') or {}).get('cut')

    def both(sp, yaw):
        hair3d.for_person = old
        try:
            a = _draw(sp, yaw, True)[0]
        finally:
            hair3d.for_person = real
        return a, _draw(sp, yaw, True)[0]

    out, same, heads, switched = [], [], 0, []
    for film in ('coplifting', 'huangderful'):
        cast = _cast(film)
        switched += [f'{film} {w}' for w, sp in cast.items() if 'hair_grown' in sp]
        for w, sp in cast.items():
            if not cut_of(sp):
                continue
            for yaw in (0, 40):
                a, b = both(sp, yaw)
                d = int((np.abs(a - b).sum(2) > 0).sum())
                out.append(d)
                heads += 1
                if not d:
                    same.append(f'{film} {w} at {yaw}')
    sp = _cast('dumbsday')['steve']
    a, b = both(sp, 0)
    d = int((np.abs(a - b).sum(2) > 0).sum())
    ok = not same and not switched and d > 500 and heads >= 4
    return ok, (f'{heads} finished-film heads on the grown hairline ({min(out) if out else 0}+ px changed each)'
                if not same else 'kept the old hairline: ' + ', '.join(same[:4])) + \
        (f'; switch still carried: {switched[:3]}' if switched else '') + f"; Dumbsday Steve {d} px changed"


@test
def new_drawing_redraws_whole_film():
    """Sam, 19 Dec: "Make it so the new hairstyles are automatically adopted by the next animatic and onwards". The
    picture cache keeps frames whose code stamp matches, and `--redo SHOT` restamps every other shot's frames as kept:
    after the grown hairline went in, a two-shot redo would have left the rest of the film on the old hair. The cache
    now remembers the film's new-film switches (film_engine._switches); a made-up 12-frame film in two shots, drawn,
    then redone for shot b: with a switch added every frame is drawn; with the switches the same only shot b's."""
    import os
    import sys
    import tempfile
    from PIL import Image
    import film_engine as E
    from audiokit import write_wav
    d = tempfile.mkdtemp()
    calls = os.path.join(d, 'calls')
    os.makedirs(calls)

    def pic(t):                                         # (drawn in worker processes: counted by files)
        open(os.path.join(calls, f'{int(round(t * 12)):02d}'), 'w').close()
        return Image.new('RGB', (216, 384), (150, 190, 225))

    def go(code, sw, redo=None):
        for f in os.listdir(calls):
            os.remove(os.path.join(calls, f))
        oc, os_ = E._code_print, E._switches
        E._code_print, E._switches = (lambda: code), (lambda name: sw)
        argv = list(sys.argv)
        sys.argv = argv + (['--redo', redo] if redo else [])
        try:
            E.render('kittest-switch', os.path.join(d, 'k.mp4'), size=(216, 384), ss=1, fps=12, dur=1.0, picture=pic,
                     overlay=lambda im, t: im, shot_of=lambda t: 'a' if t < 0.5 else 'b',
                     sound=lambda: np.zeros(48000, np.float32), write_wav=write_wav, set_ss=lambda v: None, crf=1,
                     preset='ultrafast', stamp=False, lock=False, look=False)
        finally:
            E._code_print, E._switches = oc, os_
            sys.argv = argv
        return sorted(int(f) for f in os.listdir(calls))

    real = os.environ.get('FILM_CACHE')
    os.environ['FILM_CACHE'] = d
    try:
        go('c1', ['one_line'])
        same = go('c2', ['one_line'], 'b')
        new = go('c3', ['hair_grown', 'one_line'], 'b')
        after = go('c4', ['hair_grown', 'one_line'], 'b')
    finally:
        if real is None:
            os.environ.pop('FILM_CACHE', None)
        else:
            os.environ['FILM_CACHE'] = real
    ok = same == list(range(6, 12)) and new == list(range(12)) and after == list(range(6, 12))
    return ok, f'same switches: drew {len(same)} (shot b); switch added: drew {len(new)} of 12; then again {len(after)}'
