#!/usr/bin/env python3
"""toolhealth: is every essential tool still reaching all it should? (R14; Sam, 26 Nov, chat R12: "In light of
learning that this essential tool was only slightly working (just like the communication tool), how can I know if all
essential tools are working?", then "Y" to building it.)

Why: the code finder and the plain-words checker both passed their own tests on frozen old examples while the project
grew round them (code moved into shared files; new kinds of messages), so each did only part of its job. The watcher
checks a tool is switched on and ran; this checks it still COVERS everything, two ways per tool:
  reach ... computed from the project as it is now (the files a film imports, the hooks in the settings, the ways
            text reaches Sam), never a frozen example, so it moves when the project moves;
  use ..... the last week's real records (Sam's saved messages, the code finder's log, the cost records, the git
            history, the plain-words log) scored against what actually happened.
Each gives ('ok' | 'partly' | 'broken' | 'missing', plain words on what it misses). The report is one plain line
per tool for Sam: working / partly (what it misses) / broken / not built.

MAP
  Rec ............. the records, read once and lazily (git last 7 days, ledger rows, Sam's messages, show logs, plain-
                    words log, settings hooks); a kittest passes its own saved example in place of any part
  TOOLS ........... id, Sam's name, promise (one plain sentence), reach(R), use(R); R13 (printout and picture limits) built 5 Dec
  check(R) ........ [(tool, reach, use, line)]; line() the one plain line for Sam
  at_start(film) .. kitfilm.at_start / begin: the report with the kit tests at a film's start, saved to
                    notes/logs/toolhealth.txt (and printed by handover start)

    python3 source/toolhealth.py            (the report, one line per tool)
    python3 source/toolhealth.py --why      (and each part's own finding)
"""
import glob, json, os, re, subprocess, sys
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, '.claude', 'hooks'))
MAIN = 'claude/create-claude-md-oe8z4g'
DAYS = 7
OUT = os.path.join(ROOT, 'notes', 'logs', 'toolhealth.txt')
FIX_DATE = '2026-12-07'                       # tool-health-fix (Sam, 7 Dec): misses from before it are named, not counted
RED_K = 370                                   # the cost watch's red line (thousand words of history)
from handover import CHAIN_RE, NOT_SAM as _NOT_SAM      # one pattern, shared with the saver (tool-health-fix 2)
NOT_SAM_RE = re.compile(r'^\s*(?:' + '|'.join(re.escape(x) for x in _NOT_SAM) + ')'
                        r'|The following was sent by another Claude Code session')


def _git(*a):
    # tool-health-fix 17 Dec: the week's history fetch takes about a minute; at 60 s it was stopped part way, left a
    # stale shallow.lock and a short copy (saving 'cannot judge'; plan gate and body check false alarms)
    try:
        return subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True,
                              timeout=300 if a[:1] == ('fetch',) else 60).stdout
    except (OSError, subprocess.TimeoutExpired):
        return ''


class Rec:
    """The real records, read on first use. Any attribute may be set beforehand (a kittest's saved example)."""
    def __init__(self, now=None, **given):
        self.now = now or datetime.now(timezone.utc)
        self.since = self.now - timedelta(days=DAYS)
        self.__dict__.update(given)

    def __getattr__(self, k):
        if k.startswith('_'):
            raise AttributeError(k)
        v = getattr(self, '_load_' + k)()
        setattr(self, k, v)
        return v

    def _load_commits(self):
        """[(hash, iso time, session tail (8), [files])] on every known branch, last 7 days."""
        out, cur = [], None
        for ln in _git('log', '--remotes', '--all', f'--since={self.since.isoformat()}', '--format=@@%H\t%cI\t%B%x00',
                       '--name-only').splitlines():
            if ln.startswith('@@'):
                h, t, body = (ln[2:].split('\t', 2) + ['', ''])[:3]
                cur = [h, t, '', []]
                out.append(cur)
                m = re.search(r'session_(\w+)', body)
                cur[2] = m.group(1)[-8:] if m else ''
            elif cur is not None:
                m = re.search(r'session_(\w+)', ln)
                if m and not cur[2]:
                    cur[2] = m.group(1)[-8:]
                elif ln.strip() and '\x00' not in ln and '/' in ln and not ln.startswith(' ') and os.sep != ln[0]:
                    if re.match(r'^[\w.-]+(/[\w.-]+)+$', ln.strip()):
                        cur[3].append(ln.strip())
        return out

    def _load_added_films(self):
        """Videos in animations/ (not drafts) first added in the last 7 days, on any branch."""
        import catalogue           # tool-health-fix 17 Dec: a short copy's edge commit is not 'first saved' (47 old films)
        self.on_main               # the week's history first
        return sorted({f for _, f in catalogue.added_files('--remotes', '--all', f'--since={self.since.isoformat()}',
                                                     '--', 'animations/*.mp4')})

    def _load_on_main(self):
        # tool-health-fix 5 (7 Dec): on a short copy (a fresh chat holds only the last ~70 commits) a week's older work
        # looked missing from the main line ("5 of 8 chats ... no work on the main line", a false alarm). The week's
        # history is fetched first; a stale git lock left by a stopped fetch (over 10 minutes old) is cleared.
        if _git('rev-parse', '--is-shallow-repository').strip() == 'true':
            lock = os.path.join(ROOT, '.git', 'shallow.lock')
            if os.path.exists(lock) and os.path.getmtime(lock) < datetime.now().timestamp() - 600:
                os.remove(lock)
            _git('fetch', '-q', f'--shallow-since={(self.since - timedelta(days=2)).date().isoformat()}', 'origin', MAIN)
            if not _git('log', '-1', '--format=%H', 'origin/' + MAIN, f'--until={self.since.isoformat()}').strip():
                self.short_copy = True
        ref = 'origin/' + MAIN if _git('rev-parse', '--verify', '-q', 'origin/' + MAIN).strip() else 'HEAD'
        return set(_git('log', ref, f'--since={self.since.isoformat()}', '--format=%H').split())

    def _load_rows(self):
        """Every chat row in the cost records (all films) dated in the last 7 days, with its record's name."""
        out = []
        for f in glob.glob(os.path.join(ROOT, 'notes', 'ledger', '*.json')):
            try:
                d = json.load(open(f))
            except (OSError, ValueError):
                continue
            for r in d.get('chats', []) if isinstance(d, dict) else []:
                if isinstance(r, dict) and r.get('date', '') >= self.since.date().isoformat():
                    out.append(dict(r, record=os.path.basename(f)[:-5]))
        return out

    def _load_sam(self):
        """[(iso time, text, file)] of every saved message of Sam's in the last 7 days."""
        out = []
        for f in glob.glob(os.path.join(ROOT, 'notes', 'ledger', 'sam', '*.md')):
            for part in re.split(r'^### ', open(f, encoding='utf-8').read(), flags=re.M)[1:]:
                t, _, body = part.partition('\n')
                body = re.sub(r'^\(handover log:[^\n]*\)\s*$', '', body, flags=re.M).strip()
                if t.strip() >= self.since.isoformat()[:19]:
                    out.append((t.strip(), body, os.path.basename(f)))
        return sorted(out)

    def _load_shows(self):
        """{session tail: [(iso time, film, [files pointed to])]} from the code finder's logs, last 7 days."""
        out = {}
        for lg in glob.glob(os.path.join(ROOT, 'notes', 'logs', '*-show.log')):
            film = os.path.basename(lg)[:-len('-show.log')]
            for ln in open(lg, encoding='utf-8'):
                p = ln.rstrip('\n').split('\t')
                if len(p) >= 6 and p[0] >= self.since.isoformat()[:19]:
                    pts = [p[3].split(':')[0]] + (p[6].split(',') if len(p) > 6 and p[6] else [])
                    out.setdefault(p[5][-8:].lower(), []).append((p[0], film, pts, p[4] if p[4] != '-' else ''))
        return out

    def _load_plainlog(self):
        out = []
        try:
            for ln in open(os.path.join(ROOT, 'notes', 'logs', 'plainwords.log'), encoding='utf-8'):
                try:
                    out.append(json.loads(ln))
                except ValueError:
                    pass
        except OSError:
            pass
        return out

    def _load_hooks(self):
        """[(event, matcher, command)] from .claude/settings.json."""
        try:
            h = json.load(open(os.path.join(ROOT, '.claude', 'settings.json')))['hooks']
        except (OSError, ValueError, KeyError):
            return []
        return [(ev, g.get('matcher', ''), x.get('command', '')) for ev, gs in h.items() for g in gs
                for x in g.get('hooks', [])]

    def _load_notes_lines(self):
        out = []
        for f in glob.glob(os.path.join(ROOT, 'notes', '*.md')) + glob.glob(os.path.join(ROOT, 'notes', 'archive', '*.md')):
            out += [x for x in open(f, encoding='utf-8').read().splitlines() if len(x) > 20]
        return out

    def _load_routine_cmds(self):
        return routine_commands()

    def _load_edits_by_film(self):
        """{film: [(iso time, file)]}: drawing files changed by the chats whose cost row is that film's."""
        by = {}
        for r in self.rows:
            s = (r.get('sid') or '')[-8:].lower()
            if s:
                by.setdefault(s, r['record'])
        out = {}
        for s, eds in _edits_by_session(self).items():
            if s in by:
                out.setdefault(by[s], []).extend(eds)
        return out

    def _load_films(self):
        """The films worked on in the last 7 days that have their own code (source/NAME.py)."""
        names = {r['record'] for r in self.rows}
        return sorted(n for n in names if os.path.exists(os.path.join(HERE, n.replace('-', '_') + '.py')))

    def _load_page_files(self):
        import page
        return {f: [os.path.basename(x) for x in page.files(f)] for f in self.films}

    def _load_learned(self):
        try:
            w = json.load(open(os.path.join(ROOT, 'notes', 'learn', 'plain-words', 'words.json')))
        except (OSError, ValueError):
            return [], []
        ex = sorted(os.path.basename(f) for f in glob.glob(os.path.join(ROOT, 'notes', 'learn', 'plain-words', 'bad-*')))
        return w.get('learned', []), ex


