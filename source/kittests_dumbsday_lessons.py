"""kittests_dumbsday_lessons: the repairs from Dumbsday's lessons (Sam's "Y to all", 20 Dec; notes/dumbsday-lessons.md).
Each test puts the old behaviour back for a moment and passes only if the old one fails and the new one holds.

    python3 source/kittests.py --names NAME
"""
import json
import os
import subprocess
import sys
import tempfile

from kittests import test  # noqa: F401  (the shared helpers stay in kittests.py)

HERE = os.path.dirname(os.path.abspath(__file__))


def _record(lines):
    p = tempfile.mktemp(prefix='kt-rec-', suffix='.jsonl')
    with open(p, 'w', encoding='utf-8') as fh:
        for i, (shape, text) in enumerate(lines):
            fh.write(json.dumps({'type': 'user', 'timestamp': f'2026-12-19T10:{i:02d}:00',
                                 'message': {'role': 'user', 'content': text}, **shape}) + '\n')
    return p


@test
def turns_reads_typed_messages():
    """Dumbsday lessons 1 (Sam's Y, 20 Dec): the end-of-chat checks read 0 of Sam's messages, because turns() skipped
    any line with an origin and the app stamps his typed ones origin "human", promptSource "sdk" (session 8421f59b).
    A record of that shape: Sam's two typed notes are read; the parent's seed (a task notice), a chain-written opening
    stamped "human" (as nxtzghzw.md saved one) and a peer are not; Sam's words above a pasted handover still are. The
    old test reads none of Sam's, and the ledger's note count goes from 0 to 3."""
    import handover as H
    import ledger as L
    typed = {'origin': {'kind': 'human'}, 'promptSource': 'sdk'}
    rec = _record([
        ({'origin': {'kind': 'task-notification'}, 'promptSource': 'system'},
         'Read CLAUDE.md. First thing: `python3 source/handover.py start session_x --film dumbsday`.'),
        (typed, "Vetoed, chat 3 (Opus, high): the movement.\nFirst run `python3 source/handover.py start s --film v`"),
        (typed, "Thor's cape goes through his arm at 12 seconds"),
        ({'origin': {'kind': 'peer'}}, 'Chat 2 finished the costume sheet.'),
        (typed, 'The close ups are too close. And Yelena does not look at whoever speaks'),
        (typed, 'Please carry on with the axe.\n\nHandover: axe chat 3 to 4. READ THIS FIRST.'),
    ])
    bad = []
    got = [x for _, x in H.sam_messages(rec)]
    want = ["Thor's cape", 'The close ups', 'Please carry on']
    if [g[:len(w)] for g, w in zip(got, want)] != want or len(got) != 3:
        bad.append(f'new: read {[g[:20] for g in got]}, want {want}')
    n, _ = L.count_notes(rec, 'no-such-film')
    if n != 3:
        bad.append(f'new: ledger counted {n} notes, want 3')
    keep = H._robot
    H._robot = lambda d: bool((d.get('origin') or {}).get('kind') or d.get('promptSource') == 'system')   # the old way
    try:
        old = H.sam_messages(rec)
        n0, _ = L.count_notes(rec, 'no-such-film')
    finally:
        H._robot = keep
    if old or n0:
        bad.append(f'the old way read {len(old)} messages, counted {n0} (expected 0: the test does not tell them apart)')
    os.remove(rec)
    return not bad, '; '.join(bad) or 'typed messages read (3), seeds and peers dropped; the old way read 0'


@test
def house_defaults_no_title_no_signoff():
    """Dumbsday lessons 3 (Sam's Y, 20 Dec): "no title" has been the rule since 15 Oct and "no sign-off" since 18 Dec,
    yet the template still drew a title card (9 films switched it off by hand; Dumbsday got one) and finish.py added
    the sign-off unless told not to. Now both are the defaults: the template's TITLE draws nothing on its first frame
    (the old ('THE TEMPLATE',) drew a card), and a plain finish ends with the film (the old default, which --signoff
    now asks for, adds 1 s); --no-signoff is still accepted."""
    import ast
    import tempfile
    import burnham as B
    from kittests import _finish_fake
    import finish
    tree = ast.parse(open(os.path.join(HERE, 'satire_template.py'), encoding='utf-8').read())
    title = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
                 and getattr(n.targets[0], 'id', '') == 'TITLE')
    ink = lambda t: _title_ink(B, t)
    bad = []
    if ink(title):
        bad.append(f'the template draws a title card {title!r}')
    if not ink(('THE TEMPLATE',)):
        bad.append('the old title drew nothing (the test cannot tell them apart)')
    with tempfile.TemporaryDirectory() as tmp:
        plain, why = _finish_fake(tmp, out='plain.mp4')
        kept, why2 = _finish_fake(tmp, out='kept.mp4', extra=['--no-signoff'])
        old, why3 = _finish_fake(tmp, out='old.mp4', extra=['--signoff'])
        if not (plain and kept and old):
            return False, f'finish refused: {why or why2 or why3}'
        fast = os.path.join(tmp, 'fast.mp4')
        finish.speed_up(os.path.join(tmp, 'clean.mp4'), fast, 1.1)
        film = finish._duration(fast)
        d = {k: finish._duration(v) - film for k, v in (('plain', plain), ('--no-signoff', kept), ('--signoff', old))}
    if abs(d['plain']) > 0.08 or abs(d['--no-signoff']) > 0.08:
        bad.append(f'a finish not given --signoff is longer than the film: {d}')
    if d['--signoff'] < 0.9:
        bad.append(f'--signoff (the old default) added no sign-off: {d}')
    return not bad, '; '.join(bad) or (f'no title card; plain finish +{d["plain"]:.2f} s, --signoff +{d["--signoff"]:.2f} s')


