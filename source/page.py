#!/usr/bin/env python3
"""page: a notes round reads a page, not a film (ranking item 6, overnight chat 3, 14 Nov).

MAP
  build() .... story/FILM-page.md: each of the film's files (source/FILM*.py) with its size and its codemap (every
               def with its line and first docstring line); about a tenth of the code's words (Blessed: 6.7k tokens
               against ~60k). A round chat reads this page, then only the lines a note points to (rule 61).
  files() .... R12 (Sam, 26 Nov: "It should cover everything in the project that we use!!"): the film's own files plus
               every shared file they import, followed through (views, body, limbs, people, solid_seat, the checks;
               ~110 files), other films' code left out. Their map is story/FILM-page-shared.md (never read whole);
               find and show search both. A shared hit gives up show.shared points, so a tie goes to the film.
               handover.py end (reach_faults) flags edits the finder cannot see or never pointed to.
  find() ..... a note's words against the page: the defs whose name or docstring hold most of them, best first, as
               FILE:LINE, so the chat opens 40 lines, not a file. Words of 3+ letters; plurals folded.
  tokens() ... rough size (characters / 4), printed so the saving is seen.
  show() ..... THE ONE STEP A ROUND TAKES PER NOTE (Sam's Y, 15 Nov; chats 29/31 spent a third of their steps on
               greps and sed ranges): the note's words -> the code itself, ~40 numbered lines: the best def whole
               (or its head plus every line holding the note's words), then the runners-up' heads, then FILE:LINE
               for the rest. Rebuilds a stale page first. Words also count inside a def's comments and names.
  shots() .... the film's shots and times (its SHOTS list), saved to story/FILM-shots.json beside the page (importing
               a big film takes ~20 s, so once per code change); shot names are also read from `shot ==`/`in` lines.
  --shot/--at  code-finder change 1 (Sam's 1, 16 Nov; notes/proposals/code-finder.md): the notes table's shot and time
               go in apart from the note's words. Defs named for the shot and lines naming it in quotes score as a
               second count, so a shot the code does not know ("cast sheet") cannot push out a word hit; an unknown
               shot falls to the shot playing at --at, else the nearest name, said so.
  change 2 ... (Sam's yes, 16 Nov) module-level tables and constants are found like defs; any def or table whose one
               line holds 2+ of the note's words joins; tables whose keys name the note's thing are lifted (chin ->
               chin_long); the best line is shown before the head. --who (the notes table's who column) lifts a def or
               table named for them. Files are parsed once and kept until they change (the replay: 52 s -> 0.5 s).
  SAME ....... savings 2 (Sam's go, 27 Nov): Sam's everyday words bring the code's words with them (wrinkles -> age
               lines, crease; hover -> rest; overlap -> order, depth), a note's words only; page.py never searches
               itself. With --at, show prints a LOOK line: still.py cuts Sam's frame from the last render (savings 1).
  log ........ every show call writes one line to notes/logs/FILM-show.log; handover.py end flags a chat that changed
               the film's code today with no show call.
  film names . `protest-tiers` and `protest_tiers` both work (code files use _, story files use -).

    python3 source/page.py FILM show "note words" --shot SHOT --at SECONDS --who WHO [-n 40]   (one look per note;
                                                  shot, time and who from the notes table; any may be left out)
    python3 source/page.py FILM                  (writes story/FILM-page.md; prints its size against the code's)
    python3 source/page.py FILM find "the officer's arms clip the van" [-n 5]

People (item 4, 14 Nov): the page carries each person's description from story/FILM-people.txt (people.lines), so
`find` points a note on a person at their block. Places (item 5, chat 5d): one line per piece from
story/FILM-places.txt (its line number, view, kind and name), so a note on a place finds its line. Moves (item 7, chat 7): one line per move from story/FILM-moves.txt
(shot, who, the line), so a note on a move finds its line.
"""
import glob
import math, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def names(film):
    """(code name, story name): code files are protest_tiers*.py, story files protest-tiers-*.txt; either works."""
    return film.replace('-', '_'), film.replace('_', '-')


def own_files(film):
    """The film's own files (source/FILM*.py): what the page opens with and what a tie goes to."""
    film = names(film)[0]
    return sorted(f for f in glob.glob(os.path.join(HERE, f'{film}*.py')) if re.match(rf'{film}(_\w+)?\.py$', os.path.basename(f)))


def label(f):
    """How the page names a file: its bare name in source/, else its path from the project root (practice code in
    notes/learn: Vetoed lessons fix 11, the commonest hand search was practice code the finder could not reach)."""
    return os.path.basename(f) if os.path.dirname(os.path.abspath(f)) == HERE else os.path.relpath(f, ROOT)


def path_of(name):
    """A page name back to its file: a path from the root, a bare .py in source/, else a story list."""
    return os.path.join(ROOT, name) if '/' in name else os.path.join(HERE, name) if name.endswith('.py') else \
        os.path.join(ROOT, 'story', name)


def practice_files(film=None):
    """Practice code (notes/learn/**/*.py): the film's own (a folder named for it: notes/learn/vetoed-props for vetoed)
    when film is given, else every one."""
    got = sorted(glob.glob(os.path.join(ROOT, 'notes', 'learn', '**', '*.py'), recursive=True))
    if film is None:
        return got
    stem = names(film)[1]
    return [f for f in got if os.path.relpath(f, os.path.join(ROOT, 'notes', 'learn')).split(os.sep)[0]
            .startswith(stem)]


