#!/usr/bin/env python3
"""MAP  projectmap: one page that says where everything is, made from the code itself (Sam, 24 Dec: "organising our project internally, making it easier to search, understand and execute for yourself").

    python3 source/projectmap.py            writes guides/project-map.md and .ignore
    python3 source/projectmap.py check      says what is out of date (the kit test project_map_is_true)

  DOORS ........ what a chat wants to do -> the one file it opens for that. A door that is gone, or a new drawing kit
                 (blocks_*.py) with no group, is a fault.
  groups() ..... every file in source/ put in ONE group: new (a new film loads it), tool (run by name), tests, film
                 (a finished film's own), left (nothing in use loads it).
  page(), ignored() ... the page, and the list that keeps searches off dead code. Nothing is moved or deleted: a file in
                 the list still runs, still loads, and is still found when a search names it.
"""
import ast
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PAGE, SKIP = os.path.join(ROOT, 'guides', 'project-map.md'), os.path.join(ROOT, '.ignore')

DOORS = [
    ('A new film', [('start one: copy this', 'satire_template'), ('what every film shares', 'film_engine'), ('its steps, first to last', 'kitfilm')]),
    ('People (flat, the house style)', [
        ('put somebody in a picture', 'blocks_people'), ('how a flat person is drawn', 'blocks_flat'), ('faces', 'blocks_face'), ('talking lips', 'blocks_speech'),
        ('clothes', 'blocks_wear'), ('invented people', 'blocks_folk'), ('crowds', 'blocks_crowd'), ('seats and benches', 'blocks_seats')]),
    ('Movement', [('recorded moves', 'blocks_moves'), ('falls, rolls, running', 'blocks_acts'), ('sitting, standing about, holding', 'blocks_poses'), ('dancing', 'blocks_dance'),
                  ('fights', 'blocks_bouts'), ('cloth in the hands', 'blocks_fabric')]),
    ('Places and things', [('a place from a few plain lines', 'places'), ('a room built in 3D', 'sets'), ('the House of Commons', 'commons_set'), ('a new prop, from its photo', 'propsheet')]),
    ('Clipping', [('who is in front (and nearest shows by itself)', 'cover'), ('what goes into what, in metres', 'world'), ('a flat person as distances and solids', 'flatsolid'),
                  ('nothing sent unchecked', 'clipstamp')]),
    ('Other checks', [('before an animatic', 'preflight'), ('things that pop', 'popcheck'), ('bodies', 'humancheck'), ('is this them?', 'nametest'), ('a fresh eye', 'critique')]),
    ('Sound and finishing', [('Sam\'s recordings', 'voices'), ('sound', 'audiokit'), ('subtitles', 'subtitles'), ('the finishing step', 'finish'), ('finished films, kept', 'freeze')]),
    ('Running the project', [('find code by plain words', 'page'), ('start and end of a chat', 'handover'), ('cost', 'ledger'), ('kit tests', 'kittests'), ('are the tools still working', 'toolhealth'),
                             ('this page', 'projectmap')]),
]
NOISE = ['notes/archive/', 'notes/proposals/', 'notes/ledger/', 'notes/logs/', 'notes/kittest-stamps.tsv', 'story/*-page*.md', 'source/data/', '*.jsonl']


def modules():
    return {os.path.basename(f)[:-3]: open(f, encoding='utf-8').read() for f in sorted(glob.glob(os.path.join(HERE, '*.py')))}


def loads(src):
    """Each file -> the files it loads (also by __import__, import_module, and the pieces a big file is kept in, parts.py)."""
    out = {}
    for m, s in src.items():
        r = set()
        for n in ast.walk(ast.parse(s)):
            if isinstance(n, ast.Import):
                r |= {a.name.split('.')[0] for a in n.names}
            elif isinstance(n, ast.ImportFrom) and n.module:
                r.add(n.module.split('.')[0])
            elif isinstance(n, ast.Call) and n.args and isinstance(n.args[0], ast.Constant) and (getattr(n.func, 'id', '') or getattr(n.func, 'attr', '')) in ('__import__', 'import_module'):
                r.add(str(n.args[0].value).split('.')[0])
        if '_PARTS' in s:
            r |= {x for x in re.findall(r"'(\w+)'", s) if x.startswith(m + '_')}
        out[m] = (r & set(src)) - {m}
    return out


def films():
    d = json.load(open(os.path.join(HERE, 'data', 'freeze', 'films.json')))
    return {k.replace('-', '_') for k in d}


