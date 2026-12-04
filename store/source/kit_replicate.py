"""kit_replicate (STORED, tool audit chat 4, 3 Dec 2026): the Blessed bench, cut word for word from the kits.

Until 3 Dec the people, places and moves kits were proven by standing in for Blessed's own film code and matching its
frames: people.replicate (with FRAMES, KEEP, _film_people, FROZEN_*), places.replicate (and its old picture, through
blessed_sets), acting's Blessed side (_blessed, _blessed_sp, FRAMES, replicate, picture) and the kit test helper
kittests._moves_same_as_blessed; the catalogue drew finished films' props through prepper_fx (the 'fx' recipes).
Blessed matched the kit only through the old sides of the people kit's switches (now source/people_before.py, for
finished films' own files), so with the kit on one way the comparison could no longer pass and went to the store with
the film. The kits are now held to their own drawing of the same descriptions: source/kitsaved.py, kit tests
people_from_a_description, places_from_a_description, moves_from_the_acting_list. Last scores, for the record: people
six frames 0.00-0.04% (the live code 2.12% from the posted film), places 0.00-0.02% on 13, moves every drawing the
same with the head floor off. Not runnable from here: it is the record (the code as it stood), not a tool.
"""

# ====================================================================================== from source/people.py
# ---------------------------------------------------------------------------------------------- replicate
# The pass mark (Sam, 13 Nov): the kit redraws the film's people from their descriptions and matches the finished
# film's pictures. The film is imported as it is; each of its people's dicts is emptied and refilled IN PLACE from
# the kit (every reference to them sees the kit's person), its old face cards are taken away (so any old drawing path
# left would crash, not pass quietly), and the kit's parts are hung on the engine. Nothing is written to the film.
FRAMES = {'blessed': [(2.0, 'arrive'), (5.6, 'oath'), (8.6, 'jury'), (16.0, 'dock'), (24.0, 'escort'),
                      (28.6, 'cot'), (33.0, 'phone'), (38.0, 'tvroom'), (41.0, 'tv'), (50.0, 'gates'), (59.5, 'walliams'),
                      (20.5, 'van'), (60.5, 'gates2')]}   # van, gates2: Brand turned (turnhead)
KEEP = ('look_', 'mood')     # the film's own staging on a person (which scarf move, a default mood), not their look


def _film_people(film):
    """The film's own dicts for each person in its people file, found by name (film-specific: a small table)."""
    if film == 'blessed':
        import blessed as BL
        import blessed_cast as BC
        import blessed_jury as JY
        import blessed_walliams as BW
        found = {'judge': BC.JUDGE, 'officer': BC.OFFICER, 'newsreader': BC.NEWSREADER, 'guard2': BL.GUARDS['guard2'],
                 'brand': BC.BRAND, 'brand_stand': BC.BRAND_STAND, 'brand_dock': BC.BRAND_DOCK,
                 'brand_prison': BC.BRAND_PRISON, 'walliams': BW.WALLIAMS}
        found.update({w: BL.CAST[w] for w in ('inmate1', 'inmate2', 'inmate3')})
        found.update(JY.JURORS)

        def unhook():
            for w in found:
                BC.FRONT_FACES.pop(w, None)

        def press(d):                              # the film asks for journalist i: the kit's look, the film's job
            film_sp = BL.press_sp

            def kit_sp(i, seed):
                staging = film_sp(i, seed)
                sp = crowd_person(d, i, seed, staging['kit'])
                sp.update(kit=staging['kit'], yaw=staging['yaw'])
                return sp
            BL.press_sp = kit_sp
        return BL, found, unhook, {'press': press}
    raise SystemExit(f'replicate: no table for {film}')


def _differ(a, b):
    import numpy as np
    A, Bm = np.asarray(a.convert('RGB'), np.int16), np.asarray(b.convert('RGB'), np.int16)
    return float((np.abs(A - Bm).max(axis=2) > 24).mean() * 100)


FROZEN_DRIFT = {}                 # frame label -> % of pixels where the live film code differs from its saved copy
FROZEN_FILMS = ('blessed',)       # films whose reference pictures are drawn from their bookmark (source/freeze.py)