def _film_mods():
    """Every film's own modules (source/NAME*.py for each notes/NAME.md, as finderwarn.film_re): another film's code is
    never part of this film's reach, even when a shared file imports it for a test or an old fix."""
    names_ = []
    for d in (os.path.join(ROOT, 'notes'), os.path.join(ROOT, 'notes', 'archive')):
        for f in os.listdir(d) if os.path.isdir(d) else []:
            c = f[:-3].replace('-', '_')
            if f.endswith('.md') and os.path.exists(os.path.join(HERE, c + '.py')):
                names_.append(c)
    mods = [os.path.basename(f)[:-3] for f in glob.glob(os.path.join(HERE, '*.py'))]
    return {m for m in mods for c in names_ if re.match(rf'{c}(_\w+)?$', m)}


def _imports(path):
    """The source/ modules one file imports, at the top or inside a def (the kit imports lazily: `import people`)."""
    import ast
    key = ('imp', path, os.path.getmtime(path))
    if key not in _CACHE:
        got = set()
        for n in ast.walk(ast.parse(open(path, encoding='utf-8').read())):
            if isinstance(n, ast.Import):
                got |= {a.name.split('.')[0] for a in n.names}
            elif isinstance(n, ast.ImportFrom) and n.module and not n.level:
                got.add(n.module.split('.')[0])
        _CACHE[key] = {m for m in got if os.path.exists(os.path.join(HERE, m + '.py'))}
    return _CACHE[key]


def files(film):
    """R12 (Sam, 26 Nov: "It should cover everything in the project that we use!!"): the film's own files, then every
    shared file they reach by import, followed through (the drawing kit: views, body, limbs, people, solid_seat...;
    the checks), other films' own code left out. Own files first; the shared ones by name."""
    import parts                                 # a module kept in parts (cost-spike fix 5c): its parts are searched too
    mine = own_files(film)
    others = _film_mods() - {os.path.basename(f)[:-3] for f in mine}
    seen, todo = {os.path.basename(f)[:-3] for f in mine} | {'page'}, list(mine)   # never itself (its SAME table)
    while todo:
        for m in _imports(todo.pop()):
            if m not in seen and m not in others:
                seen.add(m); todo += parts.family(os.path.join(HERE, m + '.py'))   # its parts' imports are followed too
    shared = sorted(os.path.join(HERE, m + '.py') for m in seen - {os.path.basename(f)[:-3] for f in mine} - {'page'})
    reach = mine + practice_files(film) + [x for f in shared for x in parts.family(f)]   # fix 11: its practice too
    files.reach = {label(f) for f in reach}                  # find(): the film and its kit come first (R16)
    # R16 (Sam, 29 Nov: "I was assured the code lookup could now reach 100% of the project"): every other file too, so a
    # check run from outside (blankcheck, eyesread, whophotos), kit the film has not used yet, and a new film with no
    # code at all are found in one step. Order: the film, what it imports, the rest of the kit, other films, the tests
    # (find() weighs the last two down, so the film and its kit still win a tie).
    got = set(reach)
    rest = [f for f in sorted(glob.glob(os.path.join(HERE, '*.py'))) + practice_files() if f not in got]
    kind = lambda f: 2 if os.path.basename(f).startswith('kittests') or f == os.path.abspath(__file__) else \
        1 if os.path.basename(f)[:-3] in others or label(f).startswith('notes/') else 0
    return reach + sorted(rest, key=lambda f: (kind(f), f))


def tokens(text):
    return len(text) // 4


def build(film):
    film = names(film)[1]
    parts, code = [f'# {film}: the page a notes round reads (python3 source/page.py {film}; regenerate after any edit)\n',
                   'Read this, then only the lines a note points to (`page.py FILM find "note words"`).\n'], ''
    shared = [f'# {film}: the shared code this film uses (R12: the kit and checks it imports). Never read whole: '
              f'show/find search it with the page and point to the lines.\n']
    mine = set(own_files(film))
    for f in files(film):
        src = open(f, encoding='utf-8').read()
        code += src if f in mine else ''          # the saving printed is against the film's own code, as before
        if f in mine:                             # R16: the page a round reads keeps the short lines (under 15%);
            parts.append(f'\n## {label(f)} ({src.count(chr(10))} lines)\n' + '\n'.join(_codemap(src, False)))
            shared.append(f'\n## +{label(f)} (more of the same file, for a whole-project find)\n' +
                          '\n'.join(_codemap(src)))   # the long lines go to the map nobody reads whole
        else:
            shared.append(f'\n## {label(f)} ({src.count(chr(10))} lines)\n' + '\n'.join(_codemap(src)))
    import people                                 # item 4: each person's description lines (story/FILM-people.txt)
    ppl = people.lines(film)
    if ppl:
        parts.append(f'\n## {film}-people.txt ({len(ppl)} people; a note on a person changes their lines)\n' +
                     '\n'.join(f'- {n}: {_bare(txt)}' for n, txt in ppl))
    import places                                 # item 5: each place's pieces (story/FILM-places.txt), by line
    pcs = places.lines(film)
    if pcs:
        parts.append(f'\n## {film}-places.txt ({len(pcs)} pieces; a note on a place changes its line: open that line)\n' +
                     '\n'.join(_group(pcs, lambda t: tuple(t.split(': ', 1)) if ': ' in t else (t, ''))))
    import acting                                 # item 7: each shot's moves (story/FILM-moves.txt), by line
    mvs = acting.lines(film)
    if mvs:
        parts.append(f'\n## {film}-moves.txt ({len(mvs)} lines; a note on a move changes its line: open that line)\n' +
                     '\n'.join(_group([(n, acting.gist(t)) for n, t in mvs], lambda t: tuple(re.split(r' ?: ', t, maxsplit=1)) if re.search(r' ?: ', t) else (t, ''))))
    parts.append(f'\n(The shared code this film uses, {len(shared) - 1} files, is mapped in story/{film}-page-shared.md: '
                 'show and find search it too; do not read it whole.)')
    page = '\n'.join(parts) + '\n'
    out = os.path.join(ROOT, 'story', f'{film}-page.md')
    open(out, 'w', encoding='utf-8').write(page)
    open(shared_path(film), 'w', encoding='utf-8').write('\n'.join(shared) + '\n')
    return out, tokens(page), tokens(code)