def _plural(n, one, many=None):
    return f'{n} {one if n == 1 else (many or one + "s")}'


def _real_sam(R):
    """Sam's own typed messages: not a chat's opening prompt written by the chain, not a system notice."""
    return [(t, x, f) for t, x, f in R.sam if not NOT_SAM_RE.search(x) and not CHAIN_RE.search(x)]


# ------------------------------------------------------------------------------------------------ the tools
def handover_reach(R):
    if not any(ev == 'UserPromptSubmit' and 'handover.py log' in c for ev, _, c in R.hooks):
        return 'broken', 'the message saver is not switched on'
    chain = [t for t, x, _ in R.sam if CHAIN_RE.search(x) or NOT_SAM_RE.search(x)]
    if chain:
        return 'partly', (f'it saves {_plural(len(chain), "message")} written by a chat (a chat\'s opening '
                          f'instructions, or a system notice) as if Sam typed them, so the start check asks for them '
                          f'to be carried as his words')
    blind = _notes_unread(R)
    if blind:
        return 'partly', (f'the end-of-chat checks read none of Sam\'s messages in {_plural(len(blind), "chat")} since '
                          f'21 Dec whose saved log holds notes (e.g. chat {blind[0]}): the ledger counted 0 notes '
                          f'(handover.turns; Dumbsday lessons 1)')
    return 'ok', 'every saved message is Sam\'s own'


def _notes_unread(R, since='2026-12-21'):   # the first full day after the fix (on 18-20 Dec: 30 chats)
    """Dumbsday lessons 1 (Sam's Y, 20 Dec): chats whose cost row counted 0 notes though Sam's saved log for that
    chat holds a message that is a note (handover.turns read none: until 20 Dec it skipped every typed message)."""
    import ledger
    saved = {}
    for _, x, f in _real_sam(R):
        m = x.strip()
        if m and not ledger.NOT_A_NOTE.match(m) and not (m.endswith('?') and '\n' not in m):
            saved[os.path.basename(f or '')[:8].lower()] = True
    return [r.get('chat') or r['sid'][-8:] for r in R.rows if r.get('date', '') >= since and r.get('sid')
            and r.get('notes') == 0 and saved.get(r['sid'][-8:].lower())]


def handover_use(R):
    """What actually happened: a request of Sam's that no notes line carried, which he then had to make again later
    (most of his words again, in a later hour). The share carried is the handover's own measure, shown beside it."""
    import handover, functools
    lines = R.notes_lines
    asks = [(t, a, n) for t, x, _ in _real_sam(R) for n, a in handover.asks(re.sub(r'@"[^"]*"', ' ', x))]
    if not asks:
        return 'ok', 'no requests from Sam this week'
    plain = handover.words
    handover.words = functools.lru_cache(maxsize=None)(plain)      # each notes line read once, not once per ask
    try:
        lost = [(t, a) for t, a, n in asks if not handover.carried(a, lines, n)]
        W = lambda a: set(handover.words(a)[0])
        again = []
        for t, a in lost:
            A = W(a)
            if len(A) >= 4:
                for t2, b, _ in asks:
                    quoted = a.strip(' ."')[:60] in b                 # a chat quoting him is not Sam asking again
                    if t2[:13] > t[:13] and not quoted and len(A & W(b)) / len(A) >= 0.6:
                        again.append((t, a, t2))
                        break
    finally:
        handover.words = plain
    if again:
        return 'partly', (f'{_plural(len(again), "request")} of Sam\'s this week were never written in the notes and he '
                          f'had to make them again (e.g. "{again[0][1][:60]}", {again[0][0][:10]}, again '
                          f'{again[0][2][:10]})')
    return 'ok', (f'no request of Sam\'s this week had to be made twice ({len(asks) - len(lost)} of {len(asks)} '
                  f'sentences are carried word for word; the rest are replies and remarks)')


