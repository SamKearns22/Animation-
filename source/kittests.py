#!/usr/bin/env python3
"""kittests: the few kit tests that have caught a real fault (Sam, 24 Dec: "take out every single check that ... has not
caught anything for the last 10 films ... only keep what creates quality, economical films"). 6 of 571 stayed; the rest
are in git before 24 Dec. A new one only on Sam's Y, and it goes again if ten films pass without a catch.

MAP
  body_check_back_view()
  crowd_mix_sits_on_the_bench()
  dearest_things_named()
  early_move_size()
  finder_reaches_shared_nod()
  knee_one_shape()
  main() ........... python3 source/kittests.py [WORD] [--stale] [--names a,b]

    python3 source/kittests.py            all of them
    python3 source/kittests.py WORD       only the tests whose name contains WORD
"""
import re
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
for _k in ('BODYCHECK', 'SENDGATE_ALL'):
    os.environ.setdefault(_k, '1')
sys.path.insert(0, HERE)

TESTS = []


def test(fn):
    TESTS.append(fn)
    return fn


def _as_seen(commit, code, now, timeout=900):
    """Run `code` on a film exactly as Sam saw it: every source file from `commit` (the film's own timing, poses and
    kit as they were), with only the check under test taken from today (`now`: {name in the old copy: today's file}).
    A replay that mixes today's kit into an old film tests a drawing Sam never saw (chain A chat 6: GTA chat 43's
    "25% slower" moved v3's Jason to another pose, so the back-view check lost 1.3 s and found a head that wasn't
    missing). Returns the finished process (stdout, stderr, returncode), or None if the commit is not in this copy."""
    import shutil
    import subprocess
    import tempfile
    tmp = tempfile.mkdtemp()
    try:
        tar = subprocess.run(['git', 'archive', commit, 'source', 'story'], cwd=os.path.dirname(HERE),
                             capture_output=True).stdout
        if not tar:
            return None
        subprocess.run(['tar', '-x', '-C', tmp], input=tar, check=True)
        src = os.path.join(tmp, 'source')
        for dest, mine in now.items():
            shutil.copy(os.path.join(HERE, mine), os.path.join(src, dest))
        return subprocess.run([sys.executable, '-c', f'import sys; sys.path.insert(0, {src!r}); ' + code], cwd=src,
                              capture_output=True, text=True, timeout=timeout)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _seen_faults(commit, shot, times):
    """Today's body check (humancheck.py) on a film's shot exactly as Sam saw it (_as_seen): [(t, who, kind, text)].
    Old copies record no 'head' drawings (that hook came in GTA chat 20), so their 'head' faults are left out.
    Raises RuntimeError when the version is missing or its replay crashed (a test that cannot run says so)."""
    import json
    code = ('import json, gta_rehearse as G, humancheck as HC\nout = []\nfor t in %r:\n    HC.frame_begin(); G.%s(t)\n'
            '    out += [list(x) for x in HC.frame_end(t)]\nprint("FAULTS " + json.dumps(out))' % (tuple(times), shot))
    r = _as_seen(commit, code, {'humancheck.py': 'humancheck.py'})
    if r is None:
        raise RuntimeError(f'COULD NOT TEST: {commit} is not in this copy\'s history')
    line = next((ln for ln in r.stdout.splitlines() if ln.startswith('FAULTS ')), None)
    if line is None:
        raise RuntimeError(f'{commit} replay crashed: {r.stderr.strip().splitlines()[-1:]}')
    return [tuple(x) for x in json.loads(line[7:]) if x[2] != 'head']


V3_COMMIT = '9067f25d'                  # GTA animatic v3 as Sam saw it (chat 26): Jason's back at 15.4 and 18.3 s


V3_BACK = (1.3, 4.2)                    # shot 4's own clock (film 15.4 F1, 18.3 F5)


BREXIT_POSTED_SMALL = ('shot 2 kemi: the nod at 17.55 s', 'shot 2 kemi: the nod at 18.64 s', 'shot 2 kemi: the nod at 22.82 s',
                       'shot 3 blair: the preen at 28.83 s', 'shot 3 blair: the nod at 32.48 s')