def _codemap(src, long=True):
    """codemap.py's lines, made here (one process for ~110 files): every top-level def and class with its line and
    first docstring line, and each UPPER-CASE table."""
    import ast
    out, tree = [], ast.parse(src)
    doc = ' '.join((ast.get_docstring(tree) or '').split())   # R16: the file's own opening words (its MAP), searched too
    if doc and long:
        out.append(f'- 1: (the file) {re.sub(r"^MAP ", "", doc)}')   # R16 chat 5: whole, no 600 cut
    for n in tree.body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            full = (ast.get_docstring(n) or '').strip()
            doc = full.split('\n')[0][:110]
            more = ' '.join(full.split())[len(doc):].strip()   # R16: the rest (whole since chat 5), whole-project find only
            doc += f' ¦ {more}' if more and long else ''
            out.append(f'- {n.lineno}: `{"class " if isinstance(n, ast.ClassDef) else ""}{n.name}` {doc}')
        elif isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id.isupper():
            out.append(f'- {n.lineno}: {n.targets[0].id} (data)')
    return out


def _group(rows, split):
    """Rows (line, text) as '### head' once, then '- line: rest' under it: the shared start of neighbouring lines is
    said once (find counts the head's words too). split(text) -> (head, rest)."""
    out, cur = [], None
    for n, txt in rows:
        h, r = split(txt)
        if h != cur:
            out.append(f'### {h}'); cur = h
        out.append(f'- {n}: {r}')
    return out


def _bare(txt):
    """A person's line without its numbers (sizes, colours, seeds): the words a note would name stay."""
    return re.sub(r'\s+', ' ', re.sub(r'[-+]?\d+\.?\d*(\s*m\b)?|\bseed:?|[|]', ' ', txt)).strip()


# Sam's everyday words -> the words the code uses for the same thing (savings 2, Sam's go, 27 Nov: "too many wrinkles"
# found nothing; the code says age lines, creases, crow's feet). Added to a NOTE's words only, never to the code's.
SAME = {'wrinkle': 'age line crease crow nasolabial', 'older': 'age line', 'younger': 'age line',
        'hover': 'rest armrest', 'float': 'rest contact', 'resting': 'rest armrest',
        'sharp': 'rise fall snap head_min', 'jerky': 'rise fall snap', 'snap': 'rise fall',
        'overlap': 'order depth cover beyond', 'clip': 'order depth cover beyond', 'clipping': 'order depth cover',
        'vanish': 'pop', 'disappear': 'pop', 'appear': 'pop', 'materialise': 'pop', 'materialize': 'pop',
        'bob': 'nod', 'jump': 'leap', 'offscreen': 'frame edge on_screen', 'lost': 'frame edge on_screen',
        'mouth': 'lip mouth', 'smirk': 'smile lip', 'teeth': 'grin teeth', 'thick': 'line width weight'}


# R16 chat 5: building words that mean the same thing (each word in a group stands for all of them). Used by the
# whole-project find only (scope 'all'), on the note's side, after word endings are folded; SAME above is Sam's words.
BUILD_SAME = ['bed bunk cot mattress', 'hand palm finger', 'climb step stepup', 'sit seat seated chair sofa',
              'lie lying flat asleep', 'walk stride gait', 'head face', 'shirt top jumper', 'trouser leg',
              'wall room set', 'outside yard street', 'photo picture', 'voice lip sync', 'grip hold holding grab',
              'cup mug glass', 'car van truck', 'gun pistol rifle shoot fire', 'beard moustache stubble',
              'horse donkey pony ride']
IRREG = {'feet': 'foot', 'men': 'man', 'women': 'woman', 'teeth': 'tooth', 'children': 'child', 'knives': 'knife',
         'mice': 'mouse', 'geese': 'goose', 'people': 'person'}