def _title_ink(B, title):
    from PIL import Image
    img = Image.new('RGBA', (B.W * B.SS, B.H * B.SS), (0, 0, 0, 0))
    B.title_lines(img, title, cap=116, top=310)
    return img.getbbox() is not None


@test
def card_names_person_with_no_build():
    """Dumbsday lessons 5 (Sam's Y, 20 Dec): Dumbsday's ten heroes had height and sex only (19 Dec, 20:34, save
    312fbdc64) until Sam saw the coaster; a missing build word silently gives the house shape and no gate said so.
    The readiness card (ready.card, the film being made only) now has a cast line naming each person with no build:
    on that day's people file it names all ten, on today's none; the old card (no cast line) named nobody."""
    import subprocess
    import ready
    old = subprocess.run(['git', '-C', os.path.dirname(HERE), 'show', '312fbdc64:story/dumbsday-people.txt'],
                         capture_output=True, text=True).stdout
    if not old:
        return False, 'save 312fbdc64 not in this copy (git fetch the main line)'
    bad = []
    then, now = ready.no_build('dumbsday', old), ready.no_build('dumbsday')
    if len(then) != 10:
        bad.append(f'19 Dec people file: named {then}, want all 10')
    if now:
        bad.append(f"today's people file: named {now}, want none")
    p = os.path.join(tempfile.mkdtemp(prefix='kt-build-'), 'p.txt')
    import people
    real = people.people_file
    people.people_file = lambda film: p               # a made-up film: its people file is the 19 Dec one
    open(p, 'w', encoding='utf-8').write(old)
    try:
        lines = [x for x in ready.card('kt_no_such_film') if 'cast:' in x]
    finally:
        people.people_file = real
    if not (lines and lines[0].startswith('NOT READY') and 'thor' in lines[0]):
        bad.append(f'the card does not name them: {lines}')
    return not bad, '; '.join(bad) or f'card names {len(then)} with no build on 19 Dec, none today; the old card had no cast line'


