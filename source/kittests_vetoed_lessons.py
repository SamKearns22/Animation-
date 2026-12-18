"""kittests_vetoed_lessons: the repairs from Vetoed's lessons (Sam's answers, 18 Dec; notes/vetoed-lessons-job.md).
Each test puts the old behaviour back for a moment and passes only if the old one fails and the new one holds.

    python3 source/kittests.py --names NAME
"""
import json
import math
import os
import subprocess
import sys
import tempfile

from kittests import test  # noqa: F401  (the shared helpers stay in kittests.py)

HERE = os.path.dirname(os.path.abspath(__file__))


@test
def film_run_directly_draws_steady():
    """Fix 3 (Sam's Y, 18 Dec): Vetoed's final drew 4 frames (17.08-17.5 s) as a wide room view. Cause, proven: the
    film ran as `python3 source/vetoed.py final`, so it was the module __main__; the axe's code then said `import
    vetoed`, which loaded a SECOND copy of the film, whose top line `B.SS = body.SS = 1` put the drawing size back to
    half in the middle of the first axe frame of each of the four workers (the final draws at 2). Here a made-up film
    does the same: (a) through film_engine.one_copy the import finds the running film and the size holds; the old
    way it drops to 1; (b) a frame whose drawing size changes while it is drawn is drawn again (film_engine._frame)."""
    import film_engine as E
    bad = []
    tmp = tempfile.mkdtemp(prefix='kt-steady-')
    with open(os.path.join(tmp, 'steadyfilm.py'), 'w') as fh:
        fh.write(f'''import sys
sys.path.insert(0, {HERE!r})
import burnham as B
B.SS = 1                      # a film's top-level setting, as Vetoed's
def picture(t):
    import steadyhelper       # kit or practice code that imports the film by name
    return steadyhelper.draw(t)
if __name__ == '__main__':
    import film_engine as E
    if sys.argv[1] == 'new':
        E.one_copy(sys.modules['__main__'])
    B.SS = 2                  # the final: drawn at twice the size
    print('SIZE', picture(17.08))
''')
    with open(os.path.join(tmp, 'steadyhelper.py'), 'w') as fh:
        fh.write('def draw(t):\n    import steadyfilm\n    import burnham\n    return burnham.SS\n')
    got = {}
    for how in ('old', 'new'):
        r = subprocess.run([sys.executable, os.path.join(tmp, 'steadyfilm.py'), how], capture_output=True, text=True,
                           cwd=tmp, timeout=300)
        got[how] = next((ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith('SIZE')), 'crashed: ' + r.stderr[-200:])
    if got['old'] != '1':
        bad.append(f'the old way did not show the fault (size {got["old"]})')
    if got['new'] != '2':
        bad.append(f'one_copy: the size still dropped mid-frame ({got["new"]})')
    # (b) the steady frame: a drawing that changes the size part way (first time only) is drawn again
    import burnham
    keep_job, keep_once, keep_ss = dict(E._JOB), E._frame_once, burnham.SS
    calls = []

    def once(args):
        calls.append(args)
        if len(calls) == 1:
            burnham.SS = 1                        # an import mid-frame putting the size back
        return burnham.SS
    try:
        E._JOB.clear()
        E._JOB.update(fps=12, ss=2, set_ss=lambda s: setattr(burnham, 'SS', s))
        E._frame_once = once
        burnham.SS = 2
        old = once((205, True))                   # the old _frame: drawn once, whatever happened
        calls.clear()
        E._JOB['set_ss'](2)
        new = E._frame((205, True))
    finally:
        E._JOB.clear()
        E._JOB.update(keep_job)
        E._frame_once = keep_once
        burnham.SS = keep_ss
    if old != 1:
        bad.append('the old single draw did not show the fault')
    if new != 2 or len(calls) != 2 or calls[1][1] is not False:
        bad.append(f'steady frame: size {new}, drawn {len(calls)} time(s)')
    return not bad, '; '.join(bad) or (f'run directly: size {got["old"]} the old way, {got["new"]} through one_copy; '
                                       f'a frame whose size changed mid-draw drawn again at {new}')