def _stem(w):
    """R16 chat 5: one form for a word's endings, so stepping/step/stepped, planted/plant, feet/foot meet. Applied
    the same to the note and the code (whole-project find only), so an odd stem on both sides still matches."""
    w = IRREG.get(w, w)
    if w.endswith('ing') and len(w) >= 6:
        w = w[:-3]
    elif w.endswith('ed') and len(w) >= 5:
        w = w[:-2]
    elif w.endswith('ies') and len(w) >= 5:
        w = w[:-3] + 'y'
    if len(w) >= 4 and w[-1] == w[-2] and w[-1] not in 'lsz':
        w = w[:-1]                                   # stepp -> step, gripp -> grip, sitt -> sit
    if w.endswith('e') and len(w) >= 4:
        w = w[:-1]                                   # ride/riding -> rid, move/moved -> mov
    return w


def _stems(ws):
    return {_stem(w) for w in ws}


def _build_words(s):
    """A building question's words for the whole-project find: Sam's SAME, endings folded, then BUILD_SAME."""
    w = _stems(_note_words(s))
    for g in _BUILD_GROUPS:
        if w & g:
            w |= g
    return w


# A head that bobs is a nod, never the bob haircut (2 Dec: the new solid bob, bob3d.py, took Sam's note 26, "It's
# not a nod, it's a head-bob", away from the nod drawing; kittest tool_health_finder_head_bob went red). On the note's
# side only: 'bob' alone (a hairstyle) is left as it is.
HEAD_BOB = re.compile(r"\bhead[\s-]*bob\w*|\bbobb(?:ing|ed|les?)\b", re.I)


def _note_words(s):
    """A note's words plus the code's words for the same things (SAME)."""
    w = _words(HEAD_BOB.sub(' head nod ', s))
    return w | _words(' '.join(SAME[x].replace('_', ' ') for x in w if x in SAME))


def _words(s):
    return {w[:-1] if w.endswith('s') and len(w) > 4 else w for w in re.findall(r'[a-z]{3,}', s.lower())} - STOP


STOP = set('the and with for not but his her its are was one two too from that this what who into onto off out now '
           'just still more less very then than when where should could would can has have had all any him she they '
           # bookkeeping words: the code's comments are full of "Sam, 13 Nov, note 18, chat 5", which never name a thing
           'sam oct nov dec jan note animatic chat brief round warning again'.split())


_BUILD_GROUPS = [_stems(_words(g)) for g in BUILD_SAME]


def page_path(film):
    return os.path.join(ROOT, 'story', f'{names(film)[1]}-page.md')


def shared_path(film):
    """R12: the shared code's map, kept apart so a round that reads the page pays only for the film's own code."""
    return os.path.join(ROOT, 'story', f'{names(film)[1]}-page-shared.md')


def stale(film):
    """True when the page is missing or older than any film file or story list it is made from."""
    p = page_path(film)
    if not os.path.exists(p) or not os.path.exists(shared_path(film)):
        return True
    src = files(film) + glob.glob(os.path.join(ROOT, 'story', f'{names(film)[1]}-*.txt')) + [os.path.abspath(__file__)]
    # (the finder itself too: 27 Nov, a page built before page.files learnt to follow a module's parts missed a file)
    return any(os.path.getmtime(f) > os.path.getmtime(p) for f in src)


TAIL = 0.5


def _head(txt):
    """The part of a map line read at full weight: a file's first 600 characters, a def's first 240 (the cut before
    R16 chat 5); the rest is read too, at TAIL."""
    if txt.startswith('(the file)'):
        return txt[:611]
    if ' ¦ ' in txt:
        a, b = txt.split(' ¦ ', 1)
        return a + ' ¦ ' + b[:max(0, 240 - len(a))]
    return txt