@test
def listeners_turn_to_the_speaker():
    """Dumbsday lessons 4 (Sam's Y, 20 Dec): Sam picked "glances at whoever speaks" (Q4, 18 Dec), yet the line-up's
    heads turned in perfect sync (moves file of 19 Dec 16:45, save 33fffd952: shot 1's turns 100% alike) and were
    fixed by hand in the film's own file. On that day's shot 1: (old) the hand keys trip the named-group unison
    check; (new) with its head keys taken out and `listen: glance` written, the kit turns the listeners to Steve as he
    speaks, each toward him (look_at's side), in their own time: no two alike; Steve stays at rest on his own line;
    a block that keeps its own `keys head_yaw` is drawn from them (the film's keys win); no pick: the kit turns no one."""
    import re
    import subprocess
    import acting as A
    import listening as L
    import unison as U
    import dumbsday as M
    old_text = subprocess.run(['git', '-C', os.path.dirname(HERE), 'show', '33fffd952:story/dumbsday-moves.txt'],
                              capture_output=True, text=True).stdout
    if not old_text:
        return False, 'save 33fffd952 not in this copy (git fetch the main line)'
    film = A.film_side('dumbsday')
    a, c = film['span']('s1')
    bad = []
    old = A.parse(old_text)
    names = sorted({b['who'] for b in old['shots'].values() if b['shot'] == 's1'})
    f_old = U.named_faults(lambda w, t: A.head_yaw_at(old, film, 's1', w, t), names, a, c)
    if not f_old:
        bad.append('the old hand keys did not trip the unison check (the test cannot tell them apart)')
    keep = 'thor'                                       # one block keeps its own head keys: they must win
    out, cur = [], None
    for ln in old_text.splitlines():
        m = re.match(r'## (\w+): (\w+)', ln)
        if m:
            cur = m.groups()
        if ln.startswith('keys head_yaw') and cur and cur[0] == 's1' and cur[1] != keep:
            continue
        out.append(ln)
    new = A.parse('listen: glance\n' + '\n'.join(out))
    L._CACHE.clear()
    f_new = U.named_faults(lambda w, t: A.head_yaw_at(new, film, 's1', w, t), names, a, c)
    if f_new:
        bad.append(f'with the kit: {f_new[:3]}')
    s, e = M.LINES[0]['start'], M.LINES[0]['end']
    turned, due = 0, 0
    lines = [x for x in L.speech(film) if x[1] > a - 1.0 and x[0] < c]
    for w in L.turners([x for x in names if x != 'steve'], [x[2] for x in lines].index('steve')):
        if w == keep:
            continue
        rest = M.look_at('s1', w, None, s)
        want = M.look_at('s1', w, 'steve', s) - rest
        got = max((A.head_yaw_at(new, film, 's1', w, t) - rest for t in [s + i * 0.1 for i in range(int((e - s) / 0.1))]),
                  key=abs)
        if abs(want) > 6:
            due += 1
            if abs(got) > L.SWAY + 1 and got * want > 0:
                turned += 1
            else:
                bad.append(f'{w} did not turn to Steve (turned {got:.0f}; Steve is {want:.0f} off their rest)')
    if not due:
        bad.append('nobody this line was due to turn (the test proves nothing)')
    st = [abs(A.head_yaw_at(new, film, 's1', 'steve', t) - M.look_at('s1', 'steve', None, s)) for t in (s + 0.8, e - 0.3)]
    if max(st) > L.SWAY + 0.5:
        bad.append(f'Steve turned during his own line ({max(st):.1f})')
    t = s + 1.5
    if abs(A.head_yaw_at(new, film, 's1', keep, t) - A.head_yaw_at(old, film, 's1', keep, t)) > 0.01:
        bad.append(f"{keep}'s own keys did not win")
    bare = A.parse('\n'.join(out))
    if any(A._listen(bare, film, 's1', w, t) is not None for w in names):
        bad.append('with no pick the kit still turned someone')
    return not bad, '; '.join(bad) or (f'old hand keys: {len(f_old)} pairs alike; kit: none alike, {turned} turned to '
                                       f'Steve, he stayed at rest, the kept keys won')


# ---------------------------------------------------------------------------------------- lesson 2: one kit route
ONE_ROUTE_BEFORE = '6b31c082d'   # the main line just before one kit route (20 Dec): the old way, for the red proof
ROUTE_PEOPLE = ('thor', 'reed', 'steve')   # Dumbsday's nods drew bald crowns on these three (notes/dumbsday-lessons.md)
ROUTE_CROWD = '# m: Marchers\ncrowd: m\nmix: london\n'


def _route_probe(people_txt):
    """{route: [md5 of each drawing]}: Dumbsday's own people (ROUTE_PEOPLE, from its people file) and a crowd drawn
    every way the kit can be reached: 'film' loaded as a new film, 'finished' loaded under a finished film's name
    (milburn), 'hand' built from the description without people.load (people.person + seat_body), as a test cast or a
    film's own extra is. Each person: standing at 0, 45 and 135 degrees with a nod, seated upright at 45; two crowd
    members; and whether each route draws its acting from the shared set. One kit route: the three are identical."""
    import hashlib
    import acting
    import castsheet
    import people
    import sitting as S
    from PIL import Image
    text = open(people_txt, encoding='utf-8').read() + '\n' + ROUTE_CROWD
    tmp = tempfile.mktemp(suffix='-people.txt')
    open(tmp, 'w', encoding='utf-8').write(text)
    pf, pl = people.people_file, getattr(people, '_phone_look', None)
    people.people_file = lambda film: tmp
    if pl:
        people._phone_look = lambda film, ds: None
    out = {}
    try:
        ds = people.parse(text)
        hand = {}
        for w in ROUTE_PEOPLE:
            sp = people.person(dict(ds[w]))
            hand[w] = people.seat_body(sp)
        routes = {'film': (lambda: people.load('a-new-film'), lambda: people.crowds('a-new-film')['m'], 'a-new-film'),
                  'finished': (lambda: people.load('milburn'), lambda: people.crowds('milburn')['m'], 'milburn'),
                  'hand': (lambda: hand, lambda: dict(people.parse(text)['m']), 'by-hand')}
        _, PP = castsheet._setup('a-new-film', list(ROUTE_PEOPLE))
        V, B = PP.V, PP.B
        for name, (cast_fn, crowd_fn, film) in routes.items():
            cast = people.install({w: v for w, v in cast_fn().items() if w in ROUTE_PEOPLE})
            crowd = crowd_fn()
            got = []

            def shot(sp, yaw, j):
                img = Image.new('RGBA', (1080, 1920), (232, 232, 226, 255))
                s = 0.5 * sp['height'] / 1.75
                V.person(img, B.Cam(2.0, 540, 470), 540, 840 - 928 * s, s, dict(sp), 0.0, yaw, j)
                got.append(hashlib.md5(img.tobytes()).hexdigest()[:10])
            for w in ROUTE_PEOPLE:
                sp = cast[w]
                for yaw in (0, 45, 135):
                    shot(sp, yaw, dict(V.standing(sp), nod=14.0))
                shot(sp, 45, S.pose(sp, 'upright'))
            for i in (1, 4):
                m = people.crowd_person(crowd, i)
                people.install({m['who']: m})
                shot(m, 45, dict(V.standing(m), nod=10.0))
            got.append(f'set:{acting.uses_set(film)}')
            out[name] = got
    finally:
        people.people_file = pf
        if pl:
            people._phone_look = pl
        os.remove(tmp)
    return out