def _as_posted(now):
    """The move-size lines on the posted Brexit film that are NOT the four small moves it shipped with."""
    return [x for x in now if not (x.startswith(BREXIT_POSTED_SMALL) and 'a viewer sees no' in x)]


@test
def body_check_back_view():
    """GTA v3 F1, F5, F7 (chat 27; changed chat 28 after Sam, 21 Nov: "a great shot but a broken drawing"): a person
    seen big from behind must be DRAWN to read from behind; the camera of an approved shot never moves. The body check
    must flag Jason's back in animatic v3's shot 4 (15.4 and 18.3 s) with advice that points at the drawing (never
    "choose another camera"), flag a big flat figure drawn from behind and pass the same figure from the front."""
    from PIL import Image
    import posegallery as PG
    import body as B
    import views as V
    import humancheck as HC
    old = [x for x in _seen_faults(V3_COMMIT, 'shot4', V3_BACK) if x[1] == 'Jason' and x[2] == 'back view']
    said = ' '.join(str(v) for x in old for v in x[3:])
    to_drawing = 'DRAWING' in said and 'another camera' not in said
    flat = {}
    for deg in (0.0, 180.0):
        HC.frame_begin()
        V.person(Image.new('RGBA', (1080, 1920)), B.Cam(1.0, 540, 960), 540, 500, 0.6, PG.MODEL, 0.0, deg,
                 V.standing(PG.MODEL))
        flat[deg] = [x for x in HC.frame_end(0.0) if x[2] == 'back view']
    ok = len(old) == 2 and to_drawing and flat[180.0] and not flat[0.0]
    return ok, (f'v3 Jason back views: {len(old)} of 2; advice points at the drawing: {to_drawing}; big figure from '
                f'behind flagged: {bool(flat[180.0])}, from the front: {bool(flat[0.0])}')


@test
def early_move_size():
    """Open Wounds chat 35 (Sam's Y, 26 Nov; saved example: notes/ledger/brexit-is-done/checks.jsonl, pre-flight 26 Nov
    18:57: "MOVE SIZE: shot 2 kemi: the chin up at 9.89 s moves the head 3 px ... the nod at 17.55 s ... 8 px ... shot
    3 blair: the preen at 28.83 s ... 12 px ... the nod at 32.48 s ... 15 px", caught only at pre-flight, ten rounds
    after the moves were written 'small' and 'curt'). The early check measures a head move the moment it is new or
    changed: with those four old amounts it must flag all four, with the film's own amounts none; a second early pass
    over moves it has already measured measures nothing; and the 'curt'/'small' rows each get their own line."""
    import acting as A
    import movesize as MS
    import brexit_is_done as F
    real = A.load
    OLD = {('2', 'chin up'): 0.4, ('2', 'nod', '"job"'): 1.2, ('3', 'preen'): 1.0, ('3', 'nod', '"Hague"'): 0.8}

    def four(film, old):
        d = real(film)
        for key in ('2', '3'):
            b = d['shots'][key]
            keep = []
            for m in b['body']:
                for k, v in OLD.items():
                    if k[0] == key and m['move'] == k[1] and (len(k) < 3 or k[2] in str(m['a'])):
                        keep.append(dict(m, amount=v) if old else m)
            b['body'] = keep
        d['shots'] = {k: d['shots'][k] for k in ('2', '3')}
        return d
    try:
        A.load = lambda f: four(f, True)
        F._MOVES.clear()
        before, n0 = MS.early('brexit-is-done', seen=set(), save=False)
        A.load = lambda f: four(f, False)
        F._MOVES.clear()
        now, n1 = MS.early('brexit-is-done', seen=set(), save=False)
        seen = set()
        d = A.load('brexit-is-done')
        for key in d['shots']:
            b = A.block_for(d, key)
            seen |= {MS._sig(b['shot'], b.get('who') or key, m) for m in b['body'] if m['move'] in MS.HEAD_MOVES}
        again, n2 = MS.early('brexit-is-done', seen=seen, save=False)
        words = MS.wording('brexit-is-done')
    finally:
        A.load = real
        F._MOVES.clear()
    curt = [w for w in words if 'curt nod' in w]
    return (len(before) == 4 and not _as_posted(now) and n2 == 0 and curt,
            f'old amounts: {len(before)} of 4 flagged; the film now: {now}; measured again: {n2}; curt line: {bool(curt)}')