def find(film, note, n=5, scope='film'):
    """A note's words against the map: [(score, FILE:LINE, what)], best first.
    scope 'film' (show, a round of Sam's notes): the film's own files, the kit they import and its story lists,
    scored as before R16 (how many of the note's words a def's first doc line holds), so a round finds what it did.
    scope 'all' (R16, Sam 29 Nov: the lookup must reach 100% of the project): every file in source/; rarer words count
    more, a word in the def's or the file's name counts double, each file's whole MAP and each whole docstring are
    searched (past the old cut at half weight), word endings are folded (_stem) and building words widened
    (BUILD_SAME); outside the film's reach a hit counts 1 (the kit; 0.7 lost 2 of 27 building questions), 0.5
    (other films), 0.4 (tests)."""
    p = page_path(film)
    if stale(film):
        build(film)
    files(film)                                  # sets files.reach for this film (stale() may have run another)
    near = files.reach | {os.path.basename(x) for x in glob.glob(os.path.join(ROOT, 'story', f'{names(film)[1]}-*.txt'))}
    want, cur, grp, rows = (_note_words(note) if scope == 'film' else _build_words(note)), '', '', []
    if not want:
        return []
    for ln in [x for q in (p, shared_path(film)) for x in open(q, encoding='utf-8')]:
        if ln.startswith('## '):
            cur, grp = ln[3:].split()[0], ''
        if ln.startswith('### '):
            grp = ln[4:]
        m = re.match(r'- (\d+): (.*)', ln)
        if not m:
            continue
        txt = m.group(2)
        if scope == 'film' and cur.startswith('+'):
            continue
        if scope != 'film':
            if not cur.startswith('+') and cur in {os.path.basename(f) for f in own_files(film)}:
                continue
            cur = cur.lstrip('+')
        if scope == 'film':
            if cur in near and not txt.startswith('(the file)'):
                short = txt.split(' ¦ ')[0]
                sc = len(want & _words((grp + ' ' + short).replace('_', ' ')))
                if sc:
                    rows.append((sc, f'{cur}:{m.group(1)}', (grp + ': ' + short)[:100]))
            continue
        name = re.findall(r'`(?:class )?(\w+)`', txt)
        head = _head(txt)
        w = _stems(_words((grp + ' ' + head).replace('_', ' ')))
        rows.append((cur, m.group(1), grp, txt.replace(' ¦ ', ' '), w,
                     _stems(_words(' '.join(name).replace('_', ' ') + ' ' + re.sub(r'\.\w+$', '', cur).replace('_', ' '))),
                     _stems(_words(txt.replace('_', ' '))) - w))
    mine = {os.path.basename(f) for f in own_files(film)}
    if scope == 'film':
        return sorted(rows, key=lambda h: (-h[0], h[1].split(':')[0] not in mine))[:n]
    key = ('df', p, os.path.getmtime(p), len(rows), 'stem+tail')
    if key not in _CACHE:
        df = {}
        for r in rows:
            for w in r[4] | r[5] | r[6]:
                df[w] = df.get(w, 0) + 1
        _CACHE[key] = df
    df, N = _CACHE[key], max(len(rows), 1)
    others = {m + '.py' for m in _film_mods()} - mine
    hits = []
    for cur, ln, grp, txt, w, nw, tail in rows:
        got = want & (w | nw | tail)
        if not got:
            continue
        # R16 chat 5: a word only in the long rest of a description counts half (whole at full weight: 22 -> 17 of 27
        # building questions, long files matched everything; at half: 22 of 27 kept, the new 10 went 3 -> 6)
        score = sum(math.log(1 + N / df.get(x, 1)) * (2 if x in nw else 1 if x in w else TAIL) for x in got)
        # R16: the film and the kit it uses keep the lead (last week's 12 real notes: 12 of 12 with the old reach,
        # 8 of 12 when the whole project counted the same); the rest of the kit, other films and the tests only win
        # when they match clearly better (what a build needs that the film has not used yet)
        score *= 1 if cur in near else 0.4 if cur.startswith('kittests') or cur == 'page.py' else 0.5 if cur in others else 1
        hits.append((round(score, 2), f'{cur}:{ln}', (grp + ': ' + txt)[:100] if grp else txt[:100]))
    return sorted(hits, key=lambda h: (-h[0], h[1].split(':')[0] not in mine))[:n]


_CACHE = {}


def _parsed(path):
    """(lines, defs, blocks, line words) for a file, kept until it changes. blocks: the module-level statements outside
    any def (tables, constants, X['k'] = ...): {start: (end, name)} (code-finder change 2)."""
    import ast
    key = (path, os.path.getmtime(path))
    if key not in _CACHE:
        src = open(path, encoding='utf-8').read()
        tree, defs, blocks = ast.parse(src), {}, {}
        for n in ast.walk(tree):
            if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
                defs[n.lineno] = (n.end_lineno, n.name)
        for n in tree.body:
            if isinstance(n, (ast.Assign, ast.AugAssign, ast.AnnAssign)):
                tg = n.targets[0] if isinstance(n, ast.Assign) else n.target
                blocks[n.lineno] = (n.end_lineno, ast.unparse(tg)[:40])
        lines = src.splitlines()
        _CACHE[key] = (lines, defs, blocks, [_words(x.replace('_', ' ')) for x in lines])
    return _CACHE[key]


def _defs(path):
    """{start line: (end line, name)} for the file's top-level defs and classes (and methods inside classes); with
    show.deep (change 2) the module-level tables and constants too."""
    _, defs, blocks, _ = _parsed(path)
    return {**blocks, **defs} if show.deep else defs


# a note asking for more or less of a thing ("chin still big") wants a number: the thing's setting in a table
SIZE = set('big bigger small smaller long longer short shorter wide wider narrow high higher low lower tall thin fat '
           'fast faster slow slower loud quiet dark darker light lighter bright close far large tiny huge'.split())


def _deep(film, want, seen):
    """Change 2: every def and table, scored by its best single line (the note's words met on one line: a comment
    naming the fix, a key like chin_long). A def or table joins the hits when one line holds 2+ of the note's words,
    or, when the note asks for more or less of something, a table's key holds one of its words. -> [(0, where, name)]."""
    size, things = (want & SIZE) or not show.gate, want - SIZE
    out = []
    for f in [x for x in files(film) if label(x) in files.reach]:   # R16: the film's reach, as before
        lines, defs, blocks, lw = _parsed(f)
        for ln, (end, name) in {**blocks, **defs}.items():
            where = f'{label(f)}:{ln}'
            if where in seen:
                continue
            best = max((len(want & lw[k - 1]) for k in range(ln, min(end, len(lw)) + 1)), default=0)
            keyed = ln in blocks and size and any(things & _words(' '.join(re.findall(r'(\w+)\s*=', lines[k - 1])).replace('_', ' '))
                                                  for k in range(ln, end + 1))
            if best >= 2 or keyed:
                out.append((0, where, name))
    return out


