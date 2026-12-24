"""kittests_store: the tool audit's tests (Sam, 2 Dec 2026: only the newest tools for new films; old things moved to
the store, never deleted; notes/tool-audit-list.md).

MAP
  audiokit_same_as_mossad_audio() .. the kit's sound file gives exactly the sound of the finished film's file it was
                                     copied from (load, line, speech, pauses, master, limit_check, write_wav)
  new_film_kit_loads_no_old_film() .. the template, voices.py and signoff.py load no finished film's own file (the
                                     template loaded Mossad's two files until 3 Dec); the old template is caught
  caption_scale_without_old_film() .. a caption on a full-size picture is drawn at the picture's scale with no old
                                     film loaded (it read Burnham's film file for its scale: small, at the top)
"""
import ast
import os
import subprocess
import tempfile

from kittests import have, HERE, test

NEW_FILM_KIT = ('satire_template', 'film_plan', 'voices', 'signoff', 'audiokit')


def film_loads(src):
    """The finished films' own files a piece of code loads by name (imports anywhere in it, import_module/__import__
    with a written name): freeze.FILM decides what is a film's own file."""
    import freeze
    got = set()
    for n in ast.walk(ast.parse(src)):
        names = []
        if isinstance(n, ast.Import):
            names = [a.name for a in n.names]
        elif isinstance(n, ast.ImportFrom) and n.module and n.level == 0:
            names = [n.module]
        elif (isinstance(n, ast.Call) and getattr(n.func, 'attr', getattr(n.func, 'id', None)) in
              ('import_module', '__import__') and n.args and isinstance(n.args[0], ast.Constant)):
            names = [str(n.args[0].value)]
        got |= {m.split('.')[0] for m in names if freeze.FILM.match(m.split('.')[0])}
    return got