def replicate(film, out_dir, frames=None, film_keys=False):
    """Render the finished frames, swap the kit's people in, render the same frames again; one labelled sheet of
    pairs and a score per frame (the share of pixels that differ by more than a hair's colour).
    Turned invented people (chat 4d) are new: the film drew them on the engine's plain head. So each frame is drawn
    a third time with their turned heads off: that score is the pass mark (0.05%); the change the turned heads make
    is reported beside it (an improvement to look at, not a fail). film_keys: crowd heads keyed the film's way (one
    head per haircut, the first member's colours), to show the lifted turned heads match the film exactly."""
    from PIL import Image, ImageDraw, ImageFont
    import people_turned as PT
    os.makedirs(out_dir, exist_ok=True)
    BL, found, unhook, crowd_hooks = _film_people(film)
    FILM_TURNED.update({'blessed': ('scarf', 'officer')}.get(film, ()))   # its own turned scarf and officer kit
    frames = frames or FRAMES[film]
    old = [BL.frame_image(t) for t, _ in frames]
    FROZEN_DRIFT.clear()
    if film in FROZEN_FILMS:                        # one route to the kit: how far the live code is from the POSTED film
        import freeze
        for (t, lab), live in zip(frames, old):
            FROZEN_DRIFT[lab] = _differ(freeze.film_frame(film, t), live)
    kit = load(film)
    for w, d in crowds(film).items():
        crowd_hooks[w](d)
        if film_keys:
            PT.KEYED[w] = lambda sp, _w=w: f"kitfilm:{_w}:{sp['kit_face']['turned']}:{sorted(sp['kit_face']['m'].items())}"
    missing = [w for w in kit if w not in found]
    if missing:
        raise SystemExit(f'replicate: the film has no {missing}')
    for w, sp in kit.items():
        tgt = found[w]
        keep = {k: tgt[k] for k in KEEP if k in tgt}
        tgt.clear()
        tgt.update(sp, **keep)
    unhook()
    install(kit)
    import people_parts as PP
    import people_famous as PF
    import people_walliams as PW
    import turnhead as TH
    drawn, real = [], {}

    def spying(mod, name):                           # proof the kit drew them: who went through the kit's faces
        fn = real[(mod, name)] = getattr(mod, name)

        def spy(img, p, sp, t, hx, hy):
            drawn[-1].add(sp['who'])
            return fn(img, p, sp, t, hx, hy)
        setattr(mod, name, spy)
    for mod, name in ((PP, '_front_head'), (PF, '_famous_head'), (PW, '_head')):
        spying(mod, name)
    new, plain = [], []
    for t, _ in frames:
        drawn.append(set())
        n0 = len(TH.SEEN)
        del DREW[:]
        new.append(BL.frame_image(t))
        drawn[-1] |= {w.split(':')[1] + ' (turned)' for w, _ in TH.SEEN[n0:] if w.startswith(('kit:', 'kitfilm:'))}
        turned_new = {w for w, _ in TH.SEEN[n0:] if w.startswith(('kit:', 'kitfilm:')) and w.split(':')[1] in PT_WHO(kit, film)}
        if turned_new or DREW:
            PT.ON = False                         # the same frame with the invented people's turned heads off
            global TURNED_ON                      # (and the kit's new turned pieces: chat 15)
            TURNED_ON = False
            plain.append(BL.frame_image(t))
            PT.ON = TURNED_ON = True
        else:
            plain.append(None)
    for (mod, name), fn in real.items():
        setattr(mod, name, fn)
    font = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), 28)
    tw, th = 405, 720
    sheet_ = Image.new('RGB', (tw * 4 + 30, (th + 50) * ((len(frames) + 1) // 2) + 10), (232, 228, 222))
    d = ImageDraw.Draw(sheet_)
    scores, turned = [], {}
    for i, ((t, label), a, b, c) in enumerate(zip(frames, old, new, plain)):
        diff = _differ(a, b if c is None else c)
        if c is not None:
            turned[label] = _differ(a, b)
        scores.append((t, label, diff, sorted(drawn[i])))
        x, y = 10 + (i % 2) * (2 * tw + 10), 10 + (i // 2) * (th + 50)
        for k, im in enumerate((a, b)):
            sheet_.paste(im.convert('RGB').resize((tw, th)), (x + k * tw, y + 40))
        extra = f'; turned heads {turned[label]:.2f}%' if label in turned else ''
        d.text((x + 4, y + 4), f'{label} {t:.1f}s: finished | kit ({diff:.2f}%{extra})', font=font, fill=(30, 30, 30))
        b.convert('RGB').save(os.path.join(out_dir, f'kit-{label}.png'))
    out = os.path.join(out_dir, f'{film}-people-replicate.jpg')
    sheet_.save(out, quality=86)
    PT.KEYED.clear()
    FILM_TURNED.clear()
    replicate.turned = turned
    return out, scores


def PT_WHO(kit, film):
    """Who the new turned-head route draws that the film drew plain (invented faces; crowds were already turned)."""
    return {sp['who'] for sp in kit.values() if not sp.get('kit_head')}




# ====================================================================================== from source/places.py
# ---------------------------------------------------------------------------------------------- replicate
def _differ(a, b):
    import numpy as np
    A, Bm = np.asarray(a.convert('RGB'), np.int16), np.asarray(b.convert('RGB'), np.int16)
    return float((np.abs(A - Bm).max(axis=2) > 24).mean() * 100)


FRAMES = {'blessed': [(2.0, 'arrive'), (5.6, 'oath'), (8.6, 'jury'), (16.0, 'dock'), (20.5, 'van'), (24.0, 'escort'),
                      (28.6, 'cot'), (33.0, 'phone'), (38.0, 'tvroom'), (41.0, 'tv'), (50.0, 'gates'),
                      (60.5, 'gates2')]}


def _film_sets(film):
    if film == 'blessed':
        import blessed_sets as ST
        return ST
    raise SystemExit(f'replicate: no sets module for {film}')


def replicate(film, out_dir, views=None, frames=True):
    """Each described view's finished painting (bare, no cast) beside the kit's, then the film's frames with the kit's
    places swapped in. One labelled sheet; a score per picture (share of pixels that differ by more than 24 levels)."""
    from PIL import Image, ImageDraw, ImageFont
    ST = _film_sets(film)
    desc = load(film)
    views = views or [v for v in ST.VIEWS if v in desc['views'] or ST.view_cam(v)[0] in desc['views']]
    os.makedirs(out_dir, exist_ok=True)
    keep = {n: dict(getattr(ST, n)) for n in ('BACK', 'MID', 'FRONT')}
    old = {v: ST.painting(v) for v in views}
    olds = []
    if frames:
        import blessed as BL
        fr = [(t, lab) for t, lab in FRAMES[film] if ST.view_cam(BL.VIEW[BL.shot_of(t)])[0] in desc['views']]
        olds = [BL.frame_image(t) for t, _ in fr]
    install(desc, ST)
    keep_tv = getattr(ST, 'tv', None)
    if 'tv' in desc['views'] and keep_tv is not None:      # the film's back() calls tv(img, cam, t, feed) directly
        ST.tv = ST.BACK['tv']
    try:
        new = {v: ST.painting(v) for v in views}
        news = [BL.frame_image(t) for t, _ in fr] if frames else []
    finally:
        for n, d in keep.items():
            tab = getattr(ST, n)
            tab.clear()
            tab.update(d)
        if keep_tv is not None:
            ST.tv = keep_tv
    pairs = [(f'{v} (painting)', old[v], new[v]) for v in views] + \
            ([(f'{lab} {t:.1f}s (frame)', a, b) for (t, lab), a, b in zip(fr, olds, news)] if frames else [])
    font = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), 22)
    tw, th = 270, 480
    cols = 3
    rows = (len(pairs) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * (2 * tw + 20) + 10, rows * (th + 40) + 10), (232, 228, 222))
    d = ImageDraw.Draw(sheet)
    scores = []
    for i, (label, a, b) in enumerate(pairs):
        s = _differ(a, b)
        scores.append((label, s))
        x, y = 10 + (i % cols) * (2 * tw + 20), 10 + (i // cols) * (th + 40)
        for k, im in enumerate((a, b)):
            sheet.paste(im.convert('RGB').resize((tw, th)), (x + k * tw, y + 34))
        d.text((x + 4, y + 6), f'{label}: finished | kit {s:.2f}%', font=font, fill=(30, 30, 30))
    out = os.path.join(out_dir, f'{film}-places-replicate.jpg')
    sheet.save(out, quality=86)
    return out, scores


def picture(view, film='blessed'):
    """One view painted by the kit alone (no cast): the catalogue's tile (catalogue.py)."""
    ST = _film_sets(film)
    keep = {n: dict(getattr(ST, n)) for n in ('BACK', 'MID', 'FRONT')}
    install(load(film), ST)
    try:
        return ST.painting(view)
    finally:
        for n, d in keep.items():
            getattr(ST, n).clear()
            getattr(ST, n).update(d)




# ====================================================================================== from source/acting.py
def _blessed():
    """Blessed's side of the kit: its timeline, words, places and the things its people hold."""
    import blessed as BL
    import grips
    ST = BL.ST
    spans = {s: (a, b) for s, a, b in BL.SHOTS}
    return dict(
        module=BL, T=BL.T, word_at=BL.word_at, line_end=lambda n: BL.L[n]['end'],
        line_start=lambda n: BL.L[n]['start'],
        span=lambda shot: spans[shot],
        ground=lambda on, x, d: BL._cell_mark(x, d) if on == 'CELL' else ST._mark(getattr(ST, on), x, d),
        props={'beads': lambda j, side, sp: grips.held(j, side, sp, BL._beads(sp)),
               'sleeve edge': lambda j, side, sp: grips.held(j, side, sp, BL._sleeve_edge(sp)),
               'bible': lambda j, side, sp: BL._bible(j, sp),
               'handset': lambda j, side, sp: grips.held(j, side, sp, BL._handset(sp, side))},
        extras={'van seat': lambda j, sp, yaw: BL.van_seat(j, sp)},
        seats={'plastic': lambda: __import__('sitting').Seat('plastic', width=150)},
        sp=lambda shot, who, t, mood, shades: _blessed_sp(BL, shot, who, t, mood, shades),
        mark=lambda shot, who: ST.STAGE[BL.VIEW[shot]][who],
        # the film's person(shot, who, t) seam: the people the kit can stand in for there
        people={('oath', 'judge'), ('oath2', 'judge'), ('dock', 'guard1'), ('dock', 'guard2'), ('van', 'brand'),
                ('escort', 'brand'), ('escort', 'officer'), ('phone', 'brand'), ('tvroom', 'brand'), ('push', 'brand')},
        # film functions that read one channel of a block: name -> (block, channel, None when |value| <= this)
        acting_list='notes/archive/blessed-handovers.md',
        hooks={'gates2_head': ('gates2', 'head_yaw', 0.5), 'guard_eyes': ('gates2.guard1', 'eyes', None)},
        # which film functions the kit stands in for: shot -> (function name, returns mark and yaw too)
        stands_in={'arrive': ('arrive', True), 'oath': ('oath', False), 'oath2': ('oath', False),
                   'dock': ('dock', False), 'gates': ('gates_wide', True), 'gates2': ('gates_close', True)})


def _blessed_sp(BL, shot, who, t, mood, shades):
    """A Blessed person's build and face for a mood (what brand_sp and the shots' dict(CAST, **face(..)) make)."""
    if who == 'brand':
        look = 'prison' if shot in ('van', 'escort', 'cot', 'phone', 'tvroom', 'tv', 'push') else 'trial'
        return dict(BL.BC.LOOKS[look], head_life=BL.HEAD_LIFE['brand'], **BL.face('brand', t, mood, shades=shades))
    if who == 'judge':
        return dict(BL.BC.JUDGE, **BL.face('judge', t, mood))
    if who in BL.GUARDS:
        return dict(BL.GUARDS[who], **BL.face('officer', t, mood))
    if who == 'officer':
        return dict(BL.BC.OFFICER, **BL.face('officer', t, mood))
    raise KeyError(f'moves: Blessed has no {who}')




FRAMES = {'blessed': [1.0, 2.3, 2.9, 3.6, 4.1, 5.0, 5.6, 6.6, 12.0, 12.6, 14.2, 15.6, 16.8, 18.5, 21.5, 23.9, 26.4,
                      31.0, 34.6, 37.0, 46.2, 48.3, 49.6, 50.3, 51.6, 52.6, 53.5, 54.6, 54.9, 57.0]}


def _differ(a, b):
    import numpy as np
    x = np.asarray(a.convert('RGB'), dtype=np.int16)
    y = np.asarray(b.convert('RGB'), dtype=np.int16)
    return float((np.abs(x - y).max(axis=2) > 24).mean() * 100)


def replicate(film_name, out_dir, times=None):
    """The finished film's frames beside the same frames with the kit's moves swapped in. One labelled sheet; a score
    per frame (share of pixels that differ by more than 24 levels; 0.00% = the same picture)."""
    from PIL import Image, ImageDraw, ImageFont
    desc = load(film_name)
    film = film_side(film_name)
    BL = film['module']
    times = times or FRAMES[film_name]
    olds = [BL.frame_image(t) for t in times]
    keep = install(desc, film)
    try:
        news = [BL.frame_image(t) for t in times]
    finally:
        uninstall(film, keep)
    font = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), 22)
    tw, th, cols = 270, 480, 3
    rows = (len(times) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * (2 * tw + 20) + 10, rows * (th + 40) + 10), (232, 228, 222))
    d = ImageDraw.Draw(sheet)
    scores = []
    for i, (t, a, b) in enumerate(zip(times, olds, news)):
        s = _differ(a, b)
        scores.append((f'{BL.shot_of(t)} {t:.1f}s', s))
        x, y = 10 + (i % cols) * (2 * tw + 20), 10 + (i // cols) * (th + 40)
        for k, im in enumerate((a, b)):
            sheet.paste(im.convert('RGB').resize((tw, th)), (x + k * tw, y + 34))
        d.text((x + 4, y + 6), f'{BL.shot_of(t)} {t:.1f}s: finished | kit {s:.2f}%', font=font, fill=(30, 30, 30))
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, f'{film_name}-moves-replicate.jpg')
    sheet.save(out, quality=86)
    return out, scores