def costwatch_reach(R):
    if not any(ev == 'PostToolUse' and 'costwatch.py' in c and m in ('*', '') for ev, m, c in R.hooks):
        return 'broken', 'it is not run after every step'
    measured = {r.get('sid') for r in R.rows if r.get('steps')}
    bare = {r['sid']: r for r in R.rows if r.get('sid') and not r.get('steps') and r['sid'] not in measured}
    new = [r for r in bare.values() if r.get('date', '') >= FIX_DATE]       # tool-health-fix 3: the real-cost row now
    if new:                                                                # takes its own count at the chat's end
        return 'partly', f'{_plural(len(new), "chat")} this week have no step count (e.g. chat {new[0].get("chat")})'
    old = f'; {_plural(len(bare), "older chat")} from before {FIX_DATE} were measured on machines now gone' if bare else ''
    return 'ok', 'every step is priced and every chat\'s cost row carries its step count' + old


def costwatch_use(R):
    over = [r for r in R.rows if (r.get('hist_k') or 0) > RED_K and r.get('date', '') >= FIX_DATE]
    before = [r for r in R.rows if (r.get('hist_k') or 0) > RED_K and r.get('date', '') < FIX_DATE]
    if over:
        return 'partly', (f'{_plural(len(over), "chat")} this week went past the red line without handing over '
                          f'(e.g. chat {over[0].get("chat")}, {over[0].get("hist_k")} thousand)')
    return 'ok', (f'no chat went past the red line ({len(R.rows)} chats this week)' + (
        f'; {_plural(len(before), "chat")} did before {FIX_DATE}, when red was said only once (e.g. chat '
        f'{before[0].get("chat")})' if before else ''))


def routine_commands(texts=None):
    """The commands the guides and notes tell a chat to run for a whole-film render or the finishing step, as written
    now (so a new way of starting routine work is tested as soon as a guide names it). [(command, routine?)]: a
    command with --span is a short clip, which the guard must let through."""
    if texts is None:
        texts = [open(f, encoding='utf-8').read() for f in glob.glob(os.path.join(ROOT, 'guides', '*.md'))
                 + glob.glob(os.path.join(ROOT, 'notes', '*.md')) + [os.path.join(ROOT, 'CLAUDE.md')]]
    out = set()
    for t in texts:
        for c in re.findall(r'`((?:time\s+)?(?:cd \S+ && )?python3?\s[^`]*?(?:finish\.py|\.py (?:final|animatic))[^`]*)`', t):
            c = ' '.join(c.replace('NAME', 'brexit_is_done').replace('FILM', 'brexit_is_done').split())
            out.add((c, '--span' not in c))
    return sorted(out)


def modelguard_reach(R):
    import modelguard
    cmds = R.routine_cmds
    wrong = [c for c, want in cmds if bool(modelguard.routine(c)) != want]
    if wrong:
        return 'partly', (f'it misreads {_plural(len(wrong), "command")} the guides give for routine work, e.g. '
                          f'"{wrong[0][:70]}"')
    return 'ok', f'it reads all {len(cmds)} routine commands the guides give'


def modelguard_use(R):
    """An Opus chat whose record counts a routine step: caught if the guard's log refused it in that chat; slipped if
    not (only since the guard went in)."""
    try:
        log = open(os.path.join(ROOT, 'notes', 'logs', 'modelguard.log'), encoding='utf-8').read().lower()
    except OSError:
        log = ''
    began = _git('log', '--format=%cI', '--diff-filter=A', '--', 'notes/logs/modelguard.log').split()[-1:] or ['']
    import modelguard

    def ran_routine(r):
        """tool-health-fix 4b (7 Dec): the row's commands judged by the guard's rule as it is now, when the row keeps
        them (chat 1ea51afe's 5 'routine' steps of 30 Nov were short clips an older count took for routine work)."""
        cmds = [x[4] for x in ((r.get('search') or {}).get('list') or []) if len(x) > 4]
        if cmds:
            return any(modelguard.routine(c) for c in cmds)
        return bool((r.get('calls') or {}).get('routine'))
    tried = [r for r in R.rows if r.get('model') in ('opus', 'fable') and r.get('date', '') > began[0][:10]
             and ran_routine(r)]                                     # the log began on that day: later days only
    slipped = [r for r in tried if (r.get('sid') or r.get('chat', ''))[-8:].lower() not in log]
    if slipped:
        return 'partly', (f'{_plural(len(slipped), "Opus chat")} ran routine work this week with no refusal logged '
                          f'(e.g. chat {slipped[0]["chat"]}, {slipped[0]["date"]})')
    return 'ok', f'it stopped every routine step tried on Opus this week ({len(tried)})'


def chainguard_reach(R):
    """R15 (17 Dec): the real DWP'd case replayed: chat 14 opened on Opus against a Sonnet Next line is refused, and
    on Sonnet it is let through."""
    import tempfile
    import chainguard
    d = tempfile.mkdtemp()
    nf = os.path.join(d, 'dwpd.md')
    open(nf, 'w').write("- **Next (chat 11, Sonnet):** look at frames 47.0-50.6 s at full size\n")
    ask = lambda m: str(chainguard.decide({'tool_name': 'mcp__claude-code-remote__create_session',
                                           'tool_input': {'prompt': "DWP'd chat 14", 'model': m}},
                                          os.path.join(d, 'st'), os.path.join(d, 'log'), parent='session_x',
                                          film='dwpd', notes=nf))
    if "'deny'" not in ask('opus'):
        return 'broken', "a chat handed to Sonnet can still be opened on Opus (DWP'd chat 14, 4 Dec, replayed)"
    if "'deny'" in ask('sonnet'):
        return 'broken', 'a chat opened on the model its Next line names is refused'
    return 'ok', "it refuses opening a chat on another model than the notes' Next line names (DWP'd chat 14 replayed)"


def chainguard_use(R):
    """Chats this week that ran on another model than their handover named (chainguard.log 'switch' lines), counted
    only after the R15 fix went in (17 Dec): each one is a chat the opening step let through or Sam opened by hand."""
    try:
        lines = open(os.path.join(ROOT, 'notes', 'logs', 'chainguard.log'), encoding='utf-8').read().splitlines()
    except OSError:
        lines = []
    since = max(R.since.isoformat()[:16], '2026-12-17T12')
    rows = [ln.split('\t') for ln in lines]
    sw = [r for r in rows if len(r) > 3 and r[2] == 'switch' and r[0][:16] >= since]
    stopped = [r for r in rows if len(r) > 3 and r[2] == 'refused' and 'Next line' in r[3] and r[0][:16] >= since]
    if sw:
        return 'partly', (f'{_plural(len(sw), "chat")} ran on another model than its handover named '
                          f'(e.g. chat {sw[0][1]}, {sw[0][0][:10]}: {sw[0][3][:40]})')
    return 'ok', (f'every chat this week opened on the model its handover named '
                  f'({_plural(len(stopped), "wrong opening")} refused)')


def _dyn_imports(path):
    """source/ modules a file loads by name (__import__('x'), importlib.import_module('x')): the plain import scan
    does not see these."""
    try:
        src = open(path, encoding='utf-8').read()
    except OSError:
        return set()
    got = set(re.findall(r"""(?:__import__|import_module)\(\s*['"](\w+)['"]""", src))
    return {m for m in got if os.path.exists(os.path.join(HERE, m + '.py'))}