def _line_score(path, ln, end, want):
    """The best single line's count of the note's words (change 2), and its line number."""
    lw = _parsed(path)[3]
    return max(((len(want & lw[k - 1]), k) for k in range(ln, min(end, len(lw)) + 1)), default=(0, ln))


def shots(film):
    """[(name, start, end)] from the film's SHOTS list, cached in story/FILM-shots.json until a code file is newer."""
    import json
    code, story = names(film)
    cache = os.path.join(ROOT, 'story', f'{story}-shots.json')
    fs = own_files(film)
    if os.path.exists(cache) and all(os.path.getmtime(f) <= os.path.getmtime(cache) for f in fs):
        return [tuple(x) for x in json.load(open(cache))]
    got = []
    try:
        r = subprocess.run([sys.executable, '-c', f'import json,{code} as m;print(json.dumps([[str(x[0]),float(x[1]),'
                            f'float(x[2])] for x in m.SHOTS]))'], cwd=HERE, capture_output=True, text=True, timeout=180)
        got = [tuple(x) for x in json.loads(r.stdout.strip().splitlines()[-1])]
    except Exception:
        pass
    names_ = {n for n, _, _ in got}
    for f in fs:                                  # shots only branched on (`shot in ('tvroom', 'push')`)
        for ln in open(f, encoding='utf-8'):
            m = re.search(r'\b(?:shot|s|shot_of\([^)]*\))\s*(?:==|in)\s*\(?([^:\n]*)', ln)
            if m:
                for n in re.findall(r"'([a-z][a-z0-9_]*)'", m.group(1)):
                    if n not in names_:
                        names_.add(n); got.append((n, -1.0, -1.0))
    if fs:
        json.dump(got, open(cache, 'w'))
    return got


def _shot_of(film, shot, at):
    """The code's shot names the notes table's shot text means: ([names], message or '')."""
    import difflib
    table = shots(film)
    known = [n for n, _, _ in table]
    named = [w for w in re.findall(r'[a-z][a-z0-9_]*', (shot or '').lower()) if w in known]
    if named:
        return list(dict.fromkeys(named)), ''
    if at is not None:
        playing = [n for n, a, b in table if a <= at < b]
        if playing:
            return playing, f'shot "{shot}" is not a name in the code; at {at:g} s the code plays {playing[0]}' if shot else ''
    near = difflib.get_close_matches((shot or '').lower().split(',')[0].strip(), known, 1, 0.5) if shot else []
    if near:
        return near, f'shot "{shot}" is not a name in the code; nearest name: {near[0]}'
    return [], (f'shot "{shot}" is not in the code (a new shot? add it beside the nearest like one)' if shot else '')


def _at(txt):
    """The notes table's time column ('49.45-53.6', '36.8', 'all', '-') -> one second or None."""
    nums = [float(x) for x in re.findall(r'\d+(?:\.\d+)?', txt or '')]
    return sum(nums[:2]) / len(nums[:2]) if nums else None


def _log(film, note, shot, at, res):
    from datetime import datetime
    if os.environ.get('KITTESTS_RUNNING'):        # R16 chat 5: a kit test's lookup is not a real note (finder_use)
        return
    d = os.path.join(ROOT, 'notes', 'logs')
    os.makedirs(d, exist_ok=True)
    top = res[0][0].split()[0] if res else '-'
    with open(os.path.join(d, f'{names(film)[1]}-show.log'), 'a', encoding='utf-8') as f:
        f.write(f'{datetime.now().isoformat(timespec="seconds")}\t{shot or "-"}\t{at if at is not None else "-"}\t'
                f'{top}\t{" ".join(note.split())[:100]}\t'
                f'{os.environ.get("CLAUDE_CODE_REMOTE_SESSION_ID", "local").split("_")[-1][-8:]}\t'   # finder-use: the chat
                f'{",".join(dict.fromkeys(h.split()[1 if h.startswith("also ") else 0].split(":")[0] for h, _ in res)) or "-"}\n')


# tool-health-fix 17 Dec, 1 (Coplifting, Sam 14 Dec: "the right ear is gone" as she turns): the finder found the ear
# drawing and the haircut drawing, never the def that draws the ears and THEN lays the hair over them, where the fix
# went (people_parts._front_head -> solid_cut). A note that something is gone, hidden or missing now also lifts the
# defs that call the missing part's own drawing: they hold the order things are drawn in.
GONE = re.compile(r'\b(gone|missing|vanish\w*|disappear\w*|hidden|hid(?:es|ing)?|lost|covered|swallowed|cut off)\b', re.I)