@test
def dearest_things_named():
    """Cost audit (Sam, 21 Nov: "audit every last thing done in order to find the most expensive things and run it
    through the proposal route"): GTA's record filed 69% of its cost as "other". Every dollar of a chat must now carry a
    plain name (thinking, writing code, reading notes, critique helpers ...) that adds up to the bill, the film's GTA
    code (gta_*.py) counts as film code, and the five dearest open as proposals that pass the route's own check."""
    import glob as G
    import io
    import contextlib
    import stepcost
    import dearest
    out = []
    fr = stepcost._film_paths('grand-theft-autism')
    if not fr.search('python3 source/gta_rehearse.py'):
        out.append("GTA's gta_*.py files are not counted as the film's own code")
    mine = sorted(G.glob(os.path.expanduser('~/.claude/projects/*/*.jsonl')), key=os.path.getmtime)
    for p in ['tests/stepcost-transcript.jsonl'] + mine[-1:]:
        sp = stepcost.split(os.path.join(os.path.dirname(HERE), p) if not p.startswith('/') else p, 'grand-theft-autism')
        if not sp or not sp.get('named'):
            out.append(f'{p}: no named split')
            continue
        if abs(sum(sp['named'].values()) - sum(sp['origins'].values())) > 1.0:
            out.append(f'{p}: the named parts do not add up to the bill')
        if sp['named'].get('other tool results', 0) + sp['named'].get('unexplained', 0) > 10:
            out.append(f'{p}: over 10% still unnamed')
    with contextlib.redirect_stdout(io.StringIO()) as buf:
        ok = dearest.test()
    if not ok:
        out.append('dearest.py test: ' + ' | '.join(ln for ln in buf.getvalue().splitlines() if ln.startswith('FAIL')))
    import ledger                                   # the notes problem: Sam's notes counted from his own words
    n, maybe = ledger.count_notes(os.path.join(os.path.dirname(HERE), 'notes/ledger/sam/negkzryt.md'), 'grand-theft-autism')
    if n < 10:
        out.append(f'GTA chat with 10 of Sam\'s messages counted only {n} notes')
    if not any('gun' in m or 'fires' in m for m in maybe):
        out.append('the gun note Sam gave before (the gun not pointing at the target) is not flagged as a possible repeat')
    return not out, '; '.join(out) or 'every dollar named; five dearest ranked; Sam\'s notes counted, repeats flagged'


@test
def crowd_mix_sits_on_the_bench():
    """Sam's Y, 20 Dec (build chat 15, the crowd mix): every pose of commons_crowd.MIX (upright, legs crossed, leaning
    back, arms folded, chin on hand, reading) passes the sitting kit's checks on the bench at the room's size (hips
    on the cushion, feet on the platform, nothing through the seat or the other leg, a back leaning on the bench's
    back), for men and women of the crowd; about a third read; the heads turn no more than TURN_MAX; the PM at the
    box is drawn at the room's size (CS.PEOPLE), as the MPs."""
    import commons_crowd as C
    import commons_box as K
    import commons_set as CS
    import people
    import sitting as ST
    mps = people.crowds('commons')['mps']
    bad = []
    for i in range(6):
        sp = people.crowd_person(mps, i)
        f = sp.get('height', 1.75) / 1.75 * CS.PEOPLE
        for name, _ in C.MIX:
            bad += [f'MP {i} {name}: {x}' for x in ST.check_frame(C.seated_pose(sp, f, name), 0.0, name)]
    n = 600
    reading = sum('reading' in C.pose_for(i) for i in range(n)) / n
    if not 0.28 <= reading <= 0.38:
        bad.append(f'{reading:.0%} reading (about a third)')
    turn = max(abs(C.head_turn(x, z, 90.0, C.SPEAKER) - 90.0) for x in (-4.0, -2.0) for z in (-12.0, 0.0, 12.0))
    if turn > C.TURN_MAX + 1e-6:
        bad.append(f'a head turned {turn:.0f} degrees')
    sp, cm = K._pm(), K.cam()
    room = K.place(sp, cm)[2]
    keep, CS.PEOPLE = CS.PEOPLE, 1.0
    try:
        kit = K.place(sp, cm)[2]
    finally:
        CS.PEOPLE = keep
    if abs(room / kit - CS.PEOPLE) > 0.03:
        bad.append(f'the PM drawn at {room / kit:.2f} of the kit size (the room: {CS.PEOPLE})')
    return not bad, '; '.join(bad[:4]) or (f'{len(C.MIX)} poses x 6 MPs pass; {reading:.0%} reading; the PM at '
                                           f'{room / kit:.2f} of the kit size')