def picture(t, film_name='blessed'):
    """One film frame with the kit's moves in (the catalogue's tile: catalogue.py)."""
    desc, film = load(film_name), film_side(film_name)
    keep = install(desc, film)
    try:
        return film['module'].frame_image(t)
    finally:
        uninstall(film, keep)




# ====================================================================================== from source/kittests.py
def _moves_same_as_blessed(A):
    """moves_from_the_acting_list's comparison: the faults (empty = the kit redraws Blessed exactly)."""
    bad = []
    desc, film = A.load('blessed'), A.film_side('blessed')
    BL = film['module']
    A.install_gaits(desc)
    looks = {'arrive': 'trial', 'oath': 'stand', 'oath2': 'stand', 'dock': 'dock', 'gates': 'trial', 'gates2': 'trial'}
    for shot, a, b in BL.SHOTS:
        if shot not in looks:
            continue
        fn, walks = film['stands_in'][shot]
        n, worst = 0, 0.0
        for i in range(int((b - a) * 12)):
            t = a + i / 12
            sp = BL.brand_sp(t, looks[shot])
            o = getattr(BL, fn)(sp, t)
            mk, _, kj = A.pose(desc, film, shot, sp, t)
            oj = o[2] if walks else o
            d = max([abs(x - y) for x, y in zip(o[0], mk)] if walks else [0.0])
            for k, v in oj.items():
                if isinstance(v, tuple) and len(v) == 3 and all(isinstance(x, float) for x in v):
                    d = max(d, max(abs(x - y) for x, y in zip(v, kj[k])))
                elif isinstance(v, float):
                    d = max(d, abs(v - kj.get(k, 0.0)))
            mood = A.face(desc, film, shot, t)
            if mood[:2] != BL.brand_mood(t):
                d = max(d, 1.0)
            n += d > 1e-6
            worst = max(worst, d)
        if n:
            bad.append(f'{shot}: {n} drawings differ from the film (worst {worst:.3f} person units)')
    # chat 8: everyone else through the film's person(shot, who, t) seam, and the head and eye hooks
    def diff(a, b):
        d = 0.0
        for k, v in a.items():
            if isinstance(v, tuple) and len(v) == 3 and all(isinstance(x, (int, float)) for x in v):
                d = max(d, max(abs(x - y) for x, y in zip(v, b[k])))
            elif isinstance(v, (int, float)) and not isinstance(v, bool):
                d = max(d, abs(v - b.get(k, 0.0)))
            elif isinstance(v, (bool, str)) and v != b.get(k):
                d = max(d, 1.0)
        return d
    people = 0
    for key, blk in desc['shots'].items():
        b = A.block_for(desc, key)
        if (b['shot'], b['who']) not in film['people'] or b['code']:
            continue
        people += 1
        a, c = [(x, y) for s_, x, y in BL.SHOTS if s_ == b['shot']][0]
        n, worst = 0, 0.0
        for i in range(int((c - a) * 12)):
            t = a + i / 12
            o, k_ = BL.person(b['shot'], b['who'], t), A.person(desc, film, key, t)
            d = max(diff(o[0], k_[0]), diff(o[3], k_[3]), max(abs(x - y) for x, y in zip(o[1], k_[1])),
                    abs(o[2] - k_[2]), 0.0 if o[4] == k_[4] else 1.0)
            n += d > 1e-6
            worst = max(worst, d)
        if n:
            bad.append(f'{key}: {n} drawings differ from the film (worst {worst:.3f})')
    for fn, (key, ch, floor) in film['hooks'].items():
        a, c = [(x, y) for s_, x, y in BL.SHOTS if s_ == A.block_for(desc, key)['shot']][0]
        for i in range(int((c - a) * 12)):
            t = a + i / 12
            v = A.channel(desc, film, key, ch, t)
            v = (v if abs(v) > floor else None) if floor is not None else v
            o = getattr(BL, fn)(t)
            if (o is None) != (v is None) or (o is not None and abs(o - v) > 1e-6):
                bad.append(f'{fn}: differs from the film at {t:.2f} s')
                break
    # the acting list itself (step 4): Blessed's list was corrected to its film (14 Nov: the dock slump at the start
    #   of line 3, the face change 2.6 s after "early release"), so it finds nothing; a row with no block is caught too
    drift = A.check_list('blessed')
    if drift:
        bad.append(f'the acting-list check found {drift}')
    keep = desc['shots'].pop('phone')
    A.load = (lambda f, d=desc: d)
    try:
        if not any('no block' in d for d in A.check_list('blessed')):
            bad.append('a list row with no block was not caught')
    finally:
        desc['shots']['phone'] = keep
        import importlib
        importlib.reload(A)
    return bad




# ====================================================================================== from source/catalogue.py (draw_one's 'fx' branch)
def _draw_fx(k, out):
    if True:
        import body as B
        import prepper_fx as X           # noqa: F401  (used by the recipe)
        import sets
        B.SS = 1
        img = B.canvas((236, 232, 224))
        cam = sets.Cam((0.0, 1.15, -1.3), (0.0, 1.0, 0.0), focal=1300)
        exec(how[0], {'X': X, 'img': img, 'cam': cam})
        im = img.convert('RGB')
        from PIL import ImageChops
        box = ImageChops.difference(im, Image.new('RGB', im.size, (236, 232, 224))).getbbox() or (0, 0) + im.size
        w = max(box[2] - box[0], (box[3] - box[1]) * TILE[0] / (TILE[1] - 52)) * 1.15   # trimmed to what is drawn,
        h = w * (TILE[1] - 52) / TILE[0]                                                 # in the tile's shape
        cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
        from PIL import ImageOps
        pad = 2000                                                                       # never past the edge
        im = ImageOps.expand(im, border=pad, fill=(236, 232, 224))
        im.crop((int(cx - w / 2) + pad, int(cy - h / 2) + pad, int(cx + w / 2) + pad, int(cy + h / 2) + pad)).save(out)