@test
def pop_finder_on_every_finished_video():
    """Fix 1 (Sam's Y, 18 Dec): the bottle vanished from the posted Vetoed at 29.21 s and no tool watched the finished
    video. finish.py now runs the pop finder (popcheck.stamp) over the clean render of every video it makes, records
    it beside the video with a sheet, and prints its "Checks:" line; the send gate carries it (advice only, rule 93).
    A made-up film whose white box vanishes at 1.5 s (1.36 s delivered at 1.1x): the old finish (no finder) lists
    nothing; the new one names the vanishing box, and a smoothly moving box is not called a pop. Also the real case:
    on the posted Vetoed between 28.0 and 29.8 s the only pop is the bottle at 29.21 s."""
    import tempfile
    import popcheck
    from kittests import _finish_fake
    bad = []
    box = "drawbox=x=200:y=400:w=60:h=120:color=white:t=fill:enable='lt(t,1.5)',drawbox=x='40+40*t':y=700:w=50:h=50:color=yellow:t=fill"
    got = {}
    for how in ('old', 'new'):
        tmp = tempfile.mkdtemp(prefix=f'kt-pops-{how}-')
        keep = popcheck.stamp
        if how == 'old':
            popcheck.stamp = lambda clean, dst, speed=1.0: 'Checks: (the old finish ran no pop finder)'
        try:
            out, why = _finish_fake(tmp, vf=box)
        finally:
            popcheck.stamp = keep
        if not out:
            return False, f'{how} finish refused: {why}'
        got[how] = (popcheck.checks_line(out), popcheck.send_faults(out),
                    os.path.exists(out + popcheck.SIDE) and json.load(open(out + popcheck.SIDE))['pops'])
    line, concern, pops = got['new']
    if not pops or not any(abs(t - 1.5 / 1.1) < 0.15 and 'middle' in w for t, w, _ in pops):
        bad.append(f'the vanishing box not found: {pops}')
    if pops and any(w.startswith('bottom') for _, w, _ in pops):
        bad.append(f'the moving box called a pop: {pops}')
    if not concern or 'one frame' not in concern[0]:
        bad.append(f'the send gate did not carry it: {concern}')
    if got['old'][2] or 'DID NOT RUN' not in got['old'][0]:
        bad.append('the old finish did not show the gap')
    real, _ = popcheck.video(os.path.join(HERE, '..', 'animations', 'vetoed-vertical.mp4'), 28.0, 29.8)
    if [round(t, 1) for t, _, _ in real] != [29.2]:
        bad.append(f'posted Vetoed 28.0-29.8 s: {real} (wanted the bottle at 29.21 s alone)')
    return not bad, '; '.join(bad) or f'{line[:150]}; old: {got["old"][0][:60]}; Vetoed: {real}'


@test
def every_note_gets_a_table_row():
    """Fix 4 (Sam's Y, 18 Dec): Vetoed's notes from the side chats never reached its notes table (2 rows, both the
    tie), so no note was asked "what should have caught it?" or "has Sam said it before?". Sam's own words from the
    final chat (15-16 s glitch, Trump small, THE BOTTLE JUST DISAPPEARS) against the notes as they stood after it
    (866c255): the old end check stopped nothing (its lines were advice); the new one stops on each note with no row,
    stops on a row with "should have caught" or "given before" blank, and is clean once full rows are written. Answers
    and process asks (a Y, "pass over to an Opus chat") are not notes."""
    import subprocess
    import handover as H
    bad = []
    tr = H.turns(os.path.join(HERE, '..', 'notes', 'ledger', 'sam', 'zxxpd3fs.md'))
    tmp = tempfile.mkdtemp(prefix='kt-table-')
    p = os.path.join(tmp, 'vetoed.md')
    with open(p, 'w') as fh:
        fh.write(subprocess.run(['git', '-C', os.path.join(HERE, '..'), 'show', '866c255:notes/vetoed.md'],
                                capture_output=True, text=True).stdout)
    old_stops = [f for f in H.check(tr, H.note_lines(p)) if f.startswith('STOP:')]
    if old_stops:
        bad.append('the old check already stopped')
    new = H.table_faults(tr, 'vetoed', path=p)
    for want in ('seconds 15-16', 'BOTTLE JUST DISAPPEARS', 'looks a bit small'):
        if not any(want in f and f.startswith('STOP: NO NOTES ROW') for f in new):
            bad.append(f'no stop for "{want}"')
    if any('Opus chat' in f or 'opt-in' in f for f in new):
        bad.append('a process ask was called a note')
    if H.is_note('Y') or H.is_note('1 Y, 2 N'):
        bad.append('an answer called a note')
    txt = open(p).read()
    half = '| 3 | desk | 15-16 s | seconds 15-16: a bunch of new pictures that freak out | | | no critique | open |\n'
    full = ('| 3 | desk | 15-16 s | seconds 15-16: a bunch of new pictures that freak out; new pictures | new kind | pop finder '
            '(not run on the finished video) | no critique | fixed |\n'
            '| 4 | desk | 29.2 s | THE BOTTLE JUST DISAPPEARS as the fires start to spread | seen before (permanence) | '
            'permanence | no critique | fixed |\n'
            '| 5 | desk | - | Trump still looks a bit small, smaller than he did in MidTerminal; time to fix; why | '
            'seen before (too far away x3) | none | no critique | open |\n')
    anchor = '|---|------|------|------|------|--------------------|------------------|--------|\n'
    i = txt.index(anchor, txt.index('## Notes')) + len(anchor)
    rows_end = txt.index('\n\n', i) + 1
    open(p, 'w').write(txt[:rows_end] + half + txt[rows_end:])
    if not any('NOTES ROW HALF' in f for f in H.table_faults(tr, 'vetoed', path=p)):
        bad.append('a half row passed')
    open(p, 'w').write(txt[:rows_end] + full + txt[rows_end:])
    left = H.table_faults(tr, 'vetoed', path=p)
    if left:
        bad.append(f'full rows still stopped: {left[0][:80]}')
    return not bad, '; '.join(bad) or f'old check: no stop; new: {len(new)} stop(s) until each note has a full row'