@test
def knee_one_shape():
    """R7 chat 17 (Sam, 24 Nov: "No bum/circular knees"; 5 Dec: the bum accepted, "Y, finish the seated legs"). The
    seated trousers read as one shape over the knee (solid_seat._knee_cloth, the spec's knee_cloth). Saved example: the
    three faults on the default body tool before it (notes/learn/seated/r7-legs-drape-5dec.jpg, chat 16's 'before'
    rows): side, a V behind the knee; front, a dent at the thigh's end; three-quarter, a notch on the shin's back.
    May upright in all three views: the old drawing (knee_cloth off, drawn by the old code; its knee_faults is the same function as today's) must show a fault in every view
    (proves it red); today's drawing none, and no loose ink. One kit route (20 Dec): every film's seated legs are drawn
    this way (no switch; posted films are kept by their saved copies).
    R7 chat 18 (Sam's marked frame, 6 Dec, Blair crossed: "What's this?", the line between the legs stepping sideways
    where the top shin passes the under knee; May crossed, a loose dark mark): legs crossed, May, Kemi and Blair. With
    chat 17's drawing (solid_seat.CROSS_FIX off) the checks must catch Blair's step (knee_faults) and May's mark
    (crossed_line_faults; since one kit route, 20 Dec, their bodies are the new kit's and the mark falls on Kemi, so
    any of the three); with it on, nothing in any of the three, and no loose ink."""
    import castsheet as CS
    import people
    import sitting as S
    import solid_seat as SO
    from PIL import Image
    from scipy import ndimage
    cast, PP = CS._setup('brexit-is-done', None)
    res = {}
    for yaw in (0, 45, 90):
        sp = dict(cast['may']); sp.update(seat_solid='body', turned_curves=0.0, turned_bust=0.6)
        img = Image.new('RGBA', (1080, 1920), (232, 232, 226, 255))
        s = 0.5 * sp['height'] / 1.75
        PP.V.person(img, PP.B.Cam(2.0, 540, 470), 540, 840 - 928 * s, s, sp, 0.0, yaw, S.pose(sp, 'upright'))
        rgb = img.convert('RGB')
        ink = SO.stray_ink(rgb, sp, where=ndimage.binary_erosion(SO.LAST['shown'], iterations=6))
        res[True, yaw] = (SO.knee_faults(rgb, sp), ink)
    old = [2, 1, 1]          # the old way's faults, worked out once on 6b31c082d (notes/learn/dumbsday-lessons/old-way/results.json)
    for y, n in zip((0, 45, 90), old):
        res[False, y] = (['x'] * n, [])
    red = all(res[False, y][0] for y in (0, 45, 90))
    green = all(not res[True, y][0] and not res[True, y][1] for y in (0, 45, 90))
    posted = True
    cross = {}                                  # R7 chat 18: legs crossed, chat 17's drawing and the fix
    for fix in (False, True):
        SO.CROSS_FIX = fix
        try:
            for who in ('may', 'kemi', 'blair'):
                sp = dict(cast[who]); sp.update(seat_solid='body')
                if 'turned_curves' not in sp:
                    sp.update(turned_curves=0.0, turned_bust=0.6)
                img = Image.new('RGBA', (1080, 1920), (232, 232, 226, 255))
                s = 0.5 * sp['height'] / 1.75
                PP.V.person(img, PP.B.Cam(2.0, 540, 470), 540, 840 - 928 * s, s, sp, 0.0, -45,
                            S.pose(sp, 'cross, knee over knee'))
                rgb = img.convert('RGB')
                ink = SO.stray_ink(rgb, sp, where=ndimage.binary_erosion(SO.LAST['shown'], iterations=6))
                cross[fix, who] = (SO.knee_faults(rgb, sp), SO.crossed_line_faults(), ink)
        finally:
            SO.CROSS_FIX = True
    c_red = bool(cross[False, 'blair'][0]) and any(cross[False, w][1] for w in ('may', 'kemi', 'blair'))
    c_green = all(not any(cross[True, w]) for w in ('may', 'kemi', 'blair'))
    ok = red and green and posted and c_red and c_green
    return ok, ('the old way (kept): ' + '; '.join(f'{y}: {len(res[False, y][0])} fault' for y in (0, 45, 90))
                + ' | knee cloth on: ' + '; '.join(f'{y}: {res[True, y][0] or "clean"}, loose ink {len(res[True, y][1])}'
                                                   for y in (0, 45, 90))
                + f' | crossed, chat 17: Blair step caught {bool(cross[False, "blair"][0])}, a loose mark caught '
                  f'{[w for w in ("may", "kemi", "blair") if cross[False, w][1]]}; fixed: ' + '; '.join(
                      f'{w} ' + ('clean' if not any(cross[True, w]) else str([x for x in cross[True, w] if x]))
                      for w in ('may', 'kemi', 'blair')))