@test
def audiokit_same_as_mossad_audio():
    """Tool audit stage 2 (3 Dec): the template, voices.py and signoff.py took their sound from mossad_audio.py and
    burnham_film.py, two finished films' files. audiokit now holds the same functions, copied word for word; on two
    real takes every step must give the same samples, so moving the films' files to the store changes no sound."""
    import numpy as np
    import audiokit as K
    import burnham_film
    import mossad_audio as M
    same = []
    K.KEEP_ENDS = False                                  # the one step the kit has added since (24 Dec; kittest word_ends_kept)
    for name in ('disgraced-h1', 'disgraced-h2'):
        path = os.path.join(HERE, 'audio', name + '.m4a')
        a, b = M.line(name), K.line(name)
        same.append(np.array_equal(burnham_film.load(path), K.load(path)))
        same.append(np.array_equal(a, b))
        same.append(M.pauses(a, 0.12) == K.pauses(b, 0.12))
        same.append(np.array_equal(M.speech(a), K.speech(b)) if hasattr(M.speech(a), 'shape')
                    else M.speech(a) == K.speech(b))
    mix = np.concatenate([M.line('disgraced-h1'), np.zeros(K.SR // 2), M.line('disgraced-h2')])
    same.append(all(np.array_equal(x, y) for x, y in zip(M.master(mix), K.master(mix))))   # (sound, gain)
    same.append(M.limit_check(mix) == K.limit_check(mix))
    d = tempfile.mkdtemp()
    M.write_wav(os.path.join(d, 'm.wav'), mix[:K.SR])
    K.write_wav(os.path.join(d, 'k.wav'), mix[:K.SR])
    same.append(open(os.path.join(d, 'm.wav'), 'rb').read() == open(os.path.join(d, 'k.wav'), 'rb').read())
    K.KEEP_ENDS = True
    K.CACHE.clear()
    return all(same), f'{sum(same)} of {len(same)} steps give the same samples'


@test
def new_film_kit_loads_no_old_film():
    """Tool audit (Sam, 2 Dec: "ensure that all future films are not touching old ideas and old code"): the files a new
    film is built from load no finished film's own file. The template before 3 Dec loaded mossad.py and
    mossad_audio.py, voices.py and signoff.py burnham_film.py: that old template must be caught. (Only their own
    loads for now; the kit files they load are cleared one by one in stage 2: notes/tool-audit-list.md, list B.)"""
    now = {m: sorted(film_loads(open(os.path.join(HERE, m + '.py')).read())) for m in NEW_FILM_KIT}
    old = subprocess.run(['git', 'show', have('a33b8e9e86b55548d2a931ad026e23919d5819ac') + ':source/satire_template.py'], cwd=HERE, capture_output=True,
                         text=True).stdout
    caught = sorted(film_loads(old)) if old else None
    ok = not any(now.values()) and caught == ['mossad', 'mossad_audio']
    return ok, f'now: {now}; old template caught: {caught}'


@test
def caption_scale_without_old_film():
    """Tool audit stage 2 (3 Dec): subtitles.draw took the picture's scale from burnham.py (a finished film's file) and
    fell back to 1 without it, so the template's caption came out half size near the top once the template stopped
    loading Burnham. In a fresh process with no old film loaded, a caption on a 2x picture must match the same caption
    drawn with burnham loaded (the old way), and the old fallback (scale 1) must differ."""
    code = ('import sys; sys.path.insert(0, %r)\n'
            'import hashlib, subtitles as S\nfrom PIL import Image\n'
            '{pre}\nim = Image.new("RGBA", (2160, 3840), (200, 190, 170, 255)); S.draw(im, "This is a template line.")\n'
            'print(hashlib.md5(im.tobytes()).hexdigest())') % HERE
    run = lambda pre: subprocess.run(['python3', '-c', code.format(pre=pre)], capture_output=True, text=True).stdout.strip()
    new, old = run(''), run('import burnham')
    flat = subprocess.run(['python3', '-c', code.format(pre='').replace('S.draw(im, "This', 'S.draw(im, ss=1, text="This')],
                          capture_output=True, text=True).stdout.strip()
    ok = bool(new) and new == old and flat != new
    return ok, f'no old film = with burnham: {new == old}; scale 1 differs (the fault): {flat != new}'


def old_film(name):
    """A finished film's own file for a same-as test: from source/ while it is still there, else its copy in the
    store (store/source/, put on the path only for this load). Only these tests may load the store."""
    import importlib
    import sys
    try:
        return importlib.import_module(name)
    except ImportError:
        st = os.path.join(os.path.dirname(HERE), 'store', 'source')
        sys.path.append(st)
        try:
            return importlib.import_module(name)
        finally:
            sys.path.remove(st)


# Kit files cleared of finished films' code in stage 2 (3 Dec): each must load none (places.py's Blessed bench,
# BENCH below, is the next step: it compares the kit with Blessed's frames).
CLEARED_KIT = ('limbs', 'setparts', 'audiokit', 'subtitles', 'places_parts', 'places_outside', 'places_rooms',
               'places_tables', 'testpeople', 'lying_c', 'lying_flat', 'mounts', 'seascape', 'fxsprites', 'flashes')
BENCH = {'places': ('_film_sets', 'replicate', 'picture')}


@test
def lifted_kit_loads_no_old_film():
    """Tool audit stage 2 (3 Dec): limbs.py loaded Pee Pee and Cry Minister (the October tryouts, now in the store),
    the places kit Remakes' and Blessed's sets (now setparts.py), subtitles.py Press Secretary (now audiokit). Each
    cleared kit file loads no finished film's own file; places.py none outside its Blessed bench; the five posted
    films' own files take sound from audiokit and ink from ink.py. The old limbs.py (before 3 Dec) must be caught."""
    import ast
    now = {m: sorted(film_loads(open(os.path.join(HERE, m + '.py')).read())) for m in CLEARED_KIT}
    src = open(os.path.join(HERE, 'places.py')).read()
    tree = ast.parse(src)
    rest = '\n\n'.join(ast.get_source_segment(src, n) for n in tree.body
                       if not (isinstance(n, ast.FunctionDef) and n.name in BENCH['places']))
    now['places (outside the bench)'] = sorted(film_loads(rest))
    for m, gone in (('milburn', 'burnham_film mossad_audio'), ('milburn_voice', 'burnham_film mossad_audio'),
                    ('patriots5', 'burnham_film mossad_audio'), ('gta_cars', 'ed'), ('milburn_props', 'ed'),
                    ('milburn_sets', 'ed'), ('milburn_forest', 'ed prepper_fx'), ('gta_opener', 'flying_whales_sea'),
                    ('gta_rehearse', 'ed flying_whales_fx prepper_cast'), ('gta_shots58', 'prepper_cast')):
        now[m] = sorted(film_loads(open(os.path.join(HERE, m + '.py')).read()) & set(gone.split()))
    old = subprocess.run(['git', 'show', 'fc3e8a9e:source/limbs.py'], cwd=HERE, capture_output=True, text=True).stdout
    caught = sorted(film_loads(old)) if old else None
    ok = not any(now.values()) and caught == ['cryminister', 'peepee']
    return ok, f'{ {k: v for k, v in now.items() if v} or "all clear"}; old limbs caught: {caught}'


@test
def setparts_same_as_the_films():
    """Tool audit stage 2 (3 Dec): setparts.py holds Remakes' and Blessed's set helpers word for word. Each one, given
    the same input, must give exactly the film file's answer: colours, the level camera, the shapes, and clump, sign
    and gavel drawn on a picture (the same to the pixel). A changed copy must be caught (dk with another share)."""
    import hashlib
    import random
    from PIL import Image
    import body
    import setparts as SP
    RS, BS = old_film('remakes_sets'), old_film('blessed_sets')
    r = random.Random(7)
    same = []
    for _ in range(20):
        a, b = tuple(r.randrange(256) for _ in range(3)), tuple(r.randrange(256) for _ in range(3))
        u = r.random()
        same += [SP.mix(a, b, u) == RS.mix(a, b, u), SP.dk(a, u) == RS.dk(a, u), SP.dk(a) == RS.dk(a)]
    L1, L2 = SP.Level(1.6, 850, 1500), RS.Level(1.6, 850, 1500)
    same += [L1.p(0.7, 6.0, 1.2) == L2.p(0.7, 6.0, 1.2), L1.ppm(4) == L2.ppm(4), L1.d_at(1400) == L2.d_at(1400)]
    pts = SP.quad(10, 20, 300, 400)
    same += [pts == RS.quad(10, 20, 300, 400), SP.wob(pts, 3.0, 5) == RS.wob(pts, 3.0, 5),
             SP.blob(500, 600, 200, 120, seed=3) == RS.blob(500, 600, 200, 120, seed=3),
             SP.blob(500, 600, 200, 120, seed=3, flat_bottom=True) == RS.blob(500, 600, 200, 120, seed=3, flat_bottom=True)]

    def pic(draw):
        im = Image.new('RGBA', (1080, 1920), (230, 226, 220, 255))
        draw(im, body.Pen(im, body.Cam(1.0, 540, 960)), body.Cam(1.0, 540, 960))
        return hashlib.md5(im.tobytes()).hexdigest()
    for M in (SP, RS):
        M._pics = [pic(lambda im, p, c: M.clump(p, 540, 700, 260, 180, (90, 140, 70), 4)),
                   pic(lambda im, p, c: M.clump(p, 300, 1200, 120, 90, (60, 110, 60), 9, marks=False, shade=False))]
    for M in (SP, BS):
        M._pics2 = [pic(lambda im, p, c: M.sign(im, c, 'CROWN COURT', 540, 500, 700, (40, 40, 44))),
                    pic(lambda im, p, c: M.gavel(p, 540, 1000, 2.6)),
                    pic(lambda im, p, c: M.gavel_block(p, 540, 1400))]
    same += [SP._pics == RS._pics, SP._pics2 == BS._pics2]
    keep = SP.dk                                       # a copy changed by a hair (a darker shade) must be told apart
    SP.dk = lambda c, k=0.75: keep(c, k * 0.97)
    try:
        changed = pic(lambda im, p, c: SP.clump(p, 540, 700, 260, 180, (90, 140, 70), 4)) != RS._pics[0]
    finally:
        SP.dk = keep
    return all(same) and changed, f'{sum(same)} of {len(same)} answers the same; a changed copy caught: {changed}'


@test
def syllable_beats_same_as_press_secretary():
    """Tool audit stage 2 (3 Dec): the subtitles time their pieces by the syllable beats, which they took from Press
    Secretary's film file; audiokit.syllable_beats is the same code. On two real takes, cut into their stretches of
    speech, both give exactly the same moments; a wrong stretch list gives different ones (the test can fail)."""
    import audiokit as K
    PS = old_film('press_secretary')
    same, n = [], 0
    for name in ('disgraced-h1', 'disgraced-h2'):
        v = K.line(name)
        runs = K.pauses(v, 0.12)
        a, b = PS._syllable_beats(v, runs), K.syllable_beats(v, runs)
        n += len(b)
        same.append(list(a) == list(b) and len(b) > 3)
    v = K.line('disgraced-h1')
    told = K.syllable_beats(v, [(0.0, 0.5)]) != K.syllable_beats(v, K.pauses(v, 0.12))
    return all(same) and told, f'both takes the same: {all(same)} ({n} beats); another stretch list differs: {told}'


@test
def stored_files_out_of_reach():
    """Tool audit (Sam, 2 Dec: moved, never deleted): every file the store's register lists is in store/source/ and
    no longer in source/, so no film or kit file can load it by accident (the full guards are stage 4)."""
    import re
    root = os.path.dirname(HERE)
    reg = open(os.path.join(root, 'store', 'REGISTER.md'), encoding='utf-8').read()
    names = re.findall(r'^\| `(\w+)\.py`', reg, re.M)
    stored = [n for n in names if os.path.exists(os.path.join(root, 'store', 'source', n + '.py'))]
    live = [n for n in names if os.path.exists(os.path.join(HERE, n + '.py'))]
    return len(stored) == len(names) and not live and len(names) > 60, \
        f'{len(stored)} of {len(names)} registered files in the store; still in source/: {live or "none"}'


@test
def testpeople_same_as_the_films():
    """Tool audit stage 2 (3 Dec): lying.py's three test people (Poker Mon's players), lying_flat's Vance (Ad-Vanced
    Notice) and mounts.py's rider Zack (Bingo Bingo) came from finished films' cast files; testpeople.py holds the
    same descriptions, value for value (the horse frames and the 20 lying panels drew the same to the pixel on 3 Dec).
    A changed value must be caught."""
    import testpeople as TP
    PC, AC, PO = old_film('poker_mon_cast'), old_film('ad_vanced_notice_cast'), old_film('polanski')
    pairs = [(TP.PEOPLE[n], PC.PEOPLE[n]) for n in ('P1', 'LADY', 'MAGNATE')]
    pairs += [(TP.VANCE, AC.CAST['vance']), (TP.ZACK, PO.ZACK)]
    same = [a == b for a, b in pairs]
    caught = dict(TP.ZACK, skin=(241, 202, 176)) != PO.ZACK
    return all(same) and caught, f'{sum(same)} of {len(same)} people the same; a changed one caught: {caught}'


def _seascape_and_fxsprites_same_as_flying_whales():
    """Tool audit stage 2 (3 Dec): Grand Theft Autism's opening painted Flying Whales' sea and its chase drew Flying
    Whales' fire and smoke; seascape.py and fxsprites.py hold the same code (13 of the film's frames drew the same to
    the pixel on 3 Dec). The sea at two moments, with a fire's glow, and a fireball, a fire and smoke puffs must be
    exactly the film's; a sea with one band's colour changed must be caught."""
    import hashlib
    import numpy as np
    import fxsprites as FX
    import seascape as S
    OS, OF = old_film('flying_whales_sea'), old_film('flying_whales_fx')
    h = lambda im: hashlib.md5(np.asarray(im).tobytes()).hexdigest() if im is not None else None
    sp = lambda s: (h(s.img), tuple(s.xy)) if s else None
    same = []
    for t in (0.0, 2.5):
        same.append(h(S.paint(t, ss=1)) == h(OS.paint(t, ss=1)))
    same.append(h(S.paint(1.0, glows=[((0.0, 40.0, 6.0), 0.8, 12.0)], ss=1)) ==
                h(OS.paint(1.0, glows=[((0.0, 40.0, 6.0), 0.8, 12.0)], ss=1)))
    for M in (FX, OF):
        puffs = [M.Puff(0.0, np.array([0.0, 40.0, 2.0]), np.array([0.5, 0.0, 1.0]), 0.6, 0.8, 3.0, 4.0, 'smoke', 3)]
        M._got = [sp(M.fireball_sprite(S.CAM, np.array([0.0, 40.0, 3.0]), 4.0, 0.6, 21, 40.0)),
                  sp(M.fire_sprite(S.CAM, np.array([0.0, 40.0, 0.2]), np.array([0, 1.0, 0]), 1.6, 2.4, 1.3, 5, 40.0)),
                  sp(M.puffs_sprite(S.CAM, puffs, 1.2, 40.0))]
    same.append(FX._got == OF._got and all(FX._got))
    keep = list(S.SKY)
    S.SKY[3] = (S.SKY[3][0], (215, 120, 152))
    try:
        S.base.cache_clear() if hasattr(S.base, 'cache_clear') else None
        caught = h(S.paint(0.0, ss=1)) != h(OS.paint(0.0, ss=1))
    finally:
        S.SKY[:] = keep
        S.base.cache_clear() if hasattr(S.base, 'cache_clear') else None
    return all(same) and caught, f'{sum(same)} of {len(same)} pictures the same; a changed sky caught: {caught}'


def _flashes_same_as_prepper():
    """Tool audit stage 2 (3 Dec): Milburn's forest drew its gunfire with Prepper Minister's flash and tracer
    (prepper_fx.py, through burnham's pen); flashes.py holds the same code with that pen (8 gunfire frames of the film
    drew the same to the pixel on 3 Dec). Yellow and cobalt flashes and a tracer through the forest's own camera must be
    exactly Prepper's; a flash drawn one seed off must be caught."""
    import hashlib
    from PIL import Image
    import flashes as K
    import milburn_forest as MF
    PF = old_film('prepper_fx')
    cam = MF._FxCam(40.0)

    def pic(M, seed=3):
        im = Image.new('RGBA', (2160, 3840), (40, 60, 40, 255))
        M.flash(im, cam, (1.0, 1.6, 9.0), 0.5, seed)
        M.flash(im, cam, (-1.5, 1.2, 14.0), 0.7, seed + 1, col='blue')
        M.tracer(im, cam, (3.0, 1.8, 20.0), (-4.0, 1.5, 4.0), 0.4)
        return hashlib.md5(im.tobytes()).hexdigest()
    same = pic(K) == pic(PF)
    caught = pic(K, 4) != pic(PF)
    return same and caught, f'the same flashes and tracer: {same}; one seed off caught: {caught}'


def fresh(name):
    """Run one of this file's checks in a fresh process (ok, detail): earlier tests in a full run leave shared state
    behind (gta_opener re-colours the kit sea once loaded; another test sets burnham's scale), so a same-as check of
    two copies is only fair from a clean start (both failed in the 3 Dec full run, passed alone)."""
    code = ('import sys; sys.path.insert(0, %r)\nimport kittests_store as K\nok, d = K.%s()\n'
            'print("OK" if ok else "NO"); print(d)') % (HERE, name)
    r = subprocess.run(['python3', '-c', code], capture_output=True, text=True, cwd=HERE)
    out = r.stdout.strip().splitlines()
    if not out or out[-2:-1] not in (['OK'], ['NO']):
        return False, 'crashed: ' + (r.stderr.strip().splitlines() or ['no output'])[-1]
    return out[-2] == 'OK', out[-1]


@test
def seascape_and_fxsprites_same_as_flying_whales():
    """Tool audit stage 2 (3 Dec): GTA's sea and fire from the kit (seascape.py, fxsprites.py) are exactly Flying
    Whales' (the sea at two moments and with a glow; a fireball, a fire, smoke); a changed sky is caught. In a fresh
    process: see fresh()."""
    return fresh('_seascape_and_fxsprites_same_as_flying_whales')


@test
def flashes_same_as_prepper():
    """Tool audit stage 2 (3 Dec): Milburn's gunfire from the kit (flashes.py) is exactly Prepper's flash and tracer;
    one seed off is caught. In a fresh process: see fresh()."""
    return fresh('_flashes_same_as_prepper')


FINISHED_OWN = ('brexit_is_done', 'disgraced')    # finished films' own files that freeze.FILM does not name


def old_side_users(sources):
    """{file: why} for code that loads people_before (the old sides of the people kit's switches) and is neither a
    finished film's own file, a kit test, nor castsheet's self-test of Lucia (a posted film's saved example)."""
    import freeze
    out = {}
    for name, src in sources.items():
        if 'people_before' not in src or name in ('people_before', 'castsheet') or name.startswith('kittests'):
            continue
        loads = set()
        for n in ast.walk(ast.parse(src)):
            if isinstance(n, ast.Import):
                loads |= {a.name for a in n.names}
            elif isinstance(n, ast.ImportFrom) and n.module:
                loads.add(n.module)
            elif (isinstance(n, ast.Call) and getattr(n.func, 'id', getattr(n.func, 'attr', None)) == '__import__'
                  and n.args and isinstance(n.args[0], ast.Constant)):
                loads.add(str(n.args[0].value))
        if 'people_before' not in loads:
            continue
        if freeze.FILM.match(name) or name.startswith(FINISHED_OWN):
            continue
        out[name] = 'loads people_before (the old way) but is not a finished film\'s own file'
    return out


RETIRED = ('arm_depth', 'arm_r22', 'body_r1', 'grin_scaled', 'hair_grown', 'hair_solid', 'knee_cloth', 'one_line',
           'real_tie', 'tip3d', 'turned_r6', 'seat_r7', 'pony_edge', '_new', 'new_film', 'crowd_defaults', 'crowd_sex')
STORE = ('huang_hair3d', 'huangderful')   # a finished film's own files freeze.FILM does not name (Huang-derful's)
_LIST = __import__('re').compile(r'(^|_)BEFORE($|_)')


def old_side_tables(sources):
    """{file: [why]} for a kit file (not a finished film's own, a store copy, a kit test or people_before) that keeps
    a list of films drawn the old way (a module-level BEFORE table: a tuple, list, set or dict) or asks a person for
    a retired new-film switch (RETIRED: a .get / .pop / ['...'] / 'x' in ...)."""
    import freeze
    out = {}
    for name, src in sources.items():
        if (name.startswith('kittests') or name == 'people_before' or freeze.FILM.match(name)
                or name.startswith(FINISHED_OWN + STORE)):
            continue
        try:
            tree = ast.parse(src)
        except SyntaxError:
            continue
        why = []
        for n in tree.body:
            for tg in (n.targets if isinstance(n, ast.Assign) else [n.target] if isinstance(n, ast.AnnAssign) else []):
                if (isinstance(tg, ast.Name) and _LIST.search(tg.id)
                        and isinstance(n.value, (ast.Tuple, ast.List, ast.Set, ast.Dict, ast.Call, ast.BinOp))
                        and not (isinstance(n.value, ast.Call) and getattr(n.value.func, 'id', '') not in
                                 ('frozenset', 'set', 'tuple', 'dict'))):
                    why.append(f'line {n.lineno}: a list of films drawn the old way ({tg.id})')
        for n in ast.walk(tree):
            key = None
            if (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in ('get', 'pop', 'setdefault')
                    and n.args and isinstance(n.args[0], ast.Constant)):
                key = n.args[0].value
            elif isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Constant):
                key = n.slice.value
            elif isinstance(n, ast.Compare) and isinstance(n.left, ast.Constant) and any(isinstance(o, ast.In) for o in n.ops):
                key = n.left.value
            if isinstance(key, str) and key in RETIRED:
                why.append(f"line {n.lineno}: asks for the retired switch '{key}'")
        if why:
            out[name] = why
    return out


@test
def old_sides_only_for_finished_films():
    """One kit route (Dumbsday lessons 2, Sam's Y, 20 Dec; his plan of 20 Nov, notes/one-route-kit.md; first built in
    tool audit chat 4, 3 Dec: "ensure that all future films are not touching old ideas and old code"). The kit has
    ONE drawing for everyone: no kit file keeps a list of films drawn the old way (people's BEFORE_* lists, hair3d's,
    acting's FILMS_BEFORE_SET, the checks' excuses) or asks a person for a new-film switch (RETIRED; a person not
    loaded through people.load fell back to the old drawing: Dumbsday's nods drew bald crowns); people_before is loaded
    only by finished films' own files; the kits load no finished film's file. And on Dumbsday's own people (Thor,
    Reed, Steve: standing turned with a nod, seated) and a crowd, a new film, the same file under a finished film's
    name and the same people built by hand draw identically (note 62, Sam 6 Dec, crowd members "from an old body
    kit": two crowd members are in the probe; this test took over new_film_people_all_new), and at the change
    (ONE_ROUTE_AT) a new film drew exactly as the old kit did (the change altered nothing a new film draws; compared at
    the change, not with today, so later kit improvements never trip it: Dumbsday lessons chat 2c, 20 Dec). The old
    way (the main line before, ONE_ROUTE_BEFORE) must fail the same probe. Both saved probes are kept in
    notes/learn/dumbsday-lessons/route-probe-before.json and route-probe-at.json. Never waived (kitmarks.NEVER_KNOWN)."""
    import glob
    import json
    import kittests_dumbsday_lessons as KD
    srcs = {os.path.basename(p)[:-3]: open(p, encoding='utf-8').read() for p in glob.glob(os.path.join(HERE, '*.py'))}
    bad = []
    tables = old_side_tables(srcs)
    if tables:
        bad.append('old sides in the kit: ' + '; '.join(f'{k}: {", ".join(v[:3])}' for k, v in sorted(tables.items())))
    users = old_side_users(srcs)
    if users:
        bad.append(f'the old way loaded by {sorted(users)}')
    for kit in ('people', 'places', 'acting', 'catalogue', 'rough'):
        films = film_loads(srcs[kit])
        if films:
            bad.append(f'{kit} loads finished films\' files: {sorted(films)}')
    caught = (old_side_users({'places': srcs['places'] + '\nimport people_before\n'}),
              old_side_tables({'places': srcs['places'] + "\nBEFORE_X = ('milburn',)\n"}),
              old_side_tables({'limbs': srcs['limbs'] + "\ndef f(sp):\n    return sp.get('one_line')\n"}))
    if not all(caught):
        bad.append(f'a planted old side was not caught: {[bool(c) for c in caught]}')
    probe = KD._route_probe(os.path.join(HERE, '..', 'story', 'dumbsday-people.txt'))
    if route_faults_ := KD.route_faults(probe):
        bad.append('routes differ today: ' + '; '.join(route_faults_))
    saved = {}
    for key, commit in (('before', KD.ONE_ROUTE_BEFORE), ('at', KD.ONE_ROUTE_AT)):
        keep = os.path.join(HERE, '..', 'notes', 'learn', 'dumbsday-lessons', f'route-probe-{key}.json')
        try:
            got = json.load(open(keep))
        except (OSError, ValueError):
            got = None
        if not got or got.get('commit') != commit:
            probe_ = KD._probe_at(commit)
            if probe_ is None:
                bad.append(f'COULD NOT TEST the {key} way: {commit} is not in this copy')
                got = None
            else:
                got = dict(commit=commit, probe=probe_)
                os.makedirs(os.path.dirname(keep), exist_ok=True)
                json.dump(got, open(keep, 'w'), indent=1)
        saved[key] = got and got['probe']
    before, at = saved['before'], saved['at']
    old_faults = KD.route_faults(before) if before else []
    if before and not old_faults:
        bad.append('the old way passed the probe (it proves nothing)')
    if at and KD.route_faults(at):
        bad.append('routes differed at the change: ' + '; '.join(KD.route_faults(at)))
    if before and at and before['film'][:-1] != at['film'][:-1]:
        bad.append('at the change, a new film drew differently from the old kit: '
                   f'{sum(a != b for a, b in zip(before["film"], at["film"]))} drawings')
    return not bad, '; '.join(bad) or (f'one route: no old lists or switches in the kit; Dumbsday\'s people and a crowd '
                                        f'drawn {len(probe["film"]) - 1} ways alike by every route; at the change a new '
                                        f'film drew as the old kit did; the old way failed ({"; ".join(old_faults)})')