VETOED_CHATS = ('erhenvmc', 'tvvgjee2', 'fur4mpok', '4yzzuqjn', 'nxtzghzw', 'chf1q7t5', '94ps7nba', 'yfkwxwfy',
                'zeqjsxb9', '78wxyalu', 'rg6osfgp', 'zxxpd3fs')   # Sam's saved words from Vetoed's chats, side chats too


@test
def vetoed_notes_all_in_its_table():
    """Fix 5 (Sam's Y, 18 Dec): Vetoed's notes table held 2 rows (the tie) while Sam gave about 15 notes across its
    chats. Backfilled: every note in Sam's saved words from Vetoed's chats has a full row (should have caught, given
    before). The table as it stood (866c255) fails the same check."""
    import subprocess
    import handover as H
    root = os.path.join(HERE, '..')
    tmp = tempfile.mkdtemp(prefix='kt-backfill-')
    old = os.path.join(tmp, 'vetoed.md')
    with open(old, 'w') as fh:
        fh.write(subprocess.run(['git', '-C', root, 'show', '866c255:notes/vetoed.md'], capture_output=True,
                                text=True).stdout)
    now, before = [], []
    for c in VETOED_CHATS:
        tr = H.turns(os.path.join(root, 'notes', 'ledger', 'sam', c + '.md'))
        now += H.table_faults(tr, 'vetoed')
        before += H.table_faults(tr, 'vetoed', path=old)
    rows = len(H.table_rows(os.path.join(root, 'notes', 'vetoed.md')))
    ok = not now and len(before) >= 10
    return ok, (f'{rows} rows; Sam\'s notes without a full row: {len(now)} now, {len(before)} in the old table'
                + ('' if not now else ': ' + now[0][:120]))