@test
def finder_reaches_shared_nod():
    """R12 (Sam, 26 Nov: "It should cover everything in the project that we use!!"): the code finder searches the shared
    kit a film imports, not only the film's own files: chat 39's note 26, "It's not a nod, it's a head-bob", must show
    views.py's nod drawing (Pitched / NOD_DEG) with its lines; other films' code stays out of the film's own reach (the
    part a round of notes ranks first). R16 (Sam, 29 Nov): the whole project is searched too, after that reach."""
    import page
    page.files('brexit-is-done')
    reach = set(page.files.reach)
    out = page.show('brexit-is-done', "It's not a nod, it's a head-bob.", 40)
    nod = [h for h, rows in out if rows and re.match(r'views(_[a-z])?\.py', h) and re.search(r'Pitched|Rolled|NOD_', h + ' '.join(t for _, t in rows))]
    bad = (['views.py not in the reach'] if 'views.py' not in reach else []) + \
          (['another film (blessed.py) in the reach'] if 'blessed.py' in reach else []) + \
          ([] if nod else ['note 26 shows no views.py nod drawing: ' + ', '.join(h.split()[0] for h, _ in out)])
    return not bad, '; '.join(bad) or f'{len(reach)} files searched; note 26 -> {nod[0].split("  ")[0]}'


def main():
    args = [a for a in sys.argv[1:] if a not in ('--stale', '--verbose')]      # (6 tests: always all of them)
    for flag, n in (('--jobs', 2), ('--work-done', 2)):
        if flag in args:
            del args[args.index(flag):args.index(flag) + n]
    names = set(args[args.index('--names') + 1].split(',')) if '--names' in args else None
    word = args[0] if args and names is None else ''
    pick = [fn for fn in TESTS if (fn.__name__ in names if names is not None else word in fn.__name__)]
    if not pick or (names and len(pick) < len(names)):       # a filter that runs nothing must not read as green
        print('kittests: no such test. There are: ' + ', '.join(fn.__name__ for fn in TESTS))
        sys.exit(1)
    os.environ['KITTESTS_RUNNING'] = '1'
    bad = 0
    for fn in pick:
        if 'body' in sys.modules:
            sys.modules['body'].SMOOTH[0] = False            # a new film a test loads switches it on for itself
        try:
            ok, detail = fn()
        except Exception as e:
            import traceback
            traceback.print_exc()
            ok, detail = False, f'crashed: {e}'
        bad += not ok
        if not ok:
            print(f'FAIL {fn.__name__}: {detail}', flush=True)
    print(f'kittests: {len(pick) - bad} passed, {bad} failed')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    sys.modules.setdefault('kittests', sys.modules['__main__'])
    main()