def groups(src=None):
    src = src or modules()
    L = loads(src)

    def reach(start):
        seen, todo = set(), list(start)
        while todo:
            m = todo.pop()
            if m not in seen:
                seen.add(m)
                todo += L[m]
        return seen
    named = set()
    for f in [os.path.join(ROOT, 'CLAUDE.md')] + glob.glob(os.path.join(ROOT, 'guides', '*.md')) + glob.glob(os.path.join(ROOT, '.claude', '*.json')) + glob.glob(os.path.join(ROOT, '.claude', 'hooks', '*')) \
            + glob.glob(os.path.join(HERE, '*.sh')):
        if os.path.isfile(f) and os.path.abspath(f) != PAGE:
            named |= set(re.findall(r'\b(\w+)\.py\b', open(f, encoding='utf-8', errors='ignore').read())) & set(src)
    own = {m for m in src if any(m == s or m.startswith(s + '_') for s in films())}
    new = reach({'satire_template'} | {m for m in src if m.startswith('blocks_')} | {m for _, D in DOORS for _, m in D if m in src})
    tests = {m for m in src if m.startswith('kittests')}
    by_tests = set().union(*(L[m] for m in tests)) if tests else set()
    out = {}
    for m in src:
        out[m] = ('tests' if m in tests else 'new' if m in new else 'film' if m in own else 'tool' if m in named or m in by_tests else 'left')
    return out


def said(s):
    """The first plain sentence a file says about itself."""
    t = (ast.get_docstring(ast.parse(s)) or '').split('\n\n')[0].replace('\n', ' ')
    t = re.sub(r'^(MAP\s+)?(\w+: )?', '', t).strip()
    return re.split(r'(?<=[a-z)])[.;:] ', t)[0][:110]


def page(src=None):
    src = src or modules()
    G = groups(src)
    size = {m: s.count('\n') for m, s in src.items()}
    n = {g: [m for m in src if G[m] == g] for g in ('new', 'tool', 'tests', 'film', 'left')}
    out = ['# Where everything is (made by `python3 source/projectmap.py`; never edited by hand)', '',
           'Open the one file named; its first lines (MAP) list what is in it. For anything else: `python3 source/page.py FILM find "plain words"`.', '']
    for head, D in DOORS:
        out += [f'**{head}**'] + [f'- {what}: `source/{m}.py`' for what, m in D] + ['']
    out += ['**Not code:** the rules `guides/film-quality-rules.md`; the look `guides/satire.md`; what each stage reads `guides/job-packs.md`; every kit piece `guides/kit-catalogue.md`; '
            'live jobs `notes/next-jobs.md`; a film\'s notes `notes/FILM.md`; finished jobs `notes/archive/`.', '',
            '**What the files are**',
            f'- A new film loads: {len(n["new"])} files, {sum(size[m] for m in n["new"]):,} lines.',
            f'- Run by name, or by a test: {len(n["tool"])} files, {sum(size[m] for m in n["tool"]):,} lines. Kit tests: {len(n["tests"])} files, {sum(size[m] for m in n["tests"]):,} lines.',
            f'- Finished films\' own, no new film loads them: {len(n["film"])} files, {sum(size[m] for m in n["film"]):,} lines. Loaded by nothing in use: {len(n["left"])} files, {sum(size[m] for m in n["left"]):,} lines.',
            '- Searches (the Grep tool, ripgrep) skip those last two and old records (`.ignore`). To search one, name it: a named file or folder is always searched, or add `--no-ignore`.',
            f'- Finished films\' code a new film still drags in: {", ".join(sorted(m for m in n["new"] if any(m == s or m.startswith(s + "_") for s in films())))}.', '']
    return '\n'.join(out)


def ignored(src=None):
    G = groups(src)
    return '\n'.join(['# Made by python3 source/projectmap.py: what a search skips (guides/project-map.md). Nothing here is unused by git.']
                     + NOISE + [f'source/{m}.py' for m in sorted(G) if G[m] in ('film', 'left')]) + '\n'


def faults():
    src = modules()
    out = [f'{m}.py: a door on the page, and the file is gone' for _, D in DOORS for _, m in D if m not in src]
    if out:
        return out
    for path, want in ((PAGE, page(src)), (SKIP, ignored(src))):
        have = open(path, encoding='utf-8').read() if os.path.exists(path) else ''
        if re.sub(r'[\d,]+ lines', '', have) != re.sub(r'[\d,]+ lines', '', want):
            out.append(f'{os.path.relpath(path, ROOT)} is out of date: python3 source/projectmap.py')
    return out


if __name__ == '__main__':
    if sys.argv[1:] == ['check']:
        F = faults()
        print('\n'.join(F) or 'projectmap: true')
        sys.exit(bool(F))
    S = modules()
    open(PAGE, 'w', encoding='utf-8').write(page(S))
    open(SKIP, 'w', encoding='utf-8').write(ignored(S))
    print(page(S))