@test
def approved_vetoed_parts_catalogued():
    """Fixes 8 and 9 (Sam's Y, 18 Dec): the parts Sam approved in Vetoed could not be reused: the catalogue led a
    search for an axe swing, a pour or a fire to the FAILED practice row, had no row for the front-on walk, and said
    Vetoed's props were "sized up for a phone". Now the approved axe swing (vetoed_axe), pour and match (pourmatch),
    front walk (moves.front_walk) and floor fire (vetoed.floor_fire_item) come first, every file they name exists, the
    FAILED rows point at them, and no row sizes a prop up. The catalogue as it stood (866c255) fails each."""
    import subprocess
    import catalogue as C
    root = os.path.join(HERE, '..')
    tmp = tempfile.mkdtemp(prefix='kt-cat-')
    old = os.path.join(tmp, 'kit-catalogue.md')
    with open(old, 'w') as fh:
        fh.write(subprocess.run(['git', '-C', root, 'show', '866c255:guides/kit-catalogue.md'], capture_output=True,
                                text=True).stdout)
    asks = {'axe swing chopping a desk': 'vetoed_axe', 'pour kerosene from a bottle and strike a match': 'pourmatch',
            'someone walking towards the camera': 'front_walk', 'fire spreading across the floor rug': 'floor_fire_item'}

    def misses(path):
        out = []
        for q, want in asks.items():
            top = C.find(q, n=1, path=path)
            if not top or 'FAILED' in top[0][1] or want not in top[0][2] + top[0][1]:
                out.append(f'"{q}" -> {top[0][1][:40] if top else "nothing"}')
        txt = open(path or C.CATALOGUE).read()
        if 'sized up for a phone' in txt:
            out.append('props sized up for a phone')
        return out
    now, before = misses(None), misses(old)
    bad = now + C.faults()
    if not before:
        bad.append('the old catalogue showed no fault')
    return not bad, '; '.join(bad) or f'all four approved parts found first; the old catalogue missed {len(before)}'


@test
def practice_calls_the_shared_kit():
    """Fix 10 (Sam's Y, 18 Dec): Vetoed's pour practice set its own grip and lost held3d's 'wrap', so the arm was drawn
    over the bottle it held (fixed on The Patriot 3). Now (a) the shared kit has the missing part: held3d.carried marks a
    hold whose hands a move keys itself, with hold's one 'wrap' rule (a prop nearer the lens than the shoulders), and
    refuses a held prop with no place in the world; (b) kitreuse flags the pour practice as it stood (377ea3feb: own
    grip, no wrap) and the failed axe's own hold() and Pool render, and passes the same pose put through
    held3d.carried; (c) handover end runs it on the practice files a chat changed."""
    import subprocess
    import types
    import held3d
    import kitreuse
    import handover
    root = os.path.join(HERE, '..')
    bad = []
    cam = types.SimpleNamespace(pos=(0.0, 1.5, 4.0))                    # a lens 4 m in front of him
    draw = lambda p, j2: None
    j = {}
    held3d.carried(j, cam, 0.0, 0.0, {'R': (draw, (0.1, 1.1, 0.5)), 'L': (None, None)})
    if j.get('grip') != {'R'} or j.get('wrap') != {'R'} or not getattr(j['props'][0], 'held', False):
        bad.append(f'carried: a bottle 50 cm in front of him gave grip {j.get("grip")} wrap {j.get("wrap")}')
    j = {}
    held3d.carried(j, cam, 0.0, 0.0, {'R': (draw, (0.3, 1.0, -0.1))})
    if j.get('wrap'):
        bad.append('carried: a prop at his side was marked wrap')
    for c in ((0.1, 1.1, 0.5), (0.3, 1.0, -0.1)):                       # one rule with hold
        if held3d.wraps(cam, c, 0.0, 0.0) != (math.dist(cam.pos, c) < math.dist(cam.pos, (0.0, 1.35, 0.0)) - 0.15):
            bad.append(f'wraps differs from hold\'s rule at {c}')
    try:
        held3d.carried({}, cam, 0.0, 0.0, {'R': (draw, None)})
        bad.append('carried took a held prop with no place in the world')
    except ValueError:
        pass
    old = subprocess.run(['git', '-C', root, 'show', '377ea3feb:notes/learn/vetoed-props/pourmatch.py'],
                         capture_output=True, text=True).stdout
    if not old:
        return False, 'the old pour practice (377ea3feb) is not in this copy\'s history: fetch the full history'
    p = os.path.join(root, 'notes', 'learn', 'vetoed-props', 'pourmatch.py')
    if not any('own hold in pose()' in f for f in kitreuse.faults(p, old)):
        bad.append('kitreuse missed the old pour practice\'s own grip')
    fixed = '\n'.join(ln for ln in old.splitlines()) + '''

def pose(j, t):
    import held3d
    held3d.carried(j, cam(), 0.0, 0.0, {'R': (bottle_prop(0.0), (0.0, 1.1, 0.4))})
'''
    tree_old = [f for f in kitreuse.faults(p, fixed) if 'pose()' in f]
    if len(tree_old) != 1:      # the old pose() still flagged, the new one (same name, through carried) is not
        bad.append(f'kitreuse on a pose through held3d.carried: {tree_old}')
    axe = kitreuse.faults(os.path.join(root, 'notes', 'learn', 'vetoed-props', 'axe.py'))
    for want in ('own copy of held3d.hold', 'own render'):
        if not any(want in f for f in axe):
            bad.append(f'kitreuse missed the failed axe\'s {want}')
    if not kitreuse.is_practice('notes/learn/x/y.py') or kitreuse.is_practice('source/vetoed.py'):
        bad.append('practice files misjudged')
    if 'kitreuse' not in open(handover.__file__, encoding='utf-8').read():
        bad.append('handover end does not run kitreuse')
    return not bad, '; '.join(bad) or 'carried sets wrap by the camera; the old pour and the axe flagged, carried passes'