def _layer_callers(film, note, seen, n=2):
    """[(FILE:LINE, name)] the defs in the film's reach that call a drawing named for one of the note's things
    (ear -> ears(...)), best first by the note's words in their body."""
    m = GONE.search(note)                                # the missing thing is named beside the word: "the right
    near = re.findall(r'[a-z]{3,}', note[:m.start()].lower())[-3:] + re.findall(r'[a-z]{3,}', note[m.end():].lower())[:3]
    raw = set(near) - STOP                               # ear is gone", "a missing hat", "lost his glasses"
    paths = files(film)
    named = {}
    for f in paths:
        for ln, (end, name) in _defs(f).items():
            if name in raw or name.rstrip('s') in raw:
                named[name] = f
    if not named:
        return []
    call = re.compile(r'\b(?:' + '|'.join(map(re.escape, named)) + r')\(')
    import parts
    dist, todo = {os.path.basename(f)[:-3]: 0 for f in own_files(film)}, list(own_files(film))
    while todo:                                          # how many imports from the film's own code: a tie goes to the
        f = todo.pop(0)                                  # drawing path the film really uses (Coplifting's manager is
        d = dist[os.path.basename(f)[:-3]]               # drawn by people_parts, not facehouse or a newsdesk head)
        for m in _imports(f):
            if m not in dist and os.path.exists(os.path.join(HERE, m + '.py')):
                fm = parts.family(os.path.join(HERE, m + '.py'))
                dist.update({m: d + 1}, **{os.path.basename(x)[:-3]: d + 1 for x in fm})
                todo += fm
    fam = lambda f: os.path.basename(parts.family(f)[0])[:-3]
    want, out = _note_words(note), []
    for f in paths:
        b = os.path.basename(f)
        if b.startswith(('kittest', 'page', 'handover')) or fam(f) not in dist:
            continue                                     # tools and code the film never runs are not its layering
        lines = open(f, encoding='utf-8').read().splitlines()
        for ln, (end, name) in _defs(f).items():
            body = lines[ln:end]
            if name in named or not any(call.search(x) and not x.lstrip().startswith(('def ', '#')) for x in body):
                continue
            where = f'{os.path.basename(f)}:{ln}'
            if where not in seen:
                out.append((len(want & _words(' '.join(body).replace('_', ' '))), -dist[fam(f)], where, name))
    return [(w, nm) for *_, w, nm in sorted(out, key=lambda h: (-h[0], -h[1]))[:n]]