def _tools():
    """The project's own tools (the watcher's list of systems, the hooks): a note on a film never lands in these, so
    the finder need not point to them."""
    import watcher
    return {k.split()[0] for k in watcher.PROMISES} | {os.path.basename(f) for f in glob.glob(os.path.join(ROOT, '.claude', 'hooks', '*.py'))} | {'kittests.py', 'hookran.py'} | BOOKKEEPING


# R16 chat 5: the files that measure chats (steps, cost, charts), not drawings. Chat 4 replayed Sam's old notes to
# test the finder, then changed stepcost.py: 4 of the 12 'real notes' were those trials and 3 of them 'missed'.
BOOKKEEPING = {'stepcost.py', 'costline.py', 'costbreak.py', 'metrics_data.py', 'metrics_chart.py', 'notesteps.py'}


def closure(film):
    """Every source file the film's code loads, worked out here on its own (not with the finder's list): its own
    files, then each import, at the top, inside a def, or by name (__import__), followed through; other films' code
    left out. R12's blind spot (the finder searched only the film's own files) is the gap between the two."""
    import ast, page
    others = page._film_mods()
    mine = [os.path.basename(f)[:-3] for f in page.own_files(film)]
    seen, todo = set(mine), list(mine)
    while todo:
        path = os.path.join(HERE, todo.pop() + '.py')
        try:
            tree = ast.parse(open(path, encoding='utf-8').read())
        except (OSError, SyntaxError):
            continue
        got = set()
        for n in ast.walk(tree):
            if isinstance(n, ast.Import):
                got |= {a.name.split('.')[0] for a in n.names}
            elif isinstance(n, ast.ImportFrom) and n.module and not n.level:
                got.add(n.module.split('.')[0])
        got |= _dyn_imports(path)
        for m in got:
            if m not in seen and (m not in others or m in mine) and os.path.exists(os.path.join(HERE, m + '.py')):
                seen.add(m); todo.append(m)
    return {m + '.py' for m in seen}


def finder_reach(R):
    gaps, tools = [], _tools()
    for film, fs in R.page_files.items():
        have = set(fs)
        for f in sorted((R.closures.get(film) if 'closures' in R.__dict__ else closure(film)) - have - tools):
            gaps.append(f'{f} (the {film} drawing code uses it)')
        # R16 (Sam, 29 Nov: "I was assured the code lookup could now reach 100% of the project"): the yardstick was
        # only the files a film already loads, so it said 'ok' with 214 of 362 files out of reach (checks run from
        # outside, kit not yet used, a new film's whole kit). Now every file in source/ is the yardstick.
        allf = R.all_files if 'all_files' in R.__dict__ else {os.path.basename(x) for x in glob.glob(os.path.join(HERE, '*.py'))}
        for f in sorted(allf - have):
            gaps.append(f'{f} (in the project; {film}\'s lookup cannot see it)')
    if gaps:
        return 'partly', f'it does not search {gaps[0]}' + (f' and {len(gaps) - 1} more' if len(gaps) > 1 else '')
    return 'ok', ('it searches every file in the project (' + ', '.join(f'{k}: {len(v)} files' for k, v in R.page_files.items()) + ')')


def _edits_by_session(R):
    """{session tail: [(iso time, file)]}: code files each chat changed this week (source/*.py)."""
    out = {}
    for h, t, s, fs in R.commits:
        for f in fs:
            if s and re.match(r'source/[\w]+\.py$', f):
                out.setdefault(s.lower(), []).append((t, os.path.basename(f)))
    return out


REPLAY_MAX = 12
_GENERIC = 'sam note notes dec nov fix fixed chat handover animatic shot film work'


def _edit_messages(R):
    """{(session tail, iso time, file): the save message of the commit that changed it}."""
    out = {}
    for h, t, s, fs in R.commits:
        if s and any(re.match(r'source/[\w]+\.py$', f) for f in fs):
            msg = _git('log', '-1', '--format=%B', h) or None    # unknown (a kit test's saved example): unfiltered
            for f in fs:
                out[(s.lower(), t, os.path.basename(f))] = msg
    return out


def finder_use(R, show_fn=None):
    """Last week's real notes, asked again of the finder as it is NOW: does it point to a drawing file that chat then
    changed? (A chat that changed only tools, or nothing, is not counted.)"""
    import page
    import parts                     # a hit in a part (views_c.py) is its module's (views.py), as last week's edits were
    mod = lambda f: os.path.basename(parts.family(os.path.join(os.path.dirname(os.path.abspath(__file__)), f))[0])
    show_fn = show_fn or (lambda film, note: [mod(h.split()[0].split(':')[0]) for h, _ in page.show(film, note, 40)
                                              if not h.startswith('also')])
    edits, tools, cases = _edits_by_session(R), _tools(), []
    # tool-health-fix 17 Dec, 1: an edit was paired with every note the chat asked before it, so the head-turn note
    # (Sam's note 1, 14 Dec, still waiting on his answer) was 'fixed' by the ear fix (note 2, people_parts.py) and
    # counted as a miss. Now an edit pairs with a note only when its save message shares one of the note's words.
    said = _edit_messages(R)
    for sid, calls in R.shows.items():
        for t, film, pts, note in calls:
            # R16 (29 Nov): a kit test or still.py is never the drawing fix (the finder's own trial runs edited only
            # those, and 9 of 12 'notes' were such trials); with them out, only real fixes are replayed
            nw = page._note_words(note) - page._words(film.replace('-', ' ') + ' ' + ' '.join(film.split('-')) + ' ' + _GENERIC)
            ed = {f for te, f in edits.get(sid, []) if te[:19] >= t[:19] and f not in tools
                  and not f.startswith('kittests') and f != 'still.py'
                  and (said.get((sid, te, f)) is None or nw & page._note_words(said[(sid, te, f)]))}
            if ed and note and film in R.page_files:
                cases.append((t, film, note, ed))
    cases = sorted(cases)[-REPLAY_MAX:]
    if not cases:
        return 'ok', 'no note this week was followed by a drawing fix to replay'
    missed = []
    for t, film, note, ed in cases:
        if not ed & set(show_fn(film, note)):
            missed.append((note, sorted(ed)))
    if len(missed) > len(cases) // 3:
        return 'partly', (f'asked again now, {len(cases) - len(missed)} of {len(cases)} of last week\'s notes lead to '
                          f'the code that was fixed (e.g. "{missed[0][0][:50]}" was fixed in {missed[0][1][0]})')
    return 'ok', f'asked again now, {len(cases) - len(missed)} of {len(cases)} of last week\'s notes lead to the code that was fixed'


def finderwarn_reach(R):
    import finderwarn
    pat = finderwarn.film_re()
    shared = sorted({f for fs in R.page_files.values() for f in fs if not pat.search('source/' + f)})
    if shared and getattr(finderwarn, 'SAY_KIT', None):    # R16: a hand search of shared code gets its own line
        return 'ok', f'it watches the film\'s code and the shared code ({_plural(len(shared), "shared file")}) the finder covers'
    if shared:
        return 'partly', (f'it reminds a chat only when it hand-searches a film\'s own code, not the shared drawing '
                          f'code the finder now covers ({_plural(len(shared), "file")}, e.g. {shared[0]})')
    return 'ok', 'it watches every file the finder covers'