def route_faults(probe):
    """The routes that draw differently from a new film loaded through people.load: ['finished: 9 of 15 ...']."""
    base = probe['film']
    return [f'{name}: {sum(a != b for a, b in zip(got, base))} of {len(base)} drawings differ from a new film\'s'
            for name, got in probe.items() if got != base]


def _probe_at(commit):
    """_route_probe run on the source and story as they were at `commit` (the old way), in its own folder; None when
    the commit is not in this copy. The 3D models (gitignored) and today's pictures (references, ...) are linked in."""
    import shutil
    tmp = tempfile.mkdtemp()
    try:
        tar = subprocess.run(['git', 'archive', commit, 'source', 'story'], cwd=os.path.dirname(HERE),
                             capture_output=True).stdout
        if not tar:
            return None
        subprocess.run(['tar', '-x', '-C', tmp], input=tar, check=True)
        src = os.path.join(tmp, 'source')
        shutil.copy(os.path.join(HERE, 'kittests_dumbsday_lessons.py'), src)
        if os.path.isdir(os.path.join(HERE, 'models')) and not os.path.exists(os.path.join(src, 'models')):
            os.symlink(os.path.join(HERE, 'models'), os.path.join(src, 'models'))
        root = os.path.dirname(HERE)
        for name in os.listdir(root):             # the pictures the drawing reads (references, faces' picks)
            if name not in ('source', 'story', '.git') and not os.path.exists(os.path.join(tmp, name)):
                os.symlink(os.path.join(root, name), os.path.join(tmp, name))
        code = ('import sys, json; sys.path.insert(0, %r)\nimport kittests_dumbsday_lessons as K\n'
                'print("PROBE " + json.dumps(K._route_probe(%r)))' % (src, os.path.join(tmp, 'story', 'dumbsday-people.txt')))
        r = subprocess.run([sys.executable, '-c', code], cwd=src, capture_output=True, text=True, timeout=1200)
        line = next((ln for ln in r.stdout.splitlines() if ln.startswith('PROBE ')), None)
        if line is None:
            raise RuntimeError(f'{commit}: the probe crashed: {(r.stderr.strip().splitlines() or ["no output"])[-1]}')
        return json.loads(line[6:])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@test
def full_kit_run_only_when_work_done():
    """Sam, 20 Dec: "Can we make it so that kit tests are done once the work is complete? ... It really slows
    everything down if we run a 90-minute kit test in the middle of work." (a chat started the full run mid-job because
    its handover said so). A run of more than kittests.WIDE tests is refused unless it names the finished work; a small
    run, a named finished run and a parallel run's own workers go through; a film's end and a final pass the name."""
    import kittests
    bad = []
    if not kittests.wide_run_fault(len(kittests.TESTS), None):
        bad.append('a full run mid-work went through')
    if kittests.wide_run_fault(5, None):
        bad.append('a 5-test run was refused')
    if kittests.wide_run_fault(len(kittests.TESTS), 'Dumbsday lessons'):
        bad.append('a full run naming the finished work was refused')
    if kittests.wide_run_fault(len(kittests.TESTS), None, inner='1'):
        bad.append("a parallel run's worker was refused")
    r = subprocess.run([sys.executable, os.path.join(HERE, 'kittests.py'), '--jobs', '3'], capture_output=True,
                       text=True, timeout=120, env={k: v for k, v in os.environ.items() if k != 'KITTESTS_RUNNING'})
    if r.returncode != 2 or 'once the work is complete' not in r.stdout:
        bad.append(f'the command line did not refuse a full run (exit {r.returncode})')
    for f, want in (('kitfilm.py', "'--work-done', f'{film} (its end)'"), ('kitstamps.py', "'--work-done', 'a final'")):
        if want not in open(os.path.join(HERE, f), encoding='utf-8').read():
            bad.append(f'{f} no longer names the finished work')
    return not bad, '; '.join(bad) or 'a full run waits for the finished work; small runs go through'