def show(film, note, budget=40, shot=None, at=None, who=None):
    """A note's words -> the code to read: [(header, [(line number, text)])], at most ~budget code lines in all.
    The best hit gets the lion's share: the whole def if it fits, else its first lines plus every line holding the
    note's words (one line either side). Runners-up get their first lines; the rest are listed as FILE:LINE.
    shot/at (the notes table's columns) add a second count: defs named for the shot, lines naming it in quotes."""
    want = _note_words(note)
    hits = find(film, note, 12, 'film')
    sh, msg = _shot_of(film, shot, at) if (shot or at is not None) else ([], '')
    show.msg = msg
    quoted = re.compile('|'.join(rf"""['"]{re.escape(n)}['"]""" for n in sh)) if sh else None
    if sh:                                        # the shot's own defs and the defs that branch on it join the hits
        seen = {w for _, w, _ in hits}
        for f in own_files(film):
            lines = open(f, encoding='utf-8').read().splitlines()
            for ln, (end, name) in _defs(f).items():
                own = any(name == n or name.startswith(n + '_') or name.endswith('_' + n) for n in sh)
                if (own or any(quoted.search(x) for x in lines[ln - 1:end])) and f'{label(f)}:{ln}' not in seen:
                    hits.append((0, f'{label(f)}:{ln}', name))
    if show.deep:                                 # change 2: tables, and defs whose one line names the note's thing
        hits += _deep(film, want, {w for _, w, _ in hits})
    layer = _layer_callers(film, note, set()) if GONE.search(note) else []
    if layer:                                     # a part that vanished: where it is drawn and what is drawn after it
        top, have = max([h[0] for h in hits] + [1]), {w for _, w, _ in hits}
        hits += [(top, w, n) for w, n in layer if w not in have]
    # words inside a def's body (comments, names) break ties and lift a def whose docstring missed the note
    rescored, mine = [], set(own_files(film))
    for score, where, what in hits:
        f, ln = where.rsplit(':', 1)
        path, ln = path_of(f), int(ln)
        body = 0
        if f.endswith('.py'):
            end = _defs(path).get(ln, (ln, ''))[0]
            src = open(path, encoding='utf-8').read().splitlines()[ln - 1:end]
            body = len(want & _words(' '.join(src).replace('_', ' ')))
            if sh:                                # the shot's count: its own def 3, each line naming it 1 (at most 3)
                name = _defs(path).get(ln, (0, ''))[1]
                own = any(name == n or name.startswith(n + '_') or name.endswith('_' + n) for n in sh)
                body += 3 * own + min(3, sum(1 for x in src if quoted.search(x)))
            if show.deep and who:                 # the notes table's who column: a def or table named for them
                name = _defs(path).get(ln, (0, ''))[1].lower()
                body += 2 * len(_words(who) & _words(name.replace('_', ' ').replace("'", ' ')))
            if show.deep:                         # one line holding several of the note's words is the fix's line
                best = _line_score(path, ln, end, want)[0]
                body += 2 * best if best >= 2 else 0
                if ln in _parsed(path)[2] and (want & SIZE or not show.gate):       # a settings table a more-or-less note may want
                    keys = ' '.join(re.findall(r'(\w+)\s*=', ' '.join(src))).replace('_', ' ')
                    body += 3 * len((want - SIZE) & _words(keys))
        if score or body:                         # R12: shared code counts a little less than the film's own
            rescored.append((score * 2 + body - (0 if path in mine else show.shared), where, what, path, ln))
    rescored.sort(key=lambda h: (-h[0], h[3] not in mine))      # R12: a tie goes to the film's own code
    if layer:                                     # the layering defs come straight after the best hit (shared code
        lw = {w for w, _ in layer}                # nearly always, so the film's-own lead would bury them)
        rescored = rescored[:1] + [h for h in rescored if h[1] in lw] + [h for h in rescored[1:] if h[1] not in lw]
    out, left = [], budget
    for i, (score, where, what, path, ln) in enumerate(rescored):
        if left <= 2:                             # each def's header is a line too; at most 3 more as FILE:LINE
            if sum(1 for _, r in out if not r) < 3:
                out.append((f'also {where}  {what}', []))
            continue
        lines = open(path, encoding='utf-8').read().splitlines()
        if not path.endswith('.py'):
            take = list(range(max(1, ln), min(len(lines), ln + 2) + 1))
        else:
            end = _defs(path).get(ln, (ln + 10, ''))[0]
            span = list(range(ln, end + 1))
            room = min(show.first, left - 6) if i == 0 else min(show.rest, left)
            if len(span) <= room:
                take = span
            else:
                keep = set(span[:min(show.head, room)])
                for k in span:
                    if want & _words(lines[k - 1].replace('_', ' ')) or (quoted and quoted.search(lines[k - 1])):
                        keep |= {k - 1, k, k + 1}
                first = [k for k in span if quoted and quoted.search(lines[k - 1])][:max(1, room // 2)]
                must = {ln} | {k for k in first} | {k + 1 for k in first}     # the shot's own lines before the head
                if show.deep:                     # change 2: the def's best line (and its neighbours) before the head
                    b, k = _line_score(path, ln, end, want)
                    if b:
                        must |= {k - 1, k, k + 1} if b >= 2 or room > 5 else {k}
                rest = sorted(k for k in keep - must if ln <= k <= end)
                take = sorted((sorted(k for k in must if ln <= k <= end) + rest)[:room])
        out.append((f'{where}  {what}', [(k, lines[k - 1]) for k in take]))
        left -= len(take) + 1
    # R16: the rest of the project is reached too: its best matches outside the film's reach, listed (never opened)
    shown = {w for h, _ in out for w in [h.split()[1] if h.startswith('also') else h.split()[0]]}
    proj = [h for h in find(film, note, 10, 'all') if h[1].split(':')[0] not in files.reach and h[1] not in shown][:3]
    size = lambda: sum(len(r) + 1 for _, r in out)
    for sc, where, what in proj:                  # each takes the place of the film's last listed runner-up if needed,
        while size() + 1 > budget + 4 and any(h.startswith('also') and '(elsewhere' not in h for h, _ in out):
            out.pop(max(i for i, (h, _) in enumerate(out) if h.startswith('also') and '(elsewhere' not in h))
        if size() + 1 > budget + 4:               # so the answer stays under budget + 5 lines (bar: <45 at 40)
            break
        out.append((f'also {where}  (elsewhere in the project) {what[:80]}', []))
    return out


show.first, show.rest, show.head = 16, 5, 3     # lines for the best def, each runner-up, a def's head
show.shared = int(os.environ.get('FINDER_SHARED', '5'))   # R12: points a shared file's hit gives up to the film's own
                                                          # (5: the Blessed replay keeps 25/26, 14/14 and round_page its two; 0-4 lose one)
show.gate = False                                # True: tables lifted only for a more-or-less note (SIZE words);
                                                 # off since 16 Nov: same replay score without the hand list
show.deep = os.environ.get('FINDER_DEEP', '1') == '1'  # code-finder change 2 (Sam's yes, 16 Nov); FINDER_DEEP=0 turns it off


def main(a):
    if not a or a[0] in ('-h', '--help'):
        print(__doc__); return 0
    if len(a) > 2 and a[1] == 'show':
        b = int(a[a.index('-n') + 1]) if '-n' in a else 40
        shot = a[a.index('--shot') + 1] if '--shot' in a else None
        at = _at(a[a.index('--at') + 1]) if '--at' in a else None
        who = a[a.index('--who') + 1] if '--who' in a else None
        res = show(a[0], a[2], b, shot, at, who)
        _log(a[0], a[2], shot, at, res)
        if getattr(show, 'msg', ''):
            print('note: ' + show.msg)
        if at is not None:                         # savings 1 (Sam's go, 27 Nov): the look, cut from the last render
            print(f'LOOK: python3 source/still.py {a[0]} {at:g} [--box X0,Y0,X1,Y1] (what Sam saw; add --after once '
                  f'the code is changed, for the new frame beside it)')
        if not res:
            print('no code matches those words: try the thing on screen (who, what object), or `page.py FILM` and read the page')
        for head, rows in res:
            print(f'== {head}' if rows else f'   {head}')
            last = None
            for k, t in rows:
                if last is not None and k != last + 1:
                    print('      ...')
                print(f'{k:6}  {t}')
                last = k
        return 0
    if len(a) > 2 and a[1] == 'find':
        n = int(a[a.index('-n') + 1]) if '-n' in a else 5
        for s, where, what in find(a[0], a[2], n, 'film' if '--film' in a else 'all'):   # R16: the whole project
            print(f'{where}  ({s}) {what}')
        return 0
    out, pg, code = build(a[0])
    print(f'page: {os.path.relpath(out, ROOT)} ~{pg:,} tokens (the code ~{code:,}; {pg * 100 // max(code, 1)}%)')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