def finderwarn_use(R):
    rounds = [r for r in R.rows if r.get('notes')]              # a round of Sam's notes: the finder's own job
    hand = [r for r in rounds if (r.get('calls') or {}).get('film-file search') and not (r.get('calls') or {}).get('page.py')]
    if len(hand) > max(1, len(rounds) // 5):
        return 'partly', (f'in {len(hand)} of {len(rounds)} rounds of Sam\'s notes this week the chat searched film code '
                          f'by hand and never used the finder (the reminder warns, it does not stop)')
    return 'ok', f'{len(rounds) - len(hand)} of {len(rounds)} rounds of Sam\'s notes this week used the finder'


def page_reach(R):
    import page
    old = [f for f in R.films if page.stale(f)]
    if old and len(old) == len(R.films):
        return 'partly', f'the page is older than the code for {", ".join(old)} (it is rebuilt on the next finder call)'
    return 'ok', 'each film\'s page is current'


def page_use(R):
    rounds = [r for r in R.rows if r.get('notes')]
    whole = [r for r in rounds if (r.get('calls') or {}).get('whole-file .py read')]
    if len(whole) > max(1, len(rounds) // 5):
        return 'partly', (f'in {len(whole)} of {len(rounds)} rounds of Sam\'s notes this week the chat read whole code '
                          f'files instead of the page')
    return 'ok', f'{len(rounds) - len(whole)} of {len(rounds)} rounds of Sam\'s notes this week read the page, not whole files'


def packs_reach(R):
    txt = open(os.path.join(ROOT, 'guides', 'job-packs.md'), encoding='utf-8').read()
    refs = set(re.findall(r'(?<![\w/])((?:source|guides|notes|story|\.claude/hooks)/[\w./-]+\.(?:py|md|sh|txt|json|tsv))', txt))
    dead = sorted(r for r in refs if 'NAME' not in r and 'FILM' not in r and not os.path.exists(os.path.join(ROOT, r)))
    if dead:
        return 'partly', f'it names {_plural(len(dead), "file")} that no longer exist (e.g. {dead[0]})'
    return 'ok', f'all {len(refs)} files the packs name exist'


def packs_use(R):
    txt = open(os.path.join(ROOT, 'guides', 'job-packs.md'), encoding='utf-8').read()
    heads = {h.strip().lower() for h in re.findall(r'^##+\s*([^(\n]+)', txt, re.M)}
    bad, n = [], 0
    for f in glob.glob(os.path.join(ROOT, 'notes', '*.md')):
        for m in re.finditer(r'^Read:[^\n]*?job-packs\.md\s*"([^"]+)"', open(f, encoding='utf-8').read(), re.M):
            n += 1
            if not any(m.group(1).strip().lower() in h or h in m.group(1).strip().lower() for h in heads):
                bad.append((os.path.basename(f), m.group(1)))
    if bad:
        return 'partly', f'{_plural(len(bad), "handover")} name a pack section that does not exist (e.g. "{bad[0][1]}")'
    return 'ok', f'all {n} handovers name a pack that exists'


def kittests_reach(R):
    tests = set(re.findall(r'^@test\ndef (\w+)', ''.join(open(f, encoding='utf-8').read() for f in __import__('kitstamps').kit_files()), re.M))
    try:
        stamped = {ln.split('\t')[0] for ln in open(os.path.join(ROOT, 'notes', 'kittest-stamps.tsv'), encoding='utf-8')
                   if not ln.startswith('#')}
    except OSError:
        stamped = set()
    never = sorted(tests - stamped)
    if len(never) > len(tests) // 10:
        return 'partly', (f'{_plural(len(never), "test")} of {len(tests)} have never passed with a record of the '
                          f'files they read, so they run again every time (e.g. {never[0]})')
    return 'ok', (f'{len(tests) - len(never)} of {len(tests)} tests know which files they read, so only changed ones '
                  f're-run')


def kittests_use(R):
    import kitfilm
    rows = [r for r in kitfilm.rows() if len(r) > 3 and r[2] >= R.since.isoformat()[:16] and not r[3].startswith('seed')]
    starts = [r for r in rows if r[1] == 'start']
    runs = 0
    try:
        runs = sum(1 for ln in open(os.path.join(ROOT, 'notes', 'kittest-stamps.tsv'), encoding='utf-8')
                   if not ln.startswith('#') and ln.split('\t')[3:4] and ln.split('\t')[3] >= R.since.isoformat()[:16])
    except OSError:
        pass
    return 'ok', (f'{_plural(len(starts), "film start")} this week ran the tests; {runs} test passes were recorded so '
                  f'unchanged tests were not run again')


def ledger_reach(R):
    if not any(ev == 'Stop' and 'ledger.py auto' in c for ev, _, c in R.hooks):
        return 'broken', 'the automatic cost row is not switched on'
    # tool-health-fix 5 (7 Dec): rows written before the chat id was read a second way are named, not counted
    bare = [r for r in R.rows if not r.get('sid') and r.get('date', '') >= FIX_DATE]
    old = [r for r in R.rows if not r.get('sid') and r.get('date', '') < FIX_DATE]
    rowed = {(r.get('sid') or '')[-8:].lower() for r in R.rows}
    worked = {s.lower() for _, t, s, fs in R.commits if s and t[:10] >= FIX_DATE
              and any(not f.startswith('notes/ledger/') for f in fs)}
    none = sorted(worked - rowed)
    if bare:
        return 'partly', f'{len(bare)} of {len(R.rows)} cost rows since {FIX_DATE} do not say which chat they belong to'
    if len(none) > max(1, len(worked) // 10):
        return 'partly', f'{len(none)} of {len(worked)} chats that saved work since {FIX_DATE} have no cost row'
    return 'ok', (f'{len(worked) - len(none)} of {len(worked)} chats that saved work since {FIX_DATE} have a cost row'
                  + (f'; {len(old)} rows from before it name no chat (the chat\'s id was not read then)' if old else ''))


def ledger_use(R):
    priced = [r for r in R.rows if r.get('cost')]
    blank = len(R.rows) - len(priced)
    if blank > max(1, len(R.rows) // 10):
        return 'partly', f'{blank} of {len(R.rows)} cost rows this week have no cost'
    return 'ok', f'{len(priced)} of {len(R.rows)} chats this week are priced'


def meter_reach(R):
    if not any(ev == 'PostToolUse' and 'meter.py hook' in c for ev, _, c in R.hooks):
        return 'broken', 'the step that files a reading by itself is not switched on'
    import meter
    seen, named = meter.measured()['now'], set(meter._letters().values())
    if any(a.startswith('?') for a in seen):
        return 'partly', 'an account is recording without a letter: ask Sam which it is'
    left = sorted(named - set(seen))
    if left:
        return 'partly', f'no reading yet from {_plural(len(left), "account")} ({", ".join(left)}): the next chat there files it'
    return 'ok', f'every named account has readings ({", ".join(sorted(seen))})'


def meter_use(R):
    import meter
    if not os.path.exists(meter.FILE):
        return 'broken', 'nothing has been filed'
    m = meter.read(open(meter.FILE, encoding='utf-8').read())
    since = R.now - timedelta(days=DAYS)
    lately = {x[2] for x in m['worked'] if x[4] >= since}
    read = {x[2] for x in m['meter'] if x[0] >= since}
    none = lately - read
    if len(none) > max(1, len(lately) // 4):
        return 'partly', f'{len(none)} of {len(lately)} chats at work this week never read the meter'
    return 'ok', f'{_plural(len(read), "chat")} read the meter this week'


def save_reach(R):
    import branches
    try:
        bs = R.branches if 'branches' in R.__dict__ else branches.scan(ROOT, days=DAYS, now=R.now.timestamp())
    except Exception as e:                                    # a scan that cannot run is itself the finding
        return 'broken', f'the branch scan could not run ({type(e).__name__})'
    notes = ' '.join(open(f, encoding='utf-8').read() for f in glob.glob(os.path.join(ROOT, 'notes', '*.md')))
    left = [b[0] for b in bs if b[0] not in notes]
    if left:
        return 'partly', (f'{_plural(len(left), "branch", "branches")} (separate copies a chat saved to) hold work '
                          f'that is neither on the main copy nor named in the notes (e.g. {left[0]})')
    return 'ok', f'every branch with work is on the main line or named in the notes ({len(bs)} named)'


def save_use(R):
    on_main = R.on_main
    if R.__dict__.get('short_copy'):
        return 'broken', 'cannot judge: this copy of the project holds less than a week of history and could not fetch more'
    worked = {}
    for h, t, s, fs in R.commits:
        if s:
            worked.setdefault(s.lower(), []).append(h)
    off = sorted(s for s, hs in worked.items() if not any(h in R.on_main for h in hs))
    notes = ' '.join(open(f, encoding='utf-8').read() for f in glob.glob(os.path.join(ROOT, 'notes', '*.md')))
    named = [s for s in off if any(b.split('/', 1)[-1] in notes for b in
                                   _git('branch', '-r', '--contains', worked[s][0]).split())]
    off = [s for s in off if s not in named]
    if off:
        return 'partly', f'{len(off)} of {len(worked)} chats this week have no work on the main line (e.g. chat {off[0]})'
    return 'ok', (f'every chat that saved work this week ({len(worked)}) reached the main copy'
                  + (f', or a separate copy named in the notes ({len(named)})' if named else ''))


def _is_final(humancheck, path):
    """humancheck.is_final as a real send sees it: the kit tests switch on 'every video is final' (SENDGATE_ALL) for
    themselves, and toolhealth imports them (catalogue_use), so the switch is set aside here (tool-health-fix 6)."""
    was = os.environ.pop('SENDGATE_ALL', None)
    try:
        return humancheck.is_final(path)
    finally:
        if was is not None:
            os.environ['SENDGATE_ALL'] = was


def body_reach(R):
    import humancheck
    if not any(ev == 'PreToolUse' and 'humancheck.py sendgate' in c for ev, _, c in R.hooks):
        return 'broken', 'the send check is not switched on'
    notes = ' '.join(open(f, encoding='utf-8').read() for f in glob.glob(os.path.join(ROOT, 'notes', '*.md'))
                     + glob.glob(os.path.join(ROOT, 'notes', 'archive', '*.md')))
    finals = [f for f in glob.glob(os.path.join(ROOT, 'animations', '*-vertical.mp4'))
              + glob.glob(os.path.join(ROOT, 'animations', '*-story.mp4')) if os.path.basename(f) in notes]
    blind = [os.path.basename(f) for f in finals if not _is_final(humancheck, f)]
    if blind:
        return 'partly', f'it does not know {blind[0]} is a finished film'
    return 'ok', f'it knows all {len(finals)} finished films'


def body_use(R):
    """Finished films first saved this week (tool-health-fix 6, 7 Dec: was every film a commit touched, so 50 old
    films moved or re-saved read as new) each have a body check record, or were sent by Sam's own Override (his
    choice, named; never a tool miss)."""
    import humancheck
    new = sorted({f for f in R.added_films if _is_final(humancheck, os.path.join(ROOT, f))})
    bare = [f for f in new if os.path.exists(os.path.join(ROOT, f)) and humancheck.load(os.path.join(ROOT, f)) is None]
    try:
        over = open(os.path.join(ROOT, 'notes', 'logs', 'overrides.log'), encoding='utf-8').read()
    except OSError:
        over = ''
    chosen = [f for f in bare if os.path.basename(f) in over]
    bare = [f for f in bare if f not in chosen]
    if bare:
        return 'partly', f'{_plural(len(bare), "finished film")} first saved this week have no body check record (e.g. {bare[0]})'
    said = f'; {_plural(len(chosen), "film")} sent by Sam\'s Override, his choice (e.g. {os.path.basename(chosen[0])})' if chosen else ''
    return 'ok', (f'{_plural(len(new) - len(chosen), "finished film")} first saved this week, each with its record' if new
                  else 'no finished film first saved this week (clips and animatics go as made, Sam 26 Nov)') + said


def cast_reach(R):
    import people
    gaps = []
    for film in R.films:
        p = os.path.join(ROOT, 'story', f'{film}-people.txt')
        if not os.path.exists(p) or people.old_cast(film):
            continue
        txt = open(p, encoding='utf-8').read()
        for who, blk in re.findall(r'^#\s*(\w+):[^\n]*\n(.*?)(?=^#\s*\w+:|\Z)', txt, re.M | re.S):
            if re.search(r'^crowd:', blk, re.M):
                continue                                      # the crowd pack's people, each drawn from its own list
            body = re.search(r'^body:([^\n]*)', blk, re.M)
            if not body or not re.search(r'\b(?:woman|man|girl|boy)\b', body.group(1), re.I):
                gaps.append(f'{who} ({film})')
    if gaps:
        return 'partly', f'it is not told whether {gaps[0]} is a man or a woman'
    return 'ok', 'it knows who is a woman in every cast'


def cast_use(R):
    body = [(t, x) for t, x, _ in _real_sam(R) if re.search(r"\b(?:female bod|woman'?s bod|man'?s bod|looks? like a man)", x, re.I)]
    try:
        stops = sum(1 for ln in open(os.path.join(ROOT, 'notes', 'logs', 'handover-end.log'), encoding='utf-8')
                    if 'CAST SHEET' in ln and ln[:10] >= R.since.date().isoformat())
    except OSError:
        stops = 0
    late = [x for x in body if x[0] >= '2026-11-25']           # the women's builds check went in on 25 Nov (rule S12)
    if late:
        return 'partly', f'Sam still had to say a woman looked like a man ({late[0][0][:10]})'
    return 'ok', f'it stopped {_plural(stops, "handover")} this week on a body that did not read right'


def missing(why):
    return lambda R: ('missing', why)


def limits_reach(R):
    """R13: the limits hook is switched on before every step (and after outside tools) and its own test passes; each
    reach is measured (search results, outside tools, faults in the middle of a long printout). Proven live 9 Dec."""
    try:
        hooks = json.load(open(os.path.join(ROOT, '.claude', 'settings.json')))['hooks'].get('PreToolUse', [])
    except (OSError, ValueError, KeyError):
        hooks = []
    on = [g.get('matcher', '') for g in hooks for h in g.get('hooks', []) if 'limits.py' in h.get('command', '')]
    if not on:
        return 'broken', 'it is not switched on (no step before each tool runs it)'
    if not any(m in ('*', '') or ('Bash' in m and 'Read' in m) for m in on):
        return 'broken', f'it is switched on only for {on[0]}, not for shell commands and file reads'
    try:
        post = json.load(open(os.path.join(ROOT, '.claude', 'settings.json')))['hooks'].get('PostToolUse', [])
    except (OSError, ValueError, KeyError):
        post = []
    import importlib.util
    spec = importlib.util.spec_from_file_location('limits', os.path.join(ROOT, '.claude', 'hooks', 'limits.py'))
    L = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(L)
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        if L.test():
            return 'broken', 'its own test fails'
    gaps = []                                       # tool-health-fix 7 (7 Dec): each reach measured, not assumed
    if not any(m in ('*', '') or 'Grep' in m for m in on):
        gaps.append('search results')
    if not any('mcp' in g.get('matcher', '') or g.get('matcher') in ('*', '') for g in post
               for h in g.get('hooks', []) if 'limits.py' in h.get('command', '')):
        gaps.append('outside tools')
    t = '\n'.join(['ok'] * 150 + ['FAIL x'] + ['ok'] * 100)
    if 'FAIL x' not in L.cut_text(t, '/x')[0]:
        gaps.append('faults in the middle of a long printout')
    if gaps:
        return 'partly', 'it does not reach ' + ', '.join(gaps)
    return 'ok', ('it cuts shell printouts, file reads, search results and outside tools\' answers to their first and '
                  'last lines and every fault line between, and puts pictures on one sheet; a picture from a web '
                  'browser is out of its reach (this project uses none), and a command left running in the background is '
                  'not cut (cutting it would hide its progress until it ends)')


def limits_use(R, log=None):
    """R13 (9 Dec): real use is a real cut or refusal in its live log, not only 'it ran' (proven live in chat R13)."""
    import hookran, importlib.util
    spec = importlib.util.spec_from_file_location('limits', os.path.join(ROOT, '.claude', 'hooks', 'limits.py'))
    L = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(L)
    seen = L.live_seen(DAYS, log)
    cuts = sum(v for k, v in seen.items() if k != 'picture')
    if cuts:
        pics = seen.get('picture', 0)
        return 'ok', (f'cut {_plural(cuts, "long printout")} this week' +
                      (f' and asked for one sheet {_plural(pics, "time")}' if pics else ''))
    t = hookran.last('limits.py')
    if t and t > (datetime.now(timezone.utc) - timedelta(days=DAYS)).timestamp():
        return 'ok', 'ran this week; nothing long enough to cut on this machine (proven live 9 Dec)'
    return 'partly', 'switched on but not seen running in a chat on this machine this week'


def catalogue_reach(R):
    """The kit list: every file a row names exists, and no film opened since 25 Nov has a build with no row."""
    sys.path.insert(0, os.path.join(ROOT, 'source'))
    import catalogue
    dead = catalogue.faults()
    if dead:
        return 'partly', f'{_plural(len(dead), "row")} point at a file that is not there ({dead[0][:80]})'
    films = sorted({os.path.basename(f)[:-3] for f in glob.glob(os.path.join(ROOT, 'notes', '*.md'))
                    if (catalogue.film_start(os.path.basename(f)[:-3]) or '') >= '2026-11-25'
                    and glob.glob(os.path.join(ROOT, 'story', os.path.basename(f)[:-3] + '-*.txt'))})   # films only (people or places)
    gaps = [(f, n) for f in films for _, n in catalogue.unlisted(f)]
    if gaps:
        return 'partly', f'{_plural(len(gaps), "new build")} have no row yet (e.g. {gaps[0][1]} for {gaps[0][0]})'
    return 'ok', f"every row's files exist; {_plural(len(films), 'recent film')} have every build listed"


def catalogue_use(R):
    """The finder's first answer on the saved Patriot 5 start lines and ten plain requests (kittest)."""
    sys.path.insert(0, os.path.join(ROOT, 'source'))
    import kittests_health as K
    ok, msg = K.catalogue_finder_right_first()
    return ('ok' if ok else 'partly'), msg


def plangate_reach(R):
    """Wired as a hook on every file edit and at the end of each turn, and the saved habit plans are refused."""
    import plangate as G
    if not any(ev == 'PreToolUse' and 'plangate.py hook' in c for ev, _, c in R.hooks):
        return 'broken', 'it is not switched on for file edits'
    if not any(ev == 'Stop' and 'plangate.py stop' in c for ev, _, c in R.hooks):
        return 'partly', 'it misses plans written by a shell command (the end-of-turn catch is not switched on)'
    old = open(os.path.join(ROOT, 'notes', 'plangate', 'neck-plan-6dec.md'), encoding='utf-8').read()
    if not all(G.text_faults(sec) for _, sec in G.sections(old)):
        return 'broken', 'it lets through the plan written from habit on 6 Dec'
    return 'ok', 'it stops a plan without the eight answers, and one answered with a check alone'


def plangate_use(R):
    """Every plan added to the job list since the gate went in carries its eight answers."""
    import plangate as G
    # tool-health-fix 17 Dec, 4: on a short copy the oldest commit held (no parent here) seems to add every file, so
    # the gate's start was read as that commit, the job list 'before' it came back empty and every old plan (13 Nov)
    # looked new. The week's history is fetched first (R.on_main), and a commit with no parent here is never the start.
    R.on_main
    added = lambda: [r for r in _git('log', '--diff-filter=A', '--format=%h %cI', '--', 'source/plangate.py').split('\n') if r.strip()]
    real = lambda rows: [r.split()[0] for r in rows if r.strip() and _git('rev-parse', '--verify', '-q', r.split()[0] + '~1').strip()]
    rows = added()
    first = real(rows)
    if not first and rows[-1:] and rows[-1].strip():     # only the short copy's edge: fetch the week before it, once
        edge = datetime.fromisoformat(rows[-1].split()[1]) - timedelta(days=7)
        _git('fetch', '-q', f'--shallow-since={edge.date().isoformat()}', 'origin', MAIN)
        first = real(added())
    if not first:
        return 'ok', 'no plans saved since it went in yet'
    rel = 'notes/next-jobs.md'
    before = _git('show', f'{first[-1]}~1:{rel}')
    if not before:
        return 'partly', f'cannot judge: the job list before the gate went in ({first[-1]}) could not be read'
    after = open(os.path.join(ROOT, rel), encoding='utf-8').read()
    new = G.added_plans(before, after)
    bad = G.text_faults(after, new) if new else []
    if bad:
        return 'partly', f'{_plural(len(bad), "plan")} got past it without the answers, e.g. {bad[0][:60]}'
    return 'ok', f'{_plural(len(new), "new plan")} saved since it went in, each with its eight answers'


def clipping_reach(R):
    """Every way a flat person is drawn reaches the checks, and a new film's picture is laid by distance with steady lines (24 Dec)."""
    src = lambda m: open(os.path.join(ROOT, 'source', m + '.py'), encoding='utf-8').read()
    T, FL_, K = src('film_plan'), src('blocks_flat'), src('kittests_clipping')
    miss = [w for w, ok in (('the film engine does not lay its picture by distance', 'with cover.nearest(img):' in T), ('the film engine\'s lines may pop', 'B.SMOOTH[0] = True' in T),
                            ('a flat person drawn by a film\'s own route is not handed over', 'side_door(S, G)' in FL_), ('no test stages every way of drawing', 'def clipping_seen_every_way' in K)) if not ok]
    return ('ok', 'the nearest thing shows by itself in new films, and flat people reach both checks by any route') if not miss else ('partly', '; '.join(miss))


def clipping_use(R):
    """What Sam still has to point at: his own clipping words since it was built."""
    import prevents as P
    said = [q for q in P.notes().items() if q[0][0] == 'said' and q[0][1].split('@')[-1][:10] > '2026-12-24' and re.search(r'\bclip(s|ping|ped)? (through|into)|through (his|her|their) (own )?(arm|body|clothes)', q[1][1], re.I)]
    return ('partly', f'Sam has pointed at {_plural(len(said), "thing")} going through another since 24 Dec: find why it was not seen') if said else ('ok', 'no clipping note from Sam since it was built on 24 Dec (no new film yet either)')


def filmplan_reach(R):
    """The template and the proof scene read from their texts with nothing wrong, and every new film's file is only the call to the engine (24 Dec)."""
    import film_plan as FP
    bad = []
    for name in ('satire-template', 'engine-proof'):
        try:
            F = FP.Film(name)
            bad += [f'{name}: {q}' for q in F.vanishing() + F.reaches()]
        except Exception as e:
            bad.append(f'{name}: {e}')
    if "film_plan.film(globals()" not in open(os.path.join(ROOT, 'source', 'satire_template.py'), encoding='utf-8').read():
        bad.append('the template does not go through the engine')
    return ('ok', 'the template and the proof scene are drawn from their texts, nothing wrong in either') if not bad else ('partly', '; '.join(bad)[:300])


def filmplan_use(R):
    """Films begun since it was built that go through it."""
    import glob
    plans = [os.path.basename(p)[:-len('-plan.txt')] for p in glob.glob(os.path.join(ROOT, 'story', '*-plan.txt'))]
    on = [n for n in plans if n not in ('satire-template', 'engine-proof') and os.path.exists(os.path.join(ROOT, 'source', n.replace('-', '_') + '.py'))]
    return 'ok', f'{_plural(len(on), "film")} drawn through it since it was built on 24 Dec' + ('' if on else ' (no new film yet)')


TOOLS = [
    ('filmplan', 'The film engine', 'a new film is drawn from its people, places and plan by one engine, and what cannot be drawn is said first', filmplan_reach, filmplan_use),
    ('clipping', 'The clipping checks', 'nothing passes through anything, in any way we draw', clipping_reach, clipping_use),
    ('handover', 'The handover', 'nothing Sam says or decides is lost between one chat and the next', handover_reach, handover_use),
    ('costwatch', 'The cost watch', 'every step is priced and a chat hands over in time at amber and red', costwatch_reach, costwatch_use),
    ('modelguard', 'The model guard', 'routine work (finishing, whole-film renders) never runs on the expensive model', modelguard_reach, modelguard_use),
    ('chainguard', 'The chain guard', 'a chat handed to Sonnet (or Opus) opens and stays on that model', chainguard_reach, chainguard_use),
    ('finder', 'The code finder', 'a note finds the code it touches in one step, wherever that code lives', finder_reach, finder_use),
    ('finderwarn', 'The finder reminder', 'a chat that searches code by hand before asking the finder is told at once', finderwarn_reach, finderwarn_use),
    ('catalogue', 'The kit list search', 'a film\'s start finds what is already built, says plainly when nothing fits, and every new build is listed', catalogue_reach, catalogue_use),
    ('page', 'The film page', 'each film has a short page of its code, so a chat reads the page, not whole files', page_reach, page_use),
    ('packs', 'The job packs', 'each stage reads only its own short reading list, and everything it names exists', packs_reach, packs_use),
    ('kittests', 'Kit tests only when needed', 'the checks on the drawing tools run at a film\'s start and end, and only the ones whose files changed', kittests_reach, kittests_use),
    ('ledger', 'The cost records', 'every chat\'s cost is written down so each film\'s cost is known', ledger_reach, ledger_use),
    ('meter', 'The weekly meter', 'the real share of the week each film used is recorded on every account', meter_reach, meter_use),
    ('save', 'Saving to GitHub', 'every chat\'s work reaches the main copy of the project', save_reach, save_use),
    ('body', 'The body check on finished films', 'no finished film reaches Sam without its body check and fresh critique', body_reach, body_use),
    ('cast', 'The cast check', 'every woman in a cast is drawn and read as a woman, every man as a man', cast_reach, cast_use),
    ('limits', 'Printout and picture limits', 'long printouts are cut to the faults and pictures go on one sheet',
     limits_reach, limits_use),
    ('plangate', 'The plan gate', 'no plan for a build or fix is saved until it answers Sam\'s two aims and seven points',
     plangate_reach, plangate_use),
]
RANK = {'ok': 0, 'partly': 1, 'broken': 2, 'missing': 3}


def _run(fn, R):
    try:
        return fn(R)
    except Exception as e:                                   # a part that cannot run is broken, never quiet
        return 'broken', f'its test could not run ({type(e).__name__}: {str(e)[:80]})'


def check(R=None, only=None):
    R = R or Rec()
    out = []
    for tid, name, promise, reach, use in TOOLS:
        if only and tid not in only:
            continue
        r, u = _run(reach, R), _run(use, R)
        out.append((tid, name, promise, r, u, line(name, r, u)))
    return out


def line(name, r, u):
    worst = max((r, u), key=lambda x: RANK[x[0]])
    if worst[0] == 'ok':
        return f'{name}: working.'
    if worst[0] == 'missing':
        return f'{name}: not built yet.'
    misses = '; '.join(x[1] for x in (r, u) if x[0] != 'ok')
    return f'{name}: {"partly working" if worst[0] == "partly" else "broken"} – {misses}.'


def report(rows, why=False):
    head = (f'Tool health ({datetime.now(timezone.utc):%d %b %H:%M}): '
            f'{sum(1 for x in rows if x[-1].endswith("working."))} of {len(rows)} working')
    body = [x[-1] for x in rows]
    if why:
        body = [f'{x[-1]}\n    promise: {x[2]}\n    reach: {x[3][0]}: {x[3][1]}\n    use: {x[4][0]}: {x[4][1]}' for x in rows]
    return '\n'.join([head] + body)


def at_start(film=None, out=OUT):
    """A film's start (kitfilm.at_start / begin): the report beside the kit tests, saved for handover start."""
    text = report(check())
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w', encoding='utf-8').write(text + '\n')
    except OSError:
        pass
    return text


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['start']:
        print(at_start(a[1] if len(a) > 1 else None))
    else:
        print(report(check(only=[x for x in a if not x.startswith('-')] or None), why='--why' in a))