@test
def hand_searches_measured_and_practice_found():
    """Fix 11 (Sam's Y, 18 Dec): hand searches were 25-26% of Vetoed (16-19% before) and the once-a-chat finder line had
    not lowered them. Measured (stepcost.searched, from the ledger's search lists): the rise over Coplifting is the
    practice code in notes/learn (7.3% of Vetoed), which the one-step finder could not reach; about a fifth of the
    searches were not project searches at all (a command's own printout). Now page.py reaches the practice code (the
    film's own first), the finder line names it, and every film's end prints its hand-search share against Vetoed's.
    The old finder (only source/) fails the reach."""
    import page
    import stepcost
    sys.path.insert(0, os.path.join(HERE, '..', '.claude', 'hooks'))
    import finderwarn
    bad = []
    pm = os.path.join(HERE, '..', 'notes', 'learn', 'vetoed-props', 'pourmatch.py')
    fs = [os.path.abspath(f) for f in page.files('vetoed')]
    if os.path.abspath(pm) not in fs:
        bad.append('the finder does not reach the practice code')
    elif 'notes/learn/vetoed-props/pourmatch.py' not in page.files.reach:
        bad.append('the film\'s own practice is not in its reach')
    hits = page.find('vetoed', 'kerosene bottle label wraps round the body', 5, 'all')
    if not any(h[1].startswith('notes/learn/vetoed-props/pourmatch.py:') for h in hits):
        bad.append(f'find missed pourmatch\'s bottle: {[h[1] for h in hits[:3]]}')
    w, ln = next((h[1].rsplit(':', 1) for h in hits if h[1].startswith('notes/')), ('', 0))
    if w and not os.path.exists(page.path_of(w)):
        bad.append(f'a found practice file does not open: {w}')
    old_reach = [f for f in fs if os.path.dirname(f) == os.path.abspath(HERE)]
    if os.path.abspath(pm) in old_reach:
        bad.append('the old reach (source/ only) would have found it: the test proves nothing')
    m = stepcost.searched('vetoed')
    if not (24 <= m['_tool search'] <= 27):
        bad.append(f"Vetoed's tool search measured {m['_tool search']}%, not about 25%")
    singles = {k: v[1] for k, v in m.items() if not k.startswith(('_', 'shared:'))}
    if max(singles, key=singles.get) != 'practice code':
        bad.append(f'the commonest look is not practice code: {singles}')
    for e, want in (([1, 'other', 'other', '', 'git status --short | head'], 'own output'),
                    ([1, 'other', 'other', 'notes/learn/x/a.py', 'def hold'], 'practice code'),
                    ([1, 'other', 'shared:views.py', 'source/views.py', 'def arm'], 'shared:views.py')):
        if stepcost.look_for(e + ['', 10]) != want:
            bad.append(f'look_for {e[3] or e[4]} -> {stepcost.look_for(e + ["", 10])}')
    tmp = tempfile.mkdtemp(prefix='kt-fw-')
    tr = os.path.join(tmp, 't.jsonl')
    open(tr, 'w').close()
    got = finderwarn.decide({'tool_name': 'Bash', 'tool_input': {'command': 'grep -n "def pose" notes/learn/a/b.py'},
                             'transcript_path': tr}, state_dir=tmp)
    if not got:
        bad.append('the finder line stays quiet on a hand search of practice code')
    if 'searched_lines' not in open(os.path.join(HERE, 'kitfilm.py'), encoding='utf-8').read():
        bad.append("the film's end does not print the hand-search line")
    return not bad, '; '.join(bad) or (f"Vetoed {m['_tool search']}%: practice code {singles['practice code']}% "
                                       'now reached; every film end measured against it')
